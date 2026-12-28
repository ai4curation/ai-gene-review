"""Tests for the deterministic quote repair classifier."""

import importlib
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from ai_gene_review.tools.review_row_edit import RowEditError
from ai_gene_review.validation.local_source_text import PROJECT_ROOT, quote_digest
from ai_gene_review.validation.lrv_upgrade_baseline import write_baseline
from ai_gene_review.tools.quote_repair import (
    Decision,
    RepairClass,
    Listed,
    _listed_failures,
    app,
    apply_to_data,
    apply_to_text,
    load_requotes,
    match_quote,
    scan_file,
    sibling_source,
    unsupported_claims,
)

SOURCE = (
    "Alpha kinase binds ATP in the cytosol and phosphorylates beta protein at serine 45. "
    "In a separate experiment, loss of gamma did not reduce growth of the mutant cells. "
    "The “delta” complex\nassembles near co\u2011factor sites on the outer membrane of mitochondria."
)
RECORD = """ID   TST_HUMAN               Reviewed;         100 AA.
AC   P12345; Q99999;
DE   RecName: Full=Testase;
CC   -!- FUNCTION: Hydrolyzes test substrates in the
CC       cytosol. {ECO:0000269|PubMed:1}.
DR   GO; GO:0005829; C:cytosol; IDA:UniProtKB.
"""


@pytest.mark.parametrize(
    "quote,expected",
    [
        # whitespace and unicode differences only
        ('The "delta" complex assembles near co-factor sites', "The “delta” complex assembles near co\u2011factor sites"),
        # cut inside a word: completed from the source
        ("Alpha kinase binds ATP in the cyto", "Alpha kinase binds ATP in the cytosol"),
    ],
)
def test_exact(quote, expected):
    match = match_quote(quote, [SOURCE])
    assert match.repair is RepairClass.EXACT
    assert match.passage == expected


def test_best_match_is_source_text():
    quote = "Alpha kinase binds ATP in cytosol and phosphorylates beta protein at serine 45"
    match = match_quote(quote, [SOURCE])
    assert match.repair is RepairClass.BEST_MATCH
    assert match.passage in SOURCE


@pytest.mark.parametrize(
    "quote,reason",
    [
        ("Alpha kinase binds ATP in the cytosol and phosphorylates beta protein at serine 46", "number"),
        ("In a separate experiment, loss of gamma did reduce growth of the mutant cells", "polarity"),
        ("Zeta is a transporter of unrelated ions in the plant vacuole", "below_threshold"),
        ("Alpha kinase loves ATP", "too_short"),
        ("Alpha kinase binds ATP in the nucleus and phosphorylates beta protein at serine 45", "substitution"),
    ],
)
def test_no_clear_match(quote, reason):
    match = match_quote(quote, [SOURCE])
    assert match.repair is RepairClass.NO_MATCH
    assert match.reason == reason


def test_two_different_equally_good_passages_are_ambiguous():
    source = "Purified protein often binds DNA in the nucleus here. Purified protein rarely binds DNA in the nucleus here."
    match = match_quote("Purified protein binds DNA in the nucleus here", [source])
    assert (match.repair, match.reason) == (RepairClass.NO_MATCH, "ambiguous")


def test_parts_must_come_from_one_text():
    quote = "Alpha kinase binds ATP ... Omega synthase needs zinc"
    first, second = "Alpha kinase binds ATP.", "Omega synthase needs zinc."
    assert match_quote(quote, [first, second]).repair is RepairClass.NO_MATCH
    assert match_quote(quote, [f"{first} {second}"]).repair is RepairClass.EXACT


def test_quote_cut_inside_run_together_table_cells_takes_the_whole_token():
    match = match_quote("COL6A1Collagen, type VI", ["x 0.640NDCOL6A1Collagen, type VI1.5 y"])
    assert match.passage == "0.640NDCOL6A1Collagen, type VI1.5"


