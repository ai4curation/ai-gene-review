"""Tests for deterministic residue-site validation of family reviews.

The point of the validator is to *contradict* a wrong claim, so most of these tests assert
failures. The sequence source is a local stub so the logic tests are deterministic and
offline; a separate integration test exercises the real UniProt fetch.
"""

from pathlib import Path

import pytest
import yaml

from ai_gene_review.validation.family_residue_validator import (
    InactiveEntryError,
    blocking_failures,
    load_clade_node_baseline,
    Outcome,
    SequenceCache,
    check_anchor_residues,
    check_control_correspondence,
    check_control_coverage,
    check_controls,
    summarize,
    validate_family_review,
)
from tests.frozen_repo import FROZEN_REPO


class StubCache:
    """Serves sequences from a dict instead of UniProt."""

    def __init__(self, seqs: dict[str, str]):
        self.seqs = seqs

    def get(self, accession: str) -> str:
        return self.seqs[accession.split(":")[-1]]


# A 12-residue toy protein:  positions 1..12
#                            1234567890 12
TOY = "MACDEFGHIKLC"
CACHE = StubCache({"P00001": TOY})


def _review(residues, *, motif=None, strength="REQUIRED", pos_ctl=None, neg_ctl=None):
    """Build a minimal family review dict around one residue site."""
    site = {
        "site_id": "test_site",
        "anchor": {"id": "UniProtKB:P00001"},
        "site_source": "UNIPROT_FEATURE",
        "residues": residues,
        "required_for": [
            {
                "term": {"id": "GO:0008745", "label": "x"},
                "strength": strength,
                "rationale": "test",
            }
        ],
        "positive_controls": pos_ctl if pos_ctl is not None else [{"id": "UniProtKB:P00002"}],
        "negative_controls": neg_ctl if neg_ctl is not None else [{"id": "UniProtKB:P00003"}],
    }
    if motif:
        site["motif"] = motif
    return {"family_id": "PANTHER:PTHR00001", "residue_sites": [site]}


@pytest.mark.parametrize(
    "position,expected,outcome",
    [
        (2, ["A"], Outcome.PASS),        # M-A-C-D... position 2 is A
        (3, ["C"], Outcome.PASS),
        (12, ["C"], Outcome.PASS),       # last residue
        (3, ["C", "U"], Outcome.PASS),   # multivalued: Sec-or-Cys style site
        (3, ["S"], Outcome.FAIL),        # wrong residue -- the core catch
        (2, ["C"], Outcome.FAIL),        # off-by-one style error
        (13, ["C"], Outcome.FAIL),       # beyond end of sequence
        (99, ["C"], Outcome.FAIL),       # invented position
    ],
)
def test_anchor_residue_outcomes(position, expected, outcome):
    """A curated position is checked against the anchor's actual sequence."""
    review = _review([{"position": position, "expected": expected}])
    results = check_anchor_residues(review, CACHE)
    assert len(results) == 1
    assert results[0].outcome is outcome
    assert results[0].observed == (TOY[position - 1] if position <= len(TOY) else None)


def test_wrong_residue_message_is_actionable():
    """A failure says what was expected and what is actually there."""
    review = _review([{"position": 3, "expected": ["S"]}])
    (result,) = check_anchor_residues(review, CACHE)
    assert result.outcome is Outcome.FAIL
    assert "expected S" in result.message
    assert "found C" in result.message


def test_site_without_any_anchor_is_unresolved_not_failed():
    """An incomplete claim is not the same as a contradicted one."""
    review = {
        "family_id": "PANTHER:PTHR00001",
        "residue_sites": [
            {"site_id": "s", "site_source": "UNIPROT_FEATURE",
             "residues": [{"position": 1, "expected": ["M"]}]}
        ],
    }
    (result,) = check_anchor_residues(review, CACHE)
    assert result.outcome is Outcome.UNRESOLVED


def test_falls_back_to_family_reference_protein():
    """A site with no anchor of its own uses the family reference_protein."""
    review = {
        "family_id": "PANTHER:PTHR00001",
        "reference_protein": {"id": "UniProtKB:P00001"},
        "residue_sites": [
            {"site_id": "s", "site_source": "UNIPROT_FEATURE",
             "residues": [{"position": 1, "expected": ["M"]}]}
        ],
    }
    (result,) = check_anchor_residues(review, CACHE)
    assert result.outcome is Outcome.PASS


@pytest.mark.parametrize(
    "pattern,start,end,outcome",
    [
        ("C..C", 3, 6, Outcome.FAIL),     # positions 3-6 are C,D,E,F
        ("CDEF", 3, 6, Outcome.PASS),
        ("C.{8}C", 3, 12, Outcome.PASS),  # C at 3 and C at 12, 8 between
        ("C..C", 3, 99, Outcome.FAIL),    # out of range
    ],
)
def test_motif_block_checking(pattern, start, end, outcome):
    """A CXXC-style block requirement is matched against the anchor sequence."""
    review = _review([], motif={"pattern_regex": pattern, "start": start, "end": end})
    results = check_anchor_residues(review, CACHE)
    assert results[-1].outcome is outcome


def test_required_site_without_controls_fails():
    """REQUIRED is the only strength that can contradict a gene review, so it needs controls."""
    review = _review([{"position": 1, "expected": ["M"]}], pos_ctl=[], neg_ctl=[])
    (result,) = check_controls(review, CACHE)
    assert result.outcome is Outcome.FAIL
    assert "needs both positive and negative controls" in result.message


def test_weaker_strength_does_not_require_controls():
    """ASSOCIATED records an observation and should not be held to the same bar."""
    review = _review(
        [{"position": 1, "expected": ["M"]}], strength="ASSOCIATED", pos_ctl=[], neg_ctl=[]
    )
    assert not [r for r in check_controls(review, CACHE) if r.outcome is Outcome.FAIL]


def test_protein_listed_as_both_control_types_fails():
    """Catches the mislabelled-control error that makes real enzymes look degenerate."""
    review = _review(
        [{"position": 1, "expected": ["M"]}],
        pos_ctl=[{"id": "UniProtKB:P00009"}],
        neg_ctl=[{"id": "UniProtKB:P00009"}],
    )
    results = check_controls(review, CACHE)
    assert any("both positive and negative" in r.message for r in results
               if r.outcome is Outcome.FAIL)


# --- controls are now resolved, not merely counted -------------------------

CTL_CACHE = StubCache({
    "P00001": TOY,            # MACDEFGHIKLC -- position 3 is C
    "GOOD01": "MACDEFGHIKLC",  # C at 3  -> valid positive control
    "BAD001": "MASDEFGHIKLC",  # S at 3  -> valid negative control
})


def _ctl_review(pos_ctl, neg_ctl, expected=("C",)):
    return {
        "family_id": "PANTHER:PTHR00001",
        "residue_sites": [{
            "site_id": "s",
            "anchor": {"id": "UniProtKB:P00001"},
            "site_source": "UNIPROT_FEATURE",
            "residues": [{"position": 3, "expected": list(expected)}],
            "required_for": [{"term": {"id": "GO:1"}, "strength": "REQUIRED",
                              "rationale": "t"}],
            "positive_controls": pos_ctl,
            "negative_controls": neg_ctl,
        }],
    }


def test_positive_control_lacking_the_site_is_caught():
    """A 'catalytic' control that does not have the site -- the PGRP-LE mistake."""
    review = _ctl_review(
        [{"id": "UniProtKB:GOOD01", "control_position": 3, "control_residue": "C"},
         {"id": "UniProtKB:BAD001", "control_position": 3, "control_residue": "S"}],
        [{"id": "UniProtKB:BAD001", "control_position": 3, "control_residue": "S"}],
    )
    results = check_controls(review, CTL_CACHE)
    bad = [r for r in results if r.outcome is Outcome.FAIL
           and "does not have the site" in r.message]
    assert len(bad) == 1


def test_negative_control_that_has_the_site_is_caught():
    review = _ctl_review(
        [{"id": "UniProtKB:GOOD01", "control_position": 3, "control_residue": "C"}],
        [{"id": "UniProtKB:GOOD01", "control_position": 3, "control_residue": "C"}],
    )
    results = check_controls(review, CTL_CACHE)
    assert any("cannot serve as a negative control" in r.message for r in results)


def test_control_with_a_wrong_declared_residue_is_caught():
    review = _ctl_review(
        [{"id": "UniProtKB:GOOD01", "control_position": 3, "control_residue": "W"}],
        [{"id": "UniProtKB:BAD001", "control_position": 3, "control_residue": "S"}],
    )
    results = check_controls(review, CTL_CACHE)
    assert any("but the sequence has C" in r.message for r in results)


def test_control_without_a_position_is_unresolved():
    review = _ctl_review(
        [{"id": "UniProtKB:GOOD01"}],
        [{"id": "UniProtKB:BAD001", "control_position": 3, "control_residue": "S"}],
    )
    results = check_controls(review, CTL_CACHE)
    assert any(r.outcome is Outcome.UNRESOLVED and "unchecked" in r.message
               for r in results)


def test_anchor_as_its_only_positive_control_is_rejected():
    """Asserting the anchor has the positions that define it proves nothing."""
    review = _ctl_review(
        [{"id": "UniProtKB:P00001", "control_position": 3, "control_residue": "C"}],
        [{"id": "UniProtKB:BAD001", "control_position": 3, "control_residue": "S"}],
    )
    results = check_controls(review, CTL_CACHE)
    assert any("tautological" in r.message for r in results)


def test_summarize_counts_outcomes():
    review = _review(
        [{"position": 3, "expected": ["C"]}, {"position": 3, "expected": ["S"]}]
    )
    counts = summarize(check_anchor_residues(review, CACHE))
    assert counts == {"PASS": 1, "FAIL": 1, "UNRESOLVED": 0}


def test_sequence_cache_writes_and_reads_disk(tmp_path):
    """A cached sequence is reused without refetching."""
    cache = SequenceCache(tmp_path)
    (tmp_path / "P12345.seq").write_text("MACDEF")
    assert cache.get("UniProtKB:P12345") == "MACDEF"
    assert cache.get("P12345") == "MACDEF"


