"""Select the family reviews and modules a diff can break, for scoped CI runs.

``just validate-families`` and ``just validate-modules`` check every file, which
costs about 15 and 26 runner-minutes. Most pull requests change a few gene
reviews, so most of that work re-checks files nothing could have broken. This
module reads the diff between two commits and names the files whose validation
can actually change:

* **Families.** A family review is re-validated in full when anything in its own
  ``interpro/panther/PTHRn/`` folder changes, or when a changed PAINT slice or
  GOA file adds or removes a PTN node it cites. A changed gene review or UniProt
  record re-runs only the joins that read genes: the family/gene cross-check for
  the gene's PANTHER families (before and after the change), and the gene's own
  residue-claim and reference-finding residue checks.
* **Modules.** A module is re-validated when it changes, or when it mentions
  something that changed: a sibling module (``module_ref``, ``conforms_to``), a
  gene review's accession (function conformance), a PANTHER or Pfam family
  review, a PTN node, a cited reference or a referenced file path.

Matching is textual and deliberately over-selects: a stray mention costs a few
seconds of validation, a missed one hides a break. Changes the selection cannot
reason about (code, configuration, dependencies, the PANTHER artifacts every
check reads) select everything, as does any run without a base commit. The
weekly full pass remains the safety net for upstream drift.

Output is one ``kind<TAB>path`` line per selection, or a single ``all`` line;
``just validate-families-changed`` and ``just validate-modules-changed`` read it.
"""

from __future__ import annotations

import re
import subprocess
from dataclasses import dataclass, field
from fnmatch import fnmatchcase
from pathlib import Path
from typing import Iterable, Optional

import typer
import yaml

from ai_gene_review.validation.incoming_quote_dependencies import (
    SourceChange,
    _ref_mentioned,
    diff_source_changes,
    normalize_reference_id,
    reference_ids_for_source,
)

#: Changed paths after which no subset can be trusted: code, configuration,
#: dependencies, and the PANTHER artifacts every family and module check reads.
FULL_RUN_PATTERNS = (
    "src/*",
    "conf/*",
    "scripts/*",
    "justfile",
    "project.justfile",
    "pyproject.toml",
    "uv.lock",
    "interpro/panther/panther.obo",
    "interpro/panther/panther-members-overrides.tsv",
)

#: Lists of known failing quotes in gene reviews. An entry only downgrades one
#: quote's failure in one file, so a change affects the reviews whose entries
#: changed (:func:`select_baselined_reviews`), not every review.
GENE_QUOTE_BASELINES = ("conf/local_quote_baseline.yaml", "conf/lrv_upgrade_baseline.yaml")
#: Every quote baseline. ``just validate-quotes`` rechecks the whole repository
#: outside gene reviews on every run, so ``quote_check_baseline.yaml``, which only
#: lists such files, needs no selection. The ``infra`` filter in
#: ``.github/ci-path-filters.yaml`` leaves these files out.
QUOTE_BASELINES = (*GENE_QUOTE_BASELINES, "conf/quote_check_baseline.yaml")

FAMILY_DIR_RE = re.compile(r"^interpro/panther/(PTHR\d+)/")
PFAM_DIR_RE = re.compile(r"^interpro/pfam/(PF\d+)/")
GENE_SOURCE_RE = re.compile(r"^genes/[^/]+/[^/]+/[^/]+-(ai-review\.yaml|uniprot\.txt)$")
PTN_SOURCE_RE = re.compile(r"^(interpro/panther/[^/]+/[^/]+-paint\.tsv|genes/.+-goa\.tsv)$")
PTN_RE = re.compile(r"PTN\d{9}")
REVIEW_ID_RE = re.compile(r"^id:\s*['\"]?([A-Za-z0-9_.:-]+)", re.M)
UNIPROT_AC_RE = re.compile(r"^AC   (.+)$", re.M)
PANTHER_FAMILY_RE = re.compile(r"DR   PANTHER; (PTHR\d+)[;:]")


def needs_full_run(paths: Iterable[str]) -> bool:
    """Return True when a changed path invalidates every scoped selection.

    >>> needs_full_run(["genes/human/TP53/TP53-ai-review.yaml"])
    False
    >>> needs_full_run(["src/ai_gene_review/module_qc.py"])
    True
    >>> needs_full_run(["interpro/panther/panther.obo"])
    True
    >>> needs_full_run(["conf/oak_config.yaml"]), needs_full_run(QUOTE_BASELINES)
    (True, False)
    """
    return any(
        fnmatchcase(path, pattern)
        for path in paths if path not in QUOTE_BASELINES
        for pattern in FULL_RUN_PATTERNS
    )


def changed_paths(changes: Iterable[SourceChange]) -> list[str]:
    """Every old and new path in *changes*, as posix strings, in diff order."""
    seen: dict[str, None] = {}
    for change in changes:
        for path in change.paths():
            seen.setdefault(path.as_posix(), None)
    return list(seen)