def test_provenance_quote_is_checked_and_its_real_file_reported(repo):
    path = repo / "genes/human/TST/TST-ai-review.yaml"
    (path.parent / "TST-notes.md").write_text("Entirely different words about plants.")
    item = {"reference_id": "file:human/TST/TST-notes.md",
            "supporting_text": "loss of gamma did not reduce growth of the mutant cells"}
    path.write_text(yaml.safe_dump({"id": "P12345", "knowledge_gaps": [{"provenance": [item]}]}))
    [decision] = scan_file(path, repo, {})
    assert decision.repair is RepairClass.REPOINT
    assert decision.new_reference_id == "file:human/TST/TST-deep-research.md"


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """A one-gene repository with a cached UniProt record and a deep-research file."""
    gene = tmp_path / "genes/human/TST"
    gene.mkdir(parents=True)
    (gene / "TST-uniprot.txt").write_text(RECORD)
    (gene / "TST-deep-research.md").write_text(SOURCE)

    def row(term, ref, text):
        return {"term": {"id": term, "label": term}, "evidence_type": "IEA",
                "review": {"action": "ACCEPT", "supported_by": [{"reference_id": ref, "supporting_text": text}]}}

    review = {
        "id": "P12345",
        "references": [{"id": "GO_REF:0000033", "title": "t", "findings": [
            {"statement": "s", "supporting_text": "method text"}]}],
        "existing_annotations": [
            row("GO:1", "UniProtKB:P12345", "Hydrolyzes test substrates in the cytosol"),
            row("GO:2", "UniProt:P12345", "Something never written there"),
            row("GO:3", "GO_REF:0000033", "method text"),
            row("GO:4", "UniProtKB:P12345", "RecName: Full=Testase"),
            row("GO:5", "UniProtKB:P12345", "GO:0005829; C:cytosol; IDA:UniProtKB"),
            row("GO:6", "file:human/TST/TST-deep-research.md", "Invented sentence that nobody ever wrote in any file"),
        ],
    }
    (gene / "TST-ai-review.yaml").write_text(yaml.safe_dump(review, sort_keys=False))
    return tmp_path


def test_scan_and_apply(repo):
    path = repo / "genes/human/TST/TST-ai-review.yaml"
    decisions = scan_file(path, repo, {}, Listed(local=frozenset({"genes/human/TST/TST-ai-review.yaml"})))
    by_path = {d.path: d for d in decisions}
    rows = [by_path[f"existing_annotations[{i}].review.supported_by[0].supporting_text"] for i in range(6)]
    assert [d.repair for d in rows] == [
        RepairClass.UNIPROT_TO_FILE,
        RepairClass.UNIPROT_NO_MATCH,
        RepairClass.GO_REF,
        RepairClass.LABEL_ONLY,
        RepairClass.DR_GO_ONLY,
        RepairClass.NO_MATCH,
    ]
    assert rows[0].new_reference_id == "file:human/TST/TST-uniprot.txt"

    before = yaml.safe_load(path.read_text())
    after = apply_to_data(before, decisions)
    assert before == yaml.safe_load(path.read_text())
    assert after["references"][0]["findings"] == [{"statement": "s"}]
    claims = unsupported_claims(before, after, repo)
    assert {(c.term_id, c.cause) for c in claims} == {
        ("GO:2", "no_quote_left"), ("GO:3", "no_quote_left"), ("GO:4", "no_quote_left"),
        ("GO:5", "no_quote_left"), ("GO:6", "no_quote_left"),
    }


def test_apply_handles_aliased_lists():
    data = yaml.safe_load(
        "existing_annotations:\n- review:\n    supported_by: &a\n    - {reference_id: 'GO_REF:1', supporting_text: x}\n"
        "    - {reference_id: 'PMID:1', supporting_text: y}\n- review:\n    supported_by: *a\n"
    )
    decisions = [
        Decision("f", f"existing_annotations[{i}].review.supported_by[0].supporting_text", "GO_REF:1", "x", RepairClass.GO_REF)
        for i in range(2)
    ]
    after = apply_to_data(data, decisions)
    for row in after["existing_annotations"]:
        assert row["review"]["supported_by"] == [{"reference_id": "PMID:1", "supporting_text": "y"}]


def test_cli_dry_run_writes_report_and_leaves_reviews_alone(repo):
    review = repo / "genes/human/TST/TST-ai-review.yaml"
    before = review.read_bytes()
    out = repo / "out"
    result = CliRunner().invoke(app, ["dry-run", "--root", str(repo), "--output-dir", str(out), "--jobs", "1"])
    assert result.exit_code == 0, result.output
    assert review.read_bytes() == before
    report = yaml.safe_load((out / "summary.yaml").read_text())
    assert report["places_by_class"]["uniprot_to_file"] == 1


