"""Tests for the document-kind-independent quote check (issue #6021).

They run against frozen copies of real files (UniProt flat files, cached Reactome
entries, cached publications), so they exercise the same matcher validation uses.
"""

import subprocess
from pathlib import Path

import pytest
import yaml

from ai_gene_review.validation import reference_titles
from ai_gene_review.validation.quote_check import (
    Outcome,
    Quote,
    check_document,
    check_quote,
    default_files,
    files_with_quotes,
    iter_quotes,
    main,
    validate_quote_sources_exist,
)
from ai_gene_review.validation.supporting_text import build_supporting_text_validator
from ai_gene_review.validation.validation_report import ValidationReport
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
        ("GO:0005515", "anything", Outcome.NO_SOURCE),
        ("HPA:ENSG00000141510", "anything", Outcome.NO_SOURCE),
        ("UniProtKB:P04637", "anything", Outcome.NO_SOURCE),
        ("P04637", "anything", Outcome.NO_SOURCE),
        (None, "anything", Outcome.NO_SOURCE),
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


@pytest.mark.parametrize("reference_id", ["url:https://example.org/page", "https://example.org/page"])
def test_web_page_quote_is_checked_against_the_cached_page(tmp_path, reference_id):
    pubs = tmp_path / "publications"
    pubs.mkdir()
    (pubs / "url_https___example.org_page.md").write_text(
        "---\nreference_id: url:https://example.org/page\nextractor_version: 1\n"
        "url_source_version: 2\ntitle: A page\ncontent_type: url\n---\n\n"
        "# A page\n\n## Content\n\nZinc is bound here.\n"
    )
    outcomes = [
        check_quote(Quote("x", reference_id, text), project_root=tmp_path).outcome
        for text in ("Zinc is bound", "copper is bound")
    ]
    assert outcomes == [Outcome.VERIFIED, Outcome.NOT_FOUND]


def test_every_failure_blocks():
    """Nothing excuses a quote that is wrong, or that nothing can check."""
    doc = {"evidence": [
        {"source_id": TP53, "supporting_text": GOOD_TP53},
        {"source_id": TP53, "supporting_text": "a sentence that is in no UniProt record"},
        {"source_id": "file:does/not/exist.md", "supporting_text": "anything"},
        {"source_id": "GO:0005515", "supporting_text": "anything"},
        {"supporting_text": "a quote that names no source"},
    ]}
    assert [r.blocking for r in check_document(doc)] == [False, True, True, True, True]


def test_gene_review_quote_with_no_readable_source_is_an_error():
    """Gene reviews get the same rule; quotes other checks read are left to them."""
    report = ValidationReport(is_valid=True)
    validate_quote_sources_exist({"supported_by": [
        {"reference_id": "PDB:1C26", "supporting_text": "a structure title"},
        {"reference_id": "PDB:1C26"},
        {"reference_id": TP53, "supporting_text": "invented"},
        {"reference_id": "PMID:1", "supporting_text": "invented"},
        {"reference_id": "url:https://example.org", "supporting_text": "anything"},
        {"supporting_text": "a quote that names no source"},
    ]}, report)
    assert [i.path for i in report.issues] == [
        "supported_by[0].supporting_text", "supported_by[5].supporting_text"
    ]
    assert not report.is_valid


def test_main_exit_code(tmp_path: Path):
    good = tmp_path / "good.yaml"
    good.write_text(yaml.safe_dump({"evidence": [{"source_id": TP53, "supporting_text": GOOD_TP53}]}))
    bad = tmp_path / "bad.yaml"
    bad.write_text(yaml.safe_dump({"evidence": [{"source_id": TP53, "supporting_text": "invented"}]}))
    assert main([str(good)]) == 0
    assert main([str(bad)]) == 1


