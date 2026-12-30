"""Shared helpers for validating literature supporting-text snippets."""

from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Optional

import re

import yaml


LITERATURE_PREFIXES = frozenset({"PMID", "DOI"})


@lru_cache(maxsize=None)
def build_supporting_text_validator(publications_dir: Optional[Path] = None):
    """Build the shared deterministic supporting-text validator.

    The validator is configured from ``conf/reference_validator_config.yaml`` —
    the same file the CLI passes to the external reference validator via
    ``--config`` — so the repo-local ``findings`` path and the CLI/``supported_by``
    path agree. In particular this loads ``literal_bracket_patterns``, which keep
    bracketed chemical notation such as ``[4Fe-4S]`` or ``[Na(+)]`` from being
    stripped as citation markers. Only references it can read are judged (see
    ``reference_scope``).
    ``cache_dir`` is taken from ``publications_dir`` and ``fetch_full_text`` is
    forced off regardless of what the config declares. A literature quote may
    also match the cached record's title (see ``title_matching``), or exactly match
    an excerpt in ``signed_excerpts/<STEM>.yaml`` (``signed_excerpts_dir``).
    """
    project_root = Path(__file__).resolve().parents[3]
    if publications_dir is None:
        publications_dir = project_root / "publications"
    try:
        from linkml_reference_validator.models import ReferenceValidationConfig
        from linkml_reference_validator.validation.supporting_text_validator import (
            SupportingTextValidator,
        )
    except ImportError:
        return None, publications_dir
    from ai_gene_review.validation.reference_scope import install_reference_scope
    from ai_gene_review.validation.title_matching import install_title_matching

    install_title_matching()
    install_reference_scope()

    config_data: dict = {}
    config_path = project_root / "conf" / "reference_validator_config.yaml"
    if config_path.exists():
        loaded = yaml.safe_load(config_path.read_text())
        if isinstance(loaded, dict):
            config_data = dict(loaded)

    # The caller owns the cache directory; never let the config's relative
    # cache_dir override the resolved absolute path. Resolve reference_base_dir
    # and signed_excerpts_dir against the project root so file: references and
    # signed excerpts still resolve from any working directory, and force
    # full-text fetching off (the findings path only checks cached text).
    config_data["cache_dir"] = publications_dir
    config_data["fetch_full_text"] = False
    for key in ("reference_base_dir", "signed_excerpts_dir"):
        value = config_data.get(key)
        if value is not None and not Path(value).is_absolute():
            config_data[key] = project_root / value

    config = ReferenceValidationConfig(**config_data)
    return SupportingTextValidator(config), publications_dir


def is_unfetchable(message: str) -> bool:
    """Return whether a validation failure reflects unavailable source text."""
    lowered = message.lower()
    return "could not fetch" in lowered or "no records found" in lowered


def clear_publication_caches() -> None:
    """Drop the memoised reads of the publication cache.

    ``reference_availability``, ``cached_record_has_no_body`` and
    ``cached_text_missing`` are ``lru_cache``d filesystem reads with no invalidation, which
    is fine for a validation run (nothing writes) and a trap for a repair workflow: call
    ``cache_publication(pmid, force=True)`` and re-validate **in the same process** and you
    get the pre-repair answer. Exactly that sequence repaired six stub records in this
    repository; it only escaped the trap because the steps ran as separate processes.

    Call this after any write to ``publications/``.
    """
    reference_availability.cache_clear()
    cached_record_has_no_body.cache_clear()
    cached_text_missing.cache_clear()


#: ``content_type`` values that mean the record carries no full text. A negative list,
#: matching ``etl/publication.py``: any other value (``full_text_xml``, ``full_text_html``,
#: ``full_text_pdf``, ``url``, ...) means full text is present.
NO_FULL_TEXT_CONTENT_TYPES = frozenset({"abstract_only", "unavailable"})


