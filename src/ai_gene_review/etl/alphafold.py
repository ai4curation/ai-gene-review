"""AlphaFold Database (AFDB) lookup and per-residue confidence features.

This is the fetch-and-extract half of the AlphaFold workflow described in
``projects/ALPHAFOLD.md``: given a UniProt accession, look the entry up in the
AlphaFold Database and turn its per-residue pLDDT into the spans a reviewer
actually wants to see — which stretches are confidently folded and which are
predicted to be disordered.

What this module does **not** do, deliberately:

* It makes no GO judgement. A pLDDT profile says how confident the predictor
  was, not whether an annotation is right. Nothing here should be cited as
  evidence for or against a term on its own.
* It does not detect transmembrane segments, ligand pockets or active sites.
  Those need the coordinates and a hydrophobicity/geometry analysis, not the
  confidence track.
* It does not fetch predicted complexes. ``AlphaFoldEntry.is_complex`` only
  reports whether AFDB says a quaternary prediction exists for the accession.

The confidence bands are AFDB's own: pLDDT above 90 is very high, 70-90 is
confident, 50-70 is low, and below 50 is very low and commonly indicates a
disordered region rather than a wrong fold.

One behaviour to keep in mind: :attr:`ConfidenceProfile.confident_spans` and
:attr:`ConfidenceProfile.disordered_spans` are filtered by ``min_span_length``,
which drops short spans but does *not* bridge short gaps. A stretch that
oscillates across the threshold every few residues therefore appears in neither
list, so absence from ``disordered_spans`` is not evidence of a confident fold.
:attr:`ConfidenceProfile.banded_spans` is the unfiltered partition, and
:attr:`ConfidenceProfile.confident_fraction` counts residues rather than spans.

Example (offline, using the test fixtures)::

    >>> from pathlib import Path
    >>> fixtures = Path(__file__).resolve().parents[3] / "tests/input/alphafold"
    >>> entry = load_entry(fixtures / "P38113-prediction.json")
    >>> entry.accession, entry.uniprot_id, entry.sequence_length
    ('P38113', 'ADH5_YEAST', 351)
    >>> plddt = load_plddt(fixtures / "P38113-confidence.json")
    >>> profile = ConfidenceProfile(entry, plddt, min_span_length=4)
    >>> round(profile.mean_plddt, 2)
    95.98
    >>> profile.disordered_spans
    [ConfidenceSpan(start=1, end=4, band=None, mean_plddt=53.27, min_plddt=40.81)]
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any, Callable, Iterator, Mapping, Sequence

import requests

__all__ = [
    "AFDB_API_TEMPLATE",
    "AlphaFoldEntry",
    "AlphaFoldLookupError",
    "ConfidenceBand",
    "ConfidenceProfile",
    "ConfidenceSpan",
    "DEFAULT_CACHE_DIR",
    "DEFAULT_MIN_SPAN_LENGTH",
    "DISORDER_PLDDT_THRESHOLD",
    "banded_spans",
    "fetch_confidence_profile",
    "fetch_entry",
    "fetch_plddt",
    "load_entry",
    "load_plddt",
    "plddt_band",
    "spans_at_or_above",
    "spans_below",
]

AFDB_API_TEMPLATE = "https://alphafold.ebi.ac.uk/api/prediction/{accession}"

#: AFDB's static file host rejects requests without a User-Agent (HTTP 403),
#: so every request this module makes sets one.
USER_AGENT = "ai-gene-review (https://github.com/ai4curation/ai-gene-review)"

DEFAULT_CACHE_DIR = Path(".cache/alphafold")

#: pLDDT at or below this is treated as "not confidently folded". AFDB calls
#: 70 the floor of its "confident" band.
DISORDER_PLDDT_THRESHOLD = 70.0

#: Shorter runs are noise at the band boundaries; a span has to reach this many
#: residues before it is reported as a feature.
DEFAULT_MIN_SPAN_LENGTH = 5

_REQUEST_TIMEOUT = 60


class AlphaFoldLookupError(RuntimeError):
    """Raised when AFDB has no usable prediction for an accession."""


class ConfidenceBand(str, Enum):
    """AFDB's four pLDDT confidence bands."""

    VERY_LOW = "VERY_LOW"
    LOW = "LOW"
    CONFIDENT = "CONFIDENT"
    VERY_HIGH = "VERY_HIGH"

    def __str__(self) -> str:
        """Render as the bare band name, so YAML output stays readable."""
        return self.value


