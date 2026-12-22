"""Typed models for AlphaFold-derived structural evidence."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum

#: AFDB's own pLDDT bands, as used by the database's colouring and documentation.
VERY_HIGH_CUTOFF = 90.0
CONFIDENT_CUTOFF = 70.0
LOW_CUTOFF = 50.0


class ConfidenceBand(str, Enum):
    """AFDB's per-residue pLDDT bands.

    ``VERY_LOW`` is the band AFDB itself describes as a possible marker of
    disorder, not of a badly modelled ordered region.
    """

    VERY_HIGH = "very_high"
    CONFIDENT = "confident"
    LOW = "low"
    VERY_LOW = "very_low"

    @classmethod
    def of(cls, plddt: float) -> "ConfidenceBand":
        """The band a pLDDT value falls in.

        >>> ConfidenceBand.of(95.0).value, ConfidenceBand.of(70.0).value
        ('very_high', 'confident')
        >>> ConfidenceBand.of(69.9).value, ConfidenceBand.of(12.0).value
        ('low', 'very_low')
        """
        if plddt >= VERY_HIGH_CUTOFF:
            return cls.VERY_HIGH
        if plddt >= CONFIDENT_CUTOFF:
            return cls.CONFIDENT
        if plddt >= LOW_CUTOFF:
            return cls.LOW
        return cls.VERY_LOW


class RegionVerdict(str, Enum):
    """What a predicted structure can say about a claim placed on a region.

    The verdicts are about the *model*, never about the annotation: a claim in a
    ``WELL_ORDERED`` region is one the structure is able to speak to, not one the
    structure has confirmed, and ``LIKELY_DISORDERED`` is a reason to look at the
    claim's own evidence rather than a reason to drop it.
    """

    WELL_ORDERED = "well_ordered"
    PARTLY_ORDERED = "partly_ordered"
    LIKELY_DISORDERED = "likely_disordered"
    OUT_OF_RANGE = "out_of_range"


@dataclass(frozen=True, slots=True)
class AlphafoldEntry:
    """The AFDB metadata a review needs, read from the prediction API record."""

    accession: str
    entry_id: str | None = None
    model_version: str | None = None
    model_url: str | None = None
    cif_url: str | None = None
    organism_scientific_name: str | None = None
    uniprot_sequence: str | None = None
    model_created_date: str | None = None


@dataclass(frozen=True, slots=True)
class ConfidenceSpan:
    """A maximal run of residues sharing a confidence criterion.

    Coordinates are 1-based and inclusive, matching UniProt feature numbering.
    """

    start: int
    end: int
    band: ConfidenceBand
    mean_plddt: float

    @property
    def length(self) -> int:
        """Residue count of the span.

        >>> ConfidenceSpan(10, 19, ConfidenceBand.LOW, 60.0).length
        10
        """
        return self.end - self.start + 1


@dataclass(frozen=True, slots=True)
class StructureConfidence:
    """Per-residue pLDDT for one AFDB model, keyed by 1-based residue number."""

    accession: str
    plddt: tuple[float, ...]
    sequence: str
    model_version: str | None = None
    source: str | None = None

    def __post_init__(self) -> None:
        if len(self.plddt) != len(self.sequence):
            raise ValueError(
                "pLDDT and sequence lengths differ: "
                f"{len(self.plddt)} != {len(self.sequence)}"
            )

    @property
    def length(self) -> int:
        """Modelled residue count."""
        return len(self.plddt)

    def at(self, position: int) -> float:
        """pLDDT at a 1-based residue position.

        >>> StructureConfidence("P1", (10.0, 95.0), "MK").at(2)
        95.0
        """
        if not 1 <= position <= self.length:
            raise IndexError(f"position {position} outside 1..{self.length}")
        return self.plddt[position - 1]

    def mean_over(self, start: int, end: int) -> float:
        """Mean pLDDT over a 1-based inclusive range, clipped to the model.

        >>> StructureConfidence("P1", (10.0, 90.0, 50.0), "MKT").mean_over(2, 3)
        70.0
        """
        lo = max(1, start)
        hi = min(self.length, end)
        if lo > hi:
            raise IndexError(f"range {start}..{end} does not overlap 1..{self.length}")
        window = self.plddt[lo - 1 : hi]
        return sum(window) / len(window)


@dataclass(frozen=True, slots=True)
class FeatureConfidence:
    """One UniProt sequence feature placed against the model's confidence."""

    feature_type: str
    start: int
    end: int
    verdict: RegionVerdict
    mean_plddt: float | None = None
    min_plddt: float | None = None
    note: str = ""
    evidence: str = ""


@dataclass(slots=True)
class StructuralEvidenceReport:
    """Everything one gene's AFDB model contributes to a review, as plain data."""

    accession: str
    gene: str | None = None
    organism: str | None = None
    model_version: str | None = None
    model_source: str | None = None
    modelled_length: int = 0
    mean_plddt: float = 0.0
    band_fractions: dict[str, float] = field(default_factory=dict)
    sequence_matches_uniprot: bool | None = None
    disordered_spans: list[ConfidenceSpan] = field(default_factory=list)
    ordered_spans: list[ConfidenceSpan] = field(default_factory=list)
    feature_confidence: list[FeatureConfidence] = field(default_factory=list)
    caveats: list[str] = field(default_factory=list)