DELETED_RECORD = {
    "entryType": "Inactive",
    "primaryAccession": "C0H4F3",
    "inactiveReason": {
        "inactiveReasonType": "DELETED",
        "deletedReason": "Deleted from sequence source (ENSEMBL)",
    },
    "extraAttributes": {"uniParcId": "UPI0001981FEE"},
}


def test_sequence_cache_raises_inactive_entry_error(tmp_path, monkeypatch):
    """A deleted UniProt entry has no sequence; the cache says so instead of KeyError.

    Regression for issue #6003 (C0H4F3 in PTHR21340). Nothing is written to disk, so the
    accession is looked up again if UniProt restores it.
    """
    cache = SequenceCache(tmp_path)
    monkeypatch.setattr(cache, "_fetch_json", lambda acc: DELETED_RECORD)
    with pytest.raises(InactiveEntryError, match="DELETED"):
        cache.get("UniProtKB:C0H4F3")
    assert not (tmp_path / "C0H4F3.seq").exists()


class _InactiveStub(StubCache):
    def get(self, accession: str) -> str:
        acc = accession.split(":")[-1]
        if acc == "C0H4F3":
            raise InactiveEntryError(acc, DELETED_RECORD)
        return super().get(accession)


def test_inactive_control_is_reported_as_a_failure_not_a_crash():
    """One deleted control fails its own check; the other checks still run."""
    review = _review(
        [{"position": 3, "expected": ["C"]}],
        pos_ctl=[
            {"id": "UniProtKB:C0H4F3", "control_position": 3, "control_residue": "C"},
            {"id": "UniProtKB:P00002", "control_position": 3, "control_residue": "C"},
        ],
    )
    cache = _InactiveStub({"P00001": TOY, "P00002": TOY})
    results = [r for r in check_controls(review, cache) if r.kind == "CONTROL_RESIDUE"]
    by_acc = {r.accession: r for r in results}
    assert by_acc["UniProtKB:C0H4F3"].outcome is Outcome.FAIL
    assert "inactive" in by_acc["UniProtKB:C0H4F3"].message
    assert by_acc["UniProtKB:P00002"].outcome is Outcome.PASS


def test_inactive_anchor_is_reported_as_a_failure_not_a_crash():
    review = _review([{"position": 3, "expected": ["C"]}])
    review["residue_sites"][0]["anchor"] = {"id": "UniProtKB:C0H4F3"}
    results = check_anchor_residues(review, _InactiveStub({}))
    assert [r.outcome for r in results] == [Outcome.FAIL]
    assert "inactive" in results[0].message


@pytest.mark.integration
def test_real_pgrp_family_review_validates():
    """The PGRP family review checks out against real UniProt sequences."""
    path = FROZEN_REPO / "interpro/panther/PTHR11022/PTHR11022-review.yaml"
    results = validate_family_review(path, Path(".cache/uniprot_seq"))
    # Clade-node failures merged before that check are baselined, not blocking.
    failures = blocking_failures(results, load_clade_node_baseline())
    assert not failures, f"unexpected failures: {[str(f) for f in failures]}"
    assert summarize(results)["PASS"] >= 4


@pytest.mark.integration
@pytest.mark.parametrize(
    "field,value",
    [
        ("position", 413),      # PGLYRP2 413 is Y, not H
        ("expected", ["W"]),    # no tryptophan at 410
    ],
)
def test_validator_catches_a_deliberately_wrong_claim(tmp_path, field, value):
    """Corrupting a curated claim makes the validator fail -- the property that matters."""
    src = FROZEN_REPO / "interpro/panther/PTHR11022/PTHR11022-review.yaml"
    review = yaml.safe_load(src.read_text())
    review["residue_sites"][0]["residues"][0][field] = value
    bad = tmp_path / "bad-review.yaml"
    bad.write_text(yaml.safe_dump(review))
    results = validate_family_review(bad, Path(".cache/uniprot_seq"))
    # Only the residue check is under test: a clade-node FAIL on the same file must not
    # let this pass whether or not the corruption is caught.
    assert any(r.outcome is Outcome.FAIL and r.kind == "RESIDUE" for r in results)


def test_tandem_residues_hide_off_by_one_errors():
    """Documents a real blind spot: identity checking cannot see a shift within a repeat.

    PGLYRP2 carries a tandem His pair at 410-411, so citing 411 for the zinc ligand at 410
    still finds a histidine and passes. Residue-identity validation catches invented and
    wrong-residue positions; it cannot catch an off-by-one inside a run of the same amino
    acid. Only alignment- or structure-level checking distinguishes those.
    """
    cache = StubCache({"P00001": "MAHHKL"})   # tandem H at 3 and 4
    for position in (3, 4):
        review = {
            "family_id": "PANTHER:PTHR00001",
            "reference_protein": {"id": "UniProtKB:P00001"},
            "residue_sites": [
                {"site_id": "s", "site_source": "UNIPROT_FEATURE",
                 "residues": [{"position": position, "expected": ["H"]}]}
            ],
        }
        (result,) = check_anchor_residues(review, cache)
        assert result.outcome is Outcome.PASS


# --------------------------------------------------------------------------
# Node assessments: PTN claims checked against cached PAINT rows
# --------------------------------------------------------------------------


class FakePaintRow:
    """Stand-in for module_validator.PaintAnnotationRow."""

    def __init__(self, family: str, go_id: str, evidence: str = "IBD", negated: bool = False):
        self.family = family
        self.go_id = go_id
        self.evidence = evidence
        self.negated = negated


PAINT = {
    "PANTHER:PTN000001": [
        FakePaintRow("PTHR00001", "GO:0008745"),
        FakePaintRow("PTHR00001", "GO:0016019"),
    ],
    # a node shared across families, as 283 real ones are
    "PANTHER:PTN000999": [FakePaintRow("PTHR99999", "GO:0008168")],
}


def _node_review(node, term, family="PANTHER:PTHR00001"):
    return {
        "family_id": family,
        "node_assessments": [
            {
                "node_id": node,
                "asserted_term": {"id": term, "label": "x"},
                "assessment": "SOUND",
                "assessment_reason": "test",
            }
        ],
    }


@pytest.mark.parametrize(
    "node,term,outcome,fragment",
    [
        ("PANTHER:PTN000001", "GO:0008745", Outcome.PASS, "PAINT records"),
        ("PANTHER:PTN000001", "GO:0016019", Outcome.PASS, "PAINT records"),
        # term not asserted at that node -- the invented-pairing case
        ("PANTHER:PTN000001", "GO:0004672", Outcome.FAIL, "does not record"),
        # node absent entirely -- the invented-node case
        ("PANTHER:PTN123456", "GO:0008745", Outcome.FAIL, "not found in any cached"),
        # node exists but under a different family -- PTNs are not family-unique
        ("PANTHER:PTN000999", "GO:0008168", Outcome.FAIL, "belongs to"),
    ],
)
def test_node_assessment_outcomes(node, term, outcome, fragment):
    """A node/term pairing is checked against the family's own PAINT rows."""
    from ai_gene_review.validation.family_residue_validator import check_node_assessments

    results = check_node_assessments(_node_review(node, term), PAINT)
    (result,) = [r for r in results if r.kind != "NODE_POLARITY"]
    assert result.outcome is outcome
    assert fragment in result.message


def test_cross_family_node_names_the_real_family():
    """The failure message tells the curator which family the node actually belongs to."""
    from ai_gene_review.validation.family_residue_validator import check_node_assessments

    (result,) = check_node_assessments(
        _node_review("PANTHER:PTN000999", "GO:0008168"), PAINT
    )
    assert "PTHR99999" in result.message


LOSS_PAINT = {
    "PANTHER:PTN000002": [FakePaintRow("PTHR00001", "GO:0007259", "IRD", True)],
    "PANTHER:PTN000003": [FakePaintRow("PTHR00001", "GO:0004181", "IKR", True)],
}


def _loss_review(node, verdict, **declared):
    return {
        "family_id": "PANTHER:PTHR00001",
        "node_assessments": [
            {
                "node_id": node,
                "asserted_term": {"id": LOSS_PAINT[node][0].go_id, "label": "x"},
                "assessment": verdict,
                "assessment_reason": "test",
                **declared,
            }
        ],
    }


@pytest.mark.parametrize(
    "node,verdict,declared,outcome,fragment",
    [
        # a correctly declared IRD judged with a loss verdict
        ("PANTHER:PTN000002", "LOSS_CONTRADICTED", {"negated": True, "evidence": "IRD"},
         Outcome.PASS, "agree"),
        ("PANTHER:PTN000003", "LOSS_SUPPORTED", {"negated": True, "evidence": "IKR"},
         Outcome.PASS, "agree"),
        # the pre-existing TYK2 pattern: an IRD assessed with a gain verdict, undeclared
        ("PANTHER:PTN000002", "WRONG_NODE", {}, Outcome.FAIL, "declare negated: true"),
        # declared as a loss but judged with a gain verdict
        ("PANTHER:PTN000002", "SOUND", {"negated": True, "evidence": "IRD"},
         Outcome.FAIL, "is for gain rows"),
        # wrong evidence code for the row
        ("PANTHER:PTN000002", "LOSS_SUPPORTED", {"negated": True, "evidence": "IKR"},
         Outcome.FAIL, "PAINT records ['IRD']"),
        # UNRESOLVED is allowed on either polarity
        ("PANTHER:PTN000002", "UNRESOLVED", {"negated": True, "evidence": "IRD"},
         Outcome.PASS, "agree"),
    ],
)
def test_loss_rows_need_loss_declarations(node, verdict, declared, outcome, fragment):
    """IRD/IKR rows must be declared negated and judged with LOSS_* verdicts."""
    from ai_gene_review.validation.family_residue_validator import check_node_assessments

    results = check_node_assessments(_loss_review(node, verdict, **declared), LOSS_PAINT)
    (result,) = [r for r in results if r.kind == "NODE_POLARITY"]
    assert result.outcome is outcome
    assert fragment in result.message