@lru_cache(maxsize=None)
def cached_record_has_no_body(
    reference_id: str,
    publications_dir: Path,
) -> bool:
    """True when the cached record carries no prose worth quoting.

    A record can be cached, report ``full_text_available: false``, and still have nothing in
    it -- six such stubs existed in this repository, each with ``authors: []`` and a body of
    ``"Cached metadata for local validation."``. Telling an author to "quote a verbatim
    substring of the cached abstract" is impossible advice there, and the remedy is different:
    the metadata fetch failed, so the record needs re-fetching rather than a better quote.

    Deliberately conservative: this keys on the stub's literal signature and on an empty
    body, not on a length threshold. A first version used ``len(body) < 80`` and immediately
    misclassified a genuinely short abstract in the test suite as a stub -- short abstracts
    exist, and telling their authors to re-fetch a perfectly good record is the same class of
    impossible advice this function was added to remove.
    """
    prefix, separator, _ = reference_id.partition(":")
    if not separator or prefix.upper() not in {"PMID", "DOI"}:
        return False
    text = _cached_text(reference_id, publications_dir)
    if text is None:
        return False
    body = text.split("---", 2)[-1]
    body = re.sub(r"^#.*$", "", body, flags=re.M)          # drop the title heading
    body = re.sub(r"^##\s*\w[\w \t]*$", "", body, flags=re.M)  # drop section headings
    body = re.sub(r"\s+", " ", body).strip()
    return not body or body == "Cached metadata for local validation."


@lru_cache(maxsize=None)
def cached_text_missing(reference_id: str, publications_dir: Path) -> bool:
    """True when no cached record exists for *reference_id* at all.

    Distinct from ``cached_full_text_available(...) is None``, which means "availability is
    not recorded" and is true of plenty of records that are cached and have a full body.
    Conflating the two is what this predicate exists to prevent.
    """
    return _cached_text(reference_id, publications_dir) is None


def _cached_text(reference_id: str, publications_dir: Path) -> Optional[str]:
    """Raw text of the cached record for *reference_id*, or None."""
    prefix, separator, identifier = reference_id.partition(":")
    if not separator:
        return None
    if prefix.upper() == "PMID":
        filename = f"PMID_{identifier}.md"
    elif prefix.upper() == "DOI":
        filename = f"DOI_{identifier.replace('/', '_')}.md"
    else:
        return None
    path = publications_dir / filename
    return path.read_text() if path.exists() else None


#: ``oa_status`` values that mean some version of the work is free to read.
OPEN_ACCESS_STATUSES = frozenset({"gold", "green", "hybrid", "bronze", "diamond"})


@dataclass(frozen=True)
class FullTextAvailability:
    """What the publications cache says about one reference's full text.

    Worked out from the cache entry every time; never stored in a review. Both
    cache formats are read: the linkml-reference-validator one (``content_type``,
    ``full_text_attempted``, ``full_text_declined``, ``oa_status``, ``license``)
    and the older ``full_text_available`` one.

    >>> FullTextAvailability(cached=True, full_text=False, content_type="abstract_only").badge
    'abstract only'
    >>> FullTextAvailability(cached=True, full_text=True, oa_status="green", license="cc-by").badge
    'full text · green OA · cc-by'
    >>> FullTextAvailability(cached=True, full_text=False, oa_status="gold", full_text_attempted=True).badge
    'abstract only · gold OA · fetch attempted'
    >>> FullTextAvailability(cached=True, full_text=False, full_text_declined="landing_page_only").badge
    'abstract only · declined: landing_page_only'
    >>> FullTextAvailability(cached=False).badge
    'not cached'
    >>> FullTextAvailability(cached=True, full_text=False, pmcid="PMC1").open_access
    True
    """

    cached: bool
    full_text: Optional[bool] = None
    content_type: Optional[str] = None
    full_text_attempted: bool = False
    full_text_declined: Optional[str] = None
    oa_status: Optional[str] = None
    license: Optional[str] = None
    pmcid: Optional[str] = None
    doi: Optional[str] = None
    year: Optional[str] = None
    journal: Optional[str] = None

    @property
    def open_access(self) -> bool:
        """True when some version is free to read: an open ``oa_status`` or a PMC copy."""
        return (self.oa_status or "").lower() in OPEN_ACCESS_STATUSES or bool(self.pmcid)

    @property
    def badge(self) -> str:
        """A short label for rendered pages and reports."""
        if not self.cached:
            return "not cached"
        if self.full_text is None:
            parts = ["availability not recorded"]
        else:
            parts = ["full text" if self.full_text else "abstract only"]
        if self.oa_status:
            parts.append(f"{self.oa_status} OA")
        if self.license:
            parts.append(self.license)
        if not self.full_text and self.full_text_declined:
            parts.append(f"declined: {self.full_text_declined}")
        elif not self.full_text and self.full_text_attempted:
            parts.append("fetch attempted")
        return " · ".join(parts)


