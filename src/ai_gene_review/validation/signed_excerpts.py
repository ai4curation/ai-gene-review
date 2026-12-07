"""Let the reference validator verify pre-signed full-text excerpts."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml
from linkml_reference_validator.models import (
    ReferenceValidationConfig,
    SupportingTextMatch,
)
from linkml_reference_validator.validation.supporting_text_validator import (
    SupportingTextValidator,
)

_MARKER = "_ai_gene_review_signed_excerpts"
_ORIGINAL_FIND_ATTR = "_ai_gene_review_original_find_text_in_reference"
_ORIGINAL_CONFIG_INIT_ATTR = "_ai_gene_review_original_init_signed_excerpts"


def _squash_whitespace(text: str) -> str:
    """Return *text* with any run of whitespace collapsed to one space."""
    return " ".join(text.split())


def _excerpt_path(reference_id: str, signed_excerpts_dir: Path) -> Path | None:
    prefix, separator, local_id = reference_id.strip().partition(":")
    if not separator or not local_id:
        return None
    local_file_id = local_id.replace("/", "_").replace("\\", "_")
    stem = f"{prefix.upper()}_{local_file_id}"
    return signed_excerpts_dir / f"{stem}.yaml"


def _find_signed_excerpt(
    supporting_text: str,
    reference_id: str,
    signed_excerpts_dir: Path | None,
) -> SupportingTextMatch | None:
    if signed_excerpts_dir is None:
        return None
    path = _excerpt_path(reference_id, Path(signed_excerpts_dir))
    if path is None or not path.exists():
        return None

    loaded = yaml.safe_load(path.read_text()) or {}
    if loaded.get("reference_id") != reference_id:
        return None

    target = _squash_whitespace(supporting_text)
    for entry in loaded.get("excerpts") or []:
        if not isinstance(entry, dict):
            continue
        text = entry.get("text")
        if isinstance(text, str) and _squash_whitespace(text) == target:
            return SupportingTextMatch(
                found=True,
                similarity_score=1.0,
                matched_text=text,
                match_location="signed_excerpts",
            )
    return None


def install_signed_excerpt_matching() -> None:
    """Make ``signed_excerpts_dir`` config usable with the installed validator."""
    if getattr(SupportingTextValidator, _MARKER, False):
        return

    original_init = ReferenceValidationConfig.__init__
    original_find = SupportingTextValidator.find_text_in_reference

    def __init__(self: ReferenceValidationConfig, *args: Any, **data: Any) -> None:
        signed_excerpts_dir = data.pop("signed_excerpts_dir", None)
        original_init(self, *args, **data)
        object.__setattr__(
            self,
            "signed_excerpts_dir",
            Path(signed_excerpts_dir) if signed_excerpts_dir is not None else None,
        )

    def find_text_in_reference(
        self: SupportingTextValidator,
        supporting_text: str,
        reference: Any,
    ) -> SupportingTextMatch:
        match = original_find(self, supporting_text, reference)
        if match.found:
            return match
        signed_match = _find_signed_excerpt(
            supporting_text,
            reference.reference_id,
            getattr(self.config, "signed_excerpts_dir", None),
        )
        return signed_match or match

    setattr(ReferenceValidationConfig, _ORIGINAL_CONFIG_INIT_ATTR, original_init)
    setattr(SupportingTextValidator, _ORIGINAL_FIND_ATTR, original_find)
    ReferenceValidationConfig.__init__ = __init__
    SupportingTextValidator.find_text_in_reference = find_text_in_reference
    setattr(SupportingTextValidator, _MARKER, True)