@pytest.mark.parametrize(
    "verdict,declared,outcome",
    [
        ("SOUND", {}, Outcome.PASS),
        ("LOSS_SUPPORTED", {}, Outcome.FAIL),  # loss verdict on a gain row
        ("SOUND", {"negated": True, "evidence": "IRD"}, Outcome.FAIL),  # gain declared as loss
    ],
)
def test_gain_rows_reject_loss_declarations(verdict, declared, outcome):
    """An IBD row may not be declared negated or judged with a LOSS_* verdict."""
    from ai_gene_review.validation.family_residue_validator import check_node_assessments

    review = _node_review("PANTHER:PTN000001", "GO:0008745")
    review["node_assessments"][0].update({"assessment": verdict, **declared})
    results = check_node_assessments(review, PAINT)
    (result,) = [r for r in results if r.kind == "NODE_POLARITY"]
    assert result.outcome is outcome


@pytest.mark.integration
def test_real_pgrp_node_assessments_check_out():
    """The PGRP node assessments match the PAINT slice."""
    results = validate_family_review(
        FROZEN_REPO / "interpro/panther/PTHR11022/PTHR11022-review.yaml",
        Path(".cache/uniprot_seq"),
    )
    node_results = [
        r for r in results
        if r.accession.startswith("GO:") and r.kind != "NODE_PROPOSED_ACTION"
    ]
    # two node/term pairings plus a seed check for each
    assert len(node_results) == 4, [str(r) for r in node_results]
    assert all(r.outcome is Outcome.PASS for r in node_results)
    assert sum("seed" in r.message for r in node_results) == 2


# --------------------------------------------------------------------------
# RESIDUE_DETERMINED term assessments must point at a real site
# --------------------------------------------------------------------------


@pytest.mark.parametrize(
    "site,outcome",
    [("real_site", Outcome.PASS), ("no_such_site", Outcome.FAIL)],
)
def test_determined_by_site_must_resolve(site, outcome):
    """A RESIDUE_DETERMINED pointer that names no site is a dangling reference."""
    from ai_gene_review.validation.family_residue_validator import (
        check_term_assessment_site_refs,
    )

    review = {
        "family_id": "PANTHER:PTHR00001",
        "residue_sites": [{"site_id": "real_site"}],
        "term_assessments": [
            {
                "assessed_term": {"id": "GO:1", "label": "x"},
                "scope": "RESIDUE_DETERMINED",
                "determined_by_site": site,
            }
        ],
    }
    (result,) = check_term_assessment_site_refs(review)
    assert result.outcome is outcome


def test_non_residue_determined_assessments_are_ignored():
    from ai_gene_review.validation.family_residue_validator import (
        check_term_assessment_site_refs,
    )

    review = {
        "family_id": "PANTHER:PTHR00001",
        "term_assessments": [
            {"assessed_term": {"id": "GO:1"}, "scope": "FAMILY_WIDE"}
        ],
    }
    assert check_term_assessment_site_refs(review) == []


@pytest.mark.integration
def test_real_sephs_family_review_validates():
    """The SEPHS family review, including its RESIDUE_DETERMINED scoping."""
    results = validate_family_review(
        FROZEN_REPO / "interpro/panther/PTHR10256/PTHR10256-review.yaml",
        Path(".cache/uniprot_seq"),
    )
    failures = blocking_failures(results, load_clade_node_baseline())
    assert not failures, [str(f) for f in failures]


# --- node_assessment seeds must appear in PAINT's with-list ----------------


class FakeRow:
    def __init__(self, family, go_id, seeds=""):
        self.family, self.go_id, self.seeds = family, go_id, seeds


def _seed_review(seed_ids):
    return {
        "family_id": "PANTHER:PTHR00001",
        "node_assessments": [{
            "node_id": "PANTHER:PTN000001",
            "asserted_term": {"id": "GO:1", "label": "x"},
            "assessment": "SOUND",
            "assessment_reason": "t",
            "seeds": [{"id": s} for s in seed_ids],
        }],
    }


SEED_PAINT = {
    "PANTHER:PTN000001": [
        FakeRow("PTHR00001", "GO:1", "UniProtKB:P11111|FB:FBgn0000001|ZFIN:ZDB-1")
    ]
}


@pytest.mark.parametrize(
    "seeds,outcome",
    [
        (["UniProtKB:P11111"], Outcome.PASS),                       # subset is fine
        (["UniProtKB:P11111", "FB:FBgn0000001"], Outcome.PASS),
        (["UniProtKB:P99999"], Outcome.FAIL),                       # invented seed
    ],
)
def test_declared_seeds_are_checked_against_paint(seeds, outcome):
    """A curated seed list may be a subset, but not a fabrication."""
    from ai_gene_review.validation.family_residue_validator import check_node_assessments

    results = check_node_assessments(_seed_review(seeds), SEED_PAINT)
    seed_results = [r for r in results if "seed" in r.message]
    assert [r.outcome for r in seed_results] == [outcome]


# --- PANTHER id / label / membership ---------------------------------------


PANTHER_LABELS = {
    "PANTHER:PTHR00001": "SOME FAMILY",
    "PANTHER:PTHR00001:SF1": "A SUBFAMILY",
}
PANTHER_MEMBERS = {"P00001": "PTHR00001:SF1", "P00002": "PTHR00001:SF9"}


def _panther_review(family_label="SOME FAMILY", sf_label="A SUBFAMILY",
                    sf_id="PANTHER:PTHR00001:SF1", members=("P00001",)):
    return {
        "family_id": "PANTHER:PTHR00001",
        "family_name": family_label,
        "subfamilies": [{
            "subfamily_id": sf_id,
            "label": sf_label,
            "representative_members": [{"id": f"UniProtKB:{m}"} for m in members],
        }],
    }


def _panther(review):
    from ai_gene_review.validation.family_residue_validator import check_panther_ids
    return check_panther_ids(review, PANTHER_LABELS, PANTHER_MEMBERS)


def test_panther_ids_and_labels_pass_when_correct():
    assert all(r.outcome is Outcome.PASS for r in _panther(_panther_review()))


def test_wrong_panther_label_is_caught():
    """A plausible label on a real id is how a wrong family stays hidden."""
    results = _panther(_panther_review(sf_label="PLAUSIBLE BUT WRONG"))
    bad = [r for r in results if r.outcome is Outcome.FAIL]
    assert bad and "official name" in bad[0].message


def test_unresolvable_panther_id_is_caught():
    results = _panther(_panther_review(sf_id="PANTHER:PTHR00001:SF99"))
    assert any(r.outcome is Outcome.FAIL and "does not resolve" in r.message
               for r in results)


def test_member_in_the_wrong_subfamily_is_caught():
    """The check that separates a mis-grounded family from a merely mislabelled one."""
    results = _panther(_panther_review(members=("P00002",)))
    bad = [r for r in results if r.outcome is Outcome.FAIL]
    assert bad and "is classified PTHR00001:SF9" in bad[0].message


def test_unindexed_member_is_unresolved_not_failed():
    """Coverage of panther-members.tsv is partial, so absence is not evidence."""
    results = _panther(_panther_review(members=("P99999",)))
    assert any(r.outcome is Outcome.UNRESOLVED for r in results)


def test_ptn_nodes_are_not_label_checked():
    """PTN ids are not in panther.obo; they are checked against PAINT instead."""
    review = _panther_review()
    review["subfamilies"][0]["clade_node_id"] = "PANTHER:PTN000123"
    assert not [r for r in _panther(review) if "PTN" in r.accession]


@pytest.mark.integration
def test_sf0_really_contains_both_seld_and_sps1():
    """The committed basis for RESIDUE_DETERMINED, checked from committed data.

    PTHR10256:SF0 holding both the active E. coli SelD and the arginine-substituted
    Drosophila Sps1 is why that term cannot be scoped by subfamily. Asserted here so
    the justification is not prose-only.
    """
    from ai_gene_review.etl.panther_families import load_member_index

    from ai_gene_review.etl.panther_families import member_index_path

    path = member_index_path(Path("."))
    if not path.exists():
        pytest.skip("member index not built; run `just ensure-panther-members`")
    members = load_member_index(path)
    assert members["P16456"] == "PTHR10256:SF0"   # SelD, catalytic
    assert members["O18373"] == "PTHR10256:SF0"   # Sps1, arginine-substituted
    assert members["Q99611"] == "PTHR10256:SF1"   # SEPHS2, the catalytic branch


# --- controls on a motif-only site -----------------------------------------


def _motif_site_review(control_residue):
    """A site defined by a motif, so it declares no per-residue expectations."""
    return {
        "family_id": "PANTHER:PTHR00001",
        "residue_sites": [{
            "site_id": "cxxc",
            "anchor": {"id": "UniProtKB:P00001"},
            "site_source": "UNIPROT_FEATURE",
            "motif": {"pattern_regex": "C..C", "start": 3, "end": 6},
            "required_for": [{"term": {"id": "GO:1"}, "strength": "CONTRIBUTES",
                              "rationale": "t"}],
            "positive_controls": [{
                "id": "UniProtKB:GOOD01", "control_position": 3,
                "control_residue": control_residue,
            }],
            "negative_controls": [],
        }],
    }


def test_motif_site_control_with_a_correct_residue_is_unresolved_not_failed():
    """Membership is undecidable from a pattern, so this must not be a rejection.

    Regression: the guard for this originally sat above the residue comparison and
    returned UNRESOLVED for every control of a motif-only site.
    """
    results = check_controls(_motif_site_review("C"), CTL_CACHE)
    residue = [r for r in results if r.kind == "CONTROL_RESIDUE"]
    assert [r.outcome for r in residue] == [Outcome.UNRESOLVED]
    assert "cannot be decided" in residue[0].message


def test_motif_site_control_with_a_wrong_residue_still_fails():
    """The residue identity is self-contained and must be checked regardless.

    This is the case the mispositioned guard silently accepted: a control could
    declare a residue the sequence does not have and be reported UNRESOLVED without
    the sequence ever being read.
    """
    results = check_controls(_motif_site_review("W"), CTL_CACHE)
    residue = [r for r in results if r.kind == "CONTROL_RESIDUE"]
    assert [r.outcome for r in residue] == [Outcome.FAIL]
    assert "but the sequence has C" in residue[0].message


