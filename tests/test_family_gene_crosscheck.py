"""Tests for family/gene cross-checking.

The value of this validator is that it *fires* when a family review and a gene review
disagree, so most tests construct a disagreement and assert a CONFLICT. A small synthetic
corpus is built on disk rather than pointing at `genes/`, so the tests are fast and do not
change meaning when the real corpus does.
"""

from pathlib import Path
from typing import Any

import pytest
import yaml

from ai_gene_review.validation.family_gene_crosscheck import (
    GeneRef,
    Verdict,
    check_family_gene_disagreement,
    check_member_exceptions,
    check_pruning_conflicts,
    check_scope_violations,
    crosscheck_family_review,
    gene_actions_for_term,
    index_genes_by_family,
)
from tests.frozen_repo import FROZEN_REPO

FAMILY = "PANTHER:PTHR11022"
CATALYTIC_SF = "PANTHER:PTHR11022:SF77"
RECEPTOR_SF = "PANTHER:PTHR11022:SF41"
TERM = "GO:0008745"


def _family_review(*, scope="SUBFAMILY_ONLY", allowed=(CATALYTIC_SF,), node_affects=(),
                   node_verdict="NEEDS_PRUNING"):
    review = {
        "family_id": FAMILY,
        "term_assessments": [
            {
                "assessed_term": {"id": TERM, "label": "amidase"},
                "scope": scope,
                "scope_reason": "test",
                "applicable_subfamilies": [{"id": sf, "label": "x"} for sf in allowed],
            }
        ],
    }
    if node_affects:
        review["node_assessments"] = [
            {
                "node_id": "PANTHER:PTN002475783",
                "asserted_term": {"id": TERM, "label": "amidase"},
                "assessment": node_verdict,
                "assessment_reason": "test",
                "affected_subfamilies": [
                    {"id": sf, "label": "x"} for sf in node_affects
                ],
            }
        ]
    return review


def _write_gene(tmp_path: Path, symbol: str, sf: str | None, action: str,
                *, term=TERM, negated=False) -> GeneRef:
    """Write a minimal gene review + UniProt record into a synthetic corpus."""
    d = tmp_path / "genes" / "ANOGA" / symbol
    d.mkdir(parents=True, exist_ok=True)
    lines = [f"AC   {symbol}ACC;", "DR   PANTHER; PTHR11022; PEPTIDOGLYCAN RECOGNITION PROTEIN; 1."]
    if sf:
        lines.append(f"DR   PANTHER; {sf.split(':', 1)[1]}; SUBFAM; 1.")
    (d / f"{symbol}-uniprot.txt").write_text("\n".join(lines) + "\n")
    ann: dict[str, Any] = {"term": {"id": term, "label": "x"},
                           "evidence_type": "IBA",
                           "review": {"action": action}}
    if negated:
        ann["negated"] = True
    (d / f"{symbol}-ai-review.yaml").write_text(
        yaml.safe_dump({"id": f"{symbol}ACC", "existing_annotations": [ann]})
    )
    return GeneRef(f"{symbol}ACC", symbol, FAMILY, sf, d / f"{symbol}-ai-review.yaml")


@pytest.mark.parametrize(
    "sf,action,expected",
    [
        # gene outside the allowed subfamilies that keeps the term -> conflict
        (RECEPTOR_SF, "ACCEPT", Verdict.CONFLICT),
        (RECEPTOR_SF, "KEEP_AS_NON_CORE", Verdict.CONFLICT),
        # TOO_GENERAL holds the claim true (only uninformative), so it still conflicts
        (RECEPTOR_SF, "TOO_GENERAL", Verdict.CONFLICT),
        # gene outside the allowed subfamilies that already flags it -> consistent
        (RECEPTOR_SF, "REMOVE", Verdict.OK),
        (RECEPTOR_SF, "MARK_AS_OVER_ANNOTATED", Verdict.OK),
    ],
)
def test_scope_violation_verdicts(tmp_path, sf, action, expected):
    gene = _write_gene(tmp_path, "PGRPLC", sf, action)
    (result,) = check_scope_violations(_family_review(), {FAMILY: [gene]})
    assert result.verdict is expected


