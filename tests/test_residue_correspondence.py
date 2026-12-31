"""Tests for the pairwise correspondence behind a residue claim.

The question this module answers is "does the alignment put these two positions
opposite each other?", so the tests are about the three answers a caller needs to
tell apart: confirmed, contradicted where the alignment is credible, and
contradicted where it is not.
"""

from __future__ import annotations

import pytest

from ai_gene_review.validation.residue_correspondence import (
    INDEL_TOLERANCE,
    MIN_WINDOW_IDENTITY,
    align_pair,
)

# A 40-residue anchor whose position 20 is a cysteine, and a target that is
# identical except for one substitution there (C -> S) -- the shape of a real
# residue claim. The rest of the sequence holds no second cysteine, so a shifted
# position cannot be confirmed by accident.
ANCHOR = "MKALIVTGGSDWQYFNPREC" "MADEFGHIKLMNPQRSTVWY"
CATALYTIC = 20
assert ANCHOR[CATALYTIC - 1] == "C" and ANCHOR.count("C") == 1
SUBSTITUTED = ANCHOR[:19] + "S" + ANCHOR[20:]
# The same protein with five extra residues at the N terminus: every position is
# shifted by five, which is what an alignment has to recover.
SHIFTED = "WWWWW" + ANCHOR


def test_identical_sequences_map_every_position_to_itself():
    pair = align_pair(ANCHOR, ANCHOR)
    assert all(pair.position_of(p) == p for p in range(1, len(ANCHOR) + 1))
    assert pair.residue_of(CATALYTIC) == "C"


def test_an_offset_target_is_mapped_back_to_its_own_numbering():
    """The claim's target position is in the target's numbering, not the anchor's."""
    pair = align_pair(ANCHOR, SHIFTED)
    assert pair.position_of(CATALYTIC) == CATALYTIC + 5
    assert pair.residue_of(CATALYTIC) == "C"


def test_a_substitution_is_reported_as_the_residue_that_is_there():
    pair = align_pair(ANCHOR, SUBSTITUTED)
    assert pair.position_of(CATALYTIC) == CATALYTIC
    assert pair.residue_of(CATALYTIC) == "S"


def test_a_position_the_target_lacks_has_no_counterpart():
    """A deletion in the target: the anchor residue faces a gap, so there is no position."""
    deleted = ANCHOR[:15] + ANCHOR[25:]
    pair = align_pair(ANCHOR, deleted)
    assert pair.position_of(CATALYTIC) is None
    assert pair.residue_of(CATALYTIC) is None


def test_unrelated_sequences_are_not_credible():
    """The gate exists so a disagreement between distant proteins is not read as evidence."""
    pair = align_pair(ANCHOR, "W" * len(ANCHOR))
    assert pair.window_identity(CATALYTIC) < MIN_WINDOW_IDENTITY
    assert not pair.confident(CATALYTIC)


def test_identity_is_measured_over_the_whole_window_not_the_aligned_part():
    """An island of matches between gaps must not look like a credible alignment.

    Five identical residues around the position and nothing else aligned gives
    5/21, not 5/5.
    """
    island = "Q" * 15 + ANCHOR[CATALYTIC - 3 : CATALYTIC + 2] + "Q" * 15
    pair = align_pair(ANCHOR, island)
    assert pair.position_of(CATALYTIC) is not None
    assert pair.window_identity(CATALYTIC) == pytest.approx(5 / 21)
    assert not pair.confident(CATALYTIC)


def test_a_single_substitution_leaves_the_region_credible():
    """One changed residue is the normal case for a claim and must stay actionable."""
    pair = align_pair(ANCHOR, SUBSTITUTED)
    assert pair.confident(CATALYTIC)


@pytest.mark.parametrize(
    ("claimed", "aligned", "indel"),
    [(20, 20, True), (20, 25, True), (20, 26, False), (20, 200, False), (200, 20, False)],
)
def test_indel_sized_discrepancies_are_told_from_real_ones(claimed, aligned, indel):
    pair = align_pair(ANCHOR, ANCHOR)
    assert pair.explains_as_indel(claimed, aligned) is indel
    assert abs(claimed - aligned) <= INDEL_TOLERANCE or not indel


def test_selenocysteine_and_pyrrolysine_align():
    """BLOSUM62 scores neither, and a catalytic position can legitimately be U."""
    anchor = ANCHOR[:19] + "U" + ANCHOR[20:]
    pair = align_pair(anchor, ANCHOR)
    assert pair.position_of(CATALYTIC) == CATALYTIC
    assert pair.residue_of(CATALYTIC) == "C"


def test_an_empty_sequence_yields_an_empty_correspondence():
    """Callers report "nothing to compare" themselves rather than catching an error."""
    assert align_pair("", ANCHOR).mapping == {}
    assert align_pair(ANCHOR, "").position_of(1) is None


def test_the_alignment_is_cached_per_sequence_pair():
    """One anchor is compared with the same target once per site, not once per residue."""
    first = align_pair(ANCHOR, SHIFTED)
    assert align_pair(ANCHOR, SHIFTED) is first


def test_the_gate_excludes_the_population_the_calibration_found_unreliable():
    """The gate must sit above the contradicted set's ceiling, not below it.

    The module's own measurement is that every claim the pairwise alignment
    contradicted sat at a window identity of at most 0.43, against a median of
    0.67 where the two agreed. A gate below 0.43 therefore treats that whole
    population as credible and leaves only ``INDEL_TOLERANCE`` between it and a
    FAIL -- which is where the original "no corpus failures" result actually came
    from. It was first set to 0.40, and a corpus measurement of the controls then
    showed the cost: of the 50 disagreements beyond the indel tolerance, the two
    at 0.43 included a demonstrable false positive
    (``PTHR46376#kelch_g248_switch1_gate``), while every disagreement that
    survives scrutiny sits at 0.52 or above. Between 0.45 and 0.50 there are
    none at all, so the gate is placed in that empty band rather than next to
    either case it decides.
    """
    contradicted_ceiling = 0.43
    assert MIN_WINDOW_IDENTITY > contradicted_ceiling
    assert MIN_WINDOW_IDENTITY <= 0.52  # the weakest disagreement still judged real


def test_a_position_in_a_poorly_aligned_window_is_not_trusted():
    """The gate judges the window, not whether the alignment happens to agree.

    ``confident`` is what stands between a disagreement and a FAIL, so a position
    the alignment places but cannot vouch for must read as not confident. The
    flanks here align exactly and the position is placed at its own number; only
    the window around it is divergent.
    """
    flank = "MKTAYIAKQRQISFVKSHFSR"
    middle = "LDQVSAEQVHKLWEDTQRNVGCFAMPTSDIK"
    diverged = "".join(
        c if i % 5 == 0 else ("W" if c != "W" else "P") for i, c in enumerate(middle)
    )
    pair = align_pair(flank + middle + flank, flank + diverged + flank)
    position = len(flank) + 16
    assert pair.position_of(position) == position     # placed, in register
    assert pair.window_identity(position) < MIN_WINDOW_IDENTITY
    assert not pair.confident(position)
