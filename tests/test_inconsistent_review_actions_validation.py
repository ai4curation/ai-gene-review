"""Test the BestPractices ``inconsistent_review_actions`` validator check.

The check fires when a single GO term carries divergent ``review.action`` values
across multiple rows in ``existing_annotations``. That's a useful signal for
catching curator inconsistency, but it has a well-documented false positive
class: when each row is anchored to a distinct primary reference (different
``original_reference_id``) and the evidence is IPI ("Inferred from Physical
Interaction"), the divergent actions reflect *per-reference* evidence
assessment, not a curation error.

The canonical example is GO:0042802 (identical protein binding): each IPI
row in GOA comes from a distinct IntAct interaction paper, and reviewers
correctly diverge — ACCEPT on rows where the cited paper genuinely
demonstrates self-association, MARK_AS_OVER_ANNOTATED on rows where the
cited paper supports a different (e.g. heterotypic) interaction. Both
RB1 and BRAF reviews carry this pattern intentionally. Silencing the
divergence at the YAML level would degrade curation quality.

This module locks in the targeted exemption: IPI evidence + all distinct
PMIDs → no warning. Every other configuration still warns.
"""

from pathlib import Path
import tempfile

import pytest
import yaml

from ai_gene_review.validation import validate_gene_review


def _build_yaml(term_id: str, rows: list[dict]) -> dict:
    """Construct a minimal review YAML covering the inconsistent-action case."""

    annotations = []
    for row in rows:
        annotations.append(
            {
                "term": {"id": term_id, "label": "identical protein binding"},
                "evidence_type": row["evidence_type"],
                "original_reference_id": row["pmid"],
                "review": {
                    "action": row["action"],
                    "reason": row.get("reason", "test"),
                },
            }
        )

    return {
        "id": "Q12345",
        "gene_symbol": "TEST",
        "taxon": {"id": "NCBITaxon:9606", "label": "Homo sapiens"},
        "description": "Test gene",
        "references": [{"id": row["pmid"], "title": "Paper"} for row in rows],
        "existing_annotations": annotations,
    }


def _has_inconsistent_action_warning(report) -> bool:
    return any(
        issue.check_type == "inconsistent_review_actions" for issue in report.issues
    )


def _validate(yaml_data: dict) -> object:
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "TEST-ai-review.yaml"
        path.write_text(yaml.dump(yaml_data))
        return validate_gene_review(path, check_best_practices=True)


def test_ipi_distinct_pmid_divergence_suppressed():
    """The RB1/BRAF GO:0042802 pattern: IPI rows, distinct PMIDs, divergent actions.

    Each row is independently evaluated against a distinct primary reference,
    so the divergence is a valid curation outcome rather than a defect. The
    validator must not raise an ``inconsistent_review_actions`` warning here.
    """
    yaml_data = _build_yaml(
        "GO:0042802",
        [
            {"evidence_type": "IPI", "pmid": "PMID:19727074", "action": "ACCEPT"},
            {
                "evidence_type": "IPI",
                "pmid": "PMID:35512704",
                "action": "MARK_AS_OVER_ANNOTATED",
            },
        ],
    )
    report = _validate(yaml_data)
    assert not _has_inconsistent_action_warning(report), (
        "IPI rows with distinct PMIDs should not trigger the inconsistent-actions warning"
    )


def test_ipi_same_pmid_divergence_still_warns():
    """Same PMID across IPI rows with divergent actions remains a real defect.

    If two rows cite the *same* paper but disagree on the curation action,
    that's curator inconsistency, not evidence-differentiated reasoning.
    The validator must still warn.
    """
    yaml_data = _build_yaml(
        "GO:0042802",
        [
            {"evidence_type": "IPI", "pmid": "PMID:19727074", "action": "ACCEPT"},
            {
                "evidence_type": "IPI",
                "pmid": "PMID:19727074",
                "action": "MARK_AS_OVER_ANNOTATED",
            },
        ],
    )
    report = _validate(yaml_data)
    assert _has_inconsistent_action_warning(report), (
        "Same PMID with divergent IPI actions should still trigger the warning"
    )


def test_mixed_evidence_divergence_still_warns():
    """Mixed evidence types (e.g. IPI + IDA) on the same term remain flagged.

    The exemption is narrowly scoped to IPI evidence because that's where
    the per-reference IntAct semantics make divergence valid. Mixed evidence
    types on the same term should still consolidate; divergence there is
    likely a real curation issue.
    """
    yaml_data = _build_yaml(
        "GO:0042802",
        [
            {"evidence_type": "IPI", "pmid": "PMID:19727074", "action": "ACCEPT"},
            {
                "evidence_type": "IDA",
                "pmid": "PMID:25155755",
                "action": "MARK_AS_OVER_ANNOTATED",
            },
        ],
    )
    report = _validate(yaml_data)
    assert _has_inconsistent_action_warning(report), (
        "Mixed evidence types with divergent actions should still trigger the warning"
    )


