"""Check that a recorded reference title is the title of the paper its id points to.

A wrong title usually means a wrong PMID, or a title written from memory. Gene reviews get
this check from the reference validator's LinkML plugin; every other kind of file gets it
here, from ``just validate-quotes`` (``quote_check``) and ``module_validator``.
"""

from __future__ import annotations

from pathlib import Path
from typing import Iterator, List, Optional, Tuple

from ai_gene_review.validation.reference_scope import as_replacement
from ai_gene_review.validation.supporting_text import (
    LITERATURE_PREFIXES,
    build_supporting_text_validator,
    is_unfetchable,
)

#: Keys that may hold a reference's id, in priority order.
ID_KEYS = ("id", "source_id", "reference_id")


def iter_reference_titles(obj: object) -> Iterator[Tuple[str, str]]:
    """Yield ``(reference_id, title)`` for every literature reference with a title.

    A reference is any mapping carrying a literature identifier -- ``id`` (top
    level ``references:`` list), ``source_id`` or ``reference_id`` with a
    ``PMID:``/``DOI:`` prefix -- alongside a non-empty ``title``. A record PubMed
    deleted as a duplicate is yielded as the record that replaces it. Non-literature
    ids (``GO:``, ``file:``, ``PANTHER:``, local node ids, ``MODULE:...``) are
    ignored: they have no fetchable publication title to check against.

    >>> doc = {"references": [{"id": "PMID:1", "title": "A"}],
    ...        "module": {"id": "notch", "label": "Notch",
    ...                   "evidence": [{"source_id": "GO:1", "title": "grounding"}]}}
    >>> list(iter_reference_titles(doc))
    [('PMID:1', 'A')]
    """
    if isinstance(obj, dict):
        ref_id = next((obj[k] for k in ID_KEYS if obj.get(k)), None)
        title = obj.get("title")
        if (
            isinstance(ref_id, str)
            and isinstance(title, str)
            and title.strip()
            and ref_id.split(":", 1)[0].upper() in LITERATURE_PREFIXES
        ):
            yield (as_replacement({**obj, "id": ref_id})["id"], title)
        for value in obj.values():
            yield from iter_reference_titles(value)
    elif isinstance(obj, list):
        for item in obj:
            yield from iter_reference_titles(item)


def validate_reference_titles(
    doc: object,
    publications_dir: Optional[Path] = None,
) -> List[str]:
    """Verify every literature reference title against the cited publication.

    For each ``PMID:``/``DOI:`` reference that carries a ``title`` (in the top
    level ``references:`` list or an inline ``EvidenceItem``), the title is
    compared (normalized) with the fetched/cached publication title using the
    matcher gene reviews use. Returns an error for each title that does not
    match its publication (a wrong PMID, a stale or abbreviated title) and for each
    reference that is not cached and cannot be fetched.

    A no-op when the reference validator is not installed.
    """
    if not isinstance(doc, dict):
        return []
    refs = list(dict.fromkeys(iter_reference_titles(doc)))  # de-dupe, keep order
    if not refs:
        return []

    validator, _ = build_supporting_text_validator(publications_dir)
    if validator is None:
        return []

    errors: List[str] = []
    for ref_id, title in refs:
        try:
            result = validator.validate_title(ref_id, title)
        except Exception as exc:  # noqa: BLE001 - external publication service
            errors.append(
                f"Reference title unverified ({ref_id}): fetch failed: "
                f"{type(exc).__name__}: {exc}"
            )
            continue
        if result.is_valid:
            continue
        message = str(getattr(result, "message", "") or "")
        if is_unfetchable(message):
            errors.append(f"Reference title unverified ({ref_id}): {message}")
        else:
            errors.append(f"Reference title mismatch ({ref_id}): {message}")
    return errors
