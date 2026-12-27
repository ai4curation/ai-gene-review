"""Scoped family/module validation selects exactly what a diff can break."""

import subprocess
from pathlib import Path

import pytest

from ai_gene_review.validation.ci_scope import (
    GENE_QUOTE_BASELINES,
    QUOTE_BASELINES,
    Revisions,
    changed_paths,
    select_baselined_reviews,
    select_families,
    select_modules,
)
from ai_gene_review.validation.incoming_quote_dependencies import parse_name_status_z

ROOT_FILES = {
    "interpro/panther/PTHR10001/PTHR10001-review.yaml": "id: PANTHER:PTHR10001\nnode: PTN000000001\n",
    "interpro/panther/PTHR10001/PTHR10001-paint.tsv": "PTN000000001\tGO:0000001\n",
    "interpro/panther/PTHR20002/PTHR20002-review.yaml": "id: PANTHER:PTHR20002\n",
    "interpro/panther/PTHR30003/PTHR30003-review.yaml": "id: PANTHER:PTHR30003\nnode: PTN000000009\n",
    "interpro/pfam/PF00001/PF00001-review.yaml": "id: Pfam:PF00001\n",
    "genes/human/AAA/AAA-ai-review.yaml": "id: P11111\ngene_symbol: AAA\n",
    "genes/human/AAA/AAA-uniprot.txt": "AC   P11111;\nDR   PANTHER; PTHR20002; X.\n",
    "genes/human/AAA/AAA-goa.tsv": "UniProtKB\tP11111\tPANTHER:PTN000000009\n",
    "genes/human/BBB/BBB-ai-review.yaml": "id: P22222\ngene_symbol: BBB\n",
    "genes/human/BBB/BBB-uniprot.txt": "AC   P22222;\n",
    "publications/PMID_123.md": "---\ntitle: old\n---\n",
    "modules/alpha.yaml": "parts: [{term: {id: 'UniProtKB:P11111-2'}}]\n",
    "modules/beta.yaml": "module_ref: alpha#node\n",
    "modules/gamma.yaml": "family: {term: {id: PANTHER:PTHR10001}}\n",
    "modules/delta.yaml": "source_id: PANTHER:PTN000000009\n",
    "modules/epsilon.yaml": "reference_id: PMID:123\npfam: PF00001\n",
    "modules/zeta.yaml": "parts: [{term: {id: 'UniProtKB:P111112'}}]\nmodule_ref: alpha_two\nconforms_to: alpha-from-gapmind\n",
    "modules/sub/eta.yaml": "files: [genes/human/BBB/BBB-model.bnet]\n",
}


def _git(root: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=root, check=True, capture_output=True,
                          text=True).stdout