def plddt_band(plddt: float) -> ConfidenceBand:
    """Return the AFDB confidence band for a single pLDDT score.

    >>> plddt_band(97.2)
    <ConfidenceBand.VERY_HIGH: 'VERY_HIGH'>
    >>> plddt_band(90.0)
    <ConfidenceBand.VERY_HIGH: 'VERY_HIGH'>
    >>> plddt_band(75.0)
    <ConfidenceBand.CONFIDENT: 'CONFIDENT'>
    >>> plddt_band(55.0)
    <ConfidenceBand.LOW: 'LOW'>
    >>> plddt_band(31.4)
    <ConfidenceBand.VERY_LOW: 'VERY_LOW'>
    """
    if plddt >= 90.0:
        return ConfidenceBand.VERY_HIGH
    if plddt >= DISORDER_PLDDT_THRESHOLD:
        return ConfidenceBand.CONFIDENT
    if plddt >= 50.0:
        return ConfidenceBand.LOW
    return ConfidenceBand.VERY_LOW


@dataclass(frozen=True)
class ConfidenceSpan:
    """A contiguous run of residues sharing a confidence property.

    ``start`` and ``end`` are inclusive residue numbers in the modelled
    protein's own numbering. ``band`` is set only for band-partitioned spans;
    threshold-derived spans leave it ``None`` because the run can straddle two
    bands.

    >>> span = ConfidenceSpan(start=3, end=11, band=None, mean_plddt=42.0, min_plddt=30.0)
    >>> span.length
    9
    """

    start: int
    end: int
    band: ConfidenceBand | None
    mean_plddt: float
    min_plddt: float

    @property
    def length(self) -> int:
        """Number of residues in the span."""
        return self.end - self.start + 1

    def to_dict(self) -> dict[str, Any]:
        """Return a plain-data mapping, suitable for YAML or JSON output."""
        data: dict[str, Any] = {
            "start": self.start,
            "end": self.end,
            "length": self.length,
            "mean_plddt": self.mean_plddt,
            "min_plddt": self.min_plddt,
        }
        if self.band is not None:
            data["band"] = str(self.band)
        return data


def _runs(
    plddt: Sequence[float],
    key: Callable[[float], Any],
    *,
    offset: int,
) -> Iterator[tuple[Any, int, int]]:
    """Yield ``(key_value, start, end)`` for each maximal run of equal keys."""
    if not plddt:
        return
    run_key = key(plddt[0])
    run_start = 0
    for index in range(1, len(plddt)):
        current = key(plddt[index])
        if current != run_key:
            yield run_key, run_start + offset, index - 1 + offset
            run_key = current
            run_start = index
    yield run_key, run_start + offset, len(plddt) - 1 + offset


def _span(
    plddt: Sequence[float],
    start: int,
    end: int,
    band: ConfidenceBand | None,
    offset: int,
) -> ConfidenceSpan:
    scores = plddt[start - offset : end - offset + 1]
    return ConfidenceSpan(
        start=start,
        end=end,
        band=band,
        mean_plddt=round(sum(scores) / len(scores), 2),
        min_plddt=min(scores),
    )


def banded_spans(
    plddt: Sequence[float],
    *,
    min_length: int = 1,
    offset: int = 1,
) -> list[ConfidenceSpan]:
    """Partition a pLDDT track into contiguous same-band spans.

    Unlike :func:`spans_below` and :func:`spans_at_or_above` this covers the
    whole sequence, so it is the compact view of a confidence profile.

    >>> track = [30.0, 35.0, 95.0, 96.0, 97.0, 45.0]
    >>> [(s.start, s.end, str(s.band)) for s in banded_spans(track)]
    [(1, 2, 'VERY_LOW'), (3, 5, 'VERY_HIGH'), (6, 6, 'VERY_LOW')]
    >>> [(s.start, s.end) for s in banded_spans(track, min_length=2)]
    [(1, 2), (3, 5)]
    """
    return [
        _span(plddt, start, end, band, offset)
        for band, start, end in _runs(plddt, plddt_band, offset=offset)
        if end - start + 1 >= min_length
    ]


def spans_below(
    plddt: Sequence[float],
    threshold: float = DISORDER_PLDDT_THRESHOLD,
    *,
    min_length: int = 1,
    offset: int = 1,
) -> list[ConfidenceSpan]:
    """Return runs of residues whose pLDDT is strictly below ``threshold``.

    >>> track = [30.0, 35.0, 95.0, 96.0, 97.0, 45.0, 44.0, 43.0]
    >>> [(s.start, s.end) for s in spans_below(track, min_length=3)]
    [(6, 8)]
    """
    return [
        _span(plddt, start, end, None, offset)
        for is_below, start, end in _runs(
            plddt, lambda score: score < threshold, offset=offset
        )
        if is_below and end - start + 1 >= min_length
    ]


