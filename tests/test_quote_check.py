"""Tests for the document-kind-independent quote check (issue #6021).

They run against frozen copies of real files (UniProt flat files, cached Reactome
entries, cached publications), so they exercise the same matcher validation uses.
"""

from pathlib import Path

import pytest
import yaml

from ai_gene_review.validation.local_source_text import PROJECT_ROOT, quote_digest
from ai_gene_review.validation.quote_check import (
    Outcome,
    Quote,
    check_document,
    check_quote,
    default_files,
    iter_quotes,
    load_baseline,
    main,
)
from tests.frozen_repo import FROZEN_REPO

pytestmark = pytest.mark.usefixtures("frozen_local_sources")

TP53 = "file:human/TP53/TP53-uniprot.txt"
GOOD_TP53 = "Nucleus. Cytoplasm. Note=Predominantly nuclear but localizes to the cytoplasm"


@pytest.mark.parametrize(
    "reference_id,text,outcome",
    [
        (TP53, GOOD_TP53, Outcome.VERIFIED),
        (TP53, "a sentence that is in no UniProt record", Outcome.NOT_FOUND),
        ("Reactome:R-HSA-73912", "catalyzes the reversible reaction of acetoacetate", Outcome.VERIFIED),
        ("Reactome:R-HSA-0", "anything", Outcome.UNRESOLVED),
        ("file:does/not/exist.md", "anything", Outcome.UNRESOLVED),
        ("url:https://example.org", "anything", Outcome.UNCHECKED),
        ("GO:0005515", "anything", Outcome.UNCHECKED),
        (None, "anything", Outcome.UNCHECKED),
    ],
)
def test_check_quote_outcomes(reference_id, text, outcome):
    assert check_quote(Quote("x", reference_id, text)).outcome is outcome


@pytest.mark.integration
@pytest.mark.parametrize(
    "text,outcome",
    [
        ("Bmp4 homozygous null embryos contain no PGCs", Outcome.VERIFIED),
        ("this fabricated sentence appears in no abstract", Outcome.NOT_FOUND),
    ],
)
def test_check_quote_literature(text, outcome):
    pytest.importorskip("linkml_reference_validator")
    quote = Quote("x", "PMID:10049358", text)
    assert check_quote(quote, project_root=FROZEN_REPO).outcome is outcome


def test_iter_quotes_finds_every_slot_kind():
    """source_id, reference_id, reference and inherited findings ids are all read."""
    doc = {
        "references": [{"id": "PMID:1", "findings": [{"supporting_text": "a"}]}],
        "activity_reviews": [{"evidence": [{"source_id": "PMID:2", "supporting_text": "b"}]}],
        "node_assessments": [{"supported_by": [{"reference_id": "file:x", "supporting_text": "c"}]}],
        "items": [{"reference": "PMID:3", "supporting_text": "d"}],
        "empty": [{"reference_id": "PMID:4", "supporting_text": "  "}],
    }
    assert [(q.reference_id, q.text) for q in iter_quotes(doc)] == [
        ("PMID:1", "a"),
        ("PMID:2", "b"),
        ("file:x", "c"),
        ("PMID:3", "d"),
    ]


def test_baselined_failure_warns_instead_of_blocking(tmp_path):
    bad = "a sentence that is in no UniProt record"
    doc = {"evidence": [{"source_id": TP53, "supporting_text": bad}]}
    yaml_file = PROJECT_ROOT / "modules" / "x.yaml"  # key only; not read
    key = "modules/x.yaml"
    unlisted = check_document(doc, yaml_file, baseline={})
    listed = check_document(
        doc, yaml_file, baseline={key: {"not_found": {quote_digest(TP53, bad)}}}
    )
    assert [r.blocking for r in unlisted] == [True]
    assert [(r.blocking, r.baselined) for r in listed] == [(False, True)]


def test_baseline_entry_only_covers_its_own_outcome():
    """A quote baselined as unresolved blocks once its source exists but lacks it."""
    bad = "a sentence that is in no UniProt record"
    doc = {"evidence": [{"source_id": TP53, "supporting_text": bad}]}
    yaml_file = PROJECT_ROOT / "modules" / "x.yaml"
    results = check_document(
        doc, yaml_file, baseline={"modules/x.yaml": {"unresolved": {quote_digest(TP53, bad)}}}
    )
    assert [(r.outcome, r.blocking) for r in results] == [(Outcome.NOT_FOUND, True)]