@dataclass
class Revisions:
    """Read a path's text at the base commit and in the working tree."""

    root: Path
    base: Optional[str]

    def texts(self, path: str) -> list[str]:
        """Return the base and current text of *path*, whichever exist."""
        texts = []
        if self.base:
            result = subprocess.run(
                ["git", "show", f"{self.base}:{path}"],
                cwd=self.root, capture_output=True, text=True, errors="replace",
            )
            if result.returncode == 0:
                texts.append(result.stdout)
        current = self.root / path
        if current.is_file():
            texts.append(current.read_text(errors="replace"))
        return texts

    def diff_lines(self, path: str) -> list[str]:
        """Return the added and removed lines of *path* between base and HEAD."""
        if not self.base:
            return []
        output = subprocess.run(
            ["git", "diff", "--no-color", "--unified=0", self.base, "HEAD", "--", path],
            cwd=self.root, capture_output=True, text=True, errors="replace", check=True,
        ).stdout
        return [
            line[1:] for line in output.splitlines()
            if line[:1] in "+-" and not line.startswith(("+++", "---"))
        ]


def gene_accessions(text: str) -> set[str]:
    """Return the UniProt accessions named by a gene review or UniProt record.

    >>> sorted(gene_accessions("id: P04637\\ngene_symbol: TP53\\n"))
    ['P04637']
    >>> sorted(gene_accessions("ID   X\\nAC   Q9Y6K9; O60234;\\n"))
    ['O60234', 'Q9Y6K9']
    """
    accessions = {
        match.split(":")[-1].split("-")[0] for match in REVIEW_ID_RE.findall(text)
    }
    for line in UNIPROT_AC_RE.findall(text):
        accessions.update(acc.strip() for acc in line.split(";") if acc.strip())
    return accessions


def changed_ptns(paths: Iterable[str], revisions: Revisions) -> set[str]:
    """Return PTN ids added to or removed from changed PAINT slices and GOA files."""
    nodes: set[str] = set()
    for path in paths:
        if PTN_SOURCE_RE.match(path):
            for line in revisions.diff_lines(path):
                nodes.update(PTN_RE.findall(line))
    return nodes


def mentions(text: str, token: str) -> bool:
    """True when *token* appears in *text* as a whole identifier.

    >>> mentions("module_ref: wnt_signaling#ligand", "wnt_signaling")
    True
    >>> mentions("module_ref: wnt_signaling_pcp", "wnt_signaling")
    False
    >>> mentions("UniProtKB:P04637-2", "P04637")
    True
    >>> mentions("PTHR10003:SF7", "PTHR1000")
    False
    """
    return re.search(rf"(?<![\w.-]){re.escape(token)}(?![\w.]|-(?!\d))", text) is not None


@dataclass
class FamilyScope:
    """Family-review validation work selected for a diff."""

    full: bool = False
    #: Family reviews to validate in full (all stages).
    families: list[Path] = field(default_factory=list)
    #: Further family reviews whose gene cross-check alone must re-run.
    crosscheck: list[Path] = field(default_factory=list)
    #: Gene reviews whose residue claims and finding mappings must re-run.
    genes: list[Path] = field(default_factory=list)

    def lines(self) -> list[str]:
        """Render the selection for the justfile recipe."""
        if self.full:
            return ["all"]
        return (
            [f"family\t{p.as_posix()}" for p in self.families]
            + [f"crosscheck\t{p.as_posix()}" for p in self.crosscheck]
            + [f"gene\t{p.as_posix()}" for p in self.genes]
        )


def select_families(paths: list[str], root: Path, revisions: Revisions) -> FamilyScope:
    """Select the family-review checks that *paths* can change."""
    if revisions.base is None or needs_full_run(paths):
        return FamilyScope(full=True)
    reviews = sorted((root / "interpro/panther").glob("PTHR*/PTHR*-review.yaml"))
    by_family = {path.parent.name: path for path in reviews}

    selected: set[Path] = set()
    for path in paths:
        match = FAMILY_DIR_RE.match(path)
        if match and match.group(1) in by_family:
            selected.add(by_family[match.group(1)])
    nodes = changed_ptns(paths, revisions)
    if nodes:
        for review in reviews:
            text = review.read_text(errors="replace")
            if any(node in text for node in nodes):
                selected.add(review)

    crosscheck: set[Path] = set()
    genes: set[Path] = set()
    for path in paths:
        if not GENE_SOURCE_RE.match(path):
            continue
        gene_dir = (root / path).parent
        sources = {path} | {
            record.relative_to(root).as_posix() for record in gene_dir.glob("*-uniprot.txt")
        }
        for source in sorted(sources):
            for text in revisions.texts(source):
                crosscheck.update(
                    by_family[family]
                    for family in PANTHER_FAMILY_RE.findall(text)
                    if family in by_family
                )
        genes.update(gene_dir.glob("*-ai-review.yaml"))

    return FamilyScope(
        families=sorted(p.relative_to(root) for p in selected),
        crosscheck=sorted(p.relative_to(root) for p in crosscheck - selected),
        # A full family run already re-checks every gene's claims against the sites.
        genes=[] if selected else sorted(p.relative_to(root) for p in genes),
    )


