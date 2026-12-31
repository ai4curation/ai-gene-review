"""Read and fetch UniProtKB records.

:func:`read` reads a flat file (``.txt``), :func:`fetch` and :func:`fetch_many` get
records from UniProt. All three give the same :class:`Record`.

Two things a script can easily get wrong are made explicit:

* **Whose numbering.** UniProt places some features on another isoform
  (``FT MOD_RES Q9ZSD4-2:2``), and leaves some ends unknown (``FT TRANSIT 1..?``).
  :meth:`Record.features` gives only the features on the record's own sequence, and an
  unknown position is ``None``.
* **Whether you got what you asked for.** For a merged accession UniProt answers with the
  entry it was merged into, for a deleted one with an empty page, and the batch service
  leaves both out. Here each of these raises.
"""

from __future__ import annotations

import io
import re
from collections.abc import Iterable, Iterator
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any

import requests
from Bio import SeqFeature, SwissProt
from Bio.SeqUtils.CheckSum import crc64

from aigr_bio.http import PoliteClient

BASE_URL = "https://rest.uniprot.org/uniprotkb"
#: Accessions per batch request. UniProt takes more, but the URL would get too long.
BATCH_SIZE = 400
#: A UniProtKB accession, with an isoform number or without one.
ACCESSION = re.compile(
    r"(?:[OPQ][0-9][A-Z0-9]{3}[0-9]|[A-NR-Z][0-9](?:[A-Z][A-Z0-9]{2}[0-9]){1,2})(?:-[0-9]+)?"
)
_EVIDENCE = re.compile(r"\s*\{ECO:[^{}]*\}")
_ISOFORM_SUFFIX = re.compile(r"\.?\s*\[([A-Z0-9]+-[0-9]+)\]$")


@dataclass(frozen=True)
class Feature:
    """One feature (``FT``), with 1-based inclusive positions."""

    type: str
    #: None where UniProt gives ``?``.
    start: int | None
    end: int | None
    #: False where a position is unknown or marked ``<``, ``>`` or ``?``.
    exact: bool
    #: The isoform whose sequence the positions refer to; None for the record's own sequence.
    isoform: str | None
    #: UniProt's id for the feature (``PRO_...``, ``VAR_...``, ``VSP_...``), if it has one.
    id: str | None
    #: Everything else UniProt says about it: ``note``, ``evidence``, ``ligand`` and so on.
    qualifiers: dict[str, str] = field(default_factory=dict)

    @property
    def note(self) -> str:
        return self.qualifiers.get("note", "")


@dataclass(frozen=True)
class CrossReference:
    """One cross-reference (``DR``)."""

    database: str
    id: str
    properties: tuple[str, ...]
    #: The isoform it applies to, if UniProt names one.
    isoform: str | None


@dataclass(frozen=True)
class Record:
    """The parts of a UniProtKB record that scripts use."""

    accession: str
    #: Accessions of entries merged into or split from this one.
    secondary_accessions: tuple[str, ...]
    entry_name: str
    #: True for Swiss-Prot, False for TrEMBL.
    reviewed: bool
    #: Every gene name, the primary one first, then synonyms, locus and ORF names.
    gene_names: tuple[str, ...]
    organism: str
    taxon_id: int
    #: Every EC number in the names, including those of single domains.
    ec_numbers: tuple[str, ...]
    sequence: str
    sequence_version: int
    entry_version: int
    #: UniProt's ``PE`` level, 1 (evidence at protein level) to 5 (uncertain).
    protein_existence: int
    #: CRC64 of the sequence, as in the ``SQ`` line.
    crc64: str
    cross_references: tuple[CrossReference, ...]
    #: Every feature, including those on other isoforms. Usually :meth:`features` is wanted.
    all_features: tuple[Feature, ...]
    #: UniProt release it was fetched from, such as ``2026_04``. None for a file.
    release: str | None = None

    def features(self, *types: str, isoform: str | None = None) -> list[Feature]:
        """Features of the given types (all types if none is given) on one sequence.

        That is the record's own sequence, or with ``isoform`` that isoform's, in its own
        numbering. A position UniProt does not know is None, so check before using it.
        """
        return [
            feature
            for feature in self.all_features
            if feature.isoform == isoform and (not types or feature.type in types)
        ]

    def residues(self, feature: Feature) -> str:
        """The part of the sequence a feature covers.

        Raises ``ValueError`` if a position is unknown or belongs to another isoform.
        """
        where = f"{feature.type} on {self.accession}"
        if feature.isoform is not None:
            raise ValueError(f"{where} is numbered on isoform {feature.isoform}")
        if feature.start is None or feature.end is None:
            raise ValueError(f"{where} has an unknown position")
        return self.sequence[feature.start - 1 : feature.end]

    def xrefs(self, database: str) -> list[CrossReference]:
        """Cross-references to one database, such as ``"PANTHER"`` or ``"Pfam"``."""
        return [ref for ref in self.cross_references if ref.database == database]


