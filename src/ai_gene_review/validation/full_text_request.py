"""Grade ``supported_by`` quotes that carry a ``full_text_request``.

A ``full_text_request`` asks someone with the cited paper's full text to check a quote. Only the
request is stored. Whether full text is available is worked out from the publications cache entry
(see ``supporting_text.reference_availability``), and whether the request is resolved is worked
out, never recorded. The rule is shared with dismech and the mechmaker template:

* A quote that exactly matches a **signed excerpt** resolves any request: a curator wrote that
  excerpt in go-claimstore for this claim, against the full text.
* Public full text in the cache resolves only a **VERIFY_SNIPPET_IN_CONTEXT** request, when the
  quote validates against it. A cached full text also holds the abstract, so a quote validating
  there says nothing about a table (CHECK_FIGURES_TABLES) or about support the abstract lacked
  (FIND_SUPPORT); those stay open until someone reads the full text and removes the request.

The quote is always checked; the request only selects how a result is reported:

* Not found, and the cache holds no full text (abstract-only, no body, not cached): a
  **warning**. The quote cannot be checked until someone with the full text checks it.
* Resolved: reported as INFO, so the request can be removed. The weekly cache warmer creates
  this case whenever it upgrades an abstract to full text, so it must not block other changes.
* Found, not resolved (in the abstract, or a FIND_SUPPORT / CHECK_FIGURES_TABLES quote found in
  cached full text): clean, and the request stays open.
* Not found, and the cache holds full text: an **error**, as for any quote. A request never
  excuses a quote that the full text does not contain.

Only ``supported_by`` items carry requests. ``references[].findings`` quotes are graded by
``validator.validate_reference_finding_supporting_text``, which excuses no mismatch, and
non-literature references (``file:``, ``Reactome:``) are checked by ``local_source_text``.

The reference validator has no per-entry severity, so :func:`install_full_text_request_grading`
re-grades the results of its LinkML plugin, the way ``title_matching`` extends its matcher;
``reference_cli`` installs both.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Any, Iterator, List, Optional, Tuple

import yaml

from ai_gene_review.validation.local_source_text import PROJECT_ROOT, baseline_key
from ai_gene_review.validation.supporting_text import (
    LITERATURE_PREFIXES,
    build_supporting_text_validator,
    cached_full_text_available,
    matches_signed_excerpt,
)

SLOT = "full_text_request"

#: The path of a ``supported_by`` list item, as the reference validator writes it.
_SUPPORTED_BY_ITEM = re.compile(r"(?:^|\.)supported_by\[\d+\]$")

_MARKER = "_ai_gene_review_full_text_request_grading"
_ORIGINAL_ATTR = "_ai_gene_review_original_validate_instance"


#: The one reason that cached public full text can resolve.
VERIFY = "VERIFY_SNIPPET_IN_CONTEXT"


class Grade(str, Enum):
    """What the check of a requested quote concluded."""

    #: Found in the cached abstract; the cache holds no full text. Still open.
    IN_ABSTRACT = "in_abstract"
    #: Found in cached full text, but the request asks for more than the quote. Still open.
    READ = "read"
    #: Not found, and the cache holds no full text: a warning.
    UNVERIFIABLE = "unverifiable"
    #: Matches a signed excerpt, or (VERIFY_SNIPPET_IN_CONTEXT) is in cached full text.
    RESOLVED = "resolved"
    #: Not found, and the cache holds full text: an error.
    WRONG_QUOTE = "wrong_quote"


def is_requested_literature_quote(instance: Any, path: str) -> bool:
    """True for a ``supported_by`` item with a ``full_text_request`` that quotes literature.

    >>> item = {"reference_id": "PMID:1", "supporting_text": "x",
    ...         "full_text_request": {"reason": "VERIFY_SNIPPET_IN_CONTEXT"}}
    >>> is_requested_literature_quote(item, "core_functions[0].supported_by[1]")
    True
    >>> is_requested_literature_quote(item, "references[0].findings[0]")
    False
    >>> is_requested_literature_quote({**item, "reference_id": "file:x.md"}, "supported_by[0]")
    False
    >>> is_requested_literature_quote({**item, "full_text_request": None}, "supported_by[0]")
    False
    """
    if not isinstance(instance, dict) or not isinstance(instance.get(SLOT), dict):
        return False
    reference_id = instance.get("reference_id")
    text = instance.get("supporting_text")
    if not isinstance(reference_id, str) or not isinstance(text, str) or not text.strip():
        return False
    prefix = reference_id.partition(":")[0].strip().upper()
    return prefix in LITERATURE_PREFIXES and bool(_SUPPORTED_BY_ITEM.search(path))


def cache_holds_full_text(reference_id: str, publications_dir: Path) -> bool:
    """True when the cached record for *reference_id* declares full text."""
    return cached_full_text_available(reference_id.strip(), Path(publications_dir)) is True


def grade(found: bool, full_text: bool, reason: str = VERIFY, signed_excerpt: bool = False) -> Grade:
    """Grade a requested quote from where it matched, what the cache holds, and the reason.

    >>> grade(True, False), grade(False, False)
    (<Grade.IN_ABSTRACT: 'in_abstract'>, <Grade.UNVERIFIABLE: 'unverifiable'>)
    >>> grade(True, True), grade(False, True)
    (<Grade.RESOLVED: 'resolved'>, <Grade.WRONG_QUOTE: 'wrong_quote'>)

    Cached full text resolves only VERIFY_SNIPPET_IN_CONTEXT:

    >>> grade(True, True, "FIND_SUPPORT"), grade(True, True, "CHECK_FIGURES_TABLES")
    (<Grade.READ: 'read'>, <Grade.READ: 'read'>)

    A signed excerpt resolves any request:

    >>> grade(True, False, "FIND_SUPPORT", signed_excerpt=True)
    <Grade.RESOLVED: 'resolved'>
    """
    if found and signed_excerpt:
        return Grade.RESOLVED
    if full_text:
        if not found:
            return Grade.WRONG_QUOTE
        return Grade.RESOLVED if reason == VERIFY else Grade.READ
    return Grade.IN_ABSTRACT if found else Grade.UNVERIFIABLE


def quote_missing(result: Any) -> bool:
    """True when an upstream ``ValidationResult`` failed only because the text was not there.

    A substring miss, a reference that could not be fetched, or a record with no
    content qualifies; an insubstantial quote (blank, only editorial brackets) or a
    title mismatch does not, since a request says nothing about those.
    """
    if result.is_valid:
        return False
    if result.unavailable:
        return True
    match = result.match_result
    return match is not None and not match.found


def matched_signed_excerpt(result: Any) -> bool:
    """True when an upstream ``ValidationResult`` matched a signed excerpt."""
    match = result.match_result
    return bool(result.is_valid and match is not None and match.match_location == "signed_excerpts")


def grade_result(
    result: Any, full_text: bool, reason: str = VERIFY, in_signed_excerpt: bool = False
) -> Optional[Grade]:
    """Grade an upstream result, or None when it failed for a reason a request does not cover.

    *in_signed_excerpt* is asked separately (``supporting_text.matches_signed_excerpt``),
    since the validator stops at the first match.
    """
    missing = quote_missing(result)
    if not result.is_valid and not missing:
        return None
    signed = matched_signed_excerpt(result) or in_signed_excerpt
    return grade(not missing or signed, full_text, reason, signed)


def request_reason(item: dict) -> str:
    """The request's reason (VERIFY_SNIPPET_IN_CONTEXT when unstated)."""
    return str(item[SLOT].get("reason") or VERIFY)


