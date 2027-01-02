"""Read review-relevant features out of an AlphaFold model file.

The quantity AFDB ships per residue is pLDDT, carried in the B-factor column of
the PDB file, and most of this module is derived from it: confidence bands,
ordered and low-confidence spans, and the confidence under a given sequence
range. The one thing read from the coordinates themselves is the geometry a
``DISULFID`` pairing needs -- the Cα of every residue and the Sγ of every
cysteine -- because confidence cannot assess a pairing at all. Nothing here
infers a fold, an active site or a transmembrane helix from coordinates; those
claims come from UniProt features or signature matches, and this module only says
how confidently, or with what geometry, the model places them.
"""

from __future__ import annotations

from collections.abc import Callable, Iterator
from typing import NamedTuple

from ai_gene_review.alphafold.models import (
    CONFIDENT_CUTOFF,
    ConfidenceBand,
    ConfidenceSpan,
    ModelGeometry,
    ResidueGeometry,
    StructureConfidence,
)

#: The 20 standard residues, as AFDB writes them. AFDB models carry no HETATM
#: records, so an unknown three-letter code means the file is not an AFDB model.
THREE_TO_ONE = {
    "ALA": "A",
    "ARG": "R",
    "ASN": "N",
    "ASP": "D",
    "CYS": "C",
    "GLN": "Q",
    "GLU": "E",
    "GLY": "G",
    "HIS": "H",
    "ILE": "I",
    "LEU": "L",
    "LYS": "K",
    "MET": "M",
    "PHE": "F",
    "PRO": "P",
    "SER": "S",
    "THR": "T",
    "TRP": "W",
    "TYR": "Y",
    "VAL": "V",
}

#: A disorder call needs a run of this many residues; shorter dips are loops.
MIN_SPAN_LENGTH = 5


class PdbAtom(NamedTuple):
    """One ``ATOM`` record, read by column as the PDB format fixes them."""

    name: str
    residue: str
    position: int
    plddt: float
    coordinates: tuple[float, float, float]


def pdb_atoms(text: str, accession: str, chain: str = "A") -> Iterator[PdbAtom]:
    """Every ``ATOM`` record of one chain, with its residue translated to one letter.

    >>> line = "ATOM      2  CA  MET A   1       1.000   2.000   3.000  1.00 42.11           C"
    >>> next(pdb_atoms(line, "P1"))
    PdbAtom(name='CA', residue='M', position=1, plddt=42.11, coordinates=(1.0, 2.0, 3.0))
    """
    for line in text.splitlines():
        if not line.startswith("ATOM"):
            continue
        if line[21:22].strip() != chain:
            continue
        three = line[17:20].strip().upper()
        one = THREE_TO_ONE.get(three)
        if one is None:
            raise ValueError(f"unexpected residue {three!r} in {accession} model")
        yield PdbAtom(
            name=line[12:16].strip(),
            residue=one,
            position=int(line[22:26]),
            plddt=float(line[60:66]),
            coordinates=(
                float(line[30:38]),
                float(line[38:46]),
                float(line[46:54]),
            ),
        )


def _require_contiguous(positions: set[int], accession: str, chain: str) -> range:
    """The residue range 1..max, failing if any number in it is unmodelled."""
    if not positions:
        raise ValueError(f"no ATOM records for chain {chain} in {accession} model")
    expected = range(1, max(positions) + 1)
    missing = [n for n in expected if n not in positions]
    if missing:
        raise ValueError(
            f"{accession} model is not contiguous from residue 1; "
            f"{len(missing)} residue(s) missing, first at {missing[0]}"
        )
    return expected


def parse_pdb_geometry(text: str, accession: str, *, chain: str = "A") -> ModelGeometry:
    """Cα coordinates per residue, plus Sγ for each cysteine, from an AFDB PDB file.

    Only the two atoms a ``DISULFID`` check needs are kept; the rest of the side
    chain is read past. A residue with no Cα is an error rather than a gap, for
    the same reason a missing residue number is: everything downstream indexes by
    UniProt position.

    >>> pdb = (
    ...     "ATOM      1  CA  CYS A   1       0.000   0.000   0.000  1.00 97.00           C\\n"
    ...     "ATOM      2  SG  CYS A   1       1.000   0.000   0.000  1.00 97.00           S\\n"
    ... )
    >>> geometry = parse_pdb_geometry(pdb, "P00001")
    >>> geometry.cysteines(), geometry.at(1).sg
    ([1], (1.0, 0.0, 0.0))
    """
    cas: dict[int, tuple[str, tuple[float, float, float]]] = {}
    sgs: dict[int, tuple[float, float, float]] = {}
    for atom in pdb_atoms(text, accession, chain):
        if atom.name == "CA":
            cas[atom.position] = (atom.residue, atom.coordinates)
        elif atom.name == "SG":
            sgs[atom.position] = atom.coordinates

    expected = _require_contiguous(set(cas), accession, chain)
    return ModelGeometry(
        accession=accession,
        residues={
            number: ResidueGeometry(
                position=number,
                residue=cas[number][0],
                ca=cas[number][1],
                sg=sgs.get(number),
            )
            for number in expected
        },
    )