def spans_at_or_above(
    plddt: Sequence[float],
    threshold: float = DISORDER_PLDDT_THRESHOLD,
    *,
    min_length: int = 1,
    offset: int = 1,
) -> list[ConfidenceSpan]:
    """Return runs of residues whose pLDDT is at or above ``threshold``.

    >>> track = [30.0, 35.0, 95.0, 96.0, 97.0, 45.0]
    >>> [(s.start, s.end) for s in spans_at_or_above(track)]
    [(3, 5)]
    """
    return [
        _span(plddt, start, end, None, offset)
        for is_above, start, end in _runs(
            plddt, lambda score: score >= threshold, offset=offset
        )
        if is_above and end - start + 1 >= min_length
    ]


@dataclass(frozen=True)
class AlphaFoldEntry:
    """Metadata for one AFDB prediction, as reported by the AFDB API.

    Every field is copied from the API payload; nothing here is inferred.
    """

    accession: str
    entry_id: str
    model_version: int
    model_created_date: str
    tool_used: str
    uniprot_id: str
    description: str
    gene: str | None
    organism: str
    tax_id: int | None
    sequence: str
    sequence_start: int
    sequence_end: int
    is_complex: bool
    global_plddt: float
    fraction_very_low: float
    fraction_low: float
    fraction_confident: float
    fraction_very_high: float
    plddt_doc_url: str
    cif_url: str
    pdb_url: str
    pae_doc_url: str | None

    @property
    def sequence_length(self) -> int:
        """Length of the modelled sequence."""
        return len(self.sequence)

    @classmethod
    def from_api(cls, payload: Mapping[str, Any]) -> AlphaFoldEntry:
        """Build an entry from one element of the AFDB ``/api/prediction`` list."""
        missing = {"uniprotAccession", "entryId", "sequence", "plddtDocUrl"} - set(
            payload
        )
        if missing:
            raise AlphaFoldLookupError(
                f"AFDB payload is missing required fields: {sorted(missing)}"
            )
        return cls(
            accession=payload["uniprotAccession"],
            entry_id=payload["entryId"],
            model_version=int(payload["latestVersion"]),
            model_created_date=payload["modelCreatedDate"],
            tool_used=payload["toolUsed"],
            uniprot_id=payload["uniprotId"],
            description=payload["uniprotDescription"],
            gene=payload.get("gene"),
            organism=payload["organismScientificName"],
            tax_id=payload.get("taxId"),
            sequence=payload["sequence"],
            sequence_start=int(payload["sequenceStart"]),
            sequence_end=int(payload["sequenceEnd"]),
            is_complex=bool(payload.get("isComplex", False)),
            global_plddt=float(payload["globalMetricValue"]),
            fraction_very_low=float(payload["fractionPlddtVeryLow"]),
            fraction_low=float(payload["fractionPlddtLow"]),
            fraction_confident=float(payload["fractionPlddtConfident"]),
            fraction_very_high=float(payload["fractionPlddtVeryHigh"]),
            plddt_doc_url=payload["plddtDocUrl"],
            cif_url=payload["cifUrl"],
            pdb_url=payload["pdbUrl"],
            pae_doc_url=payload.get("paeDocUrl"),
        )

    def to_dict(self) -> dict[str, Any]:
        """Return a plain-data mapping, suitable for YAML or JSON output."""
        return {
            "accession": self.accession,
            "entry_id": self.entry_id,
            "model_version": self.model_version,
            "model_created_date": self.model_created_date,
            "tool_used": self.tool_used,
            "uniprot_id": self.uniprot_id,
            "description": self.description,
            "gene": self.gene,
            "organism": self.organism,
            "tax_id": self.tax_id,
            "sequence_length": self.sequence_length,
            "sequence_start": self.sequence_start,
            "sequence_end": self.sequence_end,
            "is_complex": self.is_complex,
            "global_plddt": self.global_plddt,
            "band_fractions": {
                "VERY_LOW": self.fraction_very_low,
                "LOW": self.fraction_low,
                "CONFIDENT": self.fraction_confident,
                "VERY_HIGH": self.fraction_very_high,
            },
            "cif_url": self.cif_url,
            "pdb_url": self.pdb_url,
            "plddt_doc_url": self.plddt_doc_url,
            "pae_doc_url": self.pae_doc_url,
        }