def test_gene_inside_allowed_subfamily_is_not_reported(tmp_path):
    """A catalytic member keeping the amidase term is correct and must stay silent."""
    gene = _write_gene(tmp_path, "PGRPLB", CATALYTIC_SF, "ACCEPT")
    assert check_scope_violations(_family_review(), {FAMILY: [gene]}) == []


def test_not_applicable_scope_flags_every_member(tmp_path):
    """NOT_APPLICABLE means no member may retain the term, whatever its subfamily."""
    gene = _write_gene(tmp_path, "PGRPLB", CATALYTIC_SF, "ACCEPT")
    (result,) = check_scope_violations(
        _family_review(scope="NOT_APPLICABLE", allowed=()), {FAMILY: [gene]}
    )
    assert result.verdict is Verdict.CONFLICT
    assert "no member of this family may retain it" in result.message


def test_negated_annotation_is_agreement_not_conflict(tmp_path):
    """A curated NOT row asserts the gene lacks the function -- that agrees with the family."""
    gene = _write_gene(tmp_path, "PGRPLC", RECEPTOR_SF, "ACCEPT", negated=True)
    assert check_scope_violations(_family_review(), {FAMILY: [gene]}) == []


def test_gene_without_the_term_is_not_reported(tmp_path):
    gene = _write_gene(tmp_path, "PGRPLC", RECEPTOR_SF, "ACCEPT", term="GO:0042834")
    assert check_scope_violations(_family_review(), {FAMILY: [gene]}) == []


def test_pruning_conflict_fires_for_affected_subfamily(tmp_path):
    gene = _write_gene(tmp_path, "PGRPLC", RECEPTOR_SF, "ACCEPT")
    results = check_pruning_conflicts(
        _family_review(node_affects=(RECEPTOR_SF,)), {FAMILY: [gene]}
    )
    assert [r.verdict for r in results] == [Verdict.CONFLICT]
    assert "needs pruning" in results[0].message


@pytest.mark.parametrize(
    "verdict,fires",
    [
        ("LOSS_SUPPORTED", True),  # a correct IRD/IKR: the clade should not keep the term
        ("TERM_SUPERSEDED", True),  # the stale term is false for the clade: drop it
        ("LOSS_CONTRADICTED", False),  # the loss is wrong: keeping the term is right
        ("LOSS_TOO_BROAD", False),
    ],
)
def test_pruning_conflict_for_verdicts(tmp_path, verdict, fires):
    """A supported loss or a superseded term tells genes below it to drop the term."""
    gene = _write_gene(tmp_path, "PGRPLC", RECEPTOR_SF, "ACCEPT")
    results = check_pruning_conflicts(
        _family_review(node_affects=(RECEPTOR_SF,), node_verdict=verdict), {FAMILY: [gene]}
    )
    assert bool(results) is fires


def test_pruning_ignores_unaffected_subfamily(tmp_path):
    gene = _write_gene(tmp_path, "PGRPLB", CATALYTIC_SF, "ACCEPT")
    assert check_pruning_conflicts(
        _family_review(node_affects=(RECEPTOR_SF,)), {FAMILY: [gene]}
    ) == []


def test_converse_disagreement_family_says_safe_gene_removes(tmp_path):
    """The other direction: family covers this gene, gene removes the term anyway."""
    gene = _write_gene(tmp_path, "PGRPLB", CATALYTIC_SF, "REMOVE")
    (result,) = check_family_gene_disagreement(_family_review(), {FAMILY: [gene]})
    assert result.verdict is Verdict.CONFLICT
    assert "removes it" in result.message


def test_converse_disagreement_over_annotated_is_unresolved_not_conflict(tmp_path):
    """A gene that only marks the term over-annotated is surfaced, but does not fail."""
    gene = _write_gene(tmp_path, "PGRPLB", CATALYTIC_SF, "MARK_AS_OVER_ANNOTATED")
    (result,) = check_family_gene_disagreement(_family_review(), {FAMILY: [gene]})
    assert result.verdict is Verdict.UNRESOLVED
    assert result.gene_action == "MARK_AS_OVER_ANNOTATED"


