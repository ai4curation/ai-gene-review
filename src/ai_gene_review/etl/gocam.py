"""ETL for fetching and caching GO-CAM (Gene Ontology Causal Activity Model) data.

GO-CAMs are curated causal activity models. There are ~2,000 "production"
(reviewed, published) models, enumerated by the canonical index at
:data:`PRODUCTION_INDEX_URL`. Each model is fetched as low-level Minerva JSON,
translated into the clean ``gocam-py`` :class:`~gocam.datamodel.Model`
(activity-centric / annoton view), and cached as YAML under::

    gocams/<model_id>/<model_id>-src.yaml

The per-model folder leaves room for reviewer-authored companion files such as
``<model_id>-review.yaml`` and ``<model_id>-notes.md`` (mirroring the gene and
reactome caching conventions). ``-src.yaml`` is the canonical fetched artifact
and should not be hand-edited.
"""

from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator, Optional, Union

import csv
import hashlib
import json
import requests
import subprocess
import threading
import yaml
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from gocam.datamodel import Model
from gocam.translation.minerva_wrapper import MinervaWrapper

#: Canonical list of production (reviewed) GO-CAM models (~2k entries).
PRODUCTION_INDEX_URL = "https://go-public.s3.amazonaws.com/files/gocam-models.json"

#: Per-model low-level Minerva JSON product.
LOW_LEVEL_URL_TEMPLATE = (
    "https://live-go-cam.geneontology.io/product/json/low-level/{model_id}.json"
)

#: Default top-level cache directory.
DEFAULT_CACHE_DIR = Path("gocams")

#: Per-model refresh state written by :func:`refresh_gocam_cache`.
MANIFEST_NAME = "manifest.tsv"

#: Columns of the manifest TSV.
MANIFEST_COLUMNS = [
    "model_id",
    "cache_status",
    "upstream_state",
    "date_modified",
    "content_sha256",
    "withdrawn_since",
    "withdrawn_reason",
]

#: Columns of the generated gene/activity index TSV.
INDEX_COLUMNS = [
    "gene_product",
    "gene_label",
    "model_id",
    "model_title",
    "taxon",
    "activity_id",
    "molecular_function",
    "mf_label",
    "biological_process",
    "bp_label",
    "cellular_component",
    "cc_label",
]


def normalize_gocam_id(value: str) -> str:
    """Return the bare local GO-CAM model id, stripping prefixes and URLs.

    Examples:
        >>> normalize_gocam_id('gomodel:568b0f9600000284')
        '568b0f9600000284'
        >>> normalize_gocam_id('http://model.geneontology.org/568b0f9600000284')
        '568b0f9600000284'
        >>> normalize_gocam_id('568b0f9600000284')
        '568b0f9600000284'
        >>> normalize_gocam_id('GO_CAM:gomodel:568b0f9600000284')
        '568b0f9600000284'
        >>> normalize_gocam_id(' 568b0f9600000284 ')
        '568b0f9600000284'
    """
    text = str(value).strip().rstrip("/")
    # URL form: take the last path segment.
    text = text.split("/")[-1]
    # CURIE/prefixed form: take the segment after the last colon.
    if ":" in text:
        text = text.split(":")[-1]
    return text


@dataclass
class GoCamActivityRow:
    """One row of the GO-CAM gene/activity index (a single annoton).

    Each production GO-CAM activity ("annoton") couples a gene product
    (``enabled_by``) to a molecular function and, optionally, a biological
    process (``part_of``) and cellular component (``occurs_in``).
    """

    gene_product: Optional[str]
    gene_label: Optional[str]
    model_id: str
    model_title: Optional[str]
    taxon: Optional[str]
    activity_id: str
    molecular_function: Optional[str]
    mf_label: Optional[str]
    biological_process: Optional[str]
    bp_label: Optional[str]
    cellular_component: Optional[str]
    cc_label: Optional[str]

    def as_index_row(self) -> list[Optional[str]]:
        """Return the values ordered to match :data:`INDEX_COLUMNS`."""
        return [
            self.gene_product,
            self.gene_label,
            self.model_id,
            self.model_title,
            self.taxon,
            self.activity_id,
            self.molecular_function,
            self.mf_label,
            self.biological_process,
            self.bp_label,
            self.cellular_component,
            self.cc_label,
        ]


