"""Limit the reference validator to the references it can read.

``linkml-reference-validator`` is given every ``reference_id`` in a document, but it can
read only papers (``PMID:``, ``DOI:``) and web pages cached under ``publications/``
(``url:``). ``file:`` and ``Reactome:`` quotes are checked against the file on disk by
``local_source_text``, and a quote citing anything else is an error, reported by
``quote_check``. So nothing is lost by not asking the reference validator about them.

A list of prefixes to skip did this before. Any prefix missing from it was fetched, and
the failure was only a warning, so a quote nobody could check passed.

A reference whose ``reference_review.replacement`` names another record of the
same paper (PubMed deleted this one as a duplicate, or replaced it) is judged as the record that
replaces it: its title must be that record's title.

Like ``title_matching``, this patches the library's classes, because the library builds
them in several places. ``reference_cli`` and ``build_supporting_text_validator`` install it.
"""

from __future__ import annotations

from typing import Any

from linkml_reference_validator.models import ValidationResult, ValidationSeverity
from linkml_reference_validator.plugins.reference_validation_plugin import (
    ReferenceValidationPlugin,
)
from linkml_reference_validator.validation.supporting_text_validator import (
    SupportingTextValidator,
)

#: Reference prefixes the reference validator reads, upper-cased.
READ_PREFIXES = frozenset({"PMID", "DOI", "URL"})

#: ``replacement.reason`` values that mean the target is another record of the same paper.
SAME_PAPER = frozenset({"DUPLICATE_RECORD", "REPLACED_RECORD"})

_SAVED = "_ai_gene_review_reference_scope"


def reads(reference_id: str) -> bool:
    """True when the reference validator can read *reference_id*.

    >>> reads("PMID:1"), reads("doi:10.1/x"), reads("url:https://x.org")
    (True, True, True)
    >>> reads("file:x.md"), reads("HPA:ENSG1"), reads("https://x.org"), reads("PMID")
    (False, False, False, False)
    """
    prefix, colon, _ = reference_id.partition(":")
    return bool(colon) and prefix.strip().upper() in READ_PREFIXES


def _not_read(reference_id: str, supporting_text: str, path: Any) -> ValidationResult:
    return ValidationResult(
        is_valid=True,
        reference_id=reference_id,
        supporting_text=supporting_text,
        severity=ValidationSeverity.INFO,
        skipped=True,
        message=f"Not read by the reference validator: {reference_id}",
        path=path,
    )


def as_replacement(instance: Any) -> Any:
    """A replaced reference record under its replacement's id; anything else unchanged.

    >>> def reference(reason):
    ...     return {"id": "PMID:1", "title": "T", "reference_review":
    ...             {"replacement": {"reference_id": "PMID:2", "reason": reason}}}
    >>> as_replacement(reference("DUPLICATE_RECORD"))["id"]
    'PMID:2'

    A mis-keyed id still names its own, different paper:

    >>> as_replacement(reference("WRONG_IDENTIFIER"))["id"]
    'PMID:1'
    """
    if not isinstance(instance, dict) or "title" not in instance:
        return instance
    review = instance.get("reference_review")
    replacement = review.get("replacement") if isinstance(review, dict) else None
    if not isinstance(replacement, dict) or replacement.get("reason") not in SAME_PAPER:
        return instance
    return {**instance, "id": replacement["reference_id"]}


def install_reference_scope() -> None:
    """Make the reference validator judge only what it can read. Idempotent.

    >>> from linkml_reference_validator.models import ReferenceValidationConfig
    >>> install_reference_scope()
    >>> validator = SupportingTextValidator(ReferenceValidationConfig())
    >>> validator.validate("a quote", "file:x.md").skipped
    True
    >>> validator.validate_title("GO_REF:0000033", "A title").skipped
    True
    >>> uninstall_reference_scope()
    """
    if _SAVED in SupportingTextValidator.__dict__:
        return
    validate = SupportingTextValidator.validate
    validate_title = SupportingTextValidator.validate_title
    validate_instance = ReferenceValidationPlugin._validate_instance

    def scoped_validate(self, supporting_text, reference_id, expected_title=None, path=None):  # type: ignore[no-untyped-def]
        # A blank or bracket-only quote is wrong whatever it cites.
        if not reads(reference_id) and not self.check_excerpt_content(supporting_text):
            return _not_read(reference_id, supporting_text, path)
        return validate(self, supporting_text, reference_id, expected_title, path)

    def scoped_validate_title(self, reference_id, expected_title, path=None):  # type: ignore[no-untyped-def]
        if not reads(reference_id):
            return _not_read(reference_id, "", path)
        return validate_title(self, reference_id, expected_title, path)

    def scoped_validate_instance(self, instance, *args, **kwargs):  # type: ignore[no-untyped-def]
        yield from validate_instance(self, as_replacement(instance), *args, **kwargs)

    setattr(SupportingTextValidator, _SAVED, (validate, validate_title, validate_instance))
    SupportingTextValidator.validate = scoped_validate  # type: ignore[method-assign]
    SupportingTextValidator.validate_title = scoped_validate_title  # type: ignore[method-assign]
    ReferenceValidationPlugin._validate_instance = scoped_validate_instance  # type: ignore[method-assign]


def uninstall_reference_scope() -> None:
    """Restore the library's own methods. A no-op when not installed."""
    if _SAVED not in SupportingTextValidator.__dict__:
        return
    validate, validate_title, validate_instance = SupportingTextValidator.__dict__[_SAVED]
    SupportingTextValidator.validate = validate  # type: ignore[method-assign]
    SupportingTextValidator.validate_title = validate_title  # type: ignore[method-assign]
    ReferenceValidationPlugin._validate_instance = validate_instance  # type: ignore[method-assign]
    delattr(SupportingTextValidator, _SAVED)
