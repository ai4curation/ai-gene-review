"""Check every ``supporting_text`` quote in a YAML document, whatever its kind.

Each validator used to decide for itself which quotes to look at, so a gap in any
one of them stayed invisible to the others (issue #6021):

- ``module_validator`` checked only ``source_id`` quotes with a PMID or DOI, so
  ``file:`` / ``Reactome:`` quotes, and every ``reference_id`` / ``findings`` quote,
  passed unread;
- family reviews ran only the external reference validator, which does not read
  ``file:`` and ``Reactome:`` quotes;
- GO-CAM reviews were schema-validated and nothing else.

It also checks that each recorded reference title is the cited paper's own title
(``reference_titles``).

This module locates quotes structurally, so one walker serves every document
kind, and sorts each quote into one of these outcomes:

- **verified**: the quote is a verbatim (normalised) substring of its source;
- **failed**: the source does not resolve, is not cached, or does not contain the
  quote -- an error;
- **DR GO only** (``dr_go_only``): the quote is verbatim, but from a cached
  UniProt record and only from its ``DR   GO;`` lines, which restate the
  record's annotations rather than support them -- an error (issue #6970),
  found by ``uniprot_quote_source.cross_reference_check`` as in gene reviews.
  Quotes of only ``DR   InterPro``/``DR   PANTHER`` lines are not flagged here:
  these documents mostly cite them for family membership, which they support;
  gene reviews warn on them where they back a function claim;
- **no source** (``no_source``): the quote names no source, or one nothing in the
  repository can read (``GO:``, ``HPA:``, a bare accession) -- an error. Quote a cached
  source, or leave ``supporting_text`` out and keep the citation.

Literature quotes (``PMID:``, ``DOI:``) and web pages (``url:``, ``https:``) use the shared ``SupportingTextValidator``
against ``publications/``; ``file:`` and ``Reactome:`` quotes use
``local_source_text``. Both apply the same normaliser, so a quote passes here
exactly when it would pass in a gene review.

"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from collections import Counter
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Any, Iterator, List, Optional, Sequence, Union

import yaml

from ai_gene_review.validation.parallel import ordered_map
from ai_gene_review.validation.local_source_text import (
    PROJECT_ROOT,
    local_prefix,
    quote_matches,
    repo_path,
    resolve_local_source,
)
from ai_gene_review.validation.uniprot_quote_source import (
    CROSS_REFERENCE_MESSAGES,
    DR_GO_CHECK,
    cross_reference_check,
    is_uniprot_source,
)
from ai_gene_review.validation.reference_scope import reads
from ai_gene_review.validation.reference_titles import validate_reference_titles
from ai_gene_review.validation.supporting_text import (
    LITERATURE_PREFIXES,
    build_supporting_text_validator,
    is_unfetchable,
)
from ai_gene_review.validation.validation_report import ValidationReport, ValidationSeverity
from ai_gene_review.yaml_utils import SafeLoader

#: What the default scope reads: every YAML and JSON file in the repository that holds a
#: quote or a reference title, whatever its kind or folder.
FILE_TYPES = ("*.yaml", "*.yml", "*.json")
_HOLDS_QUOTES = r"supporting_text|title\"?:"

#: Folders whose files cite no evidence of their own: test fixtures, many of them wrong on
#: purpose; generated output, whose sources are checked instead; and ``signed_excerpts``,
#: which are themselves a source that quotes are checked against.
NOT_EVIDENCE = ("tests", "pages", "app", "signed_excerpts")

#: Keys that name the source of the ``supporting_text`` beside them, in priority order.
REFERENCE_KEYS = ("reference_id", "source_id", "reference")


def _names_source(value: Any) -> bool:
    """True for an id that a quote can be checked against, unlike a term or node id."""
    return isinstance(value, str) and (local_prefix(value) is not None or reads(value))


class Outcome(str, Enum):
    """What happened when a quote was checked."""

    VERIFIED = "verified"
    NOT_FOUND = "not_found"
    UNRESOLVED = "unresolved"
    #: No source is named, or it is of a kind nothing in the repository can read.
    NO_SOURCE = "no_source"
    #: Verbatim, but every matched line is a UniProt ``DR   GO;`` cross-reference.
    DR_GO_ONLY = "dr_go_only"


@dataclass(frozen=True)
class Quote:
    """One ``supporting_text`` and the source it cites."""

    path: str
    reference_id: Optional[str]
    text: str


@dataclass(frozen=True)
class QuoteResult:
    """A quote and the outcome of checking it."""

    quote: Quote
    outcome: Outcome
    detail: str = ""

    @property
    def blocking(self) -> bool:
        """True unless the quote was verified: nothing is reported without failing."""
        return self.outcome is not Outcome.VERIFIED


def iter_quotes(data: Any) -> Iterator[Quote]:
    """Yield every non-empty ``supporting_text`` in *data* with the id it cites.

    The cited id is the first of ``reference_id`` / ``source_id`` / ``reference``
    on the same mapping, or its ``id`` when that names a source. A mapping with none
    of them takes the nearest enclosing id that names a source; a quote with no id at
    all is yielded with ``reference_id=None``.

    >>> doc = {
    ...   "references": [{"id": "file:x.md", "findings": [{"supporting_text": "a"}]}],
    ...   "evidence": [{"source_id": "PMID:1", "supporting_text": "b"}],
    ...   "gaps": [{"provenance": [{"reference_id": "Reactome:R-1", "supporting_text": "c"}]}],
    ...   "orphan": {"supporting_text": "d"},
    ...   "ledger": [{"id": "PMID:2", "findings": [{"id": "claim-1", "supporting_text": "e"}]}],
    ... }
    >>> [(q.path, q.reference_id, q.text) for q in iter_quotes(doc)]
    ... # doctest: +NORMALIZE_WHITESPACE
    [('references[0].findings[0].supporting_text', 'file:x.md', 'a'),
     ('evidence[0].supporting_text', 'PMID:1', 'b'),
     ('gaps[0].provenance[0].supporting_text', 'Reactome:R-1', 'c'),
     ('orphan.supporting_text', None, 'd'),
     ('ledger[0].findings[0].supporting_text', 'PMID:2', 'e')]
    """

    def walk(node: Any, path: str, inherited: Optional[str]) -> Iterator[Quote]:
        if isinstance(node, dict):
            own = next(
                (node[k] for k in REFERENCE_KEYS if isinstance(node.get(k), str)),
                node["id"] if _names_source(node.get("id")) else None,
            )
            text = node.get("supporting_text")
            if isinstance(text, str) and text.strip():
                ref = own if own is not None else inherited
                yield Quote(
                    f"{path}.supporting_text" if path else "supporting_text",
                    ref.strip() if ref else None,
                    text,
                )
            for key, value in node.items():
                if key == "references" and isinstance(value, list):
                    for i, ref in enumerate(value):
                        rid = ref.get("id") if isinstance(ref, dict) else None
                        yield from walk(
                            ref,
                            f"{path}.references[{i}]" if path else f"references[{i}]",
                            rid if isinstance(rid, str) else None,
                        )
                    continue
                yield from walk(
                    value, f"{path}.{key}" if path else str(key), own if _names_source(own) else inherited
                )
        elif isinstance(node, list):
            for i, value in enumerate(node):
                yield from walk(value, f"{path}[{i}]", inherited)

    yield from walk(data, "", None)


def literature_prefix(reference_id: str) -> Optional[str]:
    """Return the upper-cased prefix when *reference_id* is a literature id.

    >>> literature_prefix("pmid:123"), literature_prefix("file:x"), literature_prefix("url")
    ('PMID', None, None)
    """
    prefix = reference_id.split(":", 1)[0].strip().upper()
    return prefix if ":" in reference_id and prefix in LITERATURE_PREFIXES else None


def check_quote(
    quote: Quote, project_root: Path = PROJECT_ROOT, validator: Any = None
) -> QuoteResult:
    """Check one quote against its source and return the outcome.

    *validator* is the ``SupportingTextValidator`` for papers and web pages; when
    omitted the shared one is built from ``project_root / "publications"``.
    """
    ref = quote.reference_id
    if not ref:
        return QuoteResult(quote, Outcome.NO_SOURCE, "the quote names no source")
    if local_prefix(ref) is not None:
        source = resolve_local_source(ref, project_root)
        if source is None:
            return QuoteResult(quote, Outcome.UNRESOLVED, f"{ref} does not resolve to a file")
        if not quote_matches(quote.text, source):
            return QuoteResult(quote, Outcome.NOT_FOUND, f"not a verbatim substring of {ref}")
        if is_uniprot_source(source) and cross_reference_check(quote.text, source) == DR_GO_CHECK:
            message, suggestion = CROSS_REFERENCE_MESSAGES[DR_GO_CHECK]
            return QuoteResult(quote, Outcome.DR_GO_ONLY, f"{message}. {suggestion}")
        return QuoteResult(quote, Outcome.VERIFIED)
    if reads(ref):
        if validator is None:
            validator, _ = build_supporting_text_validator(project_root / "publications")
        if validator is None:
            raise RuntimeError("linkml_reference_validator is not installed")
        try:
            result = validator.validate(quote.text, ref)
        except Exception as exc:  # noqa: BLE001 - external publication service
            return QuoteResult(
                quote, Outcome.UNRESOLVED, f"could not check {ref}: {type(exc).__name__}: {exc}"
            )
        if result.is_valid:
            return QuoteResult(quote, Outcome.VERIFIED)
        message = str(getattr(result, "message", "") or "")
        if is_unfetchable(message):
            return QuoteResult(quote, Outcome.UNRESOLVED, f"{ref} is not cached: {message}")
        return QuoteResult(quote, Outcome.NOT_FOUND, f"{ref}: {message}")
    return QuoteResult(
        quote, Outcome.NO_SOURCE, f"{ref} has no cached source this quote can be checked against"
    )


def check_document(
    data: Any, project_root: Path = PROJECT_ROOT, validator: Any = None
) -> List[QuoteResult]:
    """Check every quote in *data*."""
    return [check_quote(quote, project_root, validator) for quote in iter_quotes(data)]


def validate_quote_sources_exist(data: Any, report: ValidationReport) -> None:
    """Report gene-review quotes that cite something nothing in the repository can read.

    The other outcomes are reported by the checks that read those sources: the reference
    validator, ``local_source_text`` and ``uniprot_quote_source``.
    """
    for quote in iter_quotes(data):
        ref = quote.reference_id
        if ref and (local_prefix(ref) is not None or reads(ref)):
            continue
        result = check_quote(quote)
        if result.outcome is Outcome.NO_SOURCE:
            report.add_issue(
                ValidationSeverity.ERROR,
                f"Cannot check supporting text: {result.detail}",
                path=quote.path,
                suggestion=(
                    "Quote a cached source (a PMID or DOI, file:, Reactome:), or leave "
                    "supporting_text out and keep the citation"
                ),
                validation_category="ReferenceValidator",
                check_type="supporting_text_no_source",
            )


def format_result(path: Path, result: QuoteResult) -> str:
    """One output line for a non-verified result."""
    q = result.quote
    return f"❌ ERROR {path}: {q.path} [{q.reference_id}] {result.detail}"


def files_with_quotes(project_root: Path = PROJECT_ROOT) -> List[Path]:
    """Every YAML and JSON file with a quote or a reference title, gene reviews included.

    Reads tracked files and new ones that are not git-ignored.
    """
    found = subprocess.run(
        ["git", "grep", "-lzE", "--untracked", _HOLDS_QUOTES, "--", *FILE_TYPES],
        cwd=project_root, capture_output=True, text=True,
    )
    if found.returncode not in (0, 1):  # 1: no file matches
        raise RuntimeError(f"git grep failed in {project_root}: {found.stderr.strip()}")
    paths = (Path(name) for name in found.stdout.split("\0") if name)
    return sorted(project_root / p for p in paths if p.parts[0] not in NOT_EVIDENCE)


def default_files(project_root: Path = PROJECT_ROOT) -> List[Path]:
    """The files ``just validate-quotes`` checks when none are given.

    Gene reviews are left out: ``just validate`` makes the same checks on them.
    """
    reviews = set(project_root.glob("genes/*/*/*-ai-review.yaml"))
    return [path for path in files_with_quotes(project_root) if path not in reviews]


@dataclass(frozen=True)
class FileResult:
    """The quotes of one file, and the problems with its reference titles."""

    quotes: List[QuoteResult]
    title_errors: List[str]


def load_document(path: Path) -> Any:
    """Read a YAML or JSON file; a YAML file of several documents becomes a list of them."""
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".json":
        return json.loads(text)
    documents = list(yaml.load_all(text, Loader=SafeLoader))
    return documents[0] if len(documents) == 1 else documents


def _check_file(path: Path) -> Union[FileResult, str]:
    """Check one file, or return the YAML error text if it cannot be parsed."""
    try:
        data = load_document(path)
    except (yaml.YAMLError, json.JSONDecodeError) as exc:  # reported by main, which keeps checking the rest
        return str(exc)
    return FileResult(check_document(data), validate_reference_titles(data))


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Check quotes and reference titles in the given YAML files; exit 1 on failure.

    Without files, checks the default scope.
    """
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("files", nargs="*", type=Path)
    args = parser.parse_args(argv)
    files = args.files or default_files()

    totals: Counter = Counter()
    titles = 0
    unparseable: List[Path] = []
    for path, checked in zip(files, ordered_map(_check_file, files, build_supporting_text_validator)):
        if isinstance(checked, str):
            print(f"❌ ERROR {path}: not valid {path.suffix[1:].upper()}, so its quotes cannot be checked: {checked}")
            unparseable.append(path)
            continue
        shown = Path(repo_path(path) or path)
        for error in checked.title_errors:
            titles += 1
            print(f"❌ ERROR {shown}: {error}")
        for result in checked.quotes:
            totals[result.outcome.value] += 1
            if result.blocking:
                print(format_result(shown, result))
    print(
        f"Quotes: {totals['verified']} verified; "
        f"{totals['not_found']} not found in their source and "
        f"{totals['unresolved']} with a missing source and "
        f"{totals['no_source']} citing something that cannot be read and "
        f"{totals['dr_go_only']} citing only UniProt DR GO lines; "
        f"{titles} reference title{'' if titles == 1 else 's'} not matching the cited paper; "
        f"{len(unparseable)} unparseable file{'' if len(unparseable) == 1 else 's'}; "
        f"{len(files)} files"
    )
    failed = totals.total() > totals[Outcome.VERIFIED.value]
    return 1 if failed or titles or unparseable else 0


if __name__ == "__main__":
    sys.exit(main())