@pytest.mark.parametrize("kept", ["ACCEPT", "KEEP_AS_NON_CORE", "TOO_GENERAL"])
def test_over_annotated_row_beside_a_retained_row_is_not_disagreement(tmp_path, kept):
    """One row flagged, another row for the same term kept: the gene retains the term.

    This is the qualifier split, e.g. an ``enables`` IEA marked over-annotated for a
    non-catalytic subunit while the ``contributes_to`` ISS row is accepted. The gene
    agrees the term belongs to it, so a family calling the term safe is not disputed.
    """
    gene = _write_gene(tmp_path, "PGRPLB", CATALYTIC_SF, "MARK_AS_OVER_ANNOTATED")
    doc = yaml.safe_load(gene.review_path.read_text())
    doc["existing_annotations"].append(
        {"term": {"id": TERM, "label": "x"}, "evidence_type": "ISS",
         "qualifier": "contributes_to", "review": {"action": kept}}
    )
    gene.review_path.write_text(yaml.safe_dump(doc))
    assert check_family_gene_disagreement(_family_review(), {FAMILY: [gene]}) == []


def test_over_annotated_row_beside_an_identical_retained_row_is_still_reported(tmp_path):
    """Same qualifier and evidence code, opposite verdicts: that is an inconsistency to surface."""
    gene = _write_gene(tmp_path, "PGRPLB", CATALYTIC_SF, "MARK_AS_OVER_ANNOTATED")
    doc = yaml.safe_load(gene.review_path.read_text())
    doc["existing_annotations"].append(
        {"term": {"id": TERM, "label": "x"}, "evidence_type": "IBA",
         "review": {"action": "ACCEPT"}}
    )
    gene.review_path.write_text(yaml.safe_dump(doc))
    (result,) = check_family_gene_disagreement(_family_review(), {FAMILY: [gene]})
    assert result.verdict is Verdict.UNRESOLVED


def test_identical_retained_row_is_not_excused_by_a_third_differing_row(tmp_path):
    """An identical kept row still makes the flag an inconsistency, whatever else is kept."""
    gene = _write_gene(tmp_path, "PGRPLB", CATALYTIC_SF, "MARK_AS_OVER_ANNOTATED")
    doc = yaml.safe_load(gene.review_path.read_text())
    doc["existing_annotations"] += [
        {"term": {"id": TERM, "label": "x"}, "evidence_type": "IBA",
         "review": {"action": "ACCEPT"}},
        {"term": {"id": TERM, "label": "x"}, "evidence_type": "ISS",
         "qualifier": "contributes_to", "review": {"action": "ACCEPT"}},
    ]
    gene.review_path.write_text(yaml.safe_dump(doc))
    (result,) = check_family_gene_disagreement(_family_review(), {FAMILY: [gene]})
    assert result.verdict is Verdict.UNRESOLVED


def test_remove_row_beside_a_retained_row_still_conflicts(tmp_path):
    """A REMOVE asserts the term is wrong, so a retained sibling row does not excuse it."""
    gene = _write_gene(tmp_path, "PGRPLB", CATALYTIC_SF, "REMOVE")
    doc = yaml.safe_load(gene.review_path.read_text())
    doc["existing_annotations"].append(
        {"term": {"id": TERM, "label": "x"}, "evidence_type": "ISS",
         "review": {"action": "ACCEPT"}}
    )
    gene.review_path.write_text(yaml.safe_dump(doc))
    (result,) = check_family_gene_disagreement(_family_review(), {FAMILY: [gene]})
    assert result.verdict is Verdict.CONFLICT


@pytest.mark.parametrize(
    "action", ["ACCEPT", "KEEP_AS_NON_CORE", "TOO_GENERAL", "MODIFY", "UNDECIDED"]
)
def test_converse_disagreement_ignores_non_disputing_actions(tmp_path, action):
    gene = _write_gene(tmp_path, "PGRPLB", CATALYTIC_SF, action)
    assert check_family_gene_disagreement(_family_review(), {FAMILY: [gene]}) == []