def _frontmatter(text: str) -> Optional[dict]:
    """The YAML header of a cached record, or None when it has none."""
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    loaded = yaml.safe_load(text[3:end])
    return loaded if isinstance(loaded, dict) else None


def _optional_str(value: object) -> Optional[str]:
    return None if value is None else str(value)


@lru_cache(maxsize=None)
def reference_availability(reference_id: str, publications_dir: Path) -> FullTextAvailability:
    """Work out full-text availability for *reference_id* from its cache entry."""
    text = _cached_text(reference_id, publications_dir)
    if text is None:
        return FullTextAvailability(cached=False)
    header = _frontmatter(text) or {}
    content_type = header.get("content_type")
    full_text: Optional[bool] = None
    if "full_text_available" in header:
        full_text = bool(header["full_text_available"])
    elif isinstance(content_type, str):
        # A NEGATIVE list, matching etl/publication.py: an earlier positive allow-list
        # here named only full_text_html and full_text_pdf, so every full_text_xml record
        # resolved to "not recorded".
        full_text = content_type.lower() not in NO_FULL_TEXT_CONTENT_TYPES
    return FullTextAvailability(
        cached=True,
        full_text=full_text,
        content_type=_optional_str(content_type),
        full_text_attempted=bool(header.get("full_text_attempted", False)),
        full_text_declined=_optional_str(header.get("full_text_declined")),
        oa_status=_optional_str(header.get("oa_status")),
        license=_optional_str(header.get("license")),
        pmcid=_optional_str(header.get("pmcid")),
        doi=_optional_str(header.get("doi")),
        year=_optional_str(header.get("year")),
        journal=_optional_str(header.get("journal")),
    )


def matches_signed_excerpt(reference_id: str, quote: str, signed_excerpts_dir: Optional[Path]) -> bool:
    """True when *quote* is exactly (whitespace collapsed) an excerpt in the reference's signed bundle.

    Asked separately from the validator, which stops at the first match: a quote also found
    in the abstract never reaches the signed excerpts.

    >>> matches_signed_excerpt("PMID:1", "x", None)
    False
    """
    if signed_excerpts_dir is None:
        return False
    from linkml_reference_validator.cache import cache_filename

    bundle = Path(signed_excerpts_dir) / f"{Path(cache_filename(reference_id.strip())).stem}.yaml"
    if not bundle.is_file():
        return False
    target = " ".join(quote.split())
    excerpts = (yaml.safe_load(bundle.read_text()) or {}).get("excerpts") or []
    for item in excerpts:
        text = item if isinstance(item, str) else (item.get("text") or item.get("snippet") or item.get("supporting_text"))
        if isinstance(text, str) and " ".join(text.split()) == target:
            return True
    return False


def cached_full_text_available(
    reference_id: str,
    publications_dir: Path,
) -> Optional[bool]:
    """Return cached full-text availability, or `None` when not recorded or not cached."""
    return reference_availability(reference_id, publications_dir).full_text
