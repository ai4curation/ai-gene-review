"""Tests for the document-kind-independent quote check (issue #6021).

They run against frozen copies of real files (UniProt flat files, cached Reactome
entries, cached publications), so they exercise the same matcher validation uses.
"""

from pathlib import Path

import pytest
import yaml

from ai_gene_review.validation import reference_titles
from ai_gene_review.validation.local_source_text import PROJECT_ROOT
from ai_gene_review.validation.quote_check import (
    Outcome,
    Quote,
    check_document,
    check_quote,
    default_files,
    default_markdown_files,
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


def test_default_scope_covers_every_non_gene_review_kind():
    """The gate reaches shared review kinds, sidecars and shadow issues."""
    rel = {p.relative_to(PROJECT_ROOT).as_posix() for p in default_files()}
    for prefix in ("modules/", "interpro/panther/", "interpro/pfam/", "gocams/", "rules/", "projects/", "issues/", "rubrics/checklists/", "rubrics/examples/"):
        assert any(r.startswith(prefix) for r in rel), prefix
    assert not any(r.endswith("-ai-review.yaml") and r.startswith("genes/") for r in rel)
    assert not any("recapitulation-experiment" in r for r in rel)
    assert "genes/PSEPK/BenR/BenR-regulatory-evidence.yaml" in rel


def test_default_scope_reads_evidence_files_whatever_their_name(tmp_path: Path):
    quoted, plain = "supporting_text: q\n", "rows: []\n"
    for name, text in {
        "genes/human/X/X-any-name.yaml": quoted,
        "genes/human/X/X-titles.yaml": "references:\n- id: PMID:1\n  title: t\n",
        "genes/human/X/X-bioinformatics/results/y.yaml": quoted,
        "interpro/panther/F/F-notes.yaml": quoted,
        "genes/human/X/X-phylo.yaml": plain,
        "genes/human/X/X-ai-review.yaml": quoted,
    }.items():
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text(text)
    assert [p.relative_to(tmp_path).as_posix() for p in default_files(tmp_path)] == [
        "genes/human/X/X-any-name.yaml",
        "genes/human/X/X-bioinformatics/results/y.yaml",
        "genes/human/X/X-titles.yaml",
        "interpro/panther/F/F-notes.yaml",
    ]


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


@pytest.mark.parametrize(
    "page,status,message",
    [
        (f'A claim [source: {TP53} "{GOOD_TP53}"].', 0, "1 verified"),
        (f'Say [source: {TP53} "words the record does not have"].', 1, "line 1 ["),
        (f'Split [source: {TP53} "Nucleus.\nCytoplasm."].', 1, "1 malformed markdown marker;"),
        (f'Plain [{TP53} "words the record does not have"].', 0, "0 malformed markdown markers;"),
        (f'Plain [source: {TP53}] and ["no source"].', 0, "0 malformed markdown markers;"),
        ('Code `[source: PMID:N "words"]` quotes nothing.', 0, "0 verified"),
    ],
)
def test_main_checks_markdown_markers(tmp_path: Path, capsys, page, status, message):
    path = tmp_path / "page.md"
    path.write_text(page + "\n")
    assert main([str(path)]) == status
    assert message in capsys.readouterr().out


def test_default_markdown_scope(tmp_path: Path):
    marker = 'A [source: PMID:1 "b"].'
    checked = {
        "projects/P.md": marker,
        "projects/P/sub.md": marker,
        "genes/human/X/X-deep-research-manual.md": marker,
        "genes/human/X/X-bioinformatics/RESULTS.md": marker,
        "modules/m-notes.md": marker,
        "interpro/panther/PTHR1/PTHR1-notes.md": marker,
        "gocams/G/G-notes.md": marker,
        "rules/arba/R/R-notes.md": marker,
        "terms/t/t-notes.md": marker,
        "issues/tracker/1/shadow.md": marker,
    }
    skipped = {
        "projects/plain.md": 'A claim [PMID:1] and [UniProt FUNCTION; PMID:1 "b"].',
        "genes/human/X/X-notes.md": marker,
        "genes/human/X/X-pn-notes.md": marker,
        "genes/human/X/X-deep-research-falcon.md": marker,
        "genes/human/X/X-citations.md": marker,
        "publications/PMID_1.md": marker,
    }
    for name, text in {**checked, **skipped}.items():
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text(text)
    found = {p.relative_to(tmp_path).as_posix() for p in default_markdown_files(tmp_path)}
    assert found == set(checked)


@pytest.mark.parametrize(
    "entry,status,message",
    [
        ({"reference_id": TP53}, 0, "0 citations without"),
        ({"reference_id": "GO:0005515"}, 0, "0 citations without"),
        ({"note": "read by hand"}, 1, "claims[0].supported_by[0] names no source"),
        ("PMID:1", 1, "claims[0].supported_by[0] names no source"),
        ({"reference_id": "file:no/x.md", "supporting_text": " "}, 1, "cites file:no/x.md, which does not exist"),
        ({"reference_id": "file:does/not/exist.md"}, 1, "cites file:does/not/exist.md, which does not exist"),
    ],
)
def test_main_checks_citations_without_a_quote(tmp_path: Path, capsys, entry, status, message):
    path = tmp_path / "claims.yaml"
    path.write_text(yaml.safe_dump({"claims": [{"statement": "s", "supported_by": [entry]}]}))
    assert main([str(path)]) == status
    assert message in capsys.readouterr().out


@pytest.mark.parametrize(
    "source",
    [{"reference_id": TP53}, {"file_path": "genes/human/TP53/TP53-uniprot.txt", "line": 1}],
)
@pytest.mark.parametrize("excerpt,status", [("Nucleus. Cytoplasm.", 0), ("no such words", 1)])
def test_main_checks_checklist_excerpts(tmp_path: Path, source, excerpt, status):
    path = tmp_path / "x.checklist.yaml"
    path.write_text(yaml.safe_dump({"check": {"evidence": [{**source, "excerpt": excerpt}]}}))
    assert main([str(path)]) == status


def test_main_reports_an_excerpt_that_names_no_source(tmp_path: Path, capsys):
    path = tmp_path / "x.checklist.yaml"
    path.write_text(yaml.safe_dump({"check": {"evidence": [{"command": "ls", "excerpt": "words"}]}}))
    assert main([str(path)]) == 1
    assert "the quote names no source" in capsys.readouterr().out


@pytest.mark.parametrize(
    "page,status",
    [
        # plain citations and other brackets are never errors, quotation or not
        ('[SGD: "a b c"]', 0),
        ('["a b c" PMID:1]', 0),
        ('["a b\nc"]', 0),
        ('[PMID:1, "a b c"](https://example.org)', 0),
        ("[source: PMID:1]", 0),
        ("[source: UniProt,\nPMID:1]", 0),
        # a page that uses the marker has it checked
        ('[source: file:no/x.md "2-[5-amino-4-"]', 1),
        ('[source: PMID:1 "a b\nc"]', 1),
        ('[source: "a b c"]', 1),
    ],
)
def test_only_markers_are_checked(tmp_path: Path, page, status):
    path = tmp_path / "page.md"
    path.write_text(page + "\n")
    assert main([str(path)]) == status
