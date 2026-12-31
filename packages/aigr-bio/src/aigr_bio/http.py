"""Polite HTTP: per-host spacing, bounded retries, and downloads that record their source.

Public biology services ask callers to space requests out and to back off when
told to. :class:`PoliteClient` does both, and treats an incomplete answer as an
error: a body that is cut short or damaged is fetched again, and raises if that
does not help. Nothing here returns ``None`` or a partial result.

Request spacing is shared by every client and thread in the process. A client
itself holds one ``requests.Session``, so give each thread its own.
"""

from __future__ import annotations

import hashlib
import json
import os
import socket
import threading
import time
from collections.abc import Callable, Mapping, Sequence
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
from typing import Any, TypeVar
from urllib.parse import urlparse

import requests

from aigr_bio import __version__

T = TypeVar("T")
Params = Mapping[str, Any] | Sequence[tuple[str, str]] | None

#: Statuses worth asking again for. Every other error status raises at once.
RETRY_STATUSES = frozenset({408, 429, 500, 502, 503, 504})
#: Failures of the connection rather than of the request.
TRANSIENT_ERRORS = (
    requests.ConnectionError,
    requests.Timeout,
    requests.exceptions.ChunkedEncodingError,  # the body stopped early
    requests.exceptions.ContentDecodingError,  # the compressed body was damaged
)
#: Sent with every request. It names the software only, never the person running it.
USER_AGENT = f"aigr-bio/{__version__}"

_pace_lock = threading.Lock()
#: Start time of the latest request to each host, which may still be ahead of us.
_last_start: dict[str, float] = {}


def _claim_turn(host: str, interval: float) -> float:
    """Claim the next free moment for a request to ``host``; return the seconds until then."""
    with _pace_lock:
        now = time.monotonic()
        last = _last_start.get(host)
        start = now if last is None else max(now, last + interval)
        _last_start[host] = start
    return start - now


class RetryLater(requests.HTTPError):
    """The server asked for a longer wait than the client is allowed to make."""

    def __init__(self, url: str, seconds: float, limit: float, response: requests.Response):
        self.seconds = seconds
        super().__init__(
            f"{url} answered {response.status_code} and asked for a wait of "
            f"{seconds:.0f} s, over the limit of {limit:.0f} s",
            response=response,
        )


class CacheMismatch(RuntimeError):
    """A file is already at the destination, but its record does not match this URL and its size."""


def retry_after_seconds(value: str | None) -> float | None:
    """The wait a ``Retry-After`` header asks for, or None if there is no usable one.

    The header holds either seconds or an HTTP date.

    >>> retry_after_seconds("11"), retry_after_seconds("soon"), retry_after_seconds(None)
    (11.0, None, None)
    >>> retry_after_seconds("Wed, 21 Oct 2015 07:28:00 GMT")  # already past
    0.0
    """
    text = (value or "").strip()
    if text.isascii() and text.isdigit():
        return float(text)
    try:
        return max(0.0, parsedate_to_datetime(text).timestamp() - time.time())
    except (ValueError, TypeError, OverflowError):
        return None


def is_hopeless(error: BaseException) -> bool:
    """Whether asking again cannot help: a certificate problem, or a host name that is not found.

    >>> is_hopeless(requests.exceptions.SSLError("certificate verify failed"))
    True
    >>> is_hopeless(requests.ConnectionError("connection reset"))
    False
    """
    current: BaseException | None = error
    while current is not None:
        if isinstance(current, (requests.exceptions.SSLError, socket.gaierror)):
            return True
        current = current.__cause__ or current.__context__
    return False


@dataclass(frozen=True)
class Download:
    """Where a downloaded file came from. Stored beside the file as ``<name>.source.json``.

    The whole URL is stored, so send an API key as a header and not in ``params``.
    """

    path: Path
    url: str
    sha256: str
    size: int
    #: UTC time of the original fetch, unchanged when the file is reused.
    retrieved: str
    #: The response's ``Last-Modified``, ``ETag`` and any ``*release*`` headers, lower-cased.
    headers: dict[str, str]
    #: True when the file was already there and no request was made.
    reused: bool = field(default=False, compare=False)


def _record_path(dest: Path) -> Path:
    return dest.with_name(dest.name + ".source.json")


def _reuse(dest: Path, url: str) -> Download:
    """The record of a file that is already at ``dest``; raise unless it is ``url``, whole."""
    record = _record_path(dest)
    if not record.exists():
        raise CacheMismatch(
            f"{dest} exists without {record.name}, so its source is unknown; "
            "pass refresh=True to replace it"
        )
    try:
        saved = Download(path=dest, reused=True, **json.loads(record.read_text(encoding="utf-8")))
    except (ValueError, TypeError) as error:
        raise CacheMismatch(
            f"{record} is not a readable source record ({error}); pass refresh=True to replace it"
        ) from error
    if saved.url != url:
        raise CacheMismatch(
            f"{dest} was downloaded from {saved.url}, not {url}; "
            "use another path or pass refresh=True"
        )
    size = dest.stat().st_size
    if size != saved.size:
        raise CacheMismatch(
            f"{dest} has {size} bytes but {saved.size} were downloaded; "
            "pass refresh=True to replace it"
        )
    return saved