class NoEntry(LookupError):
    """UniProtKB has no live entry under this accession.

    ``reason`` is ``NOT_FOUND``, ``MERGED``, ``DEMERGED``, ``DELETED``, or ``NO_ISOFORMS``
    for an isoform (``P69905-1``) of an entry that has a single sequence. ``replaced_by``
    lists the entries UniProt names instead. They are reported and never followed.
    """

    def __init__(
        self, accession: str, reason: str, replaced_by: Iterable[str] = (), detail: str = ""
    ) -> None:
        self.accession, self.reason, self.detail = accession, reason, detail
        self.replaced_by = tuple(replaced_by)
        text = f"UniProtKB has no live entry {accession} ({reason}"
        text += f": {detail}" if detail else ""
        text += f"; see {', '.join(self.replaced_by)}" if self.replaced_by else ""
        super().__init__(text + ")")


class MissingEntries(LookupError):
    """Some of the accessions given to :func:`fetch_many` have no live entry.

    ``missing`` says why for each one; ``found`` holds the records of all the others.
    """

    def __init__(self, found: dict[str, Record], missing: dict[str, NoEntry]) -> None:
        self.found, self.missing = found, missing
        super().__init__(
            f"{len(missing)} of {len(found) + len(missing)} accessions have no live entry: "
            + "; ".join(str(error) for error in missing.values())
        )


def _position(position: Any, offset: int) -> int | None:
    unknown = isinstance(position, SeqFeature.UnknownPosition)
    return None if unknown else int(position) + offset


def _feature(source: Any) -> Feature:
    start, end = source.location.start, source.location.end
    return Feature(
        type=source.type,
        start=_position(start, 1),
        end=_position(end, 0),
        # Not isinstance: Biopython's UncertainPosition ("?183") is a kind of ExactPosition.
        exact=all(type(position) is SeqFeature.ExactPosition for position in (start, end)),
        isoform=source.location.ref,
        id=source.id,
        qualifiers=dict(source.qualifiers),
    )


def _cross_reference(fields: tuple[str, ...]) -> CrossReference:
    """
    >>> _cross_reference(("RefSeq", "NP_974288.1", "NM_202559.3. [Q9ZSD4-2]"))
    CrossReference(database='RefSeq', id='NP_974288.1', properties=('NM_202559.3',), isoform='Q9ZSD4-2')
    """
    database, *values = fields
    isoform = _ISOFORM_SUFFIX.search(values[-1])
    if isoform:
        values[-1] = values[-1][: isoform.start()]
    return CrossReference(database, values[0], tuple(values[1:]), isoform and isoform.group(1))


def _gene_names(genes: list[dict[str, Any]]) -> Iterator[str]:
    """Gene names without their evidence.

    Biopython splits lists of names at every comma, also between two pieces of evidence.

    >>> list(_gene_names([{"Name": "X1 {ECO:1}", "Synonyms": ["Y1 {ECO:1", "ECO:2}", "Y2"]}]))
    ['X1', 'Y1', 'Y2']
    """
    for gene in genes:
        for names in gene.values():
            text = names if isinstance(names, str) else ", ".join(names)
            yield from _EVIDENCE.sub("", text).split(", ")


def _record(source: Any) -> Record:
    parts = {
        "AC": source.accessions,
        "DT": source.sequence_update and source.annotation_update,
        "OX": source.taxonomy_id,
        "PE": source.protein_existence,
        "SQ": source.seqinfo,
    }
    if not all(parts.values()):
        lacking = ", ".join(line for line, value in parts.items() if not value)
        raise ValueError(f"the record {source.entry_name} has no {lacking} line")
    accession = source.accessions[0]
    length, _, checksum = source.seqinfo
    if len(source.sequence) != length or crc64(source.sequence) != f"CRC-{checksum}":
        raise ValueError(f"the sequence of {accession} does not match its own length and checksum")
    return Record(
        accession=accession,
        secondary_accessions=tuple(source.accessions[1:]),
        entry_name=source.entry_name,
        reviewed=source.data_class == "Reviewed",
        gene_names=tuple(_gene_names(source.gene_name)),
        organism=source.organism.removesuffix("."),
        taxon_id=int(source.taxonomy_id[0]),
        ec_numbers=tuple(dict.fromkeys(re.findall(r"EC=([\dn.-]+)", source.description))),
        sequence=source.sequence,
        sequence_version=source.sequence_update[1],
        entry_version=source.annotation_update[1],
        protein_existence=int(source.protein_existence),
        crc64=checksum,
        cross_references=tuple(_cross_reference(ref) for ref in source.cross_references),
        all_features=tuple(_feature(feature) for feature in source.features),
    )


