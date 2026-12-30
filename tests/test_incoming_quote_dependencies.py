from pathlib import Path

import pytest
import yaml

from ai_gene_review.validation.incoming_quote_dependencies import (
    IncomingIssue,
    IncomingQuoteResult,
    SourceChange,
    check_incoming_quotes,
    format_issue,
    parse_name_status_z,
    reference_ids_for_source,
)
from ai_gene_review.validation.quote_check import Outcome
from ai_gene_review.validation.supporting_text import build_supporting_text_validator


def _write_yaml(path: Path, data: dict) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return path


def _write_text(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _record(reference_id: str, supporting_text: str) -> dict:
    return {
        "evidence": [
            {
                "source_id": reference_id,
                "supporting_text": supporting_text,
            }
        ]
    }


def _only_quote_results(issues: list[IncomingIssue]) -> list[IncomingQuoteResult]:
    results = []
    for issue in issues:
        assert isinstance(issue, IncomingQuoteResult)
        results.append(issue)
    return results


def test_edit_changed_family_review_rechecks_unchanged_gene_quote(tmp_path: Path):
    source = _write_text(
        tmp_path / "interpro/panther/PTHR43323/PTHR43323-review.yaml",
        "The revised family review no longer contains the old ERG13 sentence.",
    )
    record = _write_yaml(
        tmp_path / "genes/CANAL/ERG13/ERG13-ai-review.yaml",
        _record(
            "file:interpro/panther/PTHR43323/PTHR43323-review.yaml",
            "Every reviewed recipient retains this IBA: ERG13 (yeast), hcs1 (SCHPO).",
        ),
    )

    issues = check_incoming_quotes(
        [SourceChange("M", source.relative_to(tmp_path))],
        project_root=tmp_path,
        citing_files=[record],
    )

    assert len(issues) == 1
    issue = _only_quote_results(issues)[0]
    assert issue.record_path == Path("genes/CANAL/ERG13/ERG13-ai-review.yaml")
    assert issue.changed_source == Path(
        "interpro/panther/PTHR43323/PTHR43323-review.yaml"
    )
    assert issue.result.quote.path == "evidence[0].supporting_text"
    assert issue.result.outcome is Outcome.NOT_FOUND
    assert (
        "changed source interpro/panther/PTHR43323/PTHR43323-review.yaml"
        in format_issue(issue)
    )


def test_deleted_local_source_reports_the_citing_slot(tmp_path: Path):
    record = _write_yaml(
        tmp_path / "modules/demo.yaml",
        _record("file:genes/human/TP53/TP53-notes.md", "quoted evidence"),
    )

    issues = check_incoming_quotes(
        [SourceChange("D", Path("genes/human/TP53/TP53-notes.md"))],
        project_root=tmp_path,
        citing_files=[record],
    )

    assert [
        (issue.record_path, issue.changed_source, issue.result.outcome)
        for issue in _only_quote_results(issues)
    ] == [
        (
            Path("modules/demo.yaml"),
            Path("genes/human/TP53/TP53-notes.md"),
            Outcome.UNRESOLVED,
        )
    ]


def test_renamed_local_source_checks_the_old_and_new_aliases(tmp_path: Path):
    old = Path("interpro/panther/PTHR1/old-review.yaml")
    new = Path("interpro/panther/PTHR1/new-review.yaml")
    _write_text(tmp_path / new, "new quote")
    stale = _write_yaml(
        tmp_path / "modules/stale.yaml", _record(f"file:{old}", "old quote")
    )
    current = _write_yaml(
        tmp_path / "modules/current.yaml", _record(f"file:{new}", "new quote")
    )

    issues = check_incoming_quotes(
        [SourceChange("R100", old, new)],
        project_root=tmp_path,
        citing_files=[stale, current],
    )

    assert len(issues) == 1
    issue = _only_quote_results(issues)[0]
    assert issue.record_path == Path("modules/stale.yaml")
    assert issue.result.outcome is Outcome.UNRESOLVED


def test_gene_local_file_aliases_match_both_legal_spellings(tmp_path: Path):
    source = _write_text(tmp_path / "genes/human/TP53/TP53-uniprot.txt", "new uniprot")
    short = _write_yaml(
        tmp_path / "modules/short.yaml",
        _record("file:human/TP53/TP53-uniprot.txt", "old uniprot"),
    )
    long = _write_yaml(
        tmp_path / "modules/long.yaml",
        _record("file:genes/human/TP53/TP53-uniprot.txt", "old uniprot"),
    )

    issues = check_incoming_quotes(
        [SourceChange("M", source.relative_to(tmp_path))],
        project_root=tmp_path,
        citing_files=[short, long],
    )

    assert {issue.record_path for issue in issues} == {
        Path("modules/short.yaml"),
        Path("modules/long.yaml"),
    }
    assert reference_ids_for_source(source, tmp_path) >= {
        "file:human/TP53/TP53-uniprot.txt",
        "file:genes/human/TP53/TP53-uniprot.txt",
    }


def test_publication_and_reactome_cache_changes_use_existing_matchers(tmp_path: Path):
    publication = _write_text(
        tmp_path / "publications/PMID_1234.md",
        "---\nreference_id: PMID:1234\n---\n\nThis is the new abstract.\n",
    )
    reactome = _write_text(
        tmp_path / "reactome/R-HSA-1234.md",
        "# Revised pathway\n\nThis is the revised reaction summary.\n",
    )
    pub_record = _write_yaml(
        tmp_path / "modules/pub.yaml", _record("PMID:1234", "old abstract")
    )
    reactome_record = _write_yaml(
        tmp_path / "modules/reactome.yaml",
        _record("Reactome:R-HSA-1234", "old reaction"),
    )

    issues = check_incoming_quotes(
        [
            SourceChange("M", publication.relative_to(tmp_path)),
            SourceChange("M", reactome.relative_to(tmp_path)),
        ],
        project_root=tmp_path,
        citing_files=[pub_record, reactome_record],
    )

    assert {(i.record_path, i.changed_source) for i in issues} == {
        (Path("modules/pub.yaml"), Path("publications/PMID_1234.md")),
        (Path("modules/reactome.yaml"), Path("reactome/R-HSA-1234.md")),
    }


def test_noncanonical_reference_id_spellings_are_matched(tmp_path: Path):
    publication = _write_text(
        tmp_path / "publications/PMID_28132884.md",
        "---\nreference_id: PMID:28132884\n---\n\nnew abstract\n",
    )
    reactome = _write_text(
        tmp_path / "reactome/R-HSA-2454264.md",
        "new Reactome pathway",
    )
    pub_record = _write_yaml(
        tmp_path / "gocams/model/model-review.yaml",
        _record("PMID: 28132884", "old abstract"),
    )
    reactome_record = _write_yaml(
        tmp_path / "genes/human/RLBP1/RLBP1-ai-review.yaml",
        _record("reactome:R-HSA-2454264", "old pathway"),
    )

    issues = check_incoming_quotes(
        [
            SourceChange("M", publication.relative_to(tmp_path)),
            SourceChange("M", reactome.relative_to(tmp_path)),
        ],
        project_root=tmp_path,
        citing_files=[pub_record, reactome_record],
    )

    assert {(i.record_path, i.changed_source) for i in issues} == {
        (Path("gocams/model/model-review.yaml"), Path("publications/PMID_28132884.md")),
        (
            Path("genes/human/RLBP1/RLBP1-ai-review.yaml"),
            Path("reactome/R-HSA-2454264.md"),
        ),
    }


def test_deleted_doi_cache_finds_underscore_alias(tmp_path: Path):
    source = Path("publications/DOI_10.1096_fasebj.25.1_supplement.714.2.md")
    record = _write_yaml(
        tmp_path / "modules/doi.yaml",
        _record("DOI:10.1096/fasebj.25.1_supplement.714.2", "old abstract"),
    )

    issues = check_incoming_quotes(
        [SourceChange("D", source)],
        project_root=tmp_path,
        citing_files=[record],
    )

    assert len(issues) == 1
    issue = _only_quote_results(issues)[0]
    assert issue.record_path == Path("modules/doi.yaml")
    assert issue.changed_source == source
    assert issue.result.outcome is Outcome.UNRESOLVED


def test_deleted_publication_cache_is_not_refetched(tmp_path: Path, monkeypatch):
    class Validator:
        def validate(self, text: str, reference_id: str):  # pragma: no cover
            raise AssertionError(f"refetched {reference_id}: {text}")

    monkeypatch.setattr(
        "ai_gene_review.validation.incoming_quote_dependencies.build_supporting_text_validator",
        lambda publications: (Validator(), publications),
    )
    source = Path("publications/PMID_1234.md")
    record = _write_yaml(
        tmp_path / "modules/pub.yaml",
        _record("PMID:1234", "old abstract"),
    )

    issues = check_incoming_quotes(
        [SourceChange("D", source)],
        project_root=tmp_path,
        citing_files=[record],
    )

    assert len(issues) == 1
    issue = _only_quote_results(issues)[0]
    assert issue.result.outcome is Outcome.UNRESOLVED
    assert "deleted cache publications/PMID_1234.md" in issue.result.detail


def _bundle(reference_id: str, *excerpts: str) -> str:
    return yaml.safe_dump(
        {"reference_id": reference_id, "excerpts": [{"text": text} for text in excerpts]}
    )


@pytest.mark.parametrize(
    "stem,reference_id",
    [("PMID_1234", "PMID:1234"), ("DOI_10.1096_a.25.1_supplement.7", "DOI:10.1096/a.25.1_supplement.7")],
)
@pytest.mark.parametrize("status", ["M", "D"])
def test_signed_excerpt_change_rechecks_the_quotes_it_verified(
    tmp_path: Path, monkeypatch, stem: str, reference_id: str, status: str
):
    """Editing or deleting a bundle rechecks its reference's quotes, and only those."""
    quote = "A passage found only in the full text."
    _write_text(
        tmp_path / f"publications/{stem}.md",
        f"---\nreference_id: {reference_id}\ntitle: A paper\ncontent_type: abstract_only\n---\n\nAbstract.\n",
    )
    bundle = _write_text(tmp_path / f"signed_excerpts/{stem}.yaml", _bundle(reference_id, quote))
    citing = _write_yaml(
        tmp_path / "genes/human/AAA/AAA-ai-review.yaml", _record(reference_id, quote)
    )
    unrelated = _write_yaml(
        tmp_path / "genes/human/BBB/BBB-ai-review.yaml", _record("PMID:99", "never checked")
    )

    def fresh_validator(publications: Path):
        """Build the real validator, reading this test's bundles, for each check."""
        build_supporting_text_validator.cache_clear()  # a CI run starts cold
        validator, publications = build_supporting_text_validator(publications)
        validator.config.signed_excerpts_dir = tmp_path / "signed_excerpts"
        return validator, publications

    monkeypatch.setattr(
        "ai_gene_review.validation.incoming_quote_dependencies.build_supporting_text_validator",
        fresh_validator,
    )

    def check() -> list[IncomingQuoteResult]:
        return _only_quote_results(
            check_incoming_quotes(
                [SourceChange(status, bundle.relative_to(tmp_path))],
                project_root=tmp_path,
                citing_files=[citing, unrelated],
            )
        )

    assert check() == []
    if status == "D":
        bundle.unlink()
    else:
        bundle.write_text(_bundle(reference_id, "Another passage."), encoding="utf-8")
    issues = check()
    assert [(i.record_path, i.changed_source, i.result.outcome) for i in issues] == [
        (
            Path("genes/human/AAA/AAA-ai-review.yaml"),
            Path(f"signed_excerpts/{stem}.yaml"),
            Outcome.NOT_FOUND,
        )
    ]


def test_changed_snapshot_source_is_excluded(tmp_path: Path):
    source = _write_text(
        tmp_path / "recapitulation-experiment/source.md",
        "changed",
    )
    record = _write_yaml(
        tmp_path / "modules/affected.yaml",
        _record("file:recapitulation-experiment/source.md", "old"),
    )

    issues = check_incoming_quotes(
        [SourceChange("M", source.relative_to(tmp_path))],
        project_root=tmp_path,
        citing_files=[record],
    )

    assert issues == []


def test_unaffected_consumers_are_not_rechecked(tmp_path: Path):
    changed = _write_text(tmp_path / "sources/changed.md", "changed")
    unchanged = _write_text(tmp_path / "sources/unchanged.md", "unchanged")
    affected = _write_yaml(
        tmp_path / "modules/affected.yaml",
        _record("file:sources/changed.md", "changed"),
    )
    unrelated_broken = _write_yaml(
        tmp_path / "modules/unrelated.yaml",
        _record("file:sources/unchanged.md", "invented quote"),
    )

    assert (
        check_incoming_quotes(
            [SourceChange("M", changed.relative_to(tmp_path))],
            project_root=tmp_path,
            citing_files=[affected, unrelated_broken],
        )
        == []
    )
    assert unchanged.read_text() == "unchanged"


@pytest.mark.parametrize("prefix", ["", "url:"])
def test_changed_web_page_rechecks_quotes_under_either_spelling(tmp_path: Path, prefix: str):
    page = _write_text(
        tmp_path / "publications/url_https___example.org_page.md",
        "---\nreference_id: url:https://example.org/page\nextractor_version: 1\n"
        "url_source_version: 2\ntitle: A page\ncontent_type: url\n---\n\n# A page\n\n## Content\n\nNew text.\n",
    )
    review = _write_yaml(
        tmp_path / "genes/human/X/X-ai-review.yaml",
        _record(f"{prefix}https://example.org/page", "old text"),
    )

    issues = check_incoming_quotes(
        [SourceChange("M", page.relative_to(tmp_path))], project_root=tmp_path, citing_files=[review]
    )

    assert [i.record_path for i in issues] == [Path("genes/human/X/X-ai-review.yaml")]


def test_broken_incoming_quotes_block_and_snapshots_are_excluded(tmp_path: Path):
    source = _write_text(tmp_path / "sources/changed.md", "changed")
    module = _write_yaml(
        tmp_path / "modules/m.yaml", _record("file:sources/changed.md", "invented quote")
    )
    snapshot = _write_yaml(
        tmp_path / "recapitulation-experiment/frozen.yaml",
        _record("file:sources/changed.md", "invented quote"),
    )

    issues = check_incoming_quotes(
        [SourceChange("M", source.relative_to(tmp_path))],
        project_root=tmp_path,
        citing_files=[module, snapshot],
    )

    assert [i.record_path for i in issues] == [Path("modules/m.yaml")]


def test_parse_name_status_z_handles_edit_delete_and_rename():
    changes = parse_name_status_z(
        b"M\0publications/PMID_1.md\0D\0reactome/R-HSA-1.md\0R100\0old.yaml\0new.yaml\0"
    )
    assert changes == [
        SourceChange("M", Path("publications/PMID_1.md")),
        SourceChange("D", Path("reactome/R-HSA-1.md")),
        SourceChange("R100", Path("old.yaml"), Path("new.yaml")),
    ]


def test_changed_source_rechecks_markdown_page(tmp_path: Path):
    source = _write_text(tmp_path / "genes/human/X/X-notes.md", "The new words.")
    page = _write_text(
        tmp_path / "projects/P.md",
        'A claim [source: file:genes/human/X/X-notes.md "the old words"].\n',
    )
    issues = check_incoming_quotes(
        [SourceChange("M", source.relative_to(tmp_path))],
        project_root=tmp_path,
        citing_files=[page],
    )
    assert [i.result.quote.text for i in _only_quote_results(issues)] == ["the old words"]


@pytest.mark.parametrize("key,prefix", [("reference_id", "file:"), ("file_path", "")])
def test_changed_notes_recheck_the_checklist_that_quotes_them(tmp_path: Path, key, prefix):
    notes = _write_text(tmp_path / "genes/human/X/X-notes.md", "The new words.")
    evidence = [{key: f"{prefix}genes/human/X/X-notes.md", "excerpt": "the old words"}]
    checklist = _write_yaml(tmp_path / "rubrics/checklists/x.yaml", {"check": {"evidence": evidence}})
    checklist.write_text(checklist.read_text().replace("file_path: ", "file_path:   "))
    issues = check_incoming_quotes(
        [SourceChange("M", notes.relative_to(tmp_path))],
        project_root=tmp_path,
        citing_files=[checklist],
    )
    assert [i.result.quote.text for i in _only_quote_results(issues)] == ["the old words"]