def test_requote_must_be_in_the_cited_source(repo):
    path = repo / "genes/human/TST/TST-ai-review.yaml"
    file = "genes/human/TST/TST-ai-review.yaml"
    listed = Listed(local=frozenset({file}))
    key = (file, "file:human/TST/TST-deep-research.md", "Invented sentence that nobody ever wrote in any file")
    passage = "Alpha kinase binds ATP in the cytosol"
    decision = scan_file(path, repo, {}, listed, {key: passage})[-1]
    assert (decision.repair, decision.new_text) == (RepairClass.REQUOTE, passage)
    with pytest.raises(ValueError, match="not_found"):
        scan_file(path, repo, {}, listed, {key: "Alpha kinase binds GTP in the nucleus"})


def test_requote_that_matches_no_quote_is_an_error(repo):
    file = "genes/human/TST/TST-ai-review.yaml"
    key = (file, "file:human/TST/TST-deep-research.md", "Invented sentence that nobody ever wrote in any fil")
    with pytest.raises(ValueError, match="that were not used"):
        scan_file(repo / file, repo, {}, Listed(local=frozenset({file})), {key: "Alpha kinase binds ATP in the cytosol"})


def test_requote_on_a_removal_path_is_an_error(repo):
    file = "genes/human/TST/TST-ai-review.yaml"
    review, ref, text = repo / file, "file:human/TST/TST-uniprot.txt", "DR   GO; GO:0005829; C:cytosol; IDA:UniProtKB."
    review.write_text(yaml.safe_dump({"existing_annotations": [
        {"review": {"supported_by": [{"reference_id": ref, "supporting_text": text}]}}
    ]}))
    listed = Listed(local=frozenset({file}))
    decision = scan_file(review, repo, {}, listed)[0]
    assert decision.repair is RepairClass.DR_GO_ONLY
    with pytest.raises(ValueError, match="that were not used"):
        scan_file(review, repo, {}, listed, {(file, ref, " ".join(text.split())): "Hydrolyzes test substrates"})


@pytest.mark.parametrize("name,files,fails", [("TST", None, False), ("TSS", None, True), ("TST", ["other"], True)])
def test_requote_for_a_file_that_is_not_repaired_is_an_error(repo, name, files, fails):
    file = f"genes/human/{name}/{name}-ai-review.yaml"
    chosen = repo / "requotes.yaml"
    chosen.write_text(yaml.safe_dump([{"file": file, "reference_id": "PMID:1", "text": "a  b", "passage": "c"}]))
    if fails:
        with pytest.raises(ValueError, match="nothing to repair"):
            load_requotes(chosen, files, repo)
    else:
        assert load_requotes(chosen, files, repo) == {(file, "PMID:1", "a b"): "c"}


def test_requote_takes_precedence_over_an_automatic_match(repo):
    file = "genes/human/TST/TST-ai-review.yaml"
    review, ref = repo / file, "file:human/TST/TST-deep-research.md"
    near = "Alpha kinase binds ATP in cytosol and phosphorylates beta protein at serine 45"
    review.write_text(yaml.safe_dump({"existing_annotations": [
        {"review": {"supported_by": [{"reference_id": ref, "supporting_text": near}]}}
    ]}))
    listed, passage = Listed(local=frozenset({file})), "loss of gamma did not reduce growth of the mutant cells"
    assert scan_file(review, repo, {}, listed)[0].repair is RepairClass.BEST_MATCH
    decision = scan_file(review, repo, {}, listed, {(file, ref, near): passage})[0]
    assert (decision.repair, decision.new_text) == (RepairClass.REQUOTE, passage)


