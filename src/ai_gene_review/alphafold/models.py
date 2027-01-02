"""Typed models for AlphaFold-derived structural evidence."""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from enum import Enum

#: AFDB's own pLDDT bands, as used by the database's colouring and documentation.
VERY_HIGH_CUTOFF = 90.0
CONFIDENT_CUTOFF = 70.0
LOW_CUTOFF = 50.0

#: A formed disulfide's Sγ-Sγ distance is 2.03-2.05 Å; the margin is for model error.
BOND_MAX_ANGSTROM = 2.5
#: Sulfurs this close face each other without being bonded -- a reduced pair.
ADJACENT_MAX_ANGSTROM = 4.5
#: Cα-Cα across a disulfide runs about 3.8-6.8 Å. Used only when the model file
#: carries no Sγ atom, where "bonded" can never be claimed.
CA_COMPATIBLE_MAX_ANGSTROM = 7.5

#: Ordered residues on one side of a membrane segment below which that side is too
#: short to be an independently folded domain. Smaller than the smallest domains in
#: SCOP or CATH, so the call errs towards reading a block as folded.
MIN_FOLDED_FLANK = 40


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


class DisulfideVerdict(str, Enum):
    """What the model's coordinates say about one curated ``DISULFID`` pairing.

    As with :class:`RegionVerdict` these describe the *model*. ``BONDED`` is the
    weakest kind of corroboration -- AlphaFold reproduces disulfides it believes
    in, and the structures the annotation was read off are in its training data --
    while ``SEPARATED`` in a confidently modelled region is the one reading worth
    taking back to the claim's own evidence.
    """

    BONDED = "bonded"
    ADJACENT = "adjacent"
    SEPARATED = "separated"
    UNPAIRED = "unpaired"
    OUT_OF_RANGE = "out_of_range"
    NOT_A_CYSTEINE = "not_a_cysteine"


class MembraneContext(str, Enum):
    """Where the model's confidence decomposition puts one annotated membrane segment.

    Confidence on the segment itself cannot separate a membrane anchor from a helix
    packed into a folded domain -- both model as well-ordered, and in the Mtr
    cohort the mispredicted one scored *higher*. What differs is where the segment
    sits in the model's ordered blocks, which is what these values describe.

    They describe the *model*, never the annotation. ``WITHIN_LARGER_BLOCK`` is not
    a claim that the segment is mispredicted, only that the model placed it inside
    a block big enough to fold on its own; a signal-anchored protein with one large
    ordered ectodomain reads the same way.
    """

    #: The segment accounts for its ordered block, bar flanks too short to fold.
    OWN_ORDERED_BLOCK = "own_ordered_block"
    #: Two or more annotated membrane segments share the block, as in a transporter.
    SHARED_ORDERED_BLOCK = "shared_ordered_block"
    #: The one segment in a block that keeps foldable ordered sequence beyond it.
    WITHIN_LARGER_BLOCK = "within_larger_block"
    #: No ordered block covers the segment: the model is not confident there.
    NOT_IN_ORDERED_BLOCK = "not_in_ordered_block"
    #: The model does not reach the segment at all.
    OUT_OF_RANGE = "out_of_range"


@dataclass(frozen=True, slots=True)
class MembranePlacement:
    """One curated ``TRANSMEM`` or ``INTRAMEM`` segment read against the ordered blocks.

    ``block_start``/``block_end`` are the ordered block the segment overlaps most,
    and ``ordered_before``/``ordered_after`` the block's residues on each side of
    it. ``linker_before``/``linker_after`` say whether a low-confidence span
    separates the block from the sequence beyond it, reading outwards past spans
    too short to fold -- not whether one abuts the block, which a blip between the
    block and the real linker would defeat. An anchor separated from the folded
    body is what carries such a flag.
    """

    feature_type: str
    start: int
    end: int
    context: MembraneContext
    block_start: int | None = None
    block_end: int | None = None
    ordered_before: int | None = None
    ordered_after: int | None = None
    #: Membrane segments this block holds: those overlapping it more than any
    #: other block, so a segment edging across the boundary is not counted twice.
    segments_in_block: int = 0
    #: Membrane segments the whole entry carries. A polytopic protein's confidence
    #: dips between helices, so some of its segments land in blocks of their own;
    #: this is what says the row belongs to a set and must be read with the others.
    segments_in_entry: int = 0
    linker_before: bool = False
    linker_after: bool = False
    mean_plddt: float | None = None
    #: The part of the segment the model covers, as in :class:`RegionPlacement`.
    assessed_start: int | None = None
    assessed_end: int | None = None
    note: str = ""
    evidence: str = ""
    comment: str = ""

    @property
    def clipped(self) -> bool:
        """True when the model covers only part of the segment.

        >>> MembranePlacement("TRANSMEM", 1, 20, MembraneContext.OUT_OF_RANGE).clipped
        False
        >>> row = MembranePlacement("TRANSMEM", 1, 20, MembraneContext.OWN_ORDERED_BLOCK,
        ...                         assessed_start=1, assessed_end=12)
        >>> row.clipped
        True
        """
        if self.assessed_start is None or self.assessed_end is None:
            return False
        return self.assessed_start != self.start or self.assessed_end != self.end