def test_absent_unchecked_and_unindexed_members_get_different_advice(tmp_path):
    """"No family exists" must not be reported as "run the indexer".

    Driven through a real write_member_index / load_member_index_gaps round trip rather
    than a hand-rolled stub: a stub duck-types the fields, so renaming one on
    MemberIndexGaps would silently revert every permanently-absent accession to the
    wrong advice with a green suite.
    """
    from ai_gene_review.etl.panther_families import (
        load_member_index_gaps,
        write_member_index,
    )
    from ai_gene_review.validation.family_residue_validator import check_panther_ids

    asked = tmp_path / "asked.tsv"
    write_member_index({"P00001": "PTHR00001:SF1"}, asked, {"P00003"})
    gaps_absent = load_member_index_gaps(asked)
    assert gaps_absent.absent == {"P00003"}, "round trip must produce a real absent set"

    skipped = tmp_path / "skipped.tsv"
    write_member_index({"P00001": "PTHR00001:SF1"}, skipped, {"P00004"}, False)
    gaps_unchecked = load_member_index_gaps(skipped)
    assert gaps_unchecked.unchecked == {"P00004"}

    review = _panther_review(members=("P00003", "P99999"))
    msgs = {
        r.accession: r.message
        for r in check_panther_ids(review, PANTHER_LABELS, PANTHER_MEMBERS, gaps_absent)
        if r.kind == "PANTHER_MEMBERSHIP"
    }
    assert "re-indexing will not help" in msgs["P00003"]
    assert "not indexed yet" in msgs["P99999"]

    review2 = _panther_review(members=("P00004",))
    (unchecked,) = [
        r for r in check_panther_ids(
            review2, PANTHER_LABELS, PANTHER_MEMBERS, gaps_unchecked
        )
        if r.kind == "PANTHER_MEMBERSHIP"
    ]
    assert "UniProt was not consulted" in unchecked.message


def _review_with_subfamily(slot: str, curie: str, label: str = "ELSEWHERE") -> dict:
    """Build a review placing `curie` in one of the three subfamily-constrained slots."""
    base: dict = {"family_id": "PANTHER:PTHR00001", "family_name": "SOME FAMILY"}
    entry = {"id": curie, "label": label}
    if slot == "subfamilies[].subfamily_id":
        base["subfamilies"] = [{"subfamily_id": curie, "label": label}]
    elif slot == "node_assessments[].affected_subfamilies[]":
        base["node_assessments"] = [{
            "node_id": "PANTHER:PTN000001",
            "asserted_term": {"id": "GO:1", "label": "x"},
            "assessment": "NEEDS_PRUNING",
            "assessment_reason": "t",
            "affected_subfamilies": [entry],
        }]
    else:
        base["term_assessments"] = [{
            "assessed_term": {"id": "GO:1", "label": "x"},
            "scope": "SUBFAMILY_ONLY",
            "applicable_subfamilies": [entry],
        }]
    return base


#: Every slot whose value must be a subfamily of the review's own family. Parametrized
#: over all three because their failure modes differ in visibility:
#: applicable_subfamilies produces loud false CONFLICTs, while affected_subfamilies
#: silently stops check_pruning_conflicts examining the node -- absent conflicts read
#: as no conflicts, so an untested slot there would hide rather than misfire.
SUBFAMILY_CONSTRAINED_SLOTS = [
    "subfamilies[].subfamily_id",
    "node_assessments[].affected_subfamilies[]",
    "term_assessments[].applicable_subfamilies[]",
]


@pytest.mark.parametrize("slot", SUBFAMILY_CONSTRAINED_SLOTS)
@pytest.mark.parametrize(
    "curie,fragment",
    [
        # a bare family: no gene's SF can match it downstream
        ("PANTHER:PTHR00001", "is a family, not a subfamily"),
        ("PANTHER:PTHR99999:SF1", "belongs to a different family"),
    ],
)
def test_subfamily_slots_reject_non_subfamilies_and_foreign_families(
    slot, curie, fragment
):
    from ai_gene_review.validation.family_residue_validator import check_panther_ids

    labels = dict(PANTHER_LABELS, **{curie: "ELSEWHERE"})
    review = _review_with_subfamily(slot, curie)
    (result,) = [
        r for r in check_panther_ids(review, labels, PANTHER_MEMBERS)
        if r.kind == "PANTHER_FAMILY_SCOPE"
    ]
    assert result.outcome is Outcome.FAIL
    assert fragment in result.message
    assert result.site_id == slot, "the failure must name the slot it came from"


@pytest.mark.parametrize("slot", SUBFAMILY_CONSTRAINED_SLOTS)
def test_every_constrained_slot_is_reached_by_the_iterator(slot):
    """The constraint travels with the term, so no slot can be dropped by a rename."""
    from ai_gene_review.validation.family_residue_validator import _iter_panther_terms

    review = _review_with_subfamily(slot, "PANTHER:PTHR00001:SF1", "A SUBFAMILY")
    constrained = {
        term.path for term in _iter_panther_terms(review) if term.must_be_own_subfamily
    }
    assert slot in constrained


def test_unresolvable_curie_is_reported_as_unresolvable_not_as_a_family():
    """Resolution is checked first; a non-PANTHER CURIE gets the clearer message."""
    from ai_gene_review.validation.family_residue_validator import check_panther_ids

    review = _review_with_subfamily(
        "term_assessments[].applicable_subfamilies[]", "GO:0008745"
    )
    (result,) = [
        r for r in check_panther_ids(review, PANTHER_LABELS, PANTHER_MEMBERS)
        if r.outcome is Outcome.FAIL
    ]
    assert result.kind == "PANTHER_ID"
    assert "does not resolve" in result.message


def test_unusable_family_id_is_unresolved_not_silently_skipped():
    from ai_gene_review.validation.family_residue_validator import check_panther_ids

    review = {"family_id": "NOT-A-CURIE", "family_name": "x"}
    (result,) = [
        r for r in check_panther_ids(review, PANTHER_LABELS, PANTHER_MEMBERS)
        if r.kind == "PANTHER_FAMILY_SCOPE"
    ]
    assert result.outcome is Outcome.UNRESOLVED


def test_own_family_subfamily_in_a_subfamily_slot_is_accepted():
    """The guard must not fire on the correct case, or it blocks real curation."""
    from ai_gene_review.validation.family_residue_validator import check_panther_ids

    review = {
        "family_id": "PANTHER:PTHR00001",
        "family_name": "SOME FAMILY",
        "term_assessments": [{
            "assessed_term": {"id": "GO:1", "label": "x"},
            "scope": "SUBFAMILY_ONLY",
            "applicable_subfamilies": [
                {"id": "PANTHER:PTHR00001:SF1", "label": "A SUBFAMILY"}
            ],
        }],
    }
    assert not [
        r for r in check_panther_ids(review, PANTHER_LABELS, PANTHER_MEMBERS)
        if r.outcome is Outcome.FAIL
    ]


def test_member_matching_only_uniprot_family_is_unresolved_not_failed():
    """PANTHER's files and UniProt can disagree; either is accepted, with a report."""
    from ai_gene_review.validation.family_residue_validator import check_panther_ids

    review = _panther_review(members=("P00002",))
    failing = [
        r for r in check_panther_ids(review, PANTHER_LABELS, PANTHER_MEMBERS)
        if r.kind == "PANTHER_MEMBERSHIP"
    ]
    assert [r.outcome for r in failing] == [Outcome.FAIL]

    results = [
        r for r in check_panther_ids(
            review, PANTHER_LABELS, PANTHER_MEMBERS,
            alternates={"P00002": "PTHR00001:SF1"},
        )
        if r.kind == "PANTHER_MEMBERSHIP"
    ]
    assert [r.outcome for r in results] == [Outcome.UNRESOLVED]
    assert "sources disagree" in results[0].message


# --- site_source: STRUCTURE -------------------------------------------------
#
# Added with the STRUCTURE enum value, for sites whose positions are read from
# ligand contacts in deposited coordinates rather than from a feature table.

SCHEMA_PATH = (
    Path(__file__).resolve().parents[1]
    / "src"
    / "ai_gene_review"
    / "schema"
    / "family_review.yaml"
)


def test_site_source_enum_offers_structure():
    """A site read off deposited coordinates has a source value of its own.

    Without it, such sites have to be filed as LITERATURE, which conflates "a paper
    says these residues matter" with "these are the residues contacting the ligand in
    this PDB entry" -- the latter being recomputable from the entry and the cutoff.
    """
    schema = yaml.safe_load(SCHEMA_PATH.read_text())
    values = schema["enums"]["SiteSourceEnum"]["permissible_values"]
    assert "STRUCTURE" in values
    assert values["STRUCTURE"]["description"].strip()


@pytest.mark.parametrize(
    "source",
    ["UNIPROT_FEATURE", "MCSA", "LITERATURE", "STRUCTURE", "ALIGNMENT_INFERENCE"],
)
def test_every_site_source_validates_the_same_residues(source):
    """site_source records provenance only; it must not change residue checking."""
    review = _review([{"position": 3, "expected": ["C"]}])
    review["residue_sites"][0]["site_source"] = source
    results = check_anchor_residues(review, CACHE)
    assert [r.outcome for r in results] == [Outcome.PASS]


# --- atom-level contact provenance on a residue ----------------------------
#
# A STRUCTURE-sourced site should remember WHICH atom makes the contact. The
# motivating case: NTCP E257 coordinates sodium through its carboxylate (OE2,
# 2.76 A) in PDB 7ZYI, while in 9QZQ the nearest atom is the backbone O at
# 2.94 A. Residue-level provenance cannot tell those apart, and a backbone-only
# contact is sequence-independent -- the distinction that stops a substitution
# being scored as loss of a ligand.


def test_residue_carries_atom_level_contact_provenance():
    schema = yaml.safe_load(SCHEMA_PATH.read_text())
    residue_slots = schema["classes"]["Residue"]["slots"]
    for slot in (
        "contact_atom",
        "contact_via",
        "contact_distance",
        "contact_ligand",
        "contact_structure",
    ):
        assert slot in residue_slots, f"Residue should accept {slot}"
        assert schema["slots"][slot].get("description")
    assert set(schema["enums"]["ContactViaEnum"]["permissible_values"]) == {
        "SIDE_CHAIN",
        "MAIN_CHAIN",
    }


