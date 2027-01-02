"""Verbatim checks for supporting_text that quotes a local source.

The external reference validator does not read these (see ``reference_scope``): it has no
Reactome source, and for ``file:`` it writes the file's content into the ``publications/``
cache and reads that copy back on later runs, so an edited source would be compared
against a stale snapshot.

This module checks those quotes against the source as it is on disk now, using
the validator's own matcher (same normalisation, ``...`` elision and
``literal_bracket_patterns``), so a quote passes here exactly when it would pass
against a cached publication. A source is tried in several renderings:

- the raw text;
- for a UniProt flat file, the text with the two-letter line codes removed, so
  a quote of a ``CC`` paragraph may run across the file's line wraps;
- that unwrapped text without ``{ECO:...}`` evidence tags.

The front matter of a deep-research report (``model:``, ``provider:``, run times, the
prompt's gene details) describes how the report was made and is not part of it, so no
rendering includes it and a quote of it fails.

Each rendering is also tried with brackets kept literally, because the matcher
strips a bracket such as Rhea's ``[protein]`` as an editorial note.

A quote that does not match is an error. When a regenerated source (``just fetch-gene``
rewriting a ``-uniprot.txt``, a re-run deep-research file) no longer contains text that a
review quotes, re-quote the new source in the same change.
"""

from __future__ import annotations

import re
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Tuple

from ai_gene_review.validation.supporting_text import build_supporting_text_validator
from ai_gene_review.validation.validation_report import (
    ValidationReport,
    ValidationSeverity,
)

PROJECT_ROOT = Path(__file__).resolve().parents[3]
CHECK_TYPE = "local_source_supporting_text"

_UNIPROT_LINE_CODE = re.compile(r"^[A-Z]{2}   ", re.M)
_DEEP_RESEARCH = re.compile(r"-deep-research(?:-[^/]*)?\.md$")
_FRONT_MATTER = re.compile(r"\A---\n.*?^---\s*$", re.S | re.M)
_ECO_TAG = re.compile(r"\s*\{ECO:[^}]*\}")


def local_prefix(reference_id: str) -> Optional[str]:
    """Return ``file`` or ``Reactome`` for a local-source id, else None.

    >>> local_prefix("file:human/TP53/TP53-uniprot.txt")
    'file'
    >>> local_prefix("Reactome:R-HSA-73912")
    'Reactome'
    >>> local_prefix("PMID:123") is None
    True
    """
    prefix = reference_id.split(":", 1)[0].strip().lower()
    if prefix == "file":
        return "file"
    if prefix == "reactome":
        return "Reactome"
    return None


def resolve_local_source(
    reference_id: str, project_root: Path = PROJECT_ROOT
) -> Optional[Path]:
    """Resolve a ``file:`` or ``Reactome:`` id to the file a quote is checked against.

    ``file:`` paths resolve against ``genes/`` first and then the project root,
    as ``validate_file_reference`` does; ``Reactome:`` ids resolve to the cached
    entry under ``reactome/``.

    >>> resolve_local_source("file:human/TP53/TP53-uniprot.txt").name
    'TP53-uniprot.txt'
    >>> resolve_local_source("Reactome:R-HSA-0") is None
    True
    """
    prefix = local_prefix(reference_id)
    identifier = reference_id.split(":", 1)[1].strip() if ":" in reference_id else ""
    if not identifier:
        return None
    if prefix == "file":
        candidates = [project_root / "genes" / identifier, project_root / identifier]
    elif prefix == "Reactome":
        candidates = [project_root / "reactome" / f"{identifier}.md"]
    else:
        return None
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return None


def source_renderings(path: Path, raw: str) -> Tuple[str, ...]:
    """Return the renderings of a source that a quote may match.

    >>> flat = "CC   -!- FUNCTION: Binds\\nCC       DNA {ECO:0000269}. Acts\\n"
    >>> for r in source_renderings(Path("X-uniprot.txt"), flat):
    ...     print(" ".join(r.split()))
    CC -!- FUNCTION: Binds CC DNA {ECO:0000269}. Acts
    -!- FUNCTION: Binds DNA {ECO:0000269}. Acts
    -!- FUNCTION: Binds DNA. Acts
    >>> source_renderings(Path("notes.md"), "text")
    ('text',)
    >>> source_renderings(Path("X-deep-research-falcon.md"), "---\\nmodel: m\\n---\\nBinds DNA.")
    ('\\nBinds DNA.',)
    """
    if _DEEP_RESEARCH.search(path.name):
        raw = _FRONT_MATTER.sub("", raw, count=1)
    renderings = [raw]
    if path.name.endswith("-uniprot.txt") or raw.startswith("ID   "):
        unwrapped = _UNIPROT_LINE_CODE.sub("", raw)
        renderings.append(unwrapped)
        renderings.append(_ECO_TAG.sub("", unwrapped))
    return tuple(renderings)


# Bounded on purpose: a review's quotes are checked together, so a small cache
# catches the repeats, and an unbounded one would hold every normalised UniProt
# file in the corpus during validate-all.
@lru_cache(maxsize=256)
def _normalized_renderings(path: Path, mtime_ns: int, size: int) -> Tuple[str, ...]:
    """Normalised renderings of *path*, keyed on its mtime and size so edits are seen."""
    validator = _validator()
    raw = path.read_text(encoding="utf-8")
    return tuple(validator.normalize_text(r) for r in source_renderings(path, raw))


def _validator() -> Any:
    """The shared supporting-text validator (memoised by its builder)."""
    validator, _ = build_supporting_text_validator()
    if validator is None:
        raise RuntimeError("linkml_reference_validator is not installed")
    return validator