def test_ipi_distinct_pmid_consistent_actions_no_warning():
    """Sanity check: consistent IPI actions across distinct PMIDs never warn.

    This is the common case (multiple IntAct rows, all ACCEPTed) and should
    not trigger the inconsistent-actions warning under any version of the
    check — the exemption is irrelevant here.
    """
    yaml_data = _build_yaml(
        "GO:0042802",
        [
            {"evidence_type": "IPI", "pmid": "PMID:19727074", "action": "ACCEPT"},
            {"evidence_type": "IPI", "pmid": "PMID:25155755", "action": "ACCEPT"},
        ],
    )
    report = _validate(yaml_data)
    assert not _has_inconsistent_action_warning(report)


def test_remove_distinct_citation_divergence_suppressed():
    """REMOVE rows anchored to a wrong citation are not curator inconsistency.

    The ATF3 GO:0000122 / GO:0001228 / GO:0045944 pattern: the term itself is
    a valid annotation supported by several genuine ATF3 papers (all ACCEPT),
    but one GOA row is anchored to a citation that does not substantiate it
    (a wrong-gene paper, or a review that does not cover the gene). REMOVE on
    that row is correct per-citation curation, not a term-level disagreement,
    so the divergence must not be flagged.
    """
    yaml_data = _build_yaml(
        "GO:0000122",
        [
            {"evidence_type": "IEA", "pmid": "PMID:7515060", "action": "ACCEPT"},
            {"evidence_type": "IDA", "pmid": "PMID:8622660", "action": "ACCEPT"},
            {"evidence_type": "TAS", "pmid": "PMID:14685163", "action": "REMOVE"},
        ],
    )
    report = _validate(yaml_data)
    assert not _has_inconsistent_action_warning(report), (
        "A REMOVE row citing a reference distinct from the kept rows should "
        "not trigger the inconsistent-actions warning"
    )


def test_remove_shared_citation_still_warns():
    """A REMOVE row sharing a citation with a kept row remains a real defect.

    If a REMOVE row and an ACCEPT row cite the *same* paper, the divergence
    cannot be a per-citation judgment — it is curator inconsistency over the
    same evidence and must still warn.
    """
    yaml_data = _build_yaml(
        "GO:0000122",
        [
            {"evidence_type": "IDA", "pmid": "PMID:7515060", "action": "ACCEPT"},
            {"evidence_type": "TAS", "pmid": "PMID:7515060", "action": "REMOVE"},
        ],
    )
    report = _validate(yaml_data)
    assert _has_inconsistent_action_warning(report), (
        "A REMOVE row sharing a citation with a kept row should still warn"
    )


def test_remove_with_inconsistent_kept_actions_still_warns():
    """REMOVE divergence is only exempt when the kept rows agree among themselves.

    If, after setting aside the REMOVE rows, the remaining rows still carry
    divergent actions (e.g. ACCEPT vs KEEP_AS_NON_CORE), the term-level
    judgment is itself inconsistent and the warning must still fire.
    """
    yaml_data = _build_yaml(
        "GO:0000122",
        [
            {"evidence_type": "IEA", "pmid": "PMID:7515060", "action": "ACCEPT"},
            {
                "evidence_type": "IDA",
                "pmid": "PMID:8622660",
                "action": "KEEP_AS_NON_CORE",
            },
            {"evidence_type": "TAS", "pmid": "PMID:14685163", "action": "REMOVE"},
        ],
    )
    report = _validate(yaml_data)
    assert _has_inconsistent_action_warning(report), (
        "Divergent actions among the kept rows should still warn even when a "
        "distinct-citation REMOVE row is present"
    )


def _negated_rows_yaml(negated_action: str, positive_actions: list[str]) -> dict:
    """Positive rows plus one NOT row, all IDA from the same paper, on one term."""
    yaml_data = _build_yaml(
        "GO:0043814",
        [{"evidence_type": "IDA", "pmid": "PMID:18260642", "action": a} for a in positive_actions]
        + [{"evidence_type": "IDA", "pmid": "PMID:18260642", "action": negated_action}],
    )
    yaml_data["existing_annotations"][-1]["negated"] = True
    yaml_data["references"] = yaml_data["references"][:1]
    return yaml_data


def test_negated_row_is_not_compared_with_positive_rows():
    """The METJA cofC pattern: a NOT row asserts the opposite claim.

    Accepting the positive rows and removing the contradicting NOT row is the
    consistent judgement, so the two polarities must not be grouped together.
    """
    report = _validate(_negated_rows_yaml("REMOVE", ["ACCEPT", "ACCEPT"]))
    assert not _has_inconsistent_action_warning(report)


def test_positive_rows_still_compared_when_a_negated_row_is_present():
    """Excluding NOT rows must not hide a real divergence among the positive rows."""
    report = _validate(_negated_rows_yaml("REMOVE", ["ACCEPT", "MARK_AS_OVER_ANNOTATED"]))
    assert _has_inconsistent_action_warning(report)