def test_atom_provenance_is_optional_and_does_not_affect_checking():
    """Provenance is recorded, not enforced: residue checking is unchanged."""
    plain = _review([{"position": 3, "expected": ["C"]}])
    annotated = _review([{
        "position": 3,
        "expected": ["C"],
        "contact_atom": "SG",
        "contact_via": "SIDE_CHAIN",
        "contact_distance": 2.76,
        "contact_ligand": "NA",
        "contact_structure": "PDB:7ZYI",
    }])
    assert [r.outcome for r in check_anchor_residues(plain, CACHE)] == [Outcome.PASS]
    assert [r.outcome for r in check_anchor_residues(annotated, CACHE)] == [Outcome.PASS]


# --- PANTHER switch transition window ---------------------------------------
# The previous release had PTHR00001:SF7 ("OLD SUBFAMILY") holding P00002, and named
# SF1 "AN OLD NAME". In the current release SF7 is gone, SF1 is renamed and P00002
# has moved to SF9 (see PANTHER_LABELS / PANTHER_MEMBERS above).

def _previous():
    from ai_gene_review.etl.panther_families import PreviousRelease
    return PreviousRelease(
        "19.0",
        {**PANTHER_LABELS, "PANTHER:PTHR00001:SF1": "AN OLD NAME",
         "PANTHER:PTHR00001:SF7": "OLD SUBFAMILY"},
        {"P00001": "PTHR00001:SF1", "P00002": "PTHR00001:SF7"},
    )


def _outcomes(review, previous):
    from ai_gene_review.validation.family_residue_validator import check_panther_ids
    return [
        (r.kind, r.outcome)
        for r in check_panther_ids(review, PANTHER_LABELS, PANTHER_MEMBERS, previous=previous)
        if r.outcome is not Outcome.PASS
    ]


@pytest.mark.parametrize(
    ("review", "kind"),
    [
        # id gone in the current release, but valid (with this label) in the previous one
        (_panther_review(sf_id="PANTHER:PTHR00001:SF7", sf_label="OLD SUBFAMILY",
                         members=()), "PANTHER_ID"),
        # id renamed: the review still carries the previous release's name
        (_panther_review(sf_label="AN OLD NAME"), "PANTHER_LABEL"),
    ],
)
def test_transition_downgrades_previous_release_ids_and_labels(review, kind):
    assert _outcomes(review, None) == [(kind, Outcome.FAIL)]
    assert _outcomes(review, _previous()) == [(kind, Outcome.UNRESOLVED)]


def test_transition_downgrades_membership_that_matched_the_previous_release():
    review = _panther_review(sf_id="PANTHER:PTHR00001:SF7", sf_label="OLD SUBFAMILY",
                             members=("P00002",))
    assert _outcomes(review, None) == [
        ("PANTHER_ID", Outcome.FAIL), ("PANTHER_MEMBERSHIP", Outcome.FAIL)]
    assert _outcomes(review, _previous()) == [
        ("PANTHER_ID", Outcome.UNRESOLVED), ("PANTHER_MEMBERSHIP", Outcome.UNRESOLVED)]


def test_transition_fails_a_gone_id_whose_label_was_never_right():
    """A gone id is deferred only while it carries the previous release's name, as in modules."""
    review = _panther_review(sf_id="PANTHER:PTHR00001:SF7", sf_label="COMPLETELY WRONG",
                             members=())
    assert _outcomes(review, _previous()) == [("PANTHER_ID", Outcome.FAIL)]


def test_transition_does_not_excuse_errors_wrong_in_both_releases():
    """A label or membership that was never right still fails during a switch."""
    wrong_label = _panther_review(sf_label="PLAUSIBLE BUT WRONG")
    assert _outcomes(wrong_label, _previous()) == [("PANTHER_LABEL", Outcome.FAIL)]
    wrong_member = _panther_review(members=("P00002",))  # SF9 now, SF7 before; never SF1
    assert _outcomes(wrong_member, _previous()) == [("PANTHER_MEMBERSHIP", Outcome.FAIL)]


def test_transition_defers_unclassified_member_of_a_changed_id():
    """A member the previous release did not classify, under an id the bump renamed,
    waits for the remap; under an id the bump left alone, a mismatch still fails."""
    renamed_sf = _panther_review(sf_label="AN OLD NAME", members=("P00003",))
    members = {**PANTHER_MEMBERS, "P00003": "PTHR00001:SF9"}
    from ai_gene_review.validation.family_residue_validator import check_panther_ids
    outcomes = [
        (r.kind, r.outcome)
        for r in check_panther_ids(renamed_sf, PANTHER_LABELS, members, previous=_previous())
        if r.outcome is not Outcome.PASS
    ]
    assert outcomes == [("PANTHER_LABEL", Outcome.UNRESOLVED), ("PANTHER_MEMBERSHIP", Outcome.UNRESOLVED)]
    unchanged_family = {**_previous().labels, "PANTHER:PTHR00001:SF1": "A SUBFAMILY"}
    from ai_gene_review.etl.panther_families import PreviousRelease
    same_name = PreviousRelease("19.0", unchanged_family, _previous().members)
    outcomes = [
        (r.kind, r.outcome)
        for r in check_panther_ids(_panther_review(members=("P00003",)), PANTHER_LABELS, members,
                                   previous=same_name)
        if r.outcome is not Outcome.PASS
    ]
    assert outcomes == [("PANTHER_MEMBERSHIP", Outcome.FAIL)]


@pytest.mark.parametrize(
    ("sf_id", "kind"),
    [
        # a family id in a slot that requires a subfamily
        ("PANTHER:PTHR00003", "PANTHER_FAMILY_SCOPE"),
        # a subfamily of a different family
        ("PANTHER:PTHR00002:SF4", "PANTHER_FAMILY_SCOPE"),
    ],
)
def test_transition_does_not_defer_release_independent_scope_errors(sf_id, kind):
    """An id gone in the current release still fails a scope rule it breaks in every release."""
    from ai_gene_review.etl.panther_families import PreviousRelease
    from ai_gene_review.validation.family_residue_validator import check_panther_ids
    # current release: the review's family exists, the id in the subfamily slot is gone
    labels = {"PANTHER:PTHR00001": "SOME FAMILY", "PANTHER:PTHR00001:SF1": "A SUBFAMILY"}
    previous = PreviousRelease("19.0", {sf_id: "OLD NAME"}, {})
    review = {"family_id": "PANTHER:PTHR00001", "family_name": "SOME FAMILY",
              "subfamilies": [{"subfamily_id": sf_id, "label": "OLD NAME"}]}
    outcomes = [(r.kind, r.outcome) for r in check_panther_ids(review, labels, {}, previous=previous)
                if r.site_id == "subfamilies[].subfamily_id"]
    assert outcomes == [(kind, Outcome.FAIL)]


def test_load_previous_release_is_offline_and_off_when_not_cached(tmp_path, capsys):
    from ai_gene_review.etl.panther_families import load_previous_release
    assert load_previous_release(tmp_path, "99.0") is None
    assert "switch allowance is off" in capsys.readouterr().err

    cache = tmp_path / ".cache" / "panther"
    cache.mkdir(parents=True)
    (cache / "PANTHER99.0_HMM_classifications").write_text("PTHR00001:SF7\tOLD SUBFAMILY\n")
    (cache / "PTHR99.0_human").write_text(
        "HUMAN|HGNC=1|UniProtKB=P00002\tP00002\tX\tPTHR00001:SF7\tOLD SUBFAMILY\n")
    previous = load_previous_release(tmp_path, "99.0")  # other organisms absent: not fetched
    assert previous is not None
    err = capsys.readouterr().err
    listed = err.split("classifications for ", 1)[1].split(" are not cached", 1)[0].split(", ")
    assert "mouse" in listed and "human" not in listed
    assert previous.labels == {"PANTHER:PTHR00001:SF7": "OLD SUBFAMILY"}
    assert previous.members == {"P00002": "PTHR00001:SF7"}


@pytest.mark.parametrize(
    "verdict,expected",
    [
        ("TOO_DEEP", "UNRESOLVED"),
        ("WRONG_NODE", "UNRESOLVED"),
        ("NEEDS_PRUNING", "UNRESOLVED"),
        ("LOSS_CONTRADICTED", "UNRESOLVED"),
        ("LOSS_TOO_BROAD", "UNRESOLVED"),
        ("SOUND", None),
        ("LOSS_SUPPORTED", None),
        ("LOSS_STALE", None),
        ("UNRESOLVED", None),
    ],
)
def test_verdicts_that_dispute_a_placement_are_asked_for_the_tree(verdict, expected):
    """Only a verdict that says PAINT's placement is wrong has to show the tree was read."""
    from ai_gene_review.validation.family_residue_validator import check_node_tree_evidence

    review = {
        "family_id": "PANTHER:PTHR11801",
        "node_assessments": [
            {"node_id": "PANTHER:PTN000927860", "asserted_term": {"id": "GO:0007259"}, "assessment": verdict,
             "supported_by": [{"reference_id": "file:interpro/panther/PTHR11801/PTHR11801-paint.tsv", "supporting_text": "x"}]}
        ],
    }
    results = check_node_tree_evidence(review)
    if expected is None:
        assert results == []
        return
    (result,) = results
    assert result.outcome.value == expected
    assert result.kind == "NODE_TREE_EVIDENCE"
    assert "just phylo-family PTHR11801" in result.message
    assert (result.site_id, result.accession) == ("PANTHER:PTN000927860", "GO:0007259")


@pytest.mark.parametrize(
    "reference",
    [
        "file:interpro/panther/PTHR11801/PTHR11801-tree-nodes.yaml",
        "file:interpro/panther/PTHR48073/PTHR48073-tree-check.txt",
        "file:worm/sta-1/sta-1-phylo.yaml",
    ],
)
def test_any_tree_listing_satisfies_the_request(reference):
    from ai_gene_review.validation.family_residue_validator import check_node_tree_evidence

    review = {
        "family_id": "PANTHER:PTHR11801",
        "node_assessments": [
            {"node_id": "PANTHER:PTN000927860", "asserted_term": {"id": "GO:0007259"}, "assessment": "TOO_DEEP",
             "supported_by": [{"reference_id": reference, "supporting_text": "x"}]}
        ],
    }
    (result,) = check_node_tree_evidence(review)
    assert result.outcome.value == "PASS"