@dataclass
class PoliteClient:
    """GET with a minimum interval per host and bounded retries.

    Two calls to one host start at least ``default_interval`` seconds apart;
    ``min_intervals`` sets another value for a host (``{"rest.uniprot.org": 0.5}``).

    Waits before a retry double from ``backoff_seconds``, or last as long as
    ``Retry-After`` asks if that is longer. None is longer than ``max_wait``: a server
    asking for more raises :class:`RetryLater` instead of stalling the caller.
    """

    min_intervals: dict[str, float] = field(default_factory=dict)
    default_interval: float = 0.1
    max_attempts: int = 5
    backoff_seconds: float = 2.0
    max_wait: float = 300.0
    timeout: float = 60.0
    user_agent: str = USER_AGENT
    sleep: Callable[[float], None] = time.sleep
    session: requests.Session = field(default_factory=requests.Session)
    #: Requests sent so far, retries included.
    calls: int = field(default=0, init=False)

    def __post_init__(self) -> None:
        if self.max_attempts < 1:
            raise ValueError("max_attempts must be at least 1")

    def _send(
        self,
        url: str,
        headers: Mapping[str, str] | None,
        read: Callable[[requests.Response], T],
    ) -> T:
        """GET ``url`` and return ``read(response)``, retrying what is transient.

        The body is read inside the retry loop, so one that stops early is fetched
        again like any other connection failure.
        """
        host = urlparse(url).netloc
        sent = {"User-Agent": self.user_agent, **(headers or {})}
        attempt = 0
        while True:
            attempt += 1
            delay = min(self.backoff_seconds * 2 ** (attempt - 1), self.max_wait)
            pause = _claim_turn(host, self.min_intervals.get(host, self.default_interval))
            if pause > 0:
                self.sleep(pause)
            self.calls += 1
            try:
                with self.session.get(
                    url, headers=sent, timeout=self.timeout, stream=True
                ) as response:
                    if response.status_code not in RETRY_STATUSES or attempt == self.max_attempts:
                        response.raise_for_status()
                        return read(response)
                    asked = retry_after_seconds(response.headers.get("Retry-After"))
                    if asked is not None:
                        if asked > self.max_wait:
                            raise RetryLater(url, asked, self.max_wait, response)
                        delay = max(delay, asked)
            except TRANSIENT_ERRORS as error:
                if attempt == self.max_attempts or is_hopeless(error):
                    raise
            self.sleep(delay)

    def get(
        self, url: str, params: Params = None, headers: Mapping[str, str] | None = None
    ) -> requests.Response:
        """GET ``url`` and return the response with its whole body read.

        Raises ``requests.HTTPError`` for an error status, once retries are used up.
        """

        def read(response: requests.Response) -> requests.Response:
            response.content  # reads the body, which requests then keeps
            return response

        return self._send(full_url(url, params), headers, read)

    def get_json(
        self, url: str, params: Params = None, headers: Mapping[str, str] | None = None
    ) -> Any:
        """GET ``url`` and return its parsed JSON; raise ``ValueError`` if it is not JSON."""
        response = self.get(url, params, {"Accept": "application/json", **(headers or {})})
        try:
            return response.json()
        except ValueError as error:
            raise ValueError(
                f"{response.url} did not return JSON; it starts {response.text[:80]!r}"
            ) from error

    def download(
        self,
        url: str,
        dest: Path,
        params: Params = None,
        headers: Mapping[str, str] | None = None,
        *,
        refresh: bool = False,
    ) -> Download:
        """Save ``url`` to ``dest`` with a record of its source, or reuse the copy there.

        A file already at ``dest`` is reused only if its record names the same URL and
        the same size; otherwise :class:`CacheMismatch` is raised. ``refresh`` fetches
        again whatever is there. ``dest`` changes only once the download is complete, and
        an empty body raises ``ValueError``, without a retry.
        """
        dest = Path(dest)
        source = full_url(url, params)
        if dest.exists() and not refresh:
            return _reuse(dest, source)
        dest.parent.mkdir(parents=True, exist_ok=True)
        record = _record_path(dest)
        suffix = f".{os.getpid()}-{threading.get_ident()}.part"
        part = dest.with_name(dest.name + suffix)
        record_part = record.with_name(record.name + suffix)

        def read(response: requests.Response) -> Download:
            digest, size = hashlib.sha256(), 0
            with part.open("wb") as handle:
                for chunk in response.iter_content(1 << 20):
                    handle.write(chunk)
                    digest.update(chunk)
                    size += len(chunk)
            if not size:
                raise ValueError(f"{source} returned an empty body")
            kept = {
                name.lower(): value
                for name, value in response.headers.items()
                if name.lower() in ("last-modified", "etag") or "release" in name.lower()
            }
            now = datetime.now(timezone.utc).isoformat(timespec="seconds")
            return Download(dest, source, digest.hexdigest(), size, now, kept)

        try:
            result = self._send(source, headers, read)
            data = asdict(result)
            del data["path"], data["reused"]
            record_part.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
            # Both files are complete now. The old record goes first, so that stopping
            # between these steps leaves a file without a record, never with a wrong one.
            record.unlink(missing_ok=True)
            part.replace(dest)
            record_part.replace(record)
        finally:
            part.unlink(missing_ok=True)
            record_part.unlink(missing_ok=True)
        return result


def full_url(url: str, params: Params = None) -> str:
    """``url`` with ``params`` encoded into it, as it is sent.

    >>> full_url("https://example.org/search", {"goId": "GO:0005739", "limit": 200})
    'https://example.org/search?goId=GO%3A0005739&limit=200'
    """
    prepared = requests.Request("GET", url, params=params).prepare()  # type: ignore[arg-type]
    assert prepared.url is not None  # prepare() raises on an unusable URL
    return prepared.url