def parse_pdb_confidence(
    text: str,
    accession: str,
    *,
    chain: str = "A",
    model_version: str | None = None,
    source: str | None = None,
) -> StructureConfidence:
    """Per-residue pLDDT and sequence from an AFDB PDB file.

    >>> pdb = (
    ...     "ATOM      1  N   MET A   1       0.000   0.000   0.000  1.00 42.11           N\\n"
    ...     "ATOM      2  CA  MET A   1       1.000   0.000   0.000  1.00 42.11           C\\n"
    ...     "ATOM      3  CA  LYS A   2       2.000   0.000   0.000  1.00 95.40           C\\n"
    ... )
    >>> conf = parse_pdb_confidence(pdb, "P00001")
    >>> conf.sequence, conf.plddt
    ('MK', (42.11, 95.4))
    """
    residues: dict[int, tuple[str, float]] = {}
    for atom in pdb_atoms(text, accession, chain):
        current = (atom.residue, atom.plddt)
        previous = residues.get(atom.position)
        if previous is not None and previous != current:
            raise ValueError(
                f"{accession} residue {atom.position} has inconsistent atoms: "
                f"{previous} then {current}"
            )
        residues[atom.position] = current

    expected = _require_contiguous(set(residues), accession, chain)
    ordered = [residues[n] for n in expected]
    return StructureConfidence(
        accession=accession,
        plddt=tuple(plddt for _, plddt in ordered),
        sequence="".join(one for one, _ in ordered),
        model_version=model_version,
        source=source,
    )


def mean_plddt(confidence: StructureConfidence) -> float:
    """Mean pLDDT over the whole model.

    >>> mean_plddt(StructureConfidence("P1", (40.0, 60.0), "MK"))
    50.0
    """
    return sum(confidence.plddt) / confidence.length


def band_fractions(confidence: StructureConfidence) -> dict[str, float]:
    """Fraction of modelled residues in each AFDB confidence band.

    >>> band_fractions(StructureConfidence("P1", (95.0, 80.0, 60.0, 20.0), "MKTA"))
    {'very_high': 0.25, 'confident': 0.25, 'low': 0.25, 'very_low': 0.25}
    """
    counts = {band.value: 0 for band in ConfidenceBand}
    for value in confidence.plddt:
        counts[ConfidenceBand.of(value).value] += 1
    return {band: count / confidence.length for band, count in counts.items()}


def _runs(
    confidence: StructureConfidence, keep: Callable[[float], bool], min_length: int
) -> Iterator[ConfidenceSpan]:
    """Maximal runs of residues satisfying ``keep``, at least ``min_length`` long."""
    start: int | None = None
    for index, value in enumerate(confidence.plddt, start=1):
        if keep(value):
            if start is None:
                start = index
            continue
        if start is not None:
            if index - start >= min_length:
                yield _span(confidence, start, index - 1)
            start = None
    if start is not None and confidence.length - start + 1 >= min_length:
        yield _span(confidence, start, confidence.length)


def _span(confidence: StructureConfidence, start: int, end: int) -> ConfidenceSpan:
    """A span carrying its own mean pLDDT and the band that mean falls in."""
    mean = confidence.mean_over(start, end)
    return ConfidenceSpan(
        start=start, end=end, band=ConfidenceBand.of(mean), mean_plddt=mean
    )


def low_confidence_spans(
    confidence: StructureConfidence,
    *,
    threshold: float = CONFIDENT_CUTOFF,
    min_length: int = MIN_SPAN_LENGTH,
) -> list[ConfidenceSpan]:
    """Runs below the confidence cutoff -- the part the model cannot argue from.

    Deliberately not called *disordered*: AFDB's guidance for the 50-70 band is
    "low confidence, treat with caution", and only the ``VERY_LOW`` band (< 50)
    is the one AFDB itself offers as a possible marker of disorder. Each span
    carries the band its mean falls in, so the disorder reading is available
    without the span name asserting it.

    >>> conf = StructureConfidence("P1", (20.0,) * 6 + (95.0,) * 4, "M" * 10)
    >>> [(s.start, s.end, s.band.value) for s in low_confidence_spans(conf)]
    [(1, 6, 'very_low')]
    """
    return list(_runs(confidence, lambda value: value < threshold, min_length))


def ordered_spans(
    confidence: StructureConfidence,
    *,
    threshold: float = CONFIDENT_CUTOFF,
    min_length: int = MIN_SPAN_LENGTH,
) -> list[ConfidenceSpan]:
    """Runs at or above the confidence cutoff -- the part a structure can argue from.

    >>> conf = StructureConfidence("P1", (20.0,) * 6 + (95.0,) * 4, "M" * 10)
    >>> [(s.start, s.end) for s in ordered_spans(conf, min_length=3)]
    [(7, 10)]
    """
    return list(_runs(confidence, lambda value: value >= threshold, min_length))