REVIEW_TEXT = """\
# header
references:
- id: UniProtKB:P12345
  title: t
  findings:
  - supporting_text: Hydrolyzes test substrates in the
      cytosol
    statement: s
  - statement: only
    supporting_text: "gone"
existing_annotations:
- term: {id: GO:1, label: x}
  review:
    supported_by: &id001
    - reference_id: UniProtKB:P12345
      supporting_text: |
        Hydrolyzes test substrates
    # a comment
    - supporting_text: gone
      reference_id: GO_REF:1
    action: ACCEPT
- review:
    action: ACCEPT
    supported_by: *id001
- review:
    action: REMOVE
    supported_by: &id002
    - reference_id: GO_REF:1
      supporting_text: gone
- review:
    action: ACCEPT
    supported_by: *id002
core_functions: []
"""


def test_apply_to_text_changes_only_the_affected_values():
    new = "file:human/TST/TST-uniprot.txt"
    row = "existing_annotations[{}].review.supported_by[{}].supporting_text"

    def convert(path, text):
        return Decision("f", path, "UniProtKB:P12345", text, RepairClass.UNIPROT_TO_FILE, text, new)

    def drop(path):
        return Decision("f", path, "GO_REF:1", "gone", RepairClass.GO_REF)

    first = "Hydrolyzes test substrates in the cytosol"
    decisions = [
        convert("references[0].findings[0].supporting_text", first),
        drop("references[0].findings[1].supporting_text"),
        *(convert(row.format(i, 0), "Hydrolyzes test substrates\n") for i in (0, 1)),
        *(drop(row.format(i, j)) for i, j in ((0, 1), (1, 1), (2, 0), (3, 0))),
    ]
    assert apply_to_text(REVIEW_TEXT, decisions) == """\
# header
references:
- id: file:human/TST/TST-uniprot.txt
  title: t
  findings:
  - supporting_text: Hydrolyzes test substrates in the
      cytosol
    statement: s
  - statement: only
existing_annotations:
- term: {id: GO:1, label: x}
  review:
    supported_by: &id001
    - reference_id: file:human/TST/TST-uniprot.txt
      supporting_text: |
        Hydrolyzes test substrates
    # a comment
    action: ACCEPT
- review:
    action: ACCEPT
    supported_by: *id001
- review:
    action: REMOVE
- review:
    action: ACCEPT
core_functions: []
"""


def test_cli_apply_repairs_in_place(repo):
    file = "genes/human/TST/TST-ai-review.yaml"
    (repo / "conf").mkdir()
    (repo / "conf/local_quote_baseline.yaml").write_text(yaml.safe_dump({"entries": {file: ["x"]}}))
    result = CliRunner().invoke(app, ["apply", str(repo / file), "--root", str(repo), "--jobs", "1"])
    assert result.exit_code == 0, result.output
    rows = yaml.safe_load((repo / file).read_text())["existing_annotations"]
    assert [len(r["review"].get("supported_by", [])) for r in rows] == [1, 0, 0, 0, 0, 0]
    assert scan_file(repo / file, repo, {}, Listed(local=frozenset({file}))) == []


def test_near_verbatim_uniprot_quote_is_repaired_from_the_record(repo):
    path = repo / "genes/human/TST/TST-ai-review.yaml"
    quote = "Efficiently hydrolyzes test substrates in the cytosol"
    item = {"reference_id": "UniProtKB:P12345", "supporting_text": quote}
    path.write_text(yaml.safe_dump({"id": "P12345", "core_functions": [{"supported_by": [item]}]}))
    [decision] = scan_file(path, repo, {})
    assert decision.repair is RepairClass.BEST_MATCH
    assert decision.new_text == "Hydrolyzes test substrates in the cytosol."
    assert decision.new_reference_id == "file:human/TST/TST-uniprot.txt"


def test_label_only_claim_is_reported(repo):
    path = repo / "genes/human/TST/TST-ai-review.yaml"
    before = {"core_functions": [{"supported_by": [
        {"reference_id": "UniProtKB:P12345", "supporting_text": "RecName: Full=Testase"}]}]}
    after = {"core_functions": [{"supported_by": [
        {"reference_id": "file:human/TST/TST-uniprot.txt", "supporting_text": "RecName: Full=Testase"}]}]}
    assert [c.cause for c in unsupported_claims(before, after, repo, str(path))] == ["label_only"]


def test_flow_mapping_is_refused_not_misread():
    text = "references:\n- id: GO_REF:1\n  findings:\n  - {statement: s, supporting_text: x}\n"
    decision = Decision("f", "references[0].findings[0].supporting_text", "GO_REF:1", "x", RepairClass.GO_REF)
    with pytest.raises(RowEditError):
        apply_to_text(text, [decision])