def test_index_genes_by_family_extracts_join_keys(tmp_path):
    _write_gene(tmp_path, "PGRPLC", RECEPTOR_SF, "ACCEPT")
    _write_gene(tmp_path, "PGRPLB", CATALYTIC_SF, "ACCEPT")
    index = index_genes_by_family(tmp_path / "genes")
    refs = {g.symbol: g for g in index[FAMILY]}
    assert refs["PGRPLC"].subfamily == RECEPTOR_SF
    assert refs["PGRPLB"].subfamily == CATALYTIC_SF


def test_gene_with_no_subfamily_is_unresolved_not_conflicting(tmp_path):
    """Missing subfamily information is a gap, not a contradiction.

    Without a PANTHER SF cross-reference we cannot place the gene inside or outside the
    allowed set, so reporting a conflict would assert more than we know.
    """
    gene = _write_gene(tmp_path, "PGRPX", None, "ACCEPT")
    (result,) = check_scope_violations(_family_review(), {FAMILY: [gene]})
    assert result.verdict is Verdict.UNRESOLVED
    assert "no PANTHER subfamily cross-reference" in result.message


def test_gene_actions_for_term_collects_multiple_rows(tmp_path):
    d = tmp_path / "g"
    d.mkdir()
    p = d / "x-ai-review.yaml"
    p.write_text(yaml.safe_dump({"existing_annotations": [
        {"term": {"id": TERM}, "review": {"action": "ACCEPT"}},
        {"term": {"id": TERM}, "review": {"action": "REMOVE"}},
    ]}))
    assert gene_actions_for_term(p)[TERM] == {"ACCEPT", "REMOVE"}


# --------------------------------------------------------------------------
# Member exceptions
# --------------------------------------------------------------------------

PRUNED_NODE = "PANTHER:PTN002475783"


def _review_with_exception(*, node_verdict="NEEDS_PRUNING", pruned=PRUNED_NODE,
                           scope="SUBFAMILY_ONLY", member="PGRPLBACC"):
    """CATALYTIC_SF is in scope, but the family excepts one of its members."""
    review = _family_review(scope=scope)
    exc = {
        "member": {"id": f"UniProtKB:{member}", "label": "x"},
        "exception_reason": "function lost on this branch",
        "supported_by": [{"reference_id": "PMID:1", "supporting_text": "x"}],
    }
    if pruned:
        exc["pruned_node_id"] = pruned
    review["term_assessments"][0]["member_exceptions"] = [exc]
    review["node_assessments"] = [{
        "node_id": PRUNED_NODE,
        "asserted_term": {"id": TERM, "label": "amidase"},
        "assessment": node_verdict,
        "assessment_reason": "test",
    }]
    return review


def test_excepted_member_may_remove_without_disagreement(tmp_path):
    """The gei-17 case: in-scope subfamily, but the family itself excepts the member."""
    gene = _write_gene(tmp_path, "PGRPLB", CATALYTIC_SF, "REMOVE")
    review = _review_with_exception()
    assert check_family_gene_disagreement(review, {FAMILY: [gene]}) == []
    (result,) = check_member_exceptions(review, {FAMILY: [gene]})
    assert result.verdict is Verdict.OK
    assert result.kind == "EXCEPTION_AGREEMENT"


def test_unexcepted_sibling_removing_still_disagrees(tmp_path):
    """An exception covers only the member it names, not its whole subfamily."""
    gene = _write_gene(tmp_path, "PGRPLA", CATALYTIC_SF, "REMOVE")
    (result,) = check_family_gene_disagreement(_review_with_exception(), {FAMILY: [gene]})
    assert result.verdict is Verdict.CONFLICT


@pytest.mark.parametrize("action", ["ACCEPT", "KEEP_AS_NON_CORE"])
def test_excepted_member_keeping_the_term_conflicts(tmp_path, action):
    gene = _write_gene(tmp_path, "PGRPLB", CATALYTIC_SF, action)
    (result,) = check_member_exceptions(_review_with_exception(), {FAMILY: [gene]})
    assert result.verdict is Verdict.CONFLICT
    assert result.kind == "EXCEPTION_AGREEMENT"