def module_tokens(paths: list[str], revisions: Revisions) -> tuple[set[str], set[str]]:
    """Return (identifier tokens, reference ids) that changed *paths* can affect.

    Identifier tokens are matched as whole identifiers (:func:`mentions`):
    module stems, gene accessions, PANTHER and Pfam family ids, PTN nodes and
    file paths. Reference ids (``PMID:``, ``DOI:``, ``file:``, ``Reactome:``)
    use the incoming-quote matcher, since a refetched publication can change
    the title a module's reference must match.
    """
    tokens: set[str] = set()
    refs: set[str] = set()
    for path in paths:
        rel = Path(path)
        tokens.add(path)
        if rel.parts[:1] == ("genes",):
            tokens.add(Path(*rel.parts[1:]).as_posix())
        if rel.parts[:1] == ("modules",) and rel.suffix in (".yaml", ".yml"):
            tokens.add(rel.stem)
        for pattern in (FAMILY_DIR_RE, PFAM_DIR_RE):
            match = pattern.match(path)
            if match:
                tokens.add(match.group(1))
        if GENE_SOURCE_RE.match(path):
            for text in revisions.texts(path):
                tokens.update(gene_accessions(text))
        for ref in reference_ids_for_source(rel, revisions.root):
            normalized = normalize_reference_id(ref)
            if normalized:
                refs.add(normalized)
    tokens.update(changed_ptns(paths, revisions))
    return tokens, refs


def select_modules(paths: list[str], root: Path, revisions: Revisions) -> Optional[list[Path]]:
    """Return the module files *paths* can affect, or None to validate them all."""
    if revisions.base is None or needs_full_run(paths):
        return None
    tokens, refs = module_tokens(paths, revisions)
    changed = set(paths)
    selected: list[Path] = []
    for module in sorted(
        p for p in (root / "modules").rglob("*") if p.suffix in (".yaml", ".yml") and p.is_file()
    ):
        rel = module.relative_to(root)
        if rel.as_posix() in changed:
            selected.append(rel)
            continue
        text = module.read_text(errors="replace")
        lower = text.lower()
        if any(mentions(text, token) for token in tokens if token in text) or any(
            _ref_mentioned(ref, lower) for ref in refs
        ):
            selected.append(rel)
    return selected


def baseline_entries(text: str) -> set[tuple[str, ...]]:
    """Return a gene quote baseline's entries as tuples that start with the file name.

    >>> sorted(baseline_entries("entries: {a.yaml: [d1, d2]}"))
    [('a.yaml', 'd1'), ('a.yaml', 'd2')]
    >>> baseline_entries("entries: [{file: a.yaml, path: p, digest: d1, cause: c}]")
    {('a.yaml', 'p', 'd1')}
    """
    entries = (yaml.safe_load(text) or {}).get("entries") or {}
    if isinstance(entries, dict):
        return {(file, digest) for file, digests in entries.items() for digest in digests or []}
    return {(entry["file"], entry["path"], entry["digest"]) for entry in entries}


def select_baselined_reviews(path: str, root: Path, revisions: Revisions) -> list[Path]:
    """Return the gene reviews whose entries changed in *path*, one of ``GENE_QUOTE_BASELINES``.

    When only one revision has the file, every review it lists is returned.
    """
    versions = [baseline_entries(text) for text in revisions.texts(path)]
    changed = versions[0] ^ versions[1] if len(versions) == 2 else set().union(*versions)
    files = {Path(entry[0]) for entry in changed}
    return sorted(
        file for file in files
        if file.match("genes/*/*/*-ai-review.yaml") and (root / file).is_file()
    )


app = typer.Typer(help=__doc__.split("\n", 1)[0], no_args_is_help=True)

BaseOption = typer.Option(..., "--base", help="Commit to diff the working tree against.")


@app.command()
def families(base: str = BaseOption) -> None:
    """Print the family-review checks the diff against BASE can change."""
    root = Path.cwd()
    paths = changed_paths(diff_source_changes(base, "HEAD"))
    for line in select_families(paths, root, Revisions(root, base)).lines():
        print(line)


@app.command()
def modules(base: str = BaseOption) -> None:
    """Print the modules the diff against BASE can change."""
    root = Path.cwd()
    paths = changed_paths(diff_source_changes(base, "HEAD"))
    selected = select_modules(paths, root, Revisions(root, base))
    if selected is None:
        print("all")
        return
    for path in selected:
        print(f"module\t{path.as_posix()}")


@app.command()
def baselined_reviews(baseline: str, base: str = BaseOption) -> None:
    """Print the gene reviews whose entries in the BASELINE file changed since BASE."""
    root = Path.cwd()
    for path in select_baselined_reviews(baseline, root, Revisions(root, base)):
        print(path.as_posix())


if __name__ == "__main__":
    app()