def test_init_baseline_refuses_partial_scope_and_existing_file(tmp_path, monkeypatch):
    """--init-baseline cannot shrink the scope or overwrite a baseline (it only shrinks)."""
    good = tmp_path / "good.yaml"
    good.write_text(yaml.safe_dump({"evidence": [{"source_id": TP53, "supporting_text": GOOD_TP53}]}))
    missing = tmp_path / "no-baseline-yet.yaml"
    monkeypatch.setattr("ai_gene_review.validation.quote_check.BASELINE_PATH", missing)
    with pytest.raises(SystemExit):
        main(["--init-baseline", str(good)])
    assert not missing.exists()
    existing = tmp_path / "baseline.yaml"
    existing.write_text("entries: {}\n")
    monkeypatch.setattr("ai_gene_review.validation.quote_check.BASELINE_PATH", existing)
    with pytest.raises(SystemExit):
        main(["--init-baseline"])
    assert existing.read_text() == "entries: {}\n"


def test_committed_baseline_uses_known_outcomes():
    """Every committed entry is filed under not_found, unresolved or dr_go_only.

    The file must exist, but it may be empty: the baseline only shrinks, and it
    reached zero entries when the rule reviews that held all of them were corrected.
    """
    from ai_gene_review.validation import quote_check

    assert quote_check.BASELINE_PATH.exists(), "conf/quote_check_baseline.yaml should exist"
    baseline = load_baseline()
    assert all(set(v) <= {"not_found", "unresolved", "dr_go_only"} for v in baseline.values())


def test_main_exit_code(tmp_path: Path):
    good = tmp_path / "good.yaml"
    good.write_text(yaml.safe_dump({"evidence": [{"source_id": TP53, "supporting_text": GOOD_TP53}]}))
    bad = tmp_path / "bad.yaml"
    bad.write_text(yaml.safe_dump({"evidence": [{"source_id": TP53, "supporting_text": "invented"}]}))
    assert main([str(good)]) == 0
    assert main([str(bad)]) == 1


def test_default_scope_covers_every_non_gene_review_kind():
    """The gate reaches shared review kinds, sidecars and shadow issues."""
    rel = {p.relative_to(PROJECT_ROOT).as_posix() for p in default_files()}
    for prefix in ("modules/", "interpro/panther/", "interpro/pfam/", "gocams/", "rules/", "projects/", "issues/"):
        assert any(r.startswith(prefix) for r in rel), prefix
    assert not any(r.endswith("-ai-review.yaml") and r.startswith("genes/") for r in rel)
    assert not any("recapitulation-experiment" in r for r in rel)
    assert "genes/PSEPK/BenR/BenR-regulatory-evidence.yaml" in rel


def test_main_reports_unparseable_yaml_and_fails(tmp_path: Path, capsys):
    bad = tmp_path / "broken.yaml"
    bad.write_text("key: [unclosed\n")
    assert main([str(bad)]) == 1
    out = capsys.readouterr().out
    assert "broken.yaml: not valid YAML" in out
    assert "(0 blocking, 0 baselined); 1 unparseable file;" in out


def test_prune_refuses_when_a_file_is_unparseable(tmp_path, monkeypatch, capsys):
    """Pruning with an unreadable file would drop that file's entries, so it refuses."""
    bad = tmp_path / "broken.yaml"
    bad.write_text("key: [unclosed\n")
    baseline = tmp_path / "baseline.yaml"
    baseline.write_text("entries:\n  broken.yaml:\n    not_found:\n    - abc\n")
    before = baseline.read_text()
    monkeypatch.setattr("ai_gene_review.validation.quote_check.BASELINE_PATH", baseline)
    monkeypatch.setattr("ai_gene_review.validation.quote_check.default_files", lambda: [bad])
    assert main(["--prune-baseline"]) == 1
    assert baseline.read_text() == before
    assert "Not pruning" in capsys.readouterr().out


def test_prune_writes_to_the_redirected_baseline(tmp_path, monkeypatch):
    """Redirecting BASELINE_PATH redirects the write, so guard tests cannot touch the real file."""
    bad_quote = "a sentence that is in no UniProt record"
    doc_file = tmp_path / "doc.yaml"
    doc_file.write_text(yaml.safe_dump({"evidence": [{"source_id": TP53, "supporting_text": bad_quote}]}))
    baseline = tmp_path / "baseline.yaml"
    key = "tmp/doc.yaml"
    baseline.write_text(yaml.safe_dump({"entries": {key: {"not_found": ["stale0000"]}}}))
    from ai_gene_review.validation.quote_check import BASELINE_PATH as committed
    committed_text = committed.read_text()
    monkeypatch.setattr("ai_gene_review.validation.quote_check.BASELINE_PATH", baseline)
    monkeypatch.setattr("ai_gene_review.validation.quote_check.default_files", lambda: [doc_file])
    main(["--prune-baseline"])
    assert "stale0000" not in baseline.read_text()  # the redirected file was rewritten
    monkeypatch.undo()
    assert committed.read_text() == committed_text  # the committed baseline was not touched