def model_dir(model_id: str, cache_dir: Path = DEFAULT_CACHE_DIR) -> Path:
    """Return the per-model cache directory for a model id."""
    return Path(cache_dir) / normalize_gocam_id(model_id)


def src_path(model_id: str, cache_dir: Path = DEFAULT_CACHE_DIR) -> Path:
    """Return the canonical ``-src.yaml`` path for a model id.

    Examples:
        >>> src_path('gomodel:568b0f9600000284', cache_dir=Path('gocams')).as_posix()
        'gocams/568b0f9600000284/568b0f9600000284-src.yaml'
    """
    mid = normalize_gocam_id(model_id)
    return model_dir(mid, cache_dir) / f"{mid}-src.yaml"


def list_production_models(
    index_url: str = PRODUCTION_INDEX_URL,
    session: Optional[requests.Session] = None,
) -> list[dict]:
    """Fetch the canonical list of production GO-CAM models.

    Returns:
        A list of dicts with keys ``id`` (bare local id), ``title``, ``date``,
        and ``groups`` (list of group names).
    """
    getter = session.get if session is not None else requests.get
    response = getter(index_url, timeout=60)
    response.raise_for_status()
    entries = response.json()
    models = []
    for entry in entries:
        models.append(
            {
                "id": normalize_gocam_id(entry.get("gocam", "")),
                "title": entry.get("title"),
                "date": entry.get("date"),
                "groups": entry.get("groupnames") or [],
            }
        )
    return models


def fetch_minerva_json(
    model_id: str, session: Optional[requests.Session] = None
) -> dict:
    """Fetch the low-level Minerva JSON for a single model."""
    mid = normalize_gocam_id(model_id)
    url = LOW_LEVEL_URL_TEMPLATE.format(model_id=mid)
    getter = session.get if session is not None else requests.get
    response = getter(url, timeout=60)
    response.raise_for_status()
    return response.json()


def minerva_json_to_model(raw: dict) -> Model:
    """Translate low-level Minerva JSON into a ``gocam-py`` :class:`Model`."""
    return MinervaWrapper().minerva_object_to_model(raw)


def canonical_order(value: Any) -> Any:
    """Sort every list in a JSON-like tree, recursively; keep mapping key order.

    The live Minerva JSON does not list individuals in a stable order, so the
    same model can serialize differently from one day to the next. No list in a
    GO-CAM model carries meaning in its order, so sorting each one (by the
    element's canonical JSON) makes the cached YAML a function of content only.
    A review pins the SHA-256 of this file, so stability here is what keeps an
    unchanged model from looking changed.

    Examples:
        >>> canonical_order({"b": [{"id": "z"}, {"id": "a"}], "a": [3, 1, 2]})
        {'b': [{'id': 'a'}, {'id': 'z'}], 'a': [1, 2, 3]}
    """
    if isinstance(value, dict):
        return {key: canonical_order(item) for key, item in value.items()}
    if isinstance(value, list):
        items = [canonical_order(item) for item in value]
        return sorted(items, key=lambda item: json.dumps(item, sort_keys=True))
    return value


def model_to_yaml(model: Model) -> str:
    """Serialize a :class:`Model` to canonical YAML (omitting null fields).

    Lists are put in :func:`canonical_order`, so the output depends only on the
    model's content, not on upstream ordering.
    """
    return yaml.dump(
        canonical_order(model.model_dump(exclude_none=True, mode="json")),
        sort_keys=False,
        allow_unicode=True,
    )


def load_cached_model(
    model_id: str, cache_dir: Path = DEFAULT_CACHE_DIR
) -> Optional[Model]:
    """Load a cached ``-src.yaml`` back into a :class:`Model`, or None if absent."""
    path = src_path(model_id, cache_dir)
    if not path.exists():
        return None
    data = yaml.safe_load(path.read_text())
    return Model(**data)