def test_prune_drops_only_what_no_longer_fails(repo):
    file = "genes/human/TST/TST-ai-review.yaml"
    source = "file:human/TST/TST-deep-research.md"
    failing = quote_digest(source, "Invented sentence that nobody ever wrote in any file")
    passing = quote_digest(source, "Alpha kinase binds ATP in the cytosol")
    (repo / "conf").mkdir()
    local, literature = repo / "conf/local_quote_baseline.yaml", repo / "conf/lrv_upgrade_baseline.yaml"
    listed = {file: sorted([failing, passing]), "genes/human/GONE/GONE-ai-review.yaml": ["0" * 16]}
    local.write_text("# header\n" + yaml.safe_dump({"entries": listed}))
    write_baseline([], literature, "2026-01-01", "2026-02-01", 0)
    result = CliRunner().invoke(app, ["prune", "--root", str(repo), "--jobs", "1"])
    assert result.exit_code == 0, result.output
    assert local.read_text().startswith("# header\n")
    assert yaml.safe_load(local.read_text()) == {"entries": {file: [failing]}}


@pytest.mark.parametrize("name", ["local_quote_baseline"])
def test_prune_uses_the_same_definition_of_failing_as_the_baseline_script(repo, name, monkeypatch):
    """The baseline script scans the real repository, so both are compared on real reviews."""
    monkeypatch.syspath_prepend(str(PROJECT_ROOT / "scripts"))
    scan = importlib.import_module(name).scan
    entries = yaml.safe_load((PROJECT_ROOT / f"conf/{name}.yaml").read_text())["entries"] or {}
    for file in list(entries)[:5]:
        _, failures = scan(PROJECT_ROOT / file)
        assert _listed_failures(file, True, PROJECT_ROOT) == {quote_digest(ref, text) for _, ref, text, _ in failures}


def test_best_match_ends_with_one_full_stop():
    source = "Testase hydrolyzes many different test substrates inside the cytosol.. Next sentence."
    match = match_quote("Testase hydrolyses many different test substrates inside the cytosol.", [source])
    assert match.passage.endswith("the cytosol.")


def test_sibling_source_prefers_the_record_and_ignores_notes(repo):
    gene = repo / "genes" / "human" / "TST"
    quote = "Hydrolyzes test substrates in the cytosol."
    review = gene / "TST-ai-review.yaml"
    prose = ("TST-notes.md", "TST-deep-research-manual.md", "TST-deep-research-claudecode.md", "TST-deep-research-codex.md")
    for name in (*prose, "TST-deep-research-falcon.md"):
        (gene / name).write_text(quote)
    assert sibling_source(quote, review, repo) == "file:human/TST/TST-uniprot.txt"
    (gene / "TST-uniprot.txt").unlink()
    assert sibling_source(quote, review, repo) == "file:human/TST/TST-deep-research-falcon.md"
    (gene / "TST-deep-research-falcon.md").unlink()
    assert sibling_source(quote, review, repo) == ""


@pytest.mark.parametrize("original,ids", [("UniProt:P12345", ["UniProt:P12345", "file:x"]), ("PMID:1", ["file:x"])])
def test_reference_entry_named_by_an_annotation_is_kept(original, ids):
    text = (
        f"existing_annotations:\n- original_reference_id: {original}\n"
        "references:\n- id: UniProt:P12345\n  title: Testase\n  findings:\n"
        "  - statement: s\n    supporting_text: some quoted text\n"
        "  reference_review:\n    relevance: HIGH\n"
    )
    decision = Decision(
        "f", "references[0].findings[0].supporting_text", "UniProt:P12345", "some quoted text",
        RepairClass.UNIPROT_TO_FILE, "some quoted text", "file:x",
    )
    references = yaml.safe_load(apply_to_text(text, [decision]))["references"]
    assert [r["id"] for r in references] == ids
    assert {r["title"] for r in references} == {"Testase"}
    assert ["findings" in r for r in references] == [False] * (len(ids) - 1) + [True]
    assert ["reference_review" in r for r in references] == [True] + [False] * (len(ids) - 1)