def test_init_refuses_when_a_file_is_unparseable(tmp_path, monkeypatch, capsys):
    """A first --init-baseline over a scope with unreadable YAML writes nothing and fails."""
    bad = tmp_path / "broken.yaml"
    bad.write_text("key: [unclosed\n")
    baseline = tmp_path / "baseline.yaml"  # does not exist yet
    monkeypatch.setattr("ai_gene_review.validation.quote_check.BASELINE_PATH", baseline)
    monkeypatch.setattr("ai_gene_review.validation.quote_check.default_files", lambda: [bad])
    assert main(["--init-baseline"]) == 1
    assert not baseline.exists()
    assert "Not writing a baseline" in capsys.readouterr().out


# --- Quotes of only UniProt DR GO lines (issue #6970) ---

DR_GO_TP53 = "GO:0005783; C:endoplasmic reticulum; IEA:UniProtKB-SubCell"


@pytest.mark.parametrize(
    "text,outcome",
    [
        (DR_GO_TP53, Outcome.DR_GO_ONLY),
        ("DR   GO; GO:0005783; C:endoplasmic reticulum; IEA:UniProtKB-SubCell.", Outcome.DR_GO_ONLY),
        # family cross-references support membership, which these documents cite them for
        ("PANTHER; PTHR11447; CELLULAR TUMOR ANTIGEN P53", Outcome.VERIFIED),
        ("InterPro; IPR011615; p53_DNA-bd.", Outcome.VERIFIED),
        # curated free text beside a GO line is evidence
        (f"{GOOD_TP53} ... C:endoplasmic reticulum; IEA:UniProtKB-SubCell", Outcome.VERIFIED),
    ],
)
def test_check_quote_flags_dr_go_only(text, outcome):
    result = check_quote(Quote("x", TP53, text))
    assert result.outcome is outcome
    assert result.blocking is (outcome is Outcome.DR_GO_ONLY)


def test_dr_go_only_quote_in_a_non_uniprot_file_is_not_flagged(tmp_path):
    """The check reads UniProt records only; the same words in notes are just text."""
    notes = tmp_path / "genes" / "human" / "X" / "X-notes.md"
    notes.parent.mkdir(parents=True)
    notes.write_text(f"DR   GO; {DR_GO_TP53}.\n")
    result = check_quote(Quote("x", "file:human/X/X-notes.md", DR_GO_TP53), project_root=tmp_path)
    assert result.outcome is Outcome.VERIFIED


def test_dr_go_only_failure_can_be_baselined():
    doc = {"evidence": [{"source_id": TP53, "supporting_text": DR_GO_TP53}]}
    yaml_file = PROJECT_ROOT / "modules" / "x.yaml"
    digest = quote_digest(TP53, DR_GO_TP53)
    [unlisted] = check_document(doc, yaml_file, baseline={})
    [listed] = check_document(doc, yaml_file, baseline={"modules/x.yaml": {"dr_go_only": {digest}}})
    [other] = check_document(doc, yaml_file, baseline={"modules/x.yaml": {"not_found": {digest}}})
    assert unlisted.blocking and not listed.blocking and other.blocking


def test_seed_outcome_adds_only_its_outcome_once(tmp_path, monkeypatch):
    from ai_gene_review.validation import quote_check

    doc = tmp_path / "doc.yaml"
    doc.write_text(yaml.safe_dump({"evidence": [
        {"source_id": TP53, "supporting_text": DR_GO_TP53},
        {"source_id": TP53, "supporting_text": "invented"},
    ]}))
    baseline_path = tmp_path / "baseline.yaml"
    baseline_path.write_text("entries: {}\n")
    monkeypatch.setattr(quote_check, "BASELINE_PATH", baseline_path)
    monkeypatch.setattr(quote_check, "default_files", lambda project_root=PROJECT_ROOT: [doc])
    monkeypatch.setattr(quote_check, "baseline_key", lambda path, project_root=PROJECT_ROOT: "doc.yaml")
    assert main(["--seed-outcome", "dr_go_only"]) == 0
    assert load_baseline() == {"doc.yaml": {"dr_go_only": {quote_digest(TP53, DR_GO_TP53)}}}
    # the invented quote still blocks; the seeded one is a warning
    assert main([str(doc)]) == 1
    with pytest.raises(SystemExit):
        main(["--seed-outcome", "dr_go_only"])