def cache_gocam_model(
    model_id: str,
    cache_dir: Path = DEFAULT_CACHE_DIR,
    force: bool = False,
    session: Optional[requests.Session] = None,
) -> Path:
    """Fetch, translate, and cache a single GO-CAM model as ``-src.yaml``.

    Args:
        model_id: GO-CAM model id (bare, ``gomodel:`` CURIE, or model URL).
        cache_dir: Top-level cache directory (default ``gocams/``).
        force: Re-fetch even if the cache file already exists.
        session: Optional requests session for connection reuse.

    Returns:
        Path to the written (or already-cached) ``-src.yaml`` file.
    """
    mid = normalize_gocam_id(model_id)
    out = src_path(mid, cache_dir)
    if out.exists() and not force:
        return out
    raw = fetch_minerva_json(mid, session=session)
    model = minerva_json_to_model(raw)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(model_to_yaml(model))
    return out


def _clean_field(value: Optional[str]) -> str:
    """Collapse internal whitespace so a field stays on one TSV line.

    Examples:
        >>> _clean_field(None)
        ''
        >>> _clean_field('a\\tb\\nc  d')
        'a b c d'
    """
    if value is None:
        return ""
    return " ".join(str(value).split())


def iter_activity_rows(model: Model) -> Iterator[GoCamActivityRow]:
    """Yield one :class:`GoCamActivityRow` per activity (annoton) in a model."""
    objects = {obj.id: obj for obj in (model.objects or [])}

    def label(term: Optional[str]) -> Optional[str]:
        obj = objects.get(term) if term else None
        return obj.label if obj is not None else None

    mid = normalize_gocam_id(model.id)
    taxon = getattr(model, "taxon", None)
    title = getattr(model, "title", None)
    for activity in model.activities or []:
        enabled_by = activity.enabled_by.term if activity.enabled_by else None
        mf = activity.molecular_function.term if activity.molecular_function else None
        bp = activity.part_of.term if activity.part_of else None
        cc = activity.occurs_in.term if activity.occurs_in else None
        yield GoCamActivityRow(
            gene_product=enabled_by,
            gene_label=label(enabled_by),
            model_id=mid,
            model_title=title,
            taxon=taxon,
            activity_id=activity.id,
            molecular_function=mf,
            mf_label=label(mf),
            biological_process=bp,
            bp_label=label(bp),
            cellular_component=cc,
            cc_label=label(cc),
        )


def review_path(model_id: str, cache_dir: Path = DEFAULT_CACHE_DIR) -> Path:
    """Return the ``-review.yaml`` path for a model id."""
    mid = normalize_gocam_id(model_id)
    return model_dir(mid, cache_dir) / f"{mid}-review.yaml"


def build_review_stub(model: Model) -> dict:
    """Build a ``GoCamReview`` stub dict from a cached model.

    One ``activity_reviews`` entry is seeded per activity (annoton), pre-filled
    with the cached gene product / MF / BP / CC and ``PENDING`` assessments for a
    reviewer to complete.
    """
    activity_reviews = []
    for row in iter_activity_rows(model):
        activity_reviews.append(
            {
                "activity_id": row.activity_id,
                "gene_product": row.gene_product,
                "molecular_function": row.molecular_function,
                "biological_process": row.biological_process,
                "cellular_component": row.cellular_component,
                "verdict": "UNCERTAIN",
                "consistency": "NO_GENE_REVIEW",
                "notes": "PENDING review.",
            }
        )
    return {
        "model": model.id,
        "title": getattr(model, "title", None),
        "taxon": getattr(model, "taxon", None),
        "status": "DRAFT",
        "summary": "PENDING: reviewer's standalone reading of the model's causal story.",
        "activity_reviews": activity_reviews,
        "references": [],
    }


