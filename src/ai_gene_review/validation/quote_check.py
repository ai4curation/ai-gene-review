"""Check every ``supporting_text`` quote in a YAML document, whatever its kind.

Markdown pages that use the quote marker are checked too (``markdown_quotes``), except
gene notes, which are working notes.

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
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any, Iterator, List, Optional, Sequence, Union

import yaml

from ai_gene_review.validation.markdown_quotes import (
    holds_markers,
    iter_markdown_quotes,
    malformed_markers,
)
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
from ai_gene_review.validation.validation_report import (
    ValidationReport,
    ValidationSeverity,
)
from ai_gene_review.yaml_utils import safe_load

#: Document kinds checked by ``just validate-quotes``: every committed YAML that
#: carries quotes and is not a gene review, including regulatory-evidence sidecars.
#: Prediction reviews are covered by
#: ``prediction_evidence`` and are listed so the census is complete.
DEFAULT_GLOBS = (
    "modules/**/*.yaml",
    "interpro/*/*/*-review.yaml",
    "gocams/*/*-review.yaml",
    "rules/**/*.yaml",
    "models/**/*.yaml",
    "projects/**/*.yaml",
    "issues/*/*/issue.yaml",
    "rubrics/checklists/**/*.yaml",
    "rubrics/examples/*.yaml",
    "src/ai_gene_review/data/imodulon_assays/*.yaml",
)

#: Evidence files kept beside a gene or family review, under any name. Most YAML there is
#: fetched or computed, so only the files that hold a quote or a title are read. Snapshots
#: of finished audits, under ``analysis/`` and ``genes/*/*/*-source-analysis/``, are not
#: read yet: other files pin their hashes, so their quotes cannot be repaired in place.
SIDECAR_GLOBS = (
    "genes/*/*/*.yaml",
    "genes/*/*/*-bioinformatics/**/*.yaml",
    "interpro/*/*/*.yaml",
)

#: Markdown whose quotes are ``[source: ID "exact words"]`` markers (``markdown_quotes``).
#: Gene notes (``_is_gene_notes``) and research reports from providers (``_is_our_own``)
#: are left out.
MARKDOWN_GLOBS = (
    "projects/**/*.md",
    "genes/*/*/**/*.md",
    "modules/*.md",
    "interpro/**/*.md",
    "gocams/**/*.md",
    "rules/**/*.md",
    "terms/**/*.md",
    "issues/**/*.md",
)

#: Directories excluded from the default scope: frozen experiment snapshots whose
#: ``file:`` ids were written relative to a copied tree, not to this repository.
EXCLUDED_PARTS = ("recapitulation-experiment",)

_HOLDS_QUOTES = re.compile(rb"supporting_text|title:")

#: Keys that name the source of the ``supporting_text`` beside them, in priority order.
REFERENCE_KEYS = ("reference_id", "source_id", "reference")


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
    on the same mapping. A mapping with none of them inherits the ``id`` of the
    nearest enclosing ``references[]`` entry (``references[].findings[]``); a
    quote with no id at all is yielded with ``reference_id=None``.

    >>> doc = {
    ...   "references": [{"id": "file:x.md", "findings": [{"supporting_text": "a"}]}],
    ...   "evidence": [{"source_id": "PMID:1", "supporting_text": "b"}],
    ...   "gaps": [{"provenance": [{"reference_id": "Reactome:R-1", "supporting_text": "c"}]}],
    ...   "orphan": {"supporting_text": "d"},
    ... }
    >>> [(q.path, q.reference_id, q.text) for q in iter_quotes(doc)]
    ... # doctest: +NORMALIZE_WHITESPACE
    [('references[0].findings[0].supporting_text', 'file:x.md', 'a'),
     ('evidence[0].supporting_text', 'PMID:1', 'b'),
     ('gaps[0].provenance[0].supporting_text', 'Reactome:R-1', 'c'),
     ('orphan.supporting_text', None, 'd')]

    A review checklist (``rubrics/``) keeps its quote in ``excerpt``, beside a
    ``reference_id`` or the ``file_path`` it was copied from.

    >>> receipt = {"evidence": [{"file_path": "genes/a.md", "line": 3, "excerpt": "e"}]}
    >>> [(q.path, q.reference_id, q.text) for q in iter_quotes(receipt)]
    [('evidence[0].excerpt', 'file:genes/a.md', 'e')]
    """

    def walk(node: Any, path: str, inherited: Optional[str]) -> Iterator[Quote]:
        if isinstance(node, dict):
            own = next(
                (node[k] for k in REFERENCE_KEYS if isinstance(node.get(k), str)), None
            )
            text = node.get("supporting_text")
            if isinstance(text, str) and text.strip():
                ref = own if own is not None else inherited
                yield Quote(
                    f"{path}.supporting_text" if path else "supporting_text",
                    ref.strip() if ref else None,
                    text,
                )
            excerpt = node.get("excerpt")
            source = own or (
                f"file:{node['file_path']}"
                if isinstance(node.get("file_path"), str)
                else None
            )
            # A checklist has no references[] list, so an excerpt inherits no source.
            if isinstance(excerpt, str) and excerpt.strip():
                yield Quote(
                    f"{path}.excerpt" if path else "excerpt",
                    source.strip() if source else None,
                    excerpt,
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
                yield from walk(value, f"{path}.{key}" if path else str(key), inherited)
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
            return QuoteResult(
                quote, Outcome.UNRESOLVED, f"{ref} does not resolve to a file"
            )
        if not quote_matches(quote.text, source):
            return QuoteResult(
                quote, Outcome.NOT_FOUND, f"not a verbatim substring of {ref}"
            )
        if (
            is_uniprot_source(source)
            and cross_reference_check(quote.text, source) == DR_GO_CHECK
        ):
            message, suggestion = CROSS_REFERENCE_MESSAGES[DR_GO_CHECK]
            return QuoteResult(quote, Outcome.DR_GO_ONLY, f"{message}. {suggestion}")
        return QuoteResult(quote, Outcome.VERIFIED)
    if reads(ref):
        if validator is None:
            validator, _ = build_supporting_text_validator(
                project_root / "publications"
            )
        if validator is None:
            raise RuntimeError("linkml_reference_validator is not installed")
        try:
            result = validator.validate(quote.text, ref)
        except Exception as exc:  # noqa: BLE001 - external publication service
            return QuoteResult(
                quote,
                Outcome.UNRESOLVED,
                f"could not check {ref}: {type(exc).__name__}: {exc}",
            )
        if result.is_valid:
            return QuoteResult(quote, Outcome.VERIFIED)
        message = str(getattr(result, "message", "") or "")
        if is_unfetchable(message):
            return QuoteResult(
                quote, Outcome.UNRESOLVED, f"{ref} is not cached: {message}"
            )
        return QuoteResult(quote, Outcome.NOT_FOUND, f"{ref}: {message}")
    return QuoteResult(
        quote,
        Outcome.NO_SOURCE,
        f"{ref} has no cached source this quote can be checked against",
    )


def check_document(
    data: Any, project_root: Path = PROJECT_ROOT, validator: Any = None
) -> List[QuoteResult]:
    """Check every quote in *data*."""
    return [check_quote(quote, project_root, validator) for quote in iter_quotes(data)]


def citation_errors(data: Any, project_root: Path = PROJECT_ROOT) -> List[str]:
    """Report ``supported_by`` entries whose source is not named or does not exist.

    A quote is checked against its source; an entry without a quote rests on the citation
    alone, so that has to name something. Only ``file:`` and ``Reactome:`` sources can be
    looked up here.

    >>> citation_errors({"supported_by": [{"reference_id": "PMID:1"}, {"note": "seen"}]})
    ['supported_by[1] names no source; give its reference_id']
    >>> citation_errors({"claim": {"supported_by": [{"reference_id": "file:no/such.md"}]}})
    ['claim.supported_by[0] cites file:no/such.md, which does not exist']
    """

    def walk(node: Any, path: str) -> Iterator[str]:
        if isinstance(node, dict):
            for key, value in node.items():
                here = f"{path}.{key}" if path else str(key)
                if key == "supported_by" and isinstance(value, list):
                    for i, entry in enumerate(value):
                        yield from entry_errors(entry, f"{here}[{i}]")
                yield from walk(value, here)
        elif isinstance(node, list):
            for i, value in enumerate(node):
                yield from walk(value, f"{path}[{i}]")

    def entry_errors(entry: Any, path: str) -> Iterator[str]:
        fields = entry if isinstance(entry, dict) else {}
        ref = next(
            (fields[k] for k in REFERENCE_KEYS if isinstance(fields.get(k), str)), ""
        ).strip()
        if not ref:
            yield f"{path} names no source; give its reference_id"
        elif (
            not str(fields.get("supporting_text") or "").strip()
            and local_prefix(ref) is not None
        ):
            if resolve_local_source(ref, project_root) is None:
                yield f"{path} cites {ref}, which does not exist"

    return list(walk(data, ""))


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


def default_files(project_root: Path = PROJECT_ROOT) -> List[Path]:
    """The YAML files ``just validate-quotes`` checks when none are given."""
    files = {path for pattern in DEFAULT_GLOBS for path in project_root.glob(pattern)}
    files.update(
        path
        for pattern in SIDECAR_GLOBS
        for path in project_root.glob(pattern)
        if not path.name.endswith("-ai-review.yaml")
        and _HOLDS_QUOTES.search(path.read_bytes())
    )
    return sorted(
        p for p in files if not any(part in EXCLUDED_PARTS for part in p.parts)
    )


def _is_gene_notes(path: Path) -> bool:
    """Whether a path, relative to the repository, is a gene's working notes.

    >>> [_is_gene_notes(Path(name)) for name in (
    ...     "genes/human/X/X-notes.md", "genes/human/X/X-pn-notes.md",
    ...     "genes/human/X/X-bioinformatics/RESULTS.md", "modules/m-notes.md")]
    [True, True, False, False]
    """
    return path.parts[0] == "genes" and path.name.endswith("-notes.md")


def _is_our_own(path: Path) -> bool:
    """Whether we wrote a markdown file; the output of a provider or model is kept as it came.

    >>> _is_our_own(Path("X-notes.md")), _is_our_own(Path("X-deep-research-manual.md"))
    (True, True)
    >>> [_is_our_own(Path(name)) for name in (
    ...     "X-deep-research-falcon.md", "X-falcon-research.md", "X-citations.md",
    ...     "X-bioreason-rl-predictions.md", "X-hypotheses/topic/openscientist.md")]
    [False, False, False, False, False]
    """
    if any(part.endswith(("-hypotheses", "_artifacts")) for part in path.parts):
        return False
    return path.name.endswith("-deep-research-manual.md") or not re.search(
        r"-deep-research|-(falcon-research|citations|wikicrow|predictions)\.md$",
        path.name,
    )


def default_markdown_files(project_root: Path = PROJECT_ROOT) -> List[Path]:
    """The markdown pages ``just validate-quotes`` checks when no files are given."""
    pages = {path for pattern in MARKDOWN_GLOBS for path in project_root.glob(pattern)}
    return sorted(
        path
        for path in pages
        if _is_our_own(path)
        and not _is_gene_notes(path.relative_to(project_root))
        and not any(part in EXCLUDED_PARTS for part in path.parts)
        and holds_markers(path.read_text(errors="replace"))
    )


@dataclass(frozen=True)
class FileResult:
    """The quotes of one file, and the problems with its reference titles."""

    quotes: List[QuoteResult]
    title_errors: List[str]
    marker_errors: List[str] = field(default_factory=list)
    citation_errors: List[str] = field(default_factory=list)


def markdown_quotes(text: str) -> List[Quote]:
    """The quotes of a markdown page.

    >>> markdown_quotes('A claim [source: PMID:1 "exact words"].')
    [Quote(path='line 1', reference_id='PMID:1', text='exact words')]
    """
    return [
        Quote(f"line {line}", source, excerpt)
        for line, source, excerpt in iter_markdown_quotes(text)
    ]


def check_markdown(text: str) -> FileResult:
    """Check every ``[source: ID "exact words"]`` marker of a markdown page.

    >>> check_markdown('No quotes here, only [a link](x.md).')
    FileResult(quotes=[], title_errors=[], marker_errors=[], citation_errors=[])
    """
    quotes = [check_quote(quote) for quote in markdown_quotes(text)]
    return FileResult(quotes, [], malformed_markers(text))


def _check_file(path: Path) -> Union[FileResult, str]:
    """Check one file, or return the YAML error text if it cannot be parsed."""
    if path.suffix == ".md":
        return check_markdown(path.read_text())
    try:
        data = safe_load(path.read_text())
    except yaml.YAMLError as exc:  # reported by main, which keeps checking the rest
        return str(exc)
    return FileResult(
        check_document(data),
        validate_reference_titles(data),
        citation_errors=citation_errors(data),
    )


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Check quotes and reference titles in the given files; exit 1 on failure.

    Without files, checks the default scope.
    """
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("files", nargs="*", type=Path)
    args = parser.parse_args(argv)
    files = args.files or [*default_files(), *default_markdown_files()]

    totals: Counter = Counter()
    titles = 0
    markers = 0
    citations = 0
    unparseable: List[Path] = []
    for path, checked in zip(
        files, ordered_map(_check_file, files, build_supporting_text_validator)
    ):
        if isinstance(checked, str):
            print(
                f"❌ ERROR {path}: not valid YAML, so its quotes cannot be checked: {checked}"
            )
            unparseable.append(path)
            continue
        shown = Path(repo_path(path) or path)
        for error in checked.title_errors:
            titles += 1
            print(f"❌ ERROR {shown}: {error}")
        for error in checked.marker_errors:
            markers += 1
            print(f"❌ ERROR {shown}: {error}")
        for error in checked.citation_errors:
            citations += 1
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
        f"{markers} malformed markdown marker{'' if markers == 1 else 's'}; "
        f"{citations} citation{'' if citations == 1 else 's'} without a source that exists; "
        f"{len(unparseable)} unparseable file{'' if len(unparseable) == 1 else 's'}; "
        f"{len(files)} files"
    )
    failed = totals.total() > totals[Outcome.VERIFIED.value]
    return 1 if failed or titles or markers or citations or unparseable else 0


if __name__ == "__main__":
    sys.exit(main())