def _resolved_message(reference_id: str, signed_excerpt: bool) -> str:
    where = "a signed excerpt" if signed_excerpt else "the cached full text"
    return (
        f"{SLOT} resolved: the quote validates against {where} of {reference_id}; "
        f"the request can be removed"
    )


def install_full_text_request_grading() -> None:
    """Re-grade the reference validator plugin's results for requested ``supported_by`` quotes.

    Installing again replaces the previous installation.
    """
    from linkml.validator.report import Severity
    from linkml.validator.report import ValidationResult as LinkMLValidationResult
    from linkml_reference_validator.plugins.reference_validation_plugin import (
        ReferenceValidationPlugin,
    )

    uninstall_full_text_request_grading()
    original = ReferenceValidationPlugin._validate_instance

    # The plugin recurses through ``_validate_instance`` with extra positional
    # arguments (inherited references and title, since 0.9); pass them through.
    def _validate_instance(self, instance, class_name, path, *args, **kwargs):  # type: ignore[no-untyped-def]
        if not is_requested_literature_quote(instance, path):
            yield from original(self, instance, class_name, path, *args, **kwargs)
            return
        results = list(original(self, instance, class_name, path, *args, **kwargs))
        reference_id = instance["reference_id"].strip()
        quote = instance["supporting_text"]
        excerpt_path = f"{path}.supporting_text" if path else "supporting_text"
        full_text = cache_holds_full_text(reference_id, self.cache_dir)
        # Runs after the plugin's own check, so the record is already loaded.
        check = self.validator.validate(quote, reference_id, path=excerpt_path)
        signed = matches_signed_excerpt(reference_id, quote, self.validator.config.signed_excerpts_dir)
        verdict = grade_result(check, full_text, request_reason(instance), signed)
        for result in results:
            if (
                verdict == Grade.UNVERIFIABLE
                and result.instantiates == excerpt_path
                and result.severity == Severity.ERROR
            ):
                result = result.model_copy(update={
                    "severity": Severity.WARN,
                    "message": f"{result.message} ({SLOT}: the cached record holds no "
                    "full text, so the quote cannot be checked yet)",
                })
            yield result
        if verdict == Grade.RESOLVED:
            yield LinkMLValidationResult(
                type="reference_validation",
                severity=Severity.INFO,
                message=_resolved_message(reference_id, signed or matched_signed_excerpt(check)),
                instance={"supporting_text": quote, "reference_id": reference_id},
                instantiates=excerpt_path,
                context=[excerpt_path],
                source="ReferenceValidationPlugin",
            )

    setattr(ReferenceValidationPlugin, _ORIGINAL_ATTR, original)
    ReferenceValidationPlugin._validate_instance = _validate_instance  # type: ignore[method-assign]
    setattr(ReferenceValidationPlugin, _MARKER, True)


