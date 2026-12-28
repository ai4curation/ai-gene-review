"""Tests for the corpus-wide audit of RHEA mappings on proposed GO terms."""

from pathlib import Path

import pytest
import yaml

from ai_gene_review.validation.rhea_review_mappings import (
    ReviewMapping,
    StagedRow,
    audit,
    collect_review_mappings,
    load_staged,
    main,
)


def _m(name: str, predicate: str, rhea: str, path: str = "a.yaml") -> ReviewMapping:
    return ReviewMapping(path, name, predicate, rhea)


def _kinds(findings) -> list[str]:
    return [f.kind for f in findings]


def test_broad_match_to_reaction_is_a_warning():
    """Usually an inverted narrowMatch, but legitimate for a Rhea reaction over a class.

    A term for one member of a compound class is narrower than a Rhea reaction written for
    the whole class (a menaquinone term against a reaction for "a quinone"); a hard error
    would force such a mapping to be mis-encoded. No corpus mapping does this today.
    """
    findings = audit([_m("protein UMPylase activity", "skos:broadMatch", "RHEA:1")], [])
    assert _kinds(findings) == ["broad_match_to_reaction"]
    assert findings[0].severity == "WARNING"


@pytest.mark.parametrize(
    "predicate", ["skos:exactMatch", "skos:narrowMatch", "skos:closeMatch"]
)
def test_non_broad_predicates_are_not_errors(predicate):
    assert audit([_m("x activity", predicate, "RHEA:1")], []) == []


def test_duplicate_exact_request_across_reviews():
    findings = audit(
        [
            _m(
                "ceramide phosphoethanolamine synthase activity",
                "skos:exactMatch",
                "RHEA:2",
                "SGMS2.yaml",
            ),
            _m(
                "PE-dependent ceramide phosphoethanolamine synthase activity",
                "skos:exactMatch",
                "RHEA:2",
                "SAMD8.yaml",
            ),
        ],
        [],
    )
    assert _kinds(findings) == ["duplicate_exact_request"]
    assert findings[0].paths == ["SAMD8.yaml", "SGMS2.yaml"]


def test_same_name_in_two_reviews_is_not_a_duplicate():
    """Case and punctuation differences do not make two requests."""
    findings = audit(
        [
            _m(
                "Thiocyanate transmembrane transporter activity",
                "skos:exactMatch",
                "RHEA:3",
                "a.yaml",
            ),
            _m(
                "thiocyanate transmembrane-transporter activity",
                "skos:exactMatch",
                "RHEA:3",
                "b.yaml",
            ),
        ],
        [],
    )
    assert findings == []


def test_proposal_for_reaction_already_staged_to_a_term():
    findings = audit(
        [_m("new activity", "skos:exactMatch", "RHEA:4")],
        [StagedRow("RHEA:4", "skos:exactMatch", "GO:0000001")],
    )
    assert _kinds(findings) == ["proposal_for_mapped_reaction"]


def test_unbacked_no_term_row():
    findings = audit([], [StagedRow("RHEA:5", "skos:exactMatch", "sssom:NoTermFound")])
    assert _kinds(findings) == ["unbacked_no_term_row"]
    assert findings[0].severity == "INFO"


@pytest.mark.parametrize(
    "review",
    ["skos:exactMatch", "skos:narrowMatch", "skos:closeMatch", "skos:relatedMatch"],
)
def test_backed_no_term_row_is_not_reported_whatever_the_review_predicate(review):
    """``exactMatch sssom:NoTermFound`` says no exact GO term exists, which stays true
    when the backing request is only a close or related match (RHEA:26522, RHEA:42624).
    """
    findings = audit(
        [_m("x activity", review, "RHEA:6")],
        [StagedRow("RHEA:6", "skos:exactMatch", "sssom:NoTermFound")],
    )
    assert findings == []


def _write_review(path: Path, mappings: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    doc = {
        "id": "P00000",
        "gene_symbol": path.parent.name,
        "proposed_new_terms": [
            {"proposed_name": "x activity", "proposed_mappings": mappings}
        ],
    }
    path.write_text(yaml.safe_dump(doc), encoding="utf-8")


def test_collect_and_main_end_to_end(tmp_path, capsys):
    genes = tmp_path / "genes"
    _write_review(
        genes / "ECOLI" / "geneA" / "geneA-ai-review.yaml",
        [
            {
                "predicate": "skos:broadMatch",
                "target_term": {"id": "RHEA:10", "label": "r"},
            },
            {
                "predicate": "skos:exactMatch",
                "target_term": {"id": "GO:0000002", "label": "t"},
            },
        ],
    )
    sssom = tmp_path / "rhea2go.sssom.yaml"
    sssom.write_text(
        yaml.safe_dump(
            {
                "mappings": [
                    {
                        "subject_id": "RHEA:11",
                        "predicate_id": "skos:exactMatch",
                        "object_id": "sssom:NoTermFound",
                    }
                ]
            }
        ),
        encoding="utf-8",
    )
    mappings = collect_review_mappings(sorted(genes.glob("*/*/*-ai-review.yaml")))
    assert [(m.predicate, m.rhea_id) for m in mappings] == [
        ("skos:broadMatch", "RHEA:10")
    ]
    assert load_staged(sssom) == [
        StagedRow("RHEA:11", "skos:exactMatch", "sssom:NoTermFound")
    ]

    empty_modules = tmp_path / "no-modules"
    empty_modules.mkdir()
    argv = ["--genes-dir", str(genes), "--sssom", str(sssom)]
    assert main(argv + ["--modules-dir", str(empty_modules)]) == 0
    out = capsys.readouterr().out
    assert "broad_match_to_reaction\tRHEA:10" in out
    assert "unbacked_no_term_row\tRHEA:11" in out

    # A module's proposal for the staged reaction backs that row.
    modules = tmp_path / "modules"
    modules.mkdir()
    module = {
        "proposed_new_terms": [
            {
                "proposed_name": "y activity",
                "proposed_mappings": [
                    {
                        "predicate": "skos:exactMatch",
                        "target_term": {"id": "RHEA:11", "label": "r"},
                    }
                ],
            }
        ]
    }
    (modules / "pathway.yaml").write_text(yaml.safe_dump(module), encoding="utf-8")
    assert main(argv + ["--modules-dir", str(modules)]) == 0
    out = capsys.readouterr().out
    assert "unbacked_no_term_row" not in out
    # The broadMatch WARNING fails the run only under --strict.
    assert main(argv + ["--modules-dir", str(modules), "--strict"]) == 1


def test_duplicate_staged_rows_are_read_once(tmp_path):
    row = {
        "subject_id": "RHEA:12",
        "predicate_id": "skos:exactMatch",
        "object_id": "sssom:NoTermFound",
    }
    sssom = tmp_path / "rhea2go.sssom.yaml"
    sssom.write_text(yaml.safe_dump({"mappings": [row, dict(row)]}), encoding="utf-8")
    assert [f.kind for f in audit([], load_staged(sssom))] == ["unbacked_no_term_row"]