def _relation_rows_yaml(rows: list[tuple[str, str, str, list[str] | None]]) -> dict:
    """Rows on one complex-level term: (evidence, qualifier, action, replacement ids).

    Models a subunit of a heteromeric enzyme (the SDHB / E. coli nuo* pattern):
    the ``contributes_to`` rows are kept, and GOA's ``enables`` rows on the same
    term get a relation-only MODIFY whose replacement is the same term.
    """
    term = {"id": "GO:0008137", "label": "NADH dehydrogenase (ubiquinone) activity"}
    annotations = []
    for i, (evidence, qualifier, action, replacement_ids) in enumerate(rows):
        review: dict = {"action": action, "reason": "test"}
        if replacement_ids is not None:
            review["proposed_replacement_terms"] = [
                {"id": rid, "label": "x"} for rid in replacement_ids
            ]
        annotations.append(
            {
                "term": dict(term),
                "evidence_type": evidence,
                "original_reference_id": f"PMID:{1000 + i}",
                "qualifier": qualifier,
                "review": review,
            }
        )
    return {
        "id": "Q12345",
        "gene_symbol": "TEST",
        "taxon": {"id": "NCBITaxon:562", "label": "Escherichia coli"},
        "description": "Test gene",
        "references": [
            {"id": a["original_reference_id"], "title": "Paper"} for a in annotations
        ],
        "existing_annotations": annotations,
    }


def test_relation_only_modify_is_not_compared_with_kept_rows():
    """A same-term MODIFY corrects the relation, not the term: it agrees with ACCEPT."""
    report = _validate(
        _relation_rows_yaml(
            [
                ("IDA", "contributes_to", "ACCEPT", None),
                ("IEA", "enables", "MODIFY", ["GO:0008137"]),
                ("IMP", "enables", "MODIFY", ["GO:0008137"]),
            ]
        )
    )
    assert not _has_inconsistent_action_warning(report)


def test_term_changing_modify_still_warns():
    """A MODIFY to a different term is a judgement on the term and is still compared."""
    report = _validate(
        _relation_rows_yaml(
            [
                ("IDA", "contributes_to", "ACCEPT", None),
                ("IEA", "enables", "MODIFY", ["GO:0003954"]),
            ]
        )
    )
    assert _has_inconsistent_action_warning(report)


def test_kept_rows_still_compared_beside_relation_only_modify():
    """Setting relation-only MODIFY rows aside must not hide divergence among the rest."""
    report = _validate(
        _relation_rows_yaml(
            [
                ("IDA", "contributes_to", "ACCEPT", None),
                ("IBA", "contributes_to", "MARK_AS_OVER_ANNOTATED", None),
                ("IEA", "enables", "MODIFY", ["GO:0008137"]),
            ]
        )
    )
    assert _has_inconsistent_action_warning(report)


@pytest.mark.parametrize(
    "denying_action", ["MARK_AS_OVER_ANNOTATED", "TOO_GENERAL", "UNDECIDED", "REMOVE"]
)
def test_relation_only_modify_still_conflicts_with_a_row_doubting_the_term(denying_action):
    """A relation-only MODIFY endorses the term, so a row doubting it is a real conflict.

    Both rows cite one paper: a REMOVE anchored to a paper no kept row cites is
    exempt from this check for an unrelated reason (a citation-specific rejection).
    """
    yaml_data = _relation_rows_yaml(
        [
            ("IDA", "contributes_to", denying_action, None),
            ("IEA", "enables", "MODIFY", ["GO:0008137"]),
        ]
    )
    for annotation in yaml_data["existing_annotations"]:
        annotation["original_reference_id"] = "PMID:1000"
    yaml_data["references"] = yaml_data["references"][:1]
    report = _validate(yaml_data)
    assert _has_inconsistent_action_warning(report)


@pytest.mark.parametrize("keeping_action", ["KEEP_AS_NON_CORE", "NEW"])
def test_relation_only_modify_agrees_with_non_core_and_new_rows(keeping_action):
    """KEEP_AS_NON_CORE and NEW also keep the term, so they agree with the MODIFY."""
    yaml_data = _relation_rows_yaml(
        [
            ("IDA", "contributes_to", keeping_action, None),
            ("IEA", "enables", "MODIFY", ["GO:0008137"]),
        ]
    )
    if keeping_action == "NEW":
        yaml_data["existing_annotations"][0]["review"]["supported_by"] = [
            {"reference_id": "PMID:1000", "supporting_text": "Paper"}
        ]
    report = _validate(yaml_data)
    assert not _has_inconsistent_action_warning(report)


def test_relation_only_modify_conflicts_with_a_modify_to_another_term():
    """Moving one row off the term while endorsing it on another is a contradiction.

    Both rows carry the action MODIFY, so they must be told apart by what the
    MODIFY does, not by the action name alone.
    """
    report = _validate(
        _relation_rows_yaml(
            [
                ("IDA", "contributes_to", "MODIFY", ["GO:0003954"]),
                ("IEA", "enables", "MODIFY", ["GO:0008137"]),
            ]
        )
    )
    assert _has_inconsistent_action_warning(report)