def seed_gocam_review(
    model_id: str,
    cache_dir: Path = DEFAULT_CACHE_DIR,
    force: bool = False,
) -> Path:
    """Write a ``GoCamReview`` stub for a cached model, if not already present.

    Args:
        model_id: GO-CAM model id (must already be cached as ``-src.yaml``).
        cache_dir: Top-level cache directory.
        force: Overwrite an existing ``-review.yaml``.

    Returns:
        Path to the ``-review.yaml`` (written or pre-existing).

    Raises:
        FileNotFoundError: if the model has not been cached yet.
    """
    mid = normalize_gocam_id(model_id)
    out = review_path(mid, cache_dir)
    if out.exists() and not force:
        return out
    model = load_cached_model(mid, cache_dir)
    if model is None:
        raise FileNotFoundError(
            f"GO-CAM {mid} is not cached; run `fetch-gocam {mid}` first."
        )
    stub = build_review_stub(model)
    src = src_path(mid, cache_dir)
    stub = {
        "model": stub.pop("model"),
        "reviewed_version": model_version(src),
        **stub,
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(yaml.dump(stub, sort_keys=False, allow_unicode=True))
    return out


def build_gene_index(
    cache_dir: Path = DEFAULT_CACHE_DIR,
    output: Optional[Path] = None,
) -> Path:
    """Build a TSV mapping gene products to GO-CAM activities across the cache.

    Scans every ``<model>/<model>-src.yaml`` under ``cache_dir``, except models
    the manifest marks withdrawn, and writes one row per activity (annoton) to ``cache_dir/index.tsv`` (or ``output``). This
    is the join key used to relate GO-CAM annotons to gene reviews and modules.

    Returns:
        Path to the written TSV.
    """
    cache_dir = Path(cache_dir)
    out = Path(output) if output is not None else cache_dir / "index.tsv"
    rows: list[GoCamActivityRow] = []
    manifest = read_manifest(cache_dir)
    for src in sorted(cache_dir.glob("*/*-src.yaml")):
        status = manifest.get(src.parent.name, {}).get("cache_status", "current")
        if status != "current":
            continue  # a withdrawn model's kept snapshot is not production
        model = Model(**yaml.safe_load(src.read_text()))
        rows.extend(iter_activity_rows(model))
    # Deterministic global ordering so regenerating the index produces a stable
    # byte-for-byte file (no diff churn) regardless of filesystem traversal or
    # upstream activity ordering. activity_id is unique, making the key total.
    # Field values are whitespace-collapsed so every activity is exactly one
    # physical line (titles can contain embedded newlines/tabs), keeping the TSV
    # safe for line-based tooling (grep/awk/cut) and avoiding quoting churn.
    table = sorted(
        ([_clean_field(v) for v in row.as_index_row()] for row in rows),
        key=lambda values: (values[2], values[5], values[0]),  # model, activity, gene
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="") as handle:
        # Force LF line endings (csv defaults to CRLF) to avoid cross-platform churn.
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(INDEX_COLUMNS)
        writer.writerows(table)
    return out


def content_digest(data: Any) -> str:
    """SHA-256 of a model's content, independent of list order and layout.

    Examples:
        >>> content_digest({"a": [2, 1]}) == content_digest({"a": [1, 2]})
        True
        >>> content_digest({"a": [1]}) == content_digest({"a": [2]})
        False
    """
    canonical = json.dumps(canonical_order(data), sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def content_sha256(path: Path) -> str:
    """Content digest of a cached ``-src.yaml`` (see :func:`content_digest`).

    This is the version identity a GO-CAM review pins (``reviewed_version``).
    It hashes the parsed content, not the bytes, so a model that upstream
    merely re-ordered, or a file written by an older serializer, keeps its
    identity.

    Examples:
        >>> import tempfile
        >>> d = Path(tempfile.mkdtemp())
        >>> _ = (d / "a.yaml").write_text("objects: [x, y]\\n")
        >>> _ = (d / "b.yaml").write_text("objects:\\n- y\\n- x\\n")
        >>> content_sha256(d / "a.yaml") == content_sha256(d / "b.yaml")
        True
    """
    return content_digest(yaml.safe_load(Path(path).read_text()))


def model_version(src: Path) -> dict[str, str]:
    """The ``reviewed_version`` pin for a cached ``-src.yaml``.

    ``date_modified`` is omitted when the model has none, so the pin stays
    schema-valid.
    """
    cached = yaml.safe_load(Path(src).read_text()) or {}
    version = {"content_sha256": content_sha256(src)}
    if cached.get("date_modified"):
        version = {"date_modified": str(cached["date_modified"]), **version}
    return version


def retrying_session(total: int = 5) -> requests.Session:
    """A requests session that retries transient HTTP failures with backoff.

    404 is not retried here: :func:`_fetch_live` confirms it with a second
    request. 403 is retried, since S3 also returns it for throttling.
    """
    session = requests.Session()
    retry = Retry(
        total=total,
        backoff_factor=1.0,
        status_forcelist=(403, 429, 500, 502, 503, 504),
        allowed_methods=("GET",),
    )
    adapter = HTTPAdapter(max_retries=retry, pool_maxsize=16)
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    return session


def read_manifest(cache_dir: Path = DEFAULT_CACHE_DIR) -> dict[str, dict[str, str]]:
    """Read ``manifest.tsv`` into ``{model_id: row}`` (empty if absent)."""
    path = Path(cache_dir) / MANIFEST_NAME
    if not path.exists():
        return {}
    with path.open(newline="") as handle:
        return {row["model_id"]: row for row in csv.DictReader(handle, delimiter="\t")}


def write_manifest(
    rows: dict[str, dict[str, str]], cache_dir: Path = DEFAULT_CACHE_DIR
) -> Path:
    """Write ``manifest.tsv`` sorted by model id, LF line endings."""
    path = Path(cache_dir) / MANIFEST_NAME
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(MANIFEST_COLUMNS)
        for mid in sorted(rows):
            writer.writerow([rows[mid].get(col, "") for col in MANIFEST_COLUMNS])
    return path


#: Paths whose mention of a model id does not make it referenced: the cache's
#: own generated files and rendered or derived site output.
REFERENCE_SCAN_EXCLUDES = (
    ":(exclude)gocams/*/*-src.yaml",
    ":(exclude)gocams/index.tsv",
    ":(exclude)gocams/manifest.tsv",
    ":(exclude)pages",
    ":(exclude)app",
    ":(exclude)reports",
)


def referenced_model_ids(
    candidates: Iterable[str],
    root: Path = Path("."),
    cache_dir: Path = DEFAULT_CACHE_DIR,
) -> set[str]:
    """Which of ``candidates`` something in the repository depends on.

    A model counts as referenced when its cache folder holds anything besides
    the ``-src.yaml`` (a review, reviewer notes), or when any tracked or
    untracked file outside the cache data and generated site output mentions
    its id: a module or gene-review ``gocam_associations`` pin, a family review
    quoting the snapshot, a notes file or a review summary citing it. The
    snapshot of a referenced withdrawn model is kept so whatever cites it stays
    interpretable. Erring towards "referenced" only ever keeps a file.
    """
    ids = sorted({normalize_gocam_id(c) for c in candidates})
    if not ids:
        return set()
    found = {
        mid
        for mid in ids
        if any(p.name != f"{mid}-src.yaml" for p in model_dir(mid, cache_dir).glob("*"))
    }
    patterns = [arg for mid in ids for arg in ("-e", mid)]
    result = subprocess.run(
        [
            "git",
            "grep",
            "--untracked",
            "-h",
            "-o",
            "-F",
            *patterns,
            "--",
            ".",
            *REFERENCE_SCAN_EXCLUDES,
        ],
        cwd=root,
        capture_output=True,
        text=True,
    )
    if result.returncode not in (0, 1):  # 1 means no match
        raise RuntimeError(f"git grep failed: {result.stderr.strip()}")
    found.update(line.strip() for line in result.stdout.splitlines())
    return found & set(ids)


@dataclass(frozen=True)
class FetchFailure:
    """A fetch that failed for a reason other than "deleted upstream".

    A failed model's cache entry is left exactly as it was: an unknown is never
    read as a withdrawal.
    """

    error: str


#: Live JSON for a model, ``None`` when upstream confirms it deleted (404 on
#: two requests), or a :class:`FetchFailure`.
FetchResult = Union[dict, None, FetchFailure]


@dataclass
class RefreshSummary:
    """What :func:`apply_refresh` changed."""

    snapshot_date: str
    production: int = 0
    added: list[str] = field(default_factory=list)
    changed: list[str] = field(default_factory=list)
    unchanged: int = 0
    withdrawn_kept: list[str] = field(default_factory=list)
    withdrawn_removed: list[str] = field(default_factory=list)
    failed: list[tuple[str, str]] = field(default_factory=list)


class TooManyRemovalsError(RuntimeError):
    """Raised, before anything is written, when a refresh would remove more
    snapshots than allowed; a burst of withdrawals is more likely an upstream
    outage than real retirements."""


def _withdrawal(raw: FetchResult) -> Optional[tuple[str, str]]:
    """``(reason, upstream_state)`` if the fetch shows the model withdrawn.

    Examples:
        >>> _withdrawal(None)
        ('deleted upstream', '')
        >>> _withdrawal({"annotations": [{"key": "state", "value": "development"}]})
        ('live state is development', 'development')
        >>> _withdrawal({"annotations": [{"key": "state", "value": "production"}]}) is None
        True
        >>> _withdrawal(FetchFailure("timeout")) is None
        True
    """
    if raw is None:
        return ("deleted upstream", "")
    if isinstance(raw, FetchFailure):
        return None
    states = [a["value"] for a in raw.get("annotations", []) if a.get("key") == "state"]
    state = states[0] if states else ""
    if state != "production":
        return (f"live state is {state or 'unset'}", state)
    return None


def apply_refresh(
    fetched: dict[str, FetchResult],
    cache_dir: Path = DEFAULT_CACHE_DIR,
    referenced: Optional[set[str]] = None,
    today: Optional[str] = None,
    max_removals: int = 25,
) -> RefreshSummary:
    """Reconcile the cache with freshly fetched models (no network).

    ``fetched`` maps model ids (the production list plus every cached model) to
    a :data:`FetchResult`. A production model is added or, if its content
    changed, rewritten. A model is *withdrawn* only on a live signal: upstream
    confirms it deleted, or its live state is no longer ``production``.
    Absence from GO's production list is not a withdrawal, since that list is
    republished rarely and models are also cached from elsewhere.

    A withdrawn model in ``referenced`` keeps its last snapshot (manifest
    status ``withdrawn``); any other withdrawn model's ``-src.yaml`` is deleted
    (status ``removed``, keeping the digest of the last snapshot as a trail).
    More than ``max_removals`` deletions raises :class:`TooManyRemovalsError`
    before anything is written. A model whose fetch failed, or that is cached
    but was not fetched, is left untouched with its previous manifest row.
    Review files are never touched.
    """
    cache_dir = Path(cache_dir)
    snapshot = today or date.today().isoformat()
    referenced = referenced or set()
    summary = RefreshSummary(snapshot_date=snapshot)
    previous = read_manifest(cache_dir)
    cached_ids = {p.parent.name for p in cache_dir.glob("*/*-src.yaml")}

    withdrawn = {
        mid: w for mid, raw in fetched.items() if (w := _withdrawal(raw)) is not None
    }
    to_remove = sorted(
        mid for mid in withdrawn if mid in cached_ids and mid not in referenced
    )
    if len(to_remove) > max_removals:
        raise TooManyRemovalsError(
            f"refresh would remove {len(to_remove)} cached models (limit "
            f"{max_removals}); check upstream, or raise --max-removals if real: "
            + ", ".join(to_remove[:20])
        )

    # Rows not re-established below (failed or unfetched models, earlier
    # removals) carry over unchanged.
    manifest: dict[str, dict[str, str]] = dict(previous)
    for mid, raw in sorted(fetched.items()):
        if isinstance(raw, FetchFailure):
            summary.failed.append((mid, raw.error))
            continue
        if mid in withdrawn:
            continue
        assert raw is not None
        model = minerva_json_to_model(raw)
        out = src_path(mid, cache_dir)
        text = model_to_yaml(model)
        old_digest = content_sha256(out) if out.exists() else None
        if old_digest is None:
            summary.added.append(mid)
        elif old_digest != content_digest(yaml.safe_load(text)):
            summary.changed.append(mid)
        else:
            summary.unchanged += 1  # same content: leave the file as it is
        if mid in summary.added or mid in summary.changed:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(text)
        summary.production += 1
        manifest[mid] = {
            "model_id": mid,
            "cache_status": "current",
            "upstream_state": "production",
            "date_modified": str(model.date_modified or ""),
            "content_sha256": content_sha256(out),
        }

    for mid, (reason, state) in sorted(withdrawn.items()):
        out = src_path(mid, cache_dir)
        if not out.exists():
            continue  # never cached, or removed by an earlier refresh
        cached = yaml.safe_load(out.read_text()) or {}
        row = {
            "model_id": mid,
            "cache_status": "withdrawn",
            "upstream_state": state,
            "date_modified": str(cached.get("date_modified") or ""),
            "content_sha256": content_sha256(out),
            "withdrawn_since": previous.get(mid, {}).get("withdrawn_since") or snapshot,
            "withdrawn_reason": reason,
        }
        if mid in to_remove:
            out.unlink()
            if not any(out.parent.iterdir()):
                out.parent.rmdir()
            row["cache_status"] = "removed"
            summary.withdrawn_removed.append(mid)
        else:
            summary.withdrawn_kept.append(mid)
        manifest[mid] = row

    summary.added.sort()
    summary.changed.sort()
    write_manifest(manifest, cache_dir)
    return summary


_thread_state = threading.local()


def _thread_session() -> requests.Session:
    """One retrying session per worker thread (``Session`` is not thread-safe)."""
    if not hasattr(_thread_state, "session"):
        _thread_state.session = retrying_session()
    return _thread_state.session


def _fetch_live(mid: str) -> tuple[str, FetchResult]:
    """Fetch one model's low-level JSON as a :data:`FetchResult`.

    Deletion needs a 404 on two separate requests; any other failure, a 403
    included, is a :class:`FetchFailure`, so it can never remove a snapshot.
    """
    url = LOW_LEVEL_URL_TEMPLATE.format(model_id=mid)
    session = _thread_session()
    try:  # external system: record the failure, never abort the whole refresh
        response = session.get(url, timeout=60)
        if response.status_code == 404:
            response = session.get(url, timeout=60)
            if response.status_code == 404:
                return mid, None
        response.raise_for_status()
        return mid, response.json()
    except requests.RequestException as exc:
        return mid, FetchFailure(f"{type(exc).__name__}: {exc}")


def refresh_gocam_cache(
    cache_dir: Path = DEFAULT_CACHE_DIR,
    root: Path = Path("."),
    workers: int = 8,
    today: Optional[str] = None,
    max_removals: int = 25,
    progress: Optional[Callable[[int, int], None]] = None,
) -> RefreshSummary:
    """Bring the cache in line with upstream GO-CAM.

    Fetches every model in GO's production list (:data:`PRODUCTION_INDEX_URL`)
    and every model already cached, from the live per-model JSON, so edited
    models are updated and withdrawn ones detected. See :func:`apply_refresh`.
    """
    cache_dir = Path(cache_dir)
    index_ids = {m["id"] for m in list_production_models(session=retrying_session())}
    cached_ids = {p.parent.name for p in cache_dir.glob("*/*-src.yaml")}
    ids = sorted(index_ids | cached_ids)
    fetched: dict[str, FetchResult] = {}
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for done, (mid, raw) in enumerate(pool.map(_fetch_live, ids), start=1):
            fetched[mid] = raw
            if progress is not None:
                progress(done, len(ids))
    withdrawn = [mid for mid, raw in fetched.items() if _withdrawal(raw) is not None]
    return apply_refresh(
        fetched,
        cache_dir=cache_dir,
        referenced=referenced_model_ids(withdrawn, root=root, cache_dir=cache_dir),
        today=today,
        max_removals=max_removals,
    )