@pytest.fixture
def repo(tmp_path):
    for rel, text in ROOT_FILES.items():
        path = tmp_path / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    _git(tmp_path, "init", "-q")
    _git(tmp_path, "-c", "user.email=t@t", "-c", "user.name=t", "add", ".")
    _git(tmp_path, "-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "base")
    return tmp_path


def _commit(root: Path, edits: dict[str, str | None]) -> tuple[list[str], Revisions]:
    base = _git(root, "rev-parse", "HEAD").strip()
    for rel, text in edits.items():
        path = root / rel
        if text is None:
            path.unlink()
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
    _git(root, "add", "-A")
    _git(root, "-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "change")
    raw = subprocess.run(["git", "diff", "--name-status", "--find-renames", "-z", base, "HEAD"],
                         cwd=root, check=True, capture_output=True).stdout
    return changed_paths(parse_name_status_z(raw)), Revisions(root, base)


def _modules(root, edits):
    paths, revisions = _commit(root, edits)
    selected = select_modules(paths, root, revisions)
    return None if selected is None else sorted(p.as_posix() for p in selected)


@pytest.mark.parametrize("edits,expected", [
    # A gene review change selects modules naming its accession (isoforms too).
    ({"genes/human/AAA/AAA-ai-review.yaml": "id: P11111\nchanged: 1\n"}, ["modules/alpha.yaml"]),
    # A module change selects itself and modules that reference or conform to it.
    ({"modules/alpha.yaml": "changed: 1\n"}, ["modules/alpha.yaml", "modules/beta.yaml"]),
    # Deleting a module still selects the modules that referenced it.
    ({"modules/alpha.yaml": None}, ["modules/beta.yaml"]),
    ({"interpro/panther/PTHR10001/PTHR10001-review.yaml": "x: 1\n"}, ["modules/gamma.yaml"]),
    ({"interpro/pfam/PF00001/PF00001-review.yaml": "x: 1\n"}, ["modules/epsilon.yaml"]),
    # A PTN removed from a GOA file can break a module citing it as attested.
    ({"genes/human/AAA/AAA-goa.tsv": "UniProtKB\tP11111\n"}, ["modules/delta.yaml"]),
    # A refetched publication can change the title a module reference must match.
    ({"publications/PMID_123.md": "---\ntitle: new\n---\n"}, ["modules/epsilon.yaml"]),
    # So can a signed excerpt bundle verify, or stop verifying, a module's quote.
    ({"signed_excerpts/PMID_123.yaml": "reference_id: PMID:123\n"}, ["modules/epsilon.yaml"]),
    # An executable-model file path is matched literally.
    ({"genes/human/BBB/BBB-model.bnet": "a, b\n"}, ["modules/sub/eta.yaml"]),
    # Unrelated content selects nothing.
    ({"genes/human/BBB/BBB-ai-review.yaml": "id: P22222\nchanged: 1\n"}, []),
    ({"docs/notes.md": "x\n"}, []),
    # Code, configuration and PANTHER artifacts validate everything.
    ({"src/ai_gene_review/module_qc.py": "x = 1\n"}, None),
    ({"conf/oak_config.yaml": "x: 1\n"}, None),
    # A quote baseline entry concerns one file; validate-quotes rechecks modules.
    ({path: "entries: {}\n" for path in QUOTE_BASELINES}, []),
    ({"uv.lock": "x\n"}, None),
    ({"interpro/panther/panther.obo": "x\n"}, None),
])
def test_module_selection(repo, edits, expected):
    assert _modules(repo, edits) == expected


def test_module_selection_without_base_validates_everything(repo):
    assert select_modules(["modules/alpha.yaml"], repo, Revisions(repo, None)) is None


def _families(root, edits):
    paths, revisions = _commit(root, edits)
    return select_families(paths, root, revisions).lines()


@pytest.mark.parametrize("edits,expected", [
    # A gene change runs only the gene joins: the cross-check of its family
    # review and its own residue checks, not the 15-minute family stages.
    ({"genes/human/AAA/AAA-ai-review.yaml": "id: P11111\nchanged: 1\n"}, [
        "crosscheck\tinterpro/panther/PTHR20002/PTHR20002-review.yaml",
        "gene\tgenes/human/AAA/AAA-ai-review.yaml",
    ]),
    # A gene that leaves a family is still cross-checked against the old one.
    ({"genes/human/AAA/AAA-uniprot.txt": "AC   P11111;\nDR   PANTHER; PTHR10001; X.\n"}, [
        "crosscheck\tinterpro/panther/PTHR10001/PTHR10001-review.yaml",
        "crosscheck\tinterpro/panther/PTHR20002/PTHR20002-review.yaml",
        "gene\tgenes/human/AAA/AAA-ai-review.yaml",
    ]),
    # A gene in no reviewed family still has its own residue claims checked.
    ({"genes/human/BBB/BBB-ai-review.yaml": "id: P22222\nchanged: 1\n"}, [
        "gene\tgenes/human/BBB/BBB-ai-review.yaml",
    ]),
    # A family folder change validates that family in full; gene claims then
    # run over every gene, so no gene list is emitted.
    ({"interpro/panther/PTHR10001/PTHR10001-paint.tsv": "PTN000000002\tGO:0000001\n"}, [
        "family\tinterpro/panther/PTHR10001/PTHR10001-review.yaml",
    ]),
    # A PTN dropped from a GOA file re-validates the family reviews citing it.
    ({"genes/human/AAA/AAA-goa.tsv": "UniProtKB\tP11111\n"}, [
        "family\tinterpro/panther/PTHR30003/PTHR30003-review.yaml",
    ]),
    ({"modules/alpha.yaml": "changed: 1\n"}, []),
    # Family residue and node checks read no excerpts; validate-quotes checks the quotes.
    ({"signed_excerpts/PMID_123.yaml": "reference_id: PMID:123\n"}, []),
    ({"interpro/panther/panther-members-overrides.tsv": "x\n"}, ["all"]),
    ({"src/ai_gene_review/etl/panther_families.py": "x = 1\n"}, ["all"]),
    ({"justfile": "x:\n"}, ["all"]),
])
def test_family_selection(repo, edits, expected):
    assert _families(repo, edits) == expected


LOCAL, LRV = GENE_QUOTE_BASELINES
AAA, BBB = "genes/human/AAA/AAA-ai-review.yaml", "genes/human/BBB/BBB-ai-review.yaml"


def _lrv(*entries: tuple[str, str]) -> str:
    return "entries:\n" + "".join(
        f"- {{file: {file}, path: 'references[0].title', digest: {digest}, cause: not_found}}\n"
        for file, digest in entries
    )


@pytest.mark.parametrize("path,before,after,expected", [
    # Removing one of a review's entries, or its whole key, selects that review only.
    (LOCAL, f"entries:\n  {AAA}: [d1, d2]\n  {BBB}: [d3]\n",
     f"entries:\n  {AAA}: [d1]\n  {BBB}: [d3]\n", [AAA]),
    (LOCAL, f"entries:\n  {AAA}: [d1]\n  {BBB}: [d3]\n", f"entries:\n  {AAA}: [d1]\n", [BBB]),
    (LRV, _lrv((AAA, "d1"), (BBB, "d2")), _lrv((BBB, "d2")), [AAA]),
    # A review that no longer exists and other kinds of record are not gene reviews to check.
    (LRV, _lrv(("genes/human/GONE/GONE-ai-review.yaml", "d1"), ("modules/alpha.yaml", "d2")),
     _lrv(), []),
    # Without a base revision every listed review is selected.
    (LOCAL, None, f"entries:\n  {AAA}: [d1]\n  {BBB}: [d3]\n", [AAA, BBB]),
    (LOCAL, f"entries:\n  {AAA}: [d1]\n", None, [AAA]),
])
def test_baseline_change_selects_the_reviews_whose_entries_changed(
    repo, path, before, after, expected
):
    if before is not None:
        _commit(repo, {path: before})
    _, revisions = _commit(repo, {path: after})
    assert [p.as_posix() for p in select_baselined_reviews(path, repo, revisions)] == expected