# --- a control has to be checking the same site ----------------------------
#
# A control declares a position in its own numbering, and until now nothing
# confirmed that position was the site at all. 49 of the 215 controls on
# REQUIRED sites in this repo do not align to the site they control, and 13 of
# those simply repeat one of the anchor's own position numbers -- all five
# controls of PTHR24173#fem1_cdegron_pocket_aspartates are "residue 126".

#: A 60-residue anchor whose position 30 is its only cysteine, plus relatives.
CORR_ANCHOR = "MKALIVTGGSDWQYFNPREKMLNDEFGHIC" "KLMNPQRSTVWYMKALIVTGSDWQYFNPRE"
#: Eight, so a control citing the anchor's own number is out by more than a short
#: gap explains. The real cases are out by 38 to 95 residues.
OFFSET = 8
CORR_CACHE = StubCache({
    "ANCH01": CORR_ANCHOR,
    # Same protein with OFFSET extra N-terminal residues: the site sits at 38.
    "POS001": "W" * OFFSET + CORR_ANCHOR,
    # The cysteine replaced by serine, in register: a sound negative control.
    "NEG001": CORR_ANCHOR[:29] + "S" + CORR_ANCHOR[30:],
    # Likewise shifted, but the control cites the anchor's own number, not 38.
    "COPIED": "W" * OFFSET + CORR_ANCHOR[:29] + "S" + CORR_ANCHOR[30:],
    # Only the anchor's C-terminal third, so the site's position 30 is outside
    # anything an alignment can place.
    "UNREL1": CORR_ANCHOR[39:],
})


def _corr_review(pos_ctl, neg_ctl):
    return {
        "family_id": "PANTHER:PTHR00001",
        "residue_sites": [{
            "site_id": "s",
            "anchor": {"id": "UniProtKB:ANCH01"},
            "site_source": "UNIPROT_FEATURE",
            "residues": [{"position": 30, "expected": ["C"]}],
            "required_for": [{"term": {"id": "GO:1"}, "strength": "REQUIRED",
                              "rationale": "t"}],
            "positive_controls": pos_ctl,
            "negative_controls": neg_ctl,
        }],
    }


def _corr(pos_ctl, neg_ctl):
    return check_control_correspondence(_corr_review(pos_ctl, neg_ctl), CORR_CACHE)


POSITIVE = {"id": "UniProtKB:POS001", "control_position": 30 + OFFSET,
            "control_residue": "C"}
NEGATIVE = {"id": "UniProtKB:NEG001", "control_position": 30, "control_residue": "S"}


def test_controls_that_align_to_the_site_pass():
    results = _corr([POSITIVE], [NEGATIVE])
    assert [r.outcome for r in results] == [Outcome.PASS, Outcome.PASS]
    assert "anchor position 30" in results[0].message


def test_a_control_citing_the_anchors_own_position_number_is_caught():
    """The fem1 error: every control is "residue 126" because the anchor is."""
    copied = {"id": "UniProtKB:COPIED", "control_position": 30, "control_residue": "S"}
    results = _corr([POSITIVE], [copied])
    failed = [r for r in results if r.outcome is Outcome.FAIL]
    assert len(failed) == 1
    assert f"aligns to position {30 + OFFSET}, not the declared 30" in failed[0].message


def test_a_control_the_alignment_cannot_place_is_unresolved():
    """An unalignable region is a real situation, not a curation error."""
    unplaced = {"id": "UniProtKB:UNREL1", "control_position": 3, "control_residue": "M"}
    results = _corr([POSITIVE], [unplaced])
    unresolved = [r for r in results if r.outcome is Outcome.UNRESOLVED]
    assert len(unresolved) == 1
    assert "does not place" in unresolved[0].message


def test_controls_without_a_declared_position_are_left_to_the_residue_check():
    """check_controls already reports those as unchecked; no duplicate line here."""
    assert _corr([{"id": "UniProtKB:POS001"}], [NEGATIVE]) == [
        r for r in _corr([{"id": "UniProtKB:POS001"}], [NEGATIVE])
        if r.accession != "UniProtKB:POS001"
    ]


def test_the_anchor_is_not_compared_with_itself():
    """A control that is the anchor is tautological and check_controls says so."""
    anchor_ctl = {"id": "UniProtKB:ANCH01", "control_position": 30,
                  "control_residue": "C"}
    assert not [r for r in _corr([anchor_ctl], [NEGATIVE])
                if r.accession == "UniProtKB:ANCH01"]


# --- the baseline of controls that already fail ----------------------------


def _copied_control_review():
    copied = {"id": "UniProtKB:COPIED", "control_position": 30, "control_residue": "S"}
    return _corr_review([POSITIVE], [copied])


def test_a_baselined_control_is_reported_but_does_not_fail(tmp_path):
    from ai_gene_review.validation.family_residue_validator import (
        apply_control_baseline,
        check_control_correspondence,
        load_control_baseline,
        write_control_baseline,
    )

    raw = check_control_correspondence(_copied_control_review(), CORR_CACHE)
    assert [r.outcome for r in raw].count(Outcome.FAIL) == 1

    path = tmp_path / "baseline.yaml"
    write_control_baseline(
        {"PANTHER:PTHR00001#s": {"UniProtKB:COPIED:30"}}, path
    )
    baselined = apply_control_baseline(raw, load_control_baseline(path))
    assert [r.outcome for r in baselined].count(Outcome.FAIL) == 0
    downgraded = next(r for r in baselined if r.accession == "UniProtKB:COPIED")
    assert downgraded.outcome is Outcome.UNRESOLVED
    # The reason is kept, so a listed control is still legible as a problem.
    assert "not the declared 30" in downgraded.message
    assert "known pre-existing control" in downgraded.message


def test_the_baseline_does_not_excuse_a_different_control(tmp_path):
    """Listing one control must not silence the next one written beside it."""
    from ai_gene_review.validation.family_residue_validator import (
        apply_control_baseline,
        check_control_correspondence,
        load_control_baseline,
        write_control_baseline,
    )

    path = tmp_path / "baseline.yaml"
    write_control_baseline({"PANTHER:PTHR00001#s": {"UniProtKB:OTHER:30"}}, path)
    results = apply_control_baseline(
        check_control_correspondence(_copied_control_review(), CORR_CACHE),
        load_control_baseline(path),
    )
    assert [r.outcome for r in results].count(Outcome.FAIL) == 1


def test_the_baseline_round_trips(tmp_path):
    from ai_gene_review.validation.family_residue_validator import (
        load_control_baseline,
        write_control_baseline,
    )

    path = tmp_path / "baseline.yaml"
    entries = {"PANTHER:PTHR1#a": {"UniProtKB:P1:5", "UniProtKB:P2:9"},
               "PANTHER:PTHR2#b": set()}
    write_control_baseline(entries, path)
    # A site whose controls all pass is dropped rather than written empty.
    assert load_control_baseline(path) == {
        "PANTHER:PTHR1#a": {"UniProtKB:P1:5", "UniProtKB:P2:9"}
    }


@pytest.mark.integration
def test_the_committed_baseline_lists_only_controls_that_still_fail():
    """A shrink-only file: every entry must still be a real failure."""
    from ai_gene_review.validation.family_residue_validator import (
        CONTROL_BASELINE_PATH,
        SequenceCache,
        check_control_correspondence,
        control_baseline_key,
        load_control_baseline,
    )

    baseline = load_control_baseline()
    if not baseline:
        pytest.skip(f"{CONTROL_BASELINE_PATH} is empty")
    cache = SequenceCache(Path(".cache/uniprot_seq"))
    failing: set[tuple[str, str]] = set()
    for site in baseline:
        family = site.split("#")[0].split(":")[-1]
        review = yaml.safe_load(
            Path(f"interpro/panther/{family}/{family}-review.yaml").read_text()
        )
        failing |= {
            control_baseline_key(r)
            for r in check_control_correspondence(review, cache)
            if r.outcome is Outcome.FAIL
        }
    stale = {
        (site, control)
        for site, controls in baseline.items()
        for control in controls
    } - failing
    assert not stale, (
        f"{sorted(stale)} now place correctly; run "
        "`just residue-control-baseline --prune-control-baseline`"
    )


# --- a control can report every position, or say the region is gone ---------
#
# A control used to declare one position, whatever the site's size: 542 controls
# at multi-position sites declare one, and 18 declare none at all. One position
# is enough for a negative control (losing any required residue loses a
# conjunctive site) but not for a positive one, which asserts the whole site.
# Declaring one position also cannot say *which* site position it is, so the
# residue could only be checked against the site's pooled expected residues --
# sound for a site that expects the same residue everywhere, and 134 of the 178
# multi-position sites do not.

#: The anchor's position 28 is its only histidine and 30 its only cysteine, so a
#: site over the two expects different residues at each.
SITE_H, SITE_C = 28, 30
assert CORR_ANCHOR[SITE_H - 1] == "H" and CORR_ANCHOR.count("H") == 1
assert CORR_ANCHOR[SITE_C - 1] == "C" and CORR_ANCHOR.count("C") == 1

PAIR_CACHE = StubCache({
    "ANCH01": CORR_ANCHOR,
    # The site intact, shifted by OFFSET: His at 36, Cys at 38.
    "BOTH01": "W" * OFFSET + CORR_ANCHOR,
    # Cys lost, His kept: a sound negative control for a conjunctive site.
    "LOSTC1": CORR_ANCHOR[:SITE_C - 1] + "S" + CORR_ANCHOR[SITE_C:],
    # His where the cysteine belongs: accepted by the site's pooled residues
    # {C, H}, but not by position 30's own {C}.
    "POOLED": CORR_ANCHOR[:SITE_C - 1] + "H" + CORR_ANCHOR[SITE_C:],
    # Both site residues replaced, the region otherwise intact.
    "NEITHR": (CORR_ANCHOR[:SITE_H - 1] + "A" + CORR_ANCHOR[SITE_H:SITE_C - 1]
               + "S" + CORR_ANCHOR[SITE_C:]),
    # Only the anchor's C-terminal third: the site's region is not in it.
    "NOREGN": CORR_ANCHOR[39:],
})