def test_wrong_reference_title_fails(tmp_path, monkeypatch, capsys):
    """Every file kind gets the title check, and the paper's own title passes it."""
    pubs = tmp_path / "publications"
    pubs.mkdir()
    (pubs / "PMID_1.md").write_text(
        "---\nreference_id: PMID:1\ntitle: The real title\ncontent_type: abstract_only\n---\n\n"
        "# The real title\n\n## Content\n\nText.\n"
    )
    validator = build_supporting_text_validator(pubs)
    monkeypatch.setattr(reference_titles, "build_supporting_text_validator", lambda _=None: validator)
    doc = tmp_path / "gocam-review.yaml"
    doc.write_text(yaml.safe_dump({"references": [{"id": "PMID:1", "title": "The real title"}]}))
    assert main([str(doc)]) == 0
    doc.write_text(yaml.safe_dump({"references": [{"id": "PMID:1", "title": "An invented title"}]}))
    assert main([str(doc)]) == 1
    assert "Reference title mismatch (PMID:1)" in capsys.readouterr().out


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """A git repository with one tracked, one new and one ignored file, and one of each other kind."""
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    quote = "supporting_text: q\n"
    for name, text in {
        ".gitignore": "ignored/\n",
        "modules/a.yaml": quote,
        "analysis/audit/deep/ledger.json": '{"supporting_text": "q"}',
        "genes/human/X/X-ai-review.yaml": quote,
        "genes/human/X/X-ai-review-CURATED.yaml": quote,
        "genes/human/X/X-goa.yaml": "rows: []\n",
        "new-kind/titles.yml": "- id: PMID:1\n  title: t\n",
        "ignored/b.yaml": quote,
        "tests/input/broken.yaml": quote,
        "pages/copy.yaml": quote,
        "signed_excerpts/PMID_1.yaml": "title: t\n",
        "notes.md": quote,
    }.items():
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text(text)
    subprocess.run(["git", "add", "modules"], cwd=tmp_path, check=True)
    return tmp_path


def test_default_scope_is_every_data_file_with_a_quote_or_title(repo: Path):
    """Files are found by content, so a new kind or folder needs no entry anywhere."""
    assert [p.relative_to(repo).as_posix() for p in default_files(repo)] == [
        "analysis/audit/deep/ledger.json",
        "genes/human/X/X-ai-review-CURATED.yaml",
        "modules/a.yaml",
        "new-kind/titles.yml",
    ]
    reviews = set(files_with_quotes(repo)) - set(default_files(repo))
    assert [p.name for p in reviews] == ["X-ai-review.yaml"]


def test_scope_outside_a_git_repository_is_an_error(tmp_path: Path):
    with pytest.raises(RuntimeError, match="git grep failed"):
        files_with_quotes(tmp_path)


def test_main_reads_json_and_several_yaml_documents(tmp_path: Path, capsys):
    (tmp_path / "a.json").write_text('[{"id": "PMID:1", "findings": [{"supporting_text": 5}]}, {"supporting_text": "x"}]')
    (tmp_path / "b.yaml").write_text("supporting_text: x\n---\nsupporting_text: y\n")
    (tmp_path / "bad.json").write_text("{")
    assert main([str(tmp_path / n) for n in ("a.json", "b.yaml", "bad.json")]) == 1
    out = capsys.readouterr().out
    assert "3 citing something that cannot be read" in out
    assert "bad.json: not valid JSON" in out


def test_quote_takes_the_nearest_enclosing_source():
    doc = {
        "id": "PMID:1",
        "claim": {"id": "claim-1", "evidence": {"supporting_text": "a"}},
        "other": {"reference_id": "PMID:2", "context": {"supporting_text": "b"}},
        "term": {"reference_id": "GO:0003677", "supporting_text": "c"},
    }
    assert [(q.reference_id, q.text) for q in iter_quotes(doc)] == [
        ("PMID:1", "a"), ("PMID:2", "b"), ("GO:0003677", "c")]


def test_main_reports_unparseable_yaml_and_fails(tmp_path: Path, capsys):
    bad = tmp_path / "broken.yaml"
    bad.write_text("key: [unclosed\n")
    assert main([str(bad)]) == 1
    out = capsys.readouterr().out
    assert "broken.yaml: not valid YAML" in out
    assert "; 1 unparseable file;" in out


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