def quote_matches(quote: str, path: Path) -> bool:
    """True when *quote* is found in any rendering of the source at *path*.

    A quote matches a rendering when every ``...``-separated part, normalised by
    the reference validator, is a substring of it (the validator's own rule), or
    when the whole quote is, with brackets kept literally.
    """
    validator = _validator()
    stat = path.stat()
    renderings = _normalized_renderings(path, stat.st_mtime_ns, stat.st_size)
    parts = [validator.normalize_text(p) for p in validator._split_query(quote)]
    parts = [p for p in parts if p]
    literal = validator.normalize_text(quote)
    for content in renderings:
        if parts and all(p in content for p in parts):
            return True
        if literal and literal in content:
            return True
    return False


def iter_local_quote_items(data: Any) -> Iterator[Tuple[str, str, Dict[str, Any]]]:
    """Yield ``(path, reference_id, item)`` for every local-source quote.

    ``item`` is the mapping holding the ``supporting_text``, so callers can read
    sibling slots such as ``record_section``; ``path`` locates the item itself.
    Covers every item with its own ``reference_id``, wherever it sits (``supported_by``,
    ``knowledge_gaps[].provenance``, ...), and the quotes on ``references[].findings[]``,
    which inherit the parent reference's id.

    >>> doc = {"references": [{"id": "file:x/y.txt", "findings": [{"supporting_text": "q"}]}],
    ...        "core_functions": [{"supported_by": [{"reference_id": "PMID:1", "supporting_text": "p"}]}],
    ...        "knowledge_gaps": [{"provenance": [{"reference_id": "file:n.md", "supporting_text": "r"}]}]}
    >>> [(p, r) for p, r, _ in iter_local_quote_items(doc)]
    [('knowledge_gaps[0].provenance[0]', 'file:n.md'), ('references[0].findings[0]', 'file:x/y.txt')]
    """

    def walk(node: Any, path: str) -> Iterator[Tuple[str, str, Dict[str, Any]]]:
        if isinstance(node, dict):
            yield from _emit(node.get("reference_id"), node, path)
            for key, value in node.items():
                yield from walk(value, f"{path}.{key}" if path else str(key))
        elif isinstance(node, list):
            for i, value in enumerate(node):
                yield from walk(value, f"{path}[{i}]")

    yield from walk(data, "")
    references = data.get("references") if isinstance(data, dict) else None
    for i, reference in enumerate(references or []):
        if not isinstance(reference, dict):
            continue
        for j, finding in enumerate(reference.get("findings") or []):
            if isinstance(finding, dict) and "reference_id" not in finding:
                yield from _emit(
                    reference.get("id"), finding, f"references[{i}].findings[{j}]"
                )


def _emit(reference_id: Any, item: Dict[str, Any], path: str) -> Iterator[Tuple[str, str, Dict[str, Any]]]:
    if not isinstance(reference_id, str) or local_prefix(reference_id) is None:
        return
    quote = item.get("supporting_text")
    if not isinstance(quote, str) or not quote.strip():
        return
    yield path, reference_id.strip(), item


def iter_local_quotes(data: Any) -> Iterator[Tuple[str, str, str]]:
    """Yield ``(path, reference_id, supporting_text)`` for every local-source quote.

    ``path`` points at the ``supporting_text`` value; see ``iter_local_quote_items``.
    """
    for path, reference_id, item in iter_local_quote_items(data):
        yield f"{path}.supporting_text", reference_id, item["supporting_text"]


def find_local_quote_failures(
    data: Any, project_root: Path = PROJECT_ROOT
) -> List[Tuple[str, str, str, str]]:
    """Return ``(path, reference_id, quote, reason)`` for each failing local quote.

    ``reason`` is ``unresolved`` when the source file is missing and
    ``not_found`` when the quote is not in it.
    """
    failures = []
    for path, reference_id, quote in iter_local_quotes(data):
        source = resolve_local_source(reference_id, project_root)
        if source is None:
            failures.append((path, reference_id, quote, "unresolved"))
        elif not quote_matches(quote, source):
            failures.append((path, reference_id, quote, "not_found"))
    return failures


def repo_path(yaml_file: Path, project_root: Path = PROJECT_ROOT) -> Optional[str]:
    """Repo-relative POSIX path of *yaml_file*, or None when it is outside the repository."""
    resolved = yaml_file.resolve()
    if not resolved.is_relative_to(project_root):
        return None
    return resolved.relative_to(project_root).as_posix()


def validate_local_source_quotes(
    data: Any,
    report: ValidationReport,
    project_root: Path = PROJECT_ROOT,
) -> None:
    """Report ``file:`` / ``Reactome:`` quotes that are not in their source."""
    for path, reference_id, _, reason in find_local_quote_failures(
        data, project_root
    ):
        if reason == "unresolved":
            message = f"Cannot check supporting text: {reference_id} does not resolve to a file"
            if local_prefix(reference_id) == "Reactome":
                suggestion = (
                    'Cache the Reactome entry: uv run python -c "from '
                    "ai_gene_review.etl.reactome import cache_reactome_pathway; "
                    f"cache_reactome_pathway('{reference_id}', "
                    'include_participants=True)"'
                )
            else:
                suggestion = "Point reference_id at an existing file under genes/ or the repository root"
        else:
            message = f"Supporting text is not a verbatim substring of {reference_id}"
            suggestion = (
                "Quote the source exactly (use ... between non-contiguous parts); a "
                "summary or placeholder belongs in the review text, not supporting_text"
            )
        report.add_issue(
            ValidationSeverity.ERROR,
            message,
            path=path,
            suggestion=suggestion,
            validation_category="ReferenceValidator",
            check_type=CHECK_TYPE,
        )