def uninstall_full_text_request_grading() -> None:
    """Restore the plugin's own ``_validate_instance``. A no-op when not installed."""
    from linkml_reference_validator.plugins.reference_validation_plugin import (
        ReferenceValidationPlugin,
    )

    if not getattr(ReferenceValidationPlugin, _MARKER, False):
        return
    ReferenceValidationPlugin._validate_instance = getattr(  # type: ignore[method-assign]
        ReferenceValidationPlugin, _ORIGINAL_ATTR
    )
    delattr(ReferenceValidationPlugin, _ORIGINAL_ATTR)
    delattr(ReferenceValidationPlugin, _MARKER)


# --- Corpus scan, shared with `just full-text-requests` ---


@dataclass(frozen=True)
class RequestedQuote:
    """One ``supported_by`` item carrying a ``full_text_request``, and its grade."""

    file: str
    path: str
    reference_id: str
    quote: Optional[str]
    request: dict
    #: None for an item the reference validator cannot grade: no literature quote, or a
    #: quote that fails for a reason a request does not cover (blank, editorial-only).
    grade: Optional[Grade]


def iter_requests(data: Any, path: str = "") -> Iterator[Tuple[str, dict]]:
    """Yield ``(path, item)`` for every item in *data* that carries a ``full_text_request``.

    >>> doc = {"core_functions": [{"supported_by": [
    ...     {"reference_id": "PMID:1", "supporting_text": "x",
    ...      "full_text_request": {"reason": "FIND_SUPPORT"}},
    ...     {"reference_id": "PMID:2", "supporting_text": "y"}]}]}
    >>> [p for p, _ in iter_requests(doc)]
    ['core_functions[0].supported_by[0]']
    """
    if isinstance(data, dict):
        if isinstance(data.get(SLOT), dict):
            yield path, data
        for key, value in data.items():
            yield from iter_requests(value, f"{path}.{key}" if path else str(key))
    elif isinstance(data, list):
        for i, value in enumerate(data):
            yield from iter_requests(value, f"{path}[{i}]")


def scan_files(
    files: List[Path],
    publications_dir: Path = PROJECT_ROOT / "publications",
    signed_excerpts_dir: Optional[Path] = None,
) -> List[RequestedQuote]:
    """Grade every ``full_text_request`` in *files* against the cache and signed excerpts.

    *signed_excerpts_dir* defaults to the one in the reference validator config.
    """
    validator, publications_dir = build_supporting_text_validator(publications_dir)
    if validator is None:
        raise RuntimeError("linkml_reference_validator is not installed")
    signed_dir = signed_excerpts_dir or validator.config.signed_excerpts_dir
    found: List[RequestedQuote] = []
    for file in files:
        data = yaml.safe_load(file.read_text())
        key = baseline_key(file) or str(file)
        for path, item in iter_requests(data):
            reference_id = str(item.get("reference_id") or "").strip()
            quote = item.get("supporting_text")
            verdict = None
            if is_requested_literature_quote(item, path):
                verdict = grade_result(
                    validator.validate(quote, reference_id),
                    cache_holds_full_text(reference_id, publications_dir),
                    request_reason(item),
                    matches_signed_excerpt(reference_id, str(quote), signed_dir),
                )
            found.append(RequestedQuote(key, path, reference_id, quote, item[SLOT], verdict))
    return found