def _pair_review(pos_ctl, neg_ctl, strength="REQUIRED"):
    """A site over two positions that expect different residues."""
    return {
        "family_id": "PANTHER:PTHR00001",
        "residue_sites": [{
            "site_id": "hc",
            "anchor": {"id": "UniProtKB:ANCH01"},
            "site_source": "UNIPROT_FEATURE",
            "residues": [
                {"position": SITE_H, "expected": ["H"], "role": "metal ligand"},
                {"position": SITE_C, "expected": ["C"], "role": "nucleophile"},
            ],
            "required_for": [{"term": {"id": "GO:1"}, "strength": strength,
                              "rationale": "t"}],
            "positive_controls": pos_ctl,
            "negative_controls": neg_ctl,
        }],
    }


def _entry(anchor_position, position, residue):
    return {"anchor_position": anchor_position, "position": position,
            "control_residue": residue}


#: The same controls in the shorthand, for the tests that compare the two forms.
BOTH_SHORT = {"id": "UniProtKB:BOTH01", "control_position": SITE_C + OFFSET,
              "control_residue": "C"}
LOSTC_SHORT = {"id": "UniProtKB:LOSTC1", "control_position": SITE_C,
               "control_residue": "S"}
BOTH_FULL = {"id": "UniProtKB:BOTH01", "site_residues": [
    _entry(SITE_H, SITE_H + OFFSET, "H"), _entry(SITE_C, SITE_C + OFFSET, "C")]}


#: What check_controls says about what each control carries at the site, as
#: opposed to the structural checks (presence, disjointness, independence).
CLAIM_KINDS = {"CONTROL_RESIDUE", "CONTROL_SITE_RESIDUES", "CONTROL_CLAIM"}


def _residues(review, cache=PAIR_CACHE):
    return [r for r in check_controls(review, cache) if r.kind in CLAIM_KINDS]


def test_a_control_can_report_every_position_of_the_site():
    results = _residues(_pair_review([BOTH_FULL], [LOSTC_SHORT]))
    full = next(r for r in results if r.accession == "UniProtKB:BOTH01")
    assert full.outcome is Outcome.PASS
    assert "all 2 of the site's positions" in full.message


def test_a_positive_control_missing_one_reported_position_fails():
    """A conjunctive site is not had in part."""
    partial = {"id": "UniProtKB:POOLED", "site_residues": [
        _entry(SITE_H, SITE_H, "H"), _entry(SITE_C, SITE_C, "H")]}
    results = _residues(_pair_review([partial], [LOSTC_SHORT]))
    failed = [r for r in results if r.outcome is Outcome.FAIL]
    assert len(failed) == 1
    assert f"position {SITE_C}" in failed[0].message and "does not have the site" in failed[0].message


def test_the_pooled_expected_set_cannot_hide_a_wrong_residue():
    """POOLED carries His where the site wants Cys: in the pooled set, not its own.

    The shorthand cannot say which position it means, so it can only be judged
    against the pooled set and passes; naming the anchor position fails it.
    """
    shorthand = {"id": "UniProtKB:POOLED", "control_position": SITE_C,
                 "control_residue": "H"}
    lenient = _residues(_pair_review([shorthand], [LOSTC_SHORT]))
    assert [r.outcome for r in lenient if r.accession == "UniProtKB:POOLED"] == [Outcome.PASS]

    named = {"id": "UniProtKB:POOLED", "site_residues": [_entry(SITE_C, SITE_C, "H")]}
    strict = _residues(_pair_review([named], [LOSTC_SHORT]))
    assert [r.outcome for r in strict if r.accession == "UniProtKB:POOLED"] == [Outcome.FAIL]


def test_a_negative_control_needs_only_one_lost_position():
    full = {"id": "UniProtKB:LOSTC1", "site_residues": [
        _entry(SITE_H, SITE_H, "H"), _entry(SITE_C, SITE_C, "S")]}
    results = _residues(_pair_review([BOTH_FULL], [full]))
    check = next(r for r in results if r.accession == "UniProtKB:LOSTC1")
    assert check.outcome is Outcome.PASS
    assert f"does not accept at position {SITE_C}" in check.message


def test_a_negative_control_carrying_every_position_fails():
    has_it = {"id": "UniProtKB:BOTH01", "site_residues": [
        _entry(SITE_H, SITE_H + OFFSET, "H"), _entry(SITE_C, SITE_C + OFFSET, "C")]}
    results = _residues(_pair_review([BOTH_FULL], [has_it]))
    assert any(r.outcome is Outcome.FAIL and "carries the site at every" in r.message
               for r in results)


def test_an_entry_naming_a_position_the_site_does_not_declare_fails():
    stray = {"id": "UniProtKB:BOTH01", "site_residues": [_entry(29, 37, "I")]}
    results = _residues(_pair_review([stray], [LOSTC_SHORT]))
    assert any(r.outcome is Outcome.FAIL and "is not one of the site's positions"
               in r.message for r in results)


def test_an_entry_whose_residue_is_not_there_fails():
    wrong = {"id": "UniProtKB:BOTH01", "site_residues": [
        _entry(SITE_C, SITE_C + OFFSET, "W")]}
    results = _residues(_pair_review([wrong], [LOSTC_SHORT]))
    assert any(r.outcome is Outcome.FAIL and "the sequence has C" in r.message
               for r in results)


# --- site_absent -----------------------------------------------------------


def _coverage(review, cache=PAIR_CACHE):
    return check_control_coverage(review, cache)


def test_a_negative_control_may_say_the_region_is_absent():
    """126 controls in the corpus control a site no alignment can place in them."""
    gone = {"id": "UniProtKB:NOREGN", "site_absent": True}
    results = _coverage(_pair_review([BOTH_FULL], [gone]))
    check = next(r for r in results if r.accession == "UniProtKB:NOREGN")
    assert check.outcome is Outcome.PASS
    assert "places none of the site's positions" in check.message


def test_an_absent_region_claim_is_contradicted_by_an_intact_site():
    gone = {"id": "UniProtKB:BOTH01", "site_absent": True}
    results = _coverage(_pair_review([BOTH_FULL], [gone]))
    check = next(r for r in results if r.accession == "UniProtKB:BOTH01"
                 and r.kind == "CONTROL_SITE_ABSENT")
    assert check.outcome is Outcome.FAIL
    assert "carries" in check.message


def test_a_region_that_is_present_with_other_residues_is_not_absent():
    """The control does lack the site, but not for the reason it states."""
    gone = {"id": "UniProtKB:NEITHR", "site_absent": True}
    results = _coverage(_pair_review([BOTH_FULL], [gone]))
    check = next(r for r in results if r.accession == "UniProtKB:NEITHR")
    assert check.outcome is Outcome.UNRESOLVED
    assert "the region is there" in check.message


def test_a_positive_control_cannot_claim_the_region_is_absent():
    odd = {"id": "UniProtKB:NOREGN", "site_absent": True}
    results = _residues(_pair_review([BOTH_FULL, odd], [LOSTC_SHORT]))
    assert any(r.outcome is Outcome.FAIL and "a positive control" in r.message
               for r in results)


def test_an_absent_region_claim_with_a_declared_position_fails():
    both_ways = {"id": "UniProtKB:NOREGN", "site_absent": True,
                 "control_position": 3, "control_residue": "M"}
    results = _residues(_pair_review([BOTH_FULL], [both_ways]))
    assert any(r.outcome is Outcome.FAIL and "both" in r.message for r in results)


# --- the positions a control does not declare ------------------------------


def test_the_other_positions_of_a_site_are_read_off_the_alignment():
    """BOTH01 declares the cysteine; the histidine is read and agrees."""
    results = _coverage(_pair_review([BOTH_SHORT], [LOSTC_SHORT]))
    check = next(r for r in results if r.accession == "UniProtKB:BOTH01")
    assert check.outcome is Outcome.PASS
    assert f"H{SITE_H + OFFSET}" in check.message


def test_a_derived_reading_that_disagrees_is_never_a_failure():
    """One alignment is not enough to condemn a curated control."""
    partial = {"id": "UniProtKB:POOLED", "control_position": SITE_H,
               "control_residue": "H"}
    results = _coverage(_pair_review([partial], [LOSTC_SHORT]))
    check = next(r for r in results if r.accession == "UniProtKB:POOLED")
    assert check.outcome is Outcome.UNRESOLVED
    assert "declare it in site_residues" in check.message


def test_negative_controls_get_no_coverage_line():
    """Losing one required residue loses the site, so the rest need not be read."""
    results = _coverage(_pair_review([BOTH_SHORT], [LOSTC_SHORT]))
    assert not [r for r in results if r.accession == "UniProtKB:LOSTC1"]


def test_a_single_position_site_gets_no_coverage_line():
    """The declared position is the whole site, and check_controls has it."""
    assert not [r for r in _coverage(_corr_review([POSITIVE], [NEGATIVE]), CORR_CACHE)
                if r.kind == "CONTROL_SITE_COVERAGE"]


# --- review follow-up: the declared positions of site_residues are the site ---
#
# site_residues is the form CLAUDE.md and the schema tell curators to prefer, and
# it states the pairing outright (anchor_position and position), so it is the
# easiest form to check -- but check_control_correspondence only looked at
# control_position, and check_control_coverage only reads the positions a control
# does NOT declare. A control that moved to the preferred slot therefore left the
# check behind, exactly where the fem1 "residue 126" error lives.

#: BOTH01 with the anchor's own site numbers planted as decoys: position 28 is His
#: and 30 is Cys, while the real correspondence is 36 and 38.
_DECOY = list(PAIR_CACHE.get("BOTH01"))
_DECOY[SITE_H - 1], _DECOY[SITE_C - 1] = "H", "C"
PAIR_CACHE.seqs["DECOY1"] = "".join(_DECOY)
assert PAIR_CACHE.get("DECOY1")[SITE_H + OFFSET - 1] == "H"      # the real site
assert PAIR_CACHE.get("DECOY1")[SITE_H - 1] == "H"               # the decoy

