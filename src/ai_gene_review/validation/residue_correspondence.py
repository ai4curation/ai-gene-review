"""Does an alignment really put two residues opposite each other?

A residue claim, and a residue site's control, both assert a *correspondence*: position
P of one protein is the same site as position Q of another. Everything else about such a
claim is checked -- both residues are resolved against their own sequences, the sequence
versions are pinned, the cited family site must exist -- but until now the correspondence
itself was taken on trust. That is the half the conclusion rests on: a ``LOST`` claim says
"the residue that should be here is not", and a wrong Q makes it read the wrong place.

How much the gap matters was measured over the 2,046 committed gene-level claims: moving a
claim's target position to another position whose residue the sequence really carries left
96-98% of ``LOST`` claims and 100% of ``SUBSTITUTED`` claims passing every existing check.
``RETAINED`` claims were caught 95% of the time, but only incidentally -- the claim states
the residue it expects, so a shifted position usually names a residue that is not there.
``LOST`` and ``SUBSTITUTED`` claims state whatever residue the target happens to have, so
the identity check cannot bite and nothing else looked.

This module provides the missing step: a pairwise alignment of the two full sequences, and
the position it places opposite a given one.

What a disagreement is worth
----------------------------

A pairwise alignment is not an oracle, and between distant homologs it is frequently the
thing that is wrong. In the committed corpus every claim the pairwise alignment
contradicted sat in a poorly aligned region: the identity in a 21-residue window around the
anchor residue was at most 0.43, against a median of 0.67 where the two agreed. So a bare
disagreement is not evidence of an error, and treating it as one would mostly flag correct
claims about diverged proteins.

Two tolerances follow, and callers are expected to apply both:

``MIN_WINDOW_IDENTITY``
    A disagreement counts as evidence only where the local alignment is credible --
    :meth:`PairAlignment.confident`. Elsewhere the right report is "the two alignments
    disagree and neither settles it", not a verdict.

``INDEL_TOLERANCE``
    A discrepancy of a few residues is what a misplaced short gap looks like, and both
    real disagreements in the corpus are of exactly that size (ATP2C1 and CFLAR, 3
    residues, window identity 0.43). A larger discrepancy is not an alignment artifact:
    it means the two numbers are about different parts of the protein.

A small discrepancy is also the case least in need of a new check, because a position
wrong by one or two usually names a residue the sequence does not carry there and the
existing residue-identity check already rejects it. What survives that check, and what
this module is for, is a position wrong by enough that another copy of the same residue
sits there.

Both tolerances err the same way, towards "the alignment does not settle this". A
disagreement is always reported with its numbers, so nothing is hidden by them; what they
decide is whether it is a failure or a lead.

They are asymmetric, though, and a caller should know it: the gate is consulted only when
the alignment *disagrees* with a declared position, so an agreement is accepted however
poor the window is. ``PTHR46376#kelch_g248_switch1_gate``'s control O75882:470 passes on a
window identity of 0.10, which this module would refuse to trust had it disagreed. If 0.10
cannot refute, it should not confirm either; making a PASS require credibility would move
many positions to UNRESOLVED and needs its own measurement before it is done.

One consequence of the window worth knowing: a position
within ten residues of either terminus cannot reach a high window identity, because the
window runs off the end of the protein and the missing neighbours count against it, so a
disagreement about a terminal residue is reported rather than failed.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from functools import lru_cache

from Bio import Align
from Bio.Align import substitution_matrices

#: Residues BLOSUM62 does not score, mapped to their nearest scored equivalent.
#: Selenocysteine and pyrrolysine are legitimate at a catalytic position (the
#: selenophosphate synthetase nucleophile is U in SEPHS2), so they must align
#: rather than break the matrix.
NONSTANDARD = {"U": "C", "O": "K"}

#: Half-width, in residues, of the window whose identity judges a disagreement.
WINDOW = 10

#: Identity in that window below which a disagreement is not treated as evidence.
#: See the module docstring: in the committed corpus every contradicted claim fell
#: below 0.43, and agreeing claims had a median of 0.67. The gate must therefore sit
#: ABOVE 0.43: at 0.40, where it started, the whole contradicted population counted as
#: credible and only ``INDEL_TOLERANCE`` stood between it and a FAIL, which is where the
#: original "no corpus failures" result came from. Measuring the controls settled where
#: to put it. Of 80 declared positions the alignment disagrees with, 30 are within the
#: indel tolerance and 45 of the remaining 50 fall below 0.40 already; of the five that
#: failed at 0.40, the two at 0.43 include a demonstrable false positive and the other
#: three sit at 0.52, 0.67 and 0.95. Nothing at all falls between 0.45 and 0.50, so the
#: gate is placed in that empty band rather than beside either case it decides.
MIN_WINDOW_IDENTITY = 0.5

#: Discrepancy, in residues, that a misplaced short gap can explain. A larger one
#: means the two positions are not the same site.
INDEL_TOLERANCE = 5


def _scoreable(sequence: str) -> str:
    """Replace residues BLOSUM62 cannot score.

    >>> _scoreable("MAUKO")
    'MACKK'
    """
    return "".join(NONSTANDARD.get(residue, residue) for residue in sequence)


def _aligner() -> Align.PairwiseAligner:
    """A local aligner with BLAST's default gap costs.

    Local rather than global: an anchor and a target often share one domain and
    little else, and a global alignment would stretch the shared part to cover the
    whole protein. (``specificity_fingerprint.align_positions`` aligns globally
    because it reads every fingerprint position of one curated reference, and
    reports an identity over the reference's whole length.)
    """
    return Align.PairwiseAligner(
        mode="local",
        substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-11,
        extend_gap_score=-1,
    )


@dataclass(eq=False)
class PairAlignment:
    """One pairwise alignment, as the correspondence it establishes.

    ``mapping`` holds the aligned pairs only: a position in a gap, or outside the
    locally aligned span, is simply absent.

    >>> pair = align_pair("MACDEFGHIKL", "MACDEFGHIKL")
    >>> pair.position_of(3), pair.residue_of(3)
    (3, 'C')
    >>> round(pair.window_identity(3), 2), pair.confident(3)
    (0.52, True)
    """

    anchor: str
    target: str
    mapping: dict[int, int] = field(default_factory=dict)

    def position_of(self, position: int) -> int | None:
        """The target position aligned to this anchor position, if any."""
        return self.mapping.get(position)

    def residue_of(self, position: int) -> str | None:
        """The target residue aligned to this anchor position, if any."""
        aligned = self.mapping.get(position)
        return self.target[aligned - 1] if aligned else None

    def window_identity(self, position: int, width: int = WINDOW) -> float:
        """Identity over the window of ``+-width`` residues around an anchor position.

        Divided by the whole window, so unaligned neighbours count against it: a
        position sitting in a short island between gaps is not credible however well
        its own few residues match.

        >>> align_pair("MACDEFGHIKL", "WWWWWWWWWWW").window_identity(3)
        0.0
        """
        span = range(position - width, position + width + 1)
        identical = sum(
            1
            for p in span
            if (q := self.mapping.get(p)) and self.anchor[p - 1] == self.target[q - 1]
        )
        return identical / (2 * width + 1)

    def confident(self, position: int, width: int = WINDOW) -> bool:
        """Whether a disagreement at this anchor position is worth acting on."""
        return self.window_identity(position, width) >= MIN_WINDOW_IDENTITY

    def explains_as_indel(self, claimed: int, aligned: int) -> bool:
        """Whether the gap between a claimed and an aligned position is indel-sized.

        >>> pair = align_pair("MACDEFGHIKL", "MACDEFGHIKL")
        >>> pair.explains_as_indel(10, 13), pair.explains_as_indel(10, 30)
        (True, False)
        """
        return abs(claimed - aligned) <= INDEL_TOLERANCE


@lru_cache(maxsize=512)
def align_pair(anchor: str, target: str) -> PairAlignment:
    """Align two sequences and return the correspondence they establish.

    Cached, because one anchor is compared with the same target for every position of
    a site, and the control checks make several passes over the same sites: the residue
    checks, the correspondence of each declared position, and the coverage of the ones
    left undeclared. The cache is large enough to hold a whole family's pairs, so each
    is aligned once per run rather than once per pass. An empty sequence yields an empty
    correspondence rather than an error, so a caller can report "nothing to compare" in
    its own terms.

    >>> align_pair("MACDEFGHIKLMNPQ", "MACDEFKLMNPQ").mapping[10]
    7
    >>> align_pair("", "MACDEF").mapping
    {}
    """
    if not anchor or not target:
        return PairAlignment(anchor, target, {})
    alignment = _aligner().align(_scoreable(anchor), _scoreable(target))[0]
    mapping: dict[int, int] = {}
    for (a_start, a_end), (t_start, _t_end) in zip(*alignment.aligned):
        for offset in range(int(a_end) - int(a_start)):
            mapping[int(a_start) + offset + 1] = int(t_start) + offset + 1
    return PairAlignment(anchor, target, mapping)