@dataclass(frozen=True, slots=True)
class ResidueGeometry:
    """The two atoms a pairing check needs, for one modelled residue.

    ``sg`` is the cysteine Sγ, and is ``None`` for every other residue and for a
    model file written without side chains.
    """

    position: int
    residue: str
    ca: tuple[float, float, float]
    sg: tuple[float, float, float] | None = None


@dataclass(frozen=True, slots=True)
class ModelGeometry:
    """Cα (and cysteine Sγ) coordinates of one AFDB model, by 1-based position."""

    accession: str
    residues: dict[int, ResidueGeometry] = field(default_factory=dict)

    @property
    def length(self) -> int:
        """Highest modelled residue number.

        >>> ModelGeometry("P1", {1: ResidueGeometry(1, "C", (0.0, 0.0, 0.0))}).length
        1
        """
        return max(self.residues) if self.residues else 0

    def at(self, position: int) -> ResidueGeometry | None:
        """The residue at a 1-based position, or ``None`` outside the model."""
        return self.residues.get(position)

    def cysteines(self) -> list[int]:
        """Positions of every modelled cysteine carrying an Sγ atom."""
        return sorted(
            position
            for position, residue in self.residues.items()
            if residue.residue == "C" and residue.sg is not None
        )


def distance(
    first: tuple[float, float, float], second: tuple[float, float, float]
) -> float:
    """Euclidean distance between two coordinates, in ångström.

    >>> distance((0.0, 0.0, 0.0), (3.0, 4.0, 0.0))
    5.0
    """
    return math.dist(first, second)


@dataclass(frozen=True, slots=True)
class DisulfidePlacement:
    """One curated ``DISULFID`` pairing placed against the model's coordinates.

    ``second`` is ``None`` when UniProt annotates one side only, which is how an
    interchain bond is recorded; a monomer model has no partner chain, so the
    only thing to report is whether the model leaves that cysteine free, which
    ``nearest_cysteine``/``nearest_sg_distance`` say.
    """

    first: int
    second: int | None
    verdict: DisulfideVerdict
    sg_distance: float | None = None
    ca_distance: float | None = None
    min_plddt: float | None = None
    nearest_cysteine: int | None = None
    nearest_sg_distance: float | None = None
    #: UniProt's ``/note="Alternate"``: one of a set of mutually exclusive
    #: connectivities, of which a single model can form only one. A ``SEPARATED``
    #: verdict on such a row is expected and is never a discrepancy.
    alternate: bool = False
    note: str = ""
    evidence: str = ""
    comment: str = ""

    @property
    def interchain(self) -> bool:
        """True when UniProt annotates only one side of the bond.

        >>> DisulfidePlacement(187, None, DisulfideVerdict.UNPAIRED).interchain
        True
        """
        return self.second is None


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
class RegionPlacement:
    """The model's confidence over one 1-based inclusive range.

    ``assessed_start``/``assessed_end`` are the part of the range the model
    actually covers. When they differ from ``start``/``end`` the range runs off
    the end of the model, so ``mean_plddt`` and ``min_plddt`` describe only the
    overlap and the range must not be quoted as confidently placed throughout.
    """

    start: int
    end: int
    verdict: RegionVerdict
    mean_plddt: float | None = None
    min_plddt: float | None = None
    assessed_start: int | None = None
    assessed_end: int | None = None

    @property
    def clipped(self) -> bool:
        """True when the model covers only part of the requested range.

        >>> RegionPlacement(2, 9, RegionVerdict.WELL_ORDERED, 90.0, 90.0, 2, 2).clipped
        True
        >>> RegionPlacement(1, 2, RegionVerdict.WELL_ORDERED, 90.0, 90.0, 1, 2).clipped
        False
        >>> RegionPlacement(20, 30, RegionVerdict.OUT_OF_RANGE).clipped
        False
        """
        if self.assessed_start is None or self.assessed_end is None:
            return False
        return self.assessed_start != self.start or self.assessed_end != self.end


@dataclass(frozen=True, slots=True)
class FeatureConfidence:
    """One UniProt sequence feature placed against the model's confidence."""

    feature_type: str
    placement: RegionPlacement
    note: str = ""
    evidence: str = ""

    @property
    def start(self) -> int:
        """First residue of the feature, in UniProt numbering."""
        return self.placement.start

    @property
    def end(self) -> int:
        """Last residue of the feature, in UniProt numbering."""
        return self.placement.end

    @property
    def verdict(self) -> RegionVerdict:
        """What the model can say about the region the feature sits in."""
        return self.placement.verdict

    @property
    def mean_plddt(self) -> float | None:
        """Mean pLDDT over the assessed part of the feature."""
        return self.placement.mean_plddt

    @property
    def min_plddt(self) -> float | None:
        """Lowest pLDDT over the assessed part of the feature."""
        return self.placement.min_plddt

    @property
    def clipped(self) -> bool:
        """True when the model covers only part of the feature."""
        return self.placement.clipped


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
    low_confidence_spans: list[ConfidenceSpan] = field(default_factory=list)
    ordered_spans: list[ConfidenceSpan] = field(default_factory=list)
    feature_confidence: list[FeatureConfidence] = field(default_factory=list)
    membrane_placement: list[MembranePlacement] = field(default_factory=list)
    disulfide_placement: list[DisulfidePlacement] = field(default_factory=list)
    caveats: list[str] = field(default_factory=list)