@dataclass(frozen=True)
class ConfidenceProfile:
    """An AFDB entry plus its per-residue pLDDT track and derived spans.

    >>> fixtures = Path(__file__).resolve().parents[3] / "tests/input/alphafold"
    >>> entry = load_entry(fixtures / "P38113-prediction.json")
    >>> plddt = load_plddt(fixtures / "P38113-confidence.json")
    >>> profile = ConfidenceProfile(entry, plddt)
    >>> profile.confident_fraction > 0.97
    True
    >>> [(s.start, s.end) for s in profile.confident_spans]
    [(5, 341), (343, 351)]

    ``min_span_length`` drops short spans but does not bridge short gaps: the
    single sub-threshold residue at 342 above is too short to be reported as
    disorder, yet it still splits the confident run. Use
    :attr:`banded_spans` when the whole track matters.
    """

    entry: AlphaFoldEntry
    plddt: tuple[float, ...] = field(default=())
    min_span_length: int = DEFAULT_MIN_SPAN_LENGTH
    disorder_threshold: float = DISORDER_PLDDT_THRESHOLD

    def __post_init__(self) -> None:
        if not self.plddt:
            raise AlphaFoldLookupError(f"{self.entry.accession}: empty pLDDT track")
        if len(self.plddt) != self.entry.sequence_length:
            raise AlphaFoldLookupError(
                f"{self.entry.accession}: pLDDT track has {len(self.plddt)} residues "
                f"but the modelled sequence has {self.entry.sequence_length}"
            )
        object.__setattr__(self, "plddt", tuple(float(score) for score in self.plddt))

    @property
    def offset(self) -> int:
        """Residue number of the first entry in the pLDDT track."""
        return self.entry.sequence_start

    @property
    def mean_plddt(self) -> float:
        """Mean pLDDT over the whole modelled sequence."""
        return sum(self.plddt) / len(self.plddt)

    @property
    def confident_fraction(self) -> float:
        """Fraction of residues at or above the disorder threshold."""
        confident = sum(1 for score in self.plddt if score >= self.disorder_threshold)
        return confident / len(self.plddt)

    @property
    def banded_spans(self) -> list[ConfidenceSpan]:
        """Whole-sequence partition into same-band spans (no length filter)."""
        return banded_spans(self.plddt, offset=self.offset)

    @property
    def disordered_spans(self) -> list[ConfidenceSpan]:
        """Low-confidence runs of at least ``min_span_length`` residues."""
        return spans_below(
            self.plddt,
            self.disorder_threshold,
            min_length=self.min_span_length,
            offset=self.offset,
        )

    @property
    def confident_spans(self) -> list[ConfidenceSpan]:
        """Confidently folded runs of at least ``min_span_length`` residues."""
        return spans_at_or_above(
            self.plddt,
            self.disorder_threshold,
            min_length=self.min_span_length,
            offset=self.offset,
        )

    @property
    def n_terminal_disorder(self) -> int:
        """Number of leading residues below the disorder threshold.

        >>> fixtures = Path(__file__).resolve().parents[3] / "tests/input/alphafold"
        >>> entry = load_entry(fixtures / "P38113-prediction.json")
        >>> plddt = load_plddt(fixtures / "P38113-confidence.json")
        >>> ConfidenceProfile(entry, plddt).n_terminal_disorder
        4
        """
        count = 0
        for score in self.plddt:
            if score >= self.disorder_threshold:
                break
            count += 1
        return count

    @property
    def c_terminal_disorder(self) -> int:
        """Number of trailing residues below the disorder threshold."""
        count = 0
        for score in reversed(self.plddt):
            if score >= self.disorder_threshold:
                break
            count += 1
        return count

    def to_dict(self) -> dict[str, Any]:
        """Return a plain-data mapping, suitable for YAML or JSON output."""
        return {
            "entry": self.entry.to_dict(),
            "features": {
                "disorder_threshold": self.disorder_threshold,
                "min_span_length": self.min_span_length,
                "mean_plddt": round(self.mean_plddt, 2),
                "confident_fraction": round(self.confident_fraction, 4),
                "n_terminal_disorder": self.n_terminal_disorder,
                "c_terminal_disorder": self.c_terminal_disorder,
                "confident_spans": [span.to_dict() for span in self.confident_spans],
                "disordered_spans": [span.to_dict() for span in self.disordered_spans],
                "banded_spans": [span.to_dict() for span in self.banded_spans],
            },
        }


def load_entry(path: Path) -> AlphaFoldEntry:
    """Load an entry from a saved AFDB ``/api/prediction`` response."""
    payload = json.loads(path.read_text())
    if isinstance(payload, Mapping):
        return AlphaFoldEntry.from_api(payload)
    if not payload:
        raise AlphaFoldLookupError(f"{path}: AFDB response holds no predictions")
    return AlphaFoldEntry.from_api(payload[0])