#: A positive control other than BOTH01, for the tests whose negative control is
#: BOTH01: one protein cannot be both without tripping the disjointness check.
DECOY_FULL = {"id": "UniProtKB:DECOY1", "site_residues": [
    _entry(SITE_H, SITE_H + OFFSET, "H"), _entry(SITE_C, SITE_C + OFFSET, "C")]}


def _correspondence(review, cache=PAIR_CACHE):
    return [r for r in check_control_correspondence(review, cache)
            if r.kind == "CONTROL_CORRESPONDENCE"]


def test_site_residues_entries_are_correspondence_checked():
    """A positive control whose entries copy the anchor's own numbering."""
    copied = {"id": "UniProtKB:DECOY1", "site_residues": [
        _entry(SITE_H, SITE_H, "H"), _entry(SITE_C, SITE_C, "C")]}
    # Every residue it states is really there, so the residue check passes it.
    assert all(r.outcome is Outcome.PASS
               for r in _residues(_pair_review([copied], [LOSTC_SHORT]))
               if r.accession == "UniProtKB:DECOY1")
    failed = [r for r in _correspondence(_pair_review([copied], [LOSTC_SHORT]))
              if r.outcome is Outcome.FAIL]
    assert len(failed) == 2, [str(r) for r in failed]
    assert f"anchor position {SITE_H} aligns to position {SITE_H + OFFSET}" in failed[0].message


def test_a_negative_control_in_the_new_slot_is_checked_too():
    """The weaker case: a wrong position supplies a non-accepted residue for free."""
    copied = {"id": "UniProtKB:BOTH01", "site_residues": [
        _entry(SITE_H, SITE_H, "K")]}       # BOTH01 position 28 is K, not H
    review = _pair_review([DECOY_FULL], [copied])
    kept = [r for r in _residues(review) if r.accession == "UniProtKB:BOTH01"]
    assert [r.outcome for r in kept] == [Outcome.PASS]   # "lacks the site" -- by luck
    failed = [r for r in _correspondence(review) if r.outcome is Outcome.FAIL]
    assert len(failed) == 1 and failed[0].accession == "UniProtKB:BOTH01"
    assert "another part of the protein" in failed[0].message


def test_correctly_declared_site_residues_pass_the_correspondence_check():
    results = _correspondence(_pair_review([BOTH_FULL], [LOSTC_SHORT]))
    declared = [r for r in results if r.accession == "UniProtKB:BOTH01"]
    assert [r.outcome for r in declared] == [Outcome.PASS, Outcome.PASS]
    assert f"position {SITE_H + OFFSET} is where anchor position {SITE_H} aligns" in declared[0].message


def test_the_baseline_also_covers_a_site_residues_entry(tmp_path):
    """One governance file for the same failure, however the control is written."""
    from ai_gene_review.validation.family_residue_validator import (
        apply_control_baseline,
        load_control_baseline,
        write_control_baseline,
    )

    copied = {"id": "UniProtKB:DECOY1", "site_residues": [_entry(SITE_H, SITE_H, "H")]}
    raw = [r for r in _correspondence(_pair_review([copied], [LOSTC_SHORT]))
           if r.accession == "UniProtKB:DECOY1"]
    assert [r.outcome for r in raw] == [Outcome.FAIL]
    path = tmp_path / "baseline.yaml"
    write_control_baseline(
        {"PANTHER:PTHR00001#hc": {f"UniProtKB:DECOY1:{SITE_H}"}}, path
    )
    assert not [r for r in apply_control_baseline(raw, load_control_baseline(path))
                if r.outcome is Outcome.FAIL]


# --- review follow-up: smaller reporting fixes -------------------------------


def test_the_baseline_is_found_from_any_working_directory(tmp_path, monkeypatch):
    """A shrink-only governance file must not depend on the caller's cwd.

    From elsewhere, a cwd-relative path reads as empty -- so the listed controls
    become hard failures -- and --prune-control-baseline would write a new file
    beside the caller instead of shrinking the real one.
    """
    from ai_gene_review.validation.family_residue_validator import (
        CONTROL_BASELINE_PATH,
        load_control_baseline,
    )

    assert CONTROL_BASELINE_PATH.is_absolute()
    load_control_baseline.cache_clear()
    monkeypatch.chdir(tmp_path)
    assert load_control_baseline() == load_control_baseline(CONTROL_BASELINE_PATH)
    load_control_baseline.cache_clear()


def test_a_positive_control_claiming_an_absent_region_is_reported_once():
    """The incoherent claim fails; it must not also collect a PASS for the region."""
    odd = {"id": "UniProtKB:NOREGN", "site_absent": True}
    review = _pair_review([BOTH_FULL, odd], [LOSTC_SHORT])
    claims = [r for r in _residues(review) if r.accession == "UniProtKB:NOREGN"]
    assert [r.outcome for r in claims] == [Outcome.FAIL]
    assert not [r for r in _coverage(review) if r.accession == "UniProtKB:NOREGN"]


def test_an_inactive_anchor_is_not_blamed_on_the_control():
    """The anchor and the control are different proteins; say which one is gone."""
    review = _pair_review(
        [{"id": "UniProtKB:BOTH01", "control_position": SITE_C + OFFSET,
          "control_residue": "C"}], [LOSTC_SHORT],
    )
    review["residue_sites"][0]["anchor"] = {"id": "UniProtKB:C0H4F3"}
    cache = _InactiveStub(dict(PAIR_CACHE.seqs))
    for results in (check_control_correspondence(review, cache),
                    check_control_coverage(review, cache)):
        for r in results:
            assert "anchor" in r.message and "this control" not in r.message, str(r)


def test_a_stray_anchor_position_is_reported_once_by_the_residue_check():
    """An entry naming a position the site does not define is one error, not two.

    The residue check owns it; correspondence has no site position to place it
    against, and placing it anyway could even PASS on an unrelated position.
    """
    stray = {"id": "UniProtKB:BOTH01",
             "site_residues": [_entry(SITE_H + 1, SITE_H + OFFSET, "H")]}
    review = _pair_review([stray], [LOSTC_SHORT])
    claimed = [r for r in _residues(review) if r.accession == "UniProtKB:BOTH01"]
    assert [r.outcome for r in claimed] == [Outcome.FAIL]
    assert "not one of the site's positions" in claimed[0].message
    assert [r for r in _correspondence(review)
            if r.accession == "UniProtKB:BOTH01"] == []


def test_one_stray_entry_does_not_suppress_its_control_s_valid_entries():
    """The stray arm drops the entry, not the control.

    The all-stray case above would also pass a guard that returned early on any
    stray entry, so this pins the half that tells the two apart: the valid entry
    is still placed, and only it.
    """
    mixed = {"id": "UniProtKB:BOTH01", "site_residues": [
        _entry(SITE_H + 1, SITE_H + OFFSET, "H"),   # names no site position
        _entry(SITE_C, SITE_C + OFFSET, "C"),       # sound
    ]}
    review = _pair_review([mixed], [LOSTC_SHORT])
    placed = [r for r in _correspondence(review)
              if r.accession == "UniProtKB:BOTH01"]
    assert [(r.position, r.outcome) for r in placed] == [
        (SITE_C + OFFSET, Outcome.PASS)
    ]


@pytest.mark.parametrize("entry,placeable", [
    ({"anchor_position": SITE_H, "control_residue": "H"}, False),       # no position
    ({"anchor_position": SITE_H, "position": SITE_H + OFFSET}, True),   # no residue
])
def test_an_incomplete_site_residues_entry_fails_its_review_without_aborting(
    entry, placeable
):
    """A malformed entry must not raise: one bad review would end the whole run.

    The schema requires all three keys, so this is a review that is already
    invalid -- but the validator still has to report it and carry on.

    Which checks speak depends on what is missing, and the split is the point: an
    entry with no position of its own cannot be placed at all, while one that
    states its position and omits only the residue is a sound correspondence
    question whose answer the residue check is separately missing.
    """
    review = _pair_review([{"id": "UniProtKB:BOTH01", "site_residues": [entry]}],
                          [LOSTC_SHORT])
    claimed = [r for r in _residues(review) if r.accession == "UniProtKB:BOTH01"]
    assert [r.outcome for r in claimed] == [Outcome.FAIL]
    assert "without both a position and a control_residue" in claimed[0].message
    placed = [r for r in _correspondence(review)
              if r.accession == "UniProtKB:BOTH01"]
    assert bool(placed) is placeable
    if placeable:
        assert placed[0].outcome is Outcome.PASS


def test_an_absent_region_claim_with_a_declared_position_is_reported_once():
    """check_controls owns the incoherent claim; correspondence stays quiet."""
    incoherent = {"id": "UniProtKB:LOSTC1", "control_position": SITE_C,
                  "control_residue": "S", "site_absent": True}
    review = _pair_review([BOTH_FULL], [incoherent])
    claimed = [r for r in check_controls(review, PAIR_CACHE)
               if r.accession == "UniProtKB:LOSTC1" and r.outcome is not Outcome.PASS]
    assert len(claimed) == 1, [str(r) for r in claimed]
    assert [r for r in _correspondence(review)
            if r.accession == "UniProtKB:LOSTC1"] == []


def test_pruning_the_baseline_preserves_the_file_as_committed(tmp_path):
    """The documented prune command must not quietly rewrite the file's own prose.

    ``write_control_baseline`` builds the file from scratch, header included, so a
    line hand-added to the committed copy is deleted the next time anyone runs
    ``just residue-control-baseline --prune-control-baseline`` -- the command the
    file itself points at, three lines below its explanation. Comparing entries
    cannot see that; only comparing bytes can. The header carries the distinction
    between "these disagreements exist" and "these were judged credible", which is
    the whole point of the list, so losing it is not a cosmetic loss.
    """
    from ai_gene_review.validation.family_residue_validator import (
        CONTROL_BASELINE_PATH,
        load_control_baseline,
        write_control_baseline,
    )

    written = tmp_path / "written.yaml"
    write_control_baseline(load_control_baseline(), written)
    assert written.read_text() == CONTROL_BASELINE_PATH.read_text()