def test_exception_must_be_anchored_in_a_negative_node_assessment(tmp_path):
    gene = _write_gene(tmp_path, "PGRPLB", CATALYTIC_SF, "REMOVE")
    review = _review_with_exception(node_verdict="SOUND")
    kinds = {r.kind: r.verdict for r in check_member_exceptions(review, {FAMILY: [gene]})}
    assert kinds["EXCEPTION_UNANCHORED"] is Verdict.CONFLICT


def test_exception_without_pruned_node_needs_no_anchor(tmp_path):
    gene = _write_gene(tmp_path, "PGRPLB", CATALYTIC_SF, "REMOVE")
    review = _review_with_exception(node_verdict="SOUND", pruned=None)
    assert [r.verdict for r in check_member_exceptions(review, {FAMILY: [gene]})] == [
        Verdict.OK
    ]


def test_exception_for_member_outside_scope_is_vacuous(tmp_path):
    gene = _write_gene(tmp_path, "PGRPLC", RECEPTOR_SF, "REMOVE")
    review = _review_with_exception(member="PGRPLCACC")
    (result,) = check_member_exceptions(review, {FAMILY: [gene]})
    assert result.kind == "EXCEPTION_OUTSIDE_SCOPE"
    assert result.verdict is Verdict.CONFLICT


def test_exception_for_member_without_subfamily_is_unresolved_not_conflict(tmp_path):
    """A missing PANTHER SF cross-reference is a gap, as in check_scope_violations."""
    gene = _write_gene(tmp_path, "PGRPLB", None, "REMOVE")
    results = check_member_exceptions(_review_with_exception(), {FAMILY: [gene]})
    verdicts = {r.kind: r.verdict for r in results}
    assert verdicts["EXCEPTION_OUTSIDE_SCOPE"] is Verdict.UNRESOLVED
    assert Verdict.CONFLICT not in {r.verdict for r in results}


def test_exception_on_not_applicable_term_is_rejected(tmp_path):
    gene = _write_gene(tmp_path, "PGRPLB", CATALYTIC_SF, "REMOVE")
    review = _review_with_exception(scope="NOT_APPLICABLE")
    (result,) = check_member_exceptions(review, {FAMILY: [gene]})
    assert result.kind == "EXCEPTION_OUTSIDE_SCOPE"


def test_exception_for_member_without_gene_review_is_only_anchor_checked():
    """No gene review to compare: the exception stands on the family's own evidence."""
    review = _review_with_exception(member="NOREVIEW1")
    assert check_member_exceptions(review, {FAMILY: []}) == []


def test_viral_records_are_indexed_as_out_of_paint_tree(tmp_path):
    """Viral UniProt records carry out-of-tree InterPro DR PANTHER HMM hits: they are
    indexed with in_paint_tree=False so PAINT-tree subfamily scope/pruning checks skip
    them while check_member_exceptions can still verify explicit member_exceptions."""
    _write_gene(tmp_path, "PGRPLC", RECEPTOR_SF, "REMOVE")
    viral_dir = tmp_path / "genes" / "BPT7" / "3.5"
    viral_dir.mkdir(parents=True)
    (viral_dir / "3.5-uniprot.txt").write_text(
        "AC   P00806;\n"
        "OC   Viruses; Duplodnaviria; Heunggongvirae; Uroviricota.\n"
        "DR   PANTHER; PTHR11022; PEPTIDOGLYCAN RECOGNITION PROTEIN; 1.\n"
        "DR   PANTHER; PTHR11022:SF41; PEPTIDOGLYCAN-RECOGNITION PROTEIN LC-RELATED; 1.\n"
    )
    (viral_dir / "3.5-ai-review.yaml").write_text(
        yaml.safe_dump({
            "id": "P00806",
            "existing_annotations": [
                {"term": {"id": TERM, "label": "amidase"}, "evidence_type": "IDA", "review": {"action": "ACCEPT"}}
            ],
        })
    )
    index = index_genes_by_family(tmp_path / "genes")
    refs = {g.symbol: g for g in index.get(FAMILY, [])}
    assert refs["PGRPLC"].in_paint_tree is True
    assert refs["3.5"].in_paint_tree is False
    review = _family_review(node_affects=(RECEPTOR_SF,))
    assert [r.gene for r in check_scope_violations(review, index)] == ["PGRPLC"]
    assert [r.gene for r in check_pruning_conflicts(review, index)] == ["PGRPLC"]