def parse(text: str) -> list[Record]:
    """Every record in UniProt flat-file text. An incomplete record raises ``ValueError``."""
    if not text.strip():
        return []
    if not text.rstrip().endswith("\n//"):
        raise ValueError("the text stops in the middle of a UniProt record")
    # Biopython takes blank lines after the last record for another one.
    return [_record(source) for source in SwissProt.parse(io.StringIO(text.rstrip() + "\n"))]


def read(path: Path | str) -> Record:
    """The one record in a UniProt flat file. Anything else in it raises ``ValueError``."""
    try:
        records = parse(Path(path).read_text(encoding="utf-8"))
    except ValueError as error:
        raise ValueError(f"{path}: {error}") from error
    if len(records) != 1:
        raise ValueError(f"{path}: expected one UniProt record, found {len(records)}")
    return records[0]


def _check_accessions(accessions: list[str]) -> None:
    bad = [accession for accession in accessions if not ACCESSION.fullmatch(accession)]
    if bad:
        raise ValueError(f"not UniProtKB accessions: {', '.join(map(repr, bad))}")


def _why_missing(accession: str, client: PoliteClient) -> NoEntry:
    """Ask UniProt what became of an accession that a request returned nothing for."""
    try:
        entry = client.get_json(f"{BASE_URL}/{accession}.json", {"fields": "accession"})
    except requests.HTTPError as error:
        if error.response.status_code != 404:
            raise
        return NoEntry(accession, "NOT_FOUND")
    why = entry.get("inactiveReason")
    if why:
        return NoEntry(
            accession,
            why["inactiveReasonType"],
            why.get("mergeDemergeTo", ()),
            why.get("deletedReason", ""),
        )
    answered = entry["primaryAccession"]
    if answered == accession:
        raise ValueError(f"UniProt returned no record for {accession}, but says it is live")
    # UniProt answers for an isoform under the isoform's own accession, unless the entry
    # lists no isoforms.
    same_entry = answered == accession.partition("-")[0]
    return NoEntry(accession, "NO_ISOFORMS" if same_entry else "MERGED", [answered])


def fetch(accession: str, client: PoliteClient | None = None) -> Record:
    """The current record of one entry, or of one isoform (``"P04637-2"``).

    Raises :class:`NoEntry` if the accession is unknown, merged, demerged or deleted.
    UniProt's record for an isoform has that isoform's sequence, but lists only the few
    features it places on that isoform.
    """
    try:
        return fetch_many([accession], client)[accession]
    except MissingEntries as error:
        raise error.missing[accession] from None


def fetch_many(accessions: Iterable[str], client: PoliteClient | None = None) -> dict[str, Record]:
    """The current records of many entries or isoforms, by accession, in the order given.

    Accessions must be written as UniProt writes them, in upper case.

    Raises :class:`MissingEntries` if any has no live entry; the exception carries the
    records that were found. Finding out why takes one more request for each.
    """
    client = client or PoliteClient()
    wanted = list(dict.fromkeys(accessions))
    _check_accessions(wanted)
    fetched: dict[str, Record] = {}
    for first in range(0, len(wanted), BATCH_SIZE):
        chunk = ",".join(wanted[first : first + BATCH_SIZE])
        url: str | None = f"{BASE_URL}/accessions?accessions={chunk}&format=txt&size={BATCH_SIZE}"
        seen = set()
        while url:
            if url in seen:
                raise ValueError(f"UniProt's list of pages loops at {url}")
            seen.add(url)
            response = client.get(url)
            release = response.headers.get("X-UniProt-Release")
            for record in parse(response.text):
                fetched[record.accession] = replace(record, release=release)
            url = response.links.get("next", {}).get("url")
    missing = {a: _why_missing(a, client) for a in wanted if a not in fetched}
    found = {a: fetched[a] for a in wanted if a in fetched}
    if missing:
        raise MissingEntries(found, missing)
    return found