def load_plddt(path: Path) -> tuple[float, ...]:
    """Load a per-residue pLDDT track from a saved AFDB confidence document."""
    payload = json.loads(path.read_text())
    scores = payload.get("confidenceScore")
    if not scores:
        raise AlphaFoldLookupError(
            f"{path}: confidence document has no confidenceScore array"
        )
    return tuple(float(score) for score in scores)


def _session(session: requests.Session | None) -> requests.Session:
    if session is not None:
        return session
    created = requests.Session()
    created.headers.update({"User-Agent": USER_AGENT})
    return created


def _get_json(url: str, session: requests.Session) -> Any:
    response = session.get(
        url, headers={"User-Agent": USER_AGENT}, timeout=_REQUEST_TIMEOUT
    )
    if response.status_code != 200:
        raise AlphaFoldLookupError(f"{url}: AFDB returned HTTP {response.status_code}")
    return response.json()


def _cached_json(
    url: str,
    cache_path: Path | None,
    session: requests.Session,
    *,
    refresh: bool,
) -> Any:
    """Fetch ``url``, reusing ``cache_path`` unless ``refresh`` is set."""
    if cache_path is not None and cache_path.exists() and not refresh:
        return json.loads(cache_path.read_text())
    payload = _get_json(url, session)
    if cache_path is not None:
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        cache_path.write_text(json.dumps(payload))
    return payload


def fetch_entry(
    accession: str,
    *,
    cache_dir: Path | None = DEFAULT_CACHE_DIR,
    refresh: bool = False,
    session: requests.Session | None = None,
) -> AlphaFoldEntry:
    """Look an accession up in AFDB and return its entry metadata.

    Args:
        accession: UniProt accession, e.g. ``P38113``.
        cache_dir: Where to cache the raw API response; ``None`` disables caching.
        refresh: Re-fetch even when a cached response exists.
        session: Reusable :class:`requests.Session`.

    Raises:
        AlphaFoldLookupError: AFDB has no prediction for the accession.
    """
    cache_path = (
        None if cache_dir is None else cache_dir / f"{accession}-prediction.json"
    )
    payload = _cached_json(
        AFDB_API_TEMPLATE.format(accession=accession),
        cache_path,
        _session(session),
        refresh=refresh,
    )
    if isinstance(payload, Mapping):
        if "error" in payload:
            raise AlphaFoldLookupError(
                f"{accession}: AFDB reported {payload['error']!r}"
            )
        return AlphaFoldEntry.from_api(payload)
    if not payload:
        raise AlphaFoldLookupError(
            f"{accession}: AFDB has no prediction for this accession"
        )
    return AlphaFoldEntry.from_api(payload[0])


def fetch_plddt(
    entry: AlphaFoldEntry,
    *,
    cache_dir: Path | None = DEFAULT_CACHE_DIR,
    refresh: bool = False,
    session: requests.Session | None = None,
) -> tuple[float, ...]:
    """Fetch the per-residue pLDDT track for an entry.

    This reads AFDB's small confidence document rather than the model
    coordinates, so it costs a few kilobytes rather than a few hundred.
    """
    cache_path = (
        None
        if cache_dir is None
        else cache_dir / f"{entry.entry_id}-confidence_v{entry.model_version}.json"
    )
    payload = _cached_json(
        entry.plddt_doc_url, cache_path, _session(session), refresh=refresh
    )
    scores = payload.get("confidenceScore")
    if not scores:
        raise AlphaFoldLookupError(
            f"{entry.accession}: confidence document has no confidenceScore array"
        )
    return tuple(float(score) for score in scores)


def fetch_confidence_profile(
    accession: str,
    *,
    min_span_length: int = DEFAULT_MIN_SPAN_LENGTH,
    disorder_threshold: float = DISORDER_PLDDT_THRESHOLD,
    cache_dir: Path | None = DEFAULT_CACHE_DIR,
    refresh: bool = False,
    session: requests.Session | None = None,
) -> ConfidenceProfile:
    """Fetch an AFDB entry and its pLDDT track, and derive confidence spans."""
    shared = _session(session)
    entry = fetch_entry(accession, cache_dir=cache_dir, refresh=refresh, session=shared)
    plddt = fetch_plddt(entry, cache_dir=cache_dir, refresh=refresh, session=shared)
    return ConfidenceProfile(
        entry=entry,
        plddt=plddt,
        min_span_length=min_span_length,
        disorder_threshold=disorder_threshold,
    )