# --------------------------------------------------------------------------
# Against frozen copies of real reviews
# --------------------------------------------------------------------------


@pytest.mark.integration
def test_real_pgrp_family_and_genes_agree():
    """The PGRP family review does not contradict any ANOGA PGRP gene review."""
    results = crosscheck_family_review(
        FROZEN_REPO / "interpro/panther/PTHR11022/PTHR11022-review.yaml",
        genes_dir=FROZEN_REPO / "genes",
    )
    conflicts = [r for r in results if r.verdict is Verdict.CONFLICT]
    assert not conflicts, [str(c) for c in conflicts]
    # and it really did join -- silence must not come from an empty join
    assert {r.gene for r in results} >= {"PGRPLC", "PGRPLD", "PGRPS1"}


@pytest.mark.integration
def test_flipping_a_real_gene_to_accept_produces_a_conflict(tmp_path):
    """Corrupting PGRPLC's action to ACCEPT makes the cross-check fire."""
    src = FROZEN_REPO.joinpath("genes/ANOGA/PGRPLC/PGRPLC-ai-review.yaml")
    doc = yaml.safe_load(src.read_text())
    flipped = 0
    for ann in doc["existing_annotations"]:
        if ann.get("term", {}).get("id") == TERM:
            ann.setdefault("review", {})["action"] = "ACCEPT"
            flipped += 1
    assert flipped, "expected PGRPLC to carry GO:0008745"

    corpus = tmp_path / "genes" / "ANOGA" / "PGRPLC"
    corpus.mkdir(parents=True)
    (corpus / "PGRPLC-ai-review.yaml").write_text(yaml.safe_dump(doc))
    (corpus / "PGRPLC-uniprot.txt").write_text(
        "AC   A7UTA1;\n"
        "DR   PANTHER; PTHR11022; PEPTIDOGLYCAN RECOGNITION PROTEIN; 1.\n"
        "DR   PANTHER; PTHR11022:SF41; PEPTIDOGLYCAN-RECOGNITION PROTEIN LC-RELATED; 1.\n"
    )
    review = yaml.safe_load(
        FROZEN_REPO.joinpath("interpro/panther/PTHR11022/PTHR11022-review.yaml").read_text()
    )
    index = index_genes_by_family(tmp_path / "genes")
    results = check_scope_violations(review, index) + check_pruning_conflicts(review, index)
    conflicts = [r for r in results if r.verdict is Verdict.CONFLICT]
    assert len(conflicts) == 2, [str(r) for r in results]
    assert {c.kind for c in conflicts} == {"SCOPE_VIOLATION", "PRUNING_CONFLICT"}


@pytest.mark.integration
def test_real_pias_family_excepts_gei17_jak_stat():
    """PTHR10782 excepts C. elegans GEI-17 from the SF94 JAK-STAT scope, and the
    gei-17 review's REMOVE agrees with it rather than conflicting."""
    results = crosscheck_family_review(
        FROZEN_REPO / "interpro/panther/PTHR10782/PTHR10782-review.yaml",
        genes_dir=FROZEN_REPO / "genes",
    )
    conflicts = [r for r in results if r.verdict is Verdict.CONFLICT]
    assert not conflicts, [str(c) for c in conflicts]
    honoured = [
        r for r in results
        if r.kind == "EXCEPTION_AGREEMENT" and r.gene == "gei-17" and r.term == "GO:0046426"
    ]
    assert [r.verdict for r in honoured] == [Verdict.OK]

