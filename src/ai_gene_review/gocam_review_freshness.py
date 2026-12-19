"""Freshness of GO-CAM reviews against the cached model they assessed.

A GO-CAM review (``gocams/<id>/<id>-review.yaml``) pins the model version it
read in ``reviewed_version`` (``date_modified`` plus the SHA-256 of the cached
``-src.yaml``). The GO-CAM cache is refreshed from upstream with
``just cache-gocams``, which records each model's current hash and whether it
has been withdrawn in ``gocams/manifest.tsv``. Freshness is computed from the
two, never stored:

* ``CURRENT``: the cached model is the version the review read.
* ``OUTDATED``: the model changed upstream after the review. The review is kept
  as the record of what it assessed and is flagged for re-review.
* ``WITHDRAWN``: the model was deleted upstream, left the production set, or
  its state is no longer ``production``. The cache keeps its last snapshot.
* ``UNPINNED``: the review records no ``reviewed_version``.

Freshness problems are warnings: they never fail validation.
"""

from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Iterable, Optional

import re
import yaml

from ai_gene_review.etl.gocam import (
    DEFAULT_CACHE_DIR,
    content_sha256,
    normalize_gocam_id,
    read_manifest,
    review_path,
    src_path,
)


class Freshness(str, Enum):
    """Computed freshness of a GO-CAM review."""

    CURRENT = "CURRENT"
    OUTDATED = "OUTDATED"
    WITHDRAWN = "WITHDRAWN"
    UNPINNED = "UNPINNED"


@dataclass
class ReviewFreshness:
    """Freshness of one review, with the versions it was decided on."""

    model_id: str
    freshness: Freshness
    reviewed_date: str = ""
    current_date: str = ""
    detail: str = ""

    @property
    def is_warning(self) -> bool:
        """True for anything but a current review."""
        return self.freshness != Freshness.CURRENT


def classify(
    pin: Optional[dict],
    current_sha: Optional[str],
    withdrawn: bool,
) -> Freshness:
    """Classify a review from its pin and the cache state.

    Withdrawal wins over everything: a withdrawn model cannot be re-reviewed
    against a newer version.

    Examples:
        >>> classify({"content_sha256": "a"}, "a", withdrawn=False).value
        'CURRENT'
        >>> classify({"content_sha256": "a"}, "b", withdrawn=False).value
        'OUTDATED'
        >>> classify({"content_sha256": "a"}, "a", withdrawn=True).value
        'WITHDRAWN'
        >>> classify({"content_sha256": "a"}, None, withdrawn=False).value
        'WITHDRAWN'
        >>> classify(None, "a", withdrawn=False).value
        'UNPINNED'
    """
    if withdrawn or current_sha is None:
        return Freshness.WITHDRAWN
    if not pin or not pin.get("content_sha256"):
        return Freshness.UNPINNED
    if pin["content_sha256"] == current_sha:
        return Freshness.CURRENT
    return Freshness.OUTDATED


def review_freshness(
    path: Path, cache_dir: Path = DEFAULT_CACHE_DIR
) -> ReviewFreshness:
    """Compute the freshness of one review file.

    The manifest row is authoritative when present; without one (a cache that
    predates the manifest) the cached ``-src.yaml`` is hashed directly.
    """
    review = yaml.safe_load(Path(path).read_text()) or {}
    mid = normalize_gocam_id(review.get("model") or Path(path).parent.name)
    pin = review.get("reviewed_version")
    row = read_manifest(cache_dir).get(mid)
    src = src_path(mid, cache_dir)
    if row is not None:
        current_sha: Optional[str] = row["content_sha256"]
        current_date = row["date_modified"]
        withdrawn = row["cache_status"] == "withdrawn"
        reason = row.get("withdrawn_reason", "")
    elif src.exists():
        current_sha = content_sha256(src)
        current_date = str(
            (yaml.safe_load(src.read_text()) or {}).get("date_modified") or ""
        )
        withdrawn, reason = False, ""
    else:
        current_sha, current_date, withdrawn, reason = None, "", True, "not cached"
    freshness = classify(pin, current_sha, withdrawn)
    detail = {
        Freshness.CURRENT: "",
        Freshness.OUTDATED: "model changed upstream since the review; re-review it",
        Freshness.WITHDRAWN: f"model withdrawn ({reason or 'no longer production'}); "
        "the review is kept for the record",
        Freshness.UNPINNED: "review records no reviewed_version; run `just pin-gocam-reviews`",
    }[freshness]
    return ReviewFreshness(
        model_id=mid,
        freshness=freshness,
        reviewed_date=str((pin or {}).get("date_modified") or ""),
        current_date=current_date,
        detail=detail,
    )


def iter_reviews(cache_dir: Path = DEFAULT_CACHE_DIR) -> Iterable[Path]:
    """Every GO-CAM review file under the cache, sorted."""
    return sorted(Path(cache_dir).glob("*/*-review.yaml"))


_PIN_BLOCK = re.compile(r"^reviewed_version:\n(?:[ ]+.*\n)*", re.MULTILINE)
_MODEL_LINE = re.compile(r"^model:.*\n", re.MULTILINE)


def pin_text(text: str, date_modified: str, sha: str) -> str:
    """Insert or replace the top-level ``reviewed_version`` block in review YAML.

    Text-level so the rest of a hand-written review keeps its formatting. A new
    block goes directly after the top-level ``model:`` line.

    Examples:
        >>> print(pin_text("model: gomodel:X\\ntitle: T\\n", "2026-06-08", "ab"), end="")
        model: gomodel:X
        reviewed_version:
          date_modified: '2026-06-08'
          content_sha256: ab
        title: T
        >>> once = pin_text("model: gomodel:X\\ntitle: T\\n", "2026-06-08", "ab")
        >>> print(pin_text(once, "2026-07-01", "cd"), end="")
        model: gomodel:X
        reviewed_version:
          date_modified: '2026-07-01'
          content_sha256: cd
        title: T
    """
    block = (
        "reviewed_version:\n"
        f"  date_modified: '{date_modified}'\n"
        f"  content_sha256: {sha}\n"
    )
    if _PIN_BLOCK.search(text):
        return _PIN_BLOCK.sub(lambda _: block, text, count=1)
    match = _MODEL_LINE.search(text)
    if match is None:
        raise ValueError("review has no top-level model: line")
    return text[: match.end()] + block + text[match.end() :]


def pin_review(
    model_id: str, cache_dir: Path = DEFAULT_CACHE_DIR, repin: bool = False
) -> bool:
    """Pin a review to the currently cached model version.

    Returns True when the file changed. An existing pin is replaced only with
    ``repin`` — the step that records a completed re-review.
    """
    mid = normalize_gocam_id(model_id)
    path = review_path(mid, cache_dir)
    src = src_path(mid, cache_dir)
    text = path.read_text()
    review = yaml.safe_load(text) or {}
    if review.get("reviewed_version") and not repin:
        return False
    cached = yaml.safe_load(src.read_text()) or {}
    new = pin_text(text, str(cached.get("date_modified") or ""), content_sha256(src))
    if new == text:
        return False
    path.write_text(new)
    return True
