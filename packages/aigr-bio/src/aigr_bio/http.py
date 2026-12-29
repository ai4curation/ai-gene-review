"""Polite HTTP: per-host spacing, bounded retries, and downloads that record their source.

Public biology services ask callers to space requests out and to back off when
told to. :class:`PoliteClient` does both, and treats an incomplete answer as an
error: a body shorter than the server announced is fetched again, and raises if
it is still short. Nothing here returns ``None`` or a partial result.

A client is for one thread; it keeps its request spacing in memory.
"""

from __future__ import annotations

import hashlib
import json
import os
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
RETRY_STATUSES = frozenset({429, 500, 502, 503, 504})
#: Failures of the connection rather than of the request.
TRANSIENT_ERRORS = (
    requests.ConnectionError,
    requests.Timeout,
    requests.exceptions.ChunkedEncodingError,  # the body stopped early
)
#: Sent with every request. It names the software only, never the person running it.
USER_AGENT = f"aigr-bio/{__version__}"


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
    """A file is already at the destination, but it is not a complete copy of this URL."""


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


@dataclass(frozen=True)
class Download:
    """Where a downloaded file came from. Stored beside the file as ``<name>.source.json``.

    The whole URL is stored, so send an API key as a header and not in ``params``.
    """

    path: Path
    url: str
    sha256: str
    size: int
    #: UTC time of the original fetch, also when the file is reused.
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
    data = json.loads(record.read_text(encoding="utf-8"))
    if data["url"] != url:
        raise CacheMismatch(
            f"{dest} was downloaded from {data['url']}, not {url}; "
            "use another path or pass refresh=True"
        )
    size = dest.stat().st_size
    if size != data["size"]:
        raise CacheMismatch(
            f"{dest} has {size} bytes but {data['size']} were downloaded; "
            "pass refresh=True to replace it"
        )
    return Download(path=dest, reused=True, **data)


@dataclass
class PoliteClient:
    """GET with a minimum interval per host and bounded retries.

    ``min_intervals`` maps a host (``"rest.uniprot.org"``) to the seconds to leave
    between two calls to it. Waits double from ``backoff_seconds`` unless the server
    sends ``Retry-After``. No retry waits longer than ``max_wait``: a server asking for
    more raises :class:`RetryLater` instead of stalling the caller.
    """

    min_intervals: dict[str, float] = field(default_factory=dict)
    max_attempts: int = 5
    backoff_seconds: float = 2.0
    max_wait: float = 300.0
    timeout: float = 30.0
    user_agent: str = USER_AGENT
    sleep: Callable[[float], None] = time.sleep
    session: requests.Session = field(default_factory=requests.Session)
    #: Requests sent so far, retries included.
    calls: int = field(default=0, init=False)
    _last_call: dict[str, float] = field(default_factory=dict, init=False, repr=False)

    def __post_init__(self) -> None:
        if self.max_attempts < 1:
            raise ValueError("max_attempts must be at least 1")

    def _wait_turn(self, host: str) -> None:
        last = self._last_call.get(host)
        if last is not None:
            remaining = self.min_intervals.get(host, 0.0) - (time.monotonic() - last)
            if remaining > 0:
                self.sleep(remaining)
        self._last_call[host] = time.monotonic()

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
            self._wait_turn(host)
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
                        delay = asked
            except TRANSIENT_ERRORS:
                if attempt == self.max_attempts:
                    raise
            self.sleep(delay)

    def get(
        self, url: str, params: Params = None, headers: Mapping[str, str] | None = None
    ) -> requests.Response:
        """GET ``url`` and return the response with its whole body read.

        Raises ``requests.HTTPError`` for an error status, once retries are used up.
        """

        def read(response: requests.Response) -> requests.Response:
            response.content  # noqa: B018 - reads the body, which requests then keeps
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
        again whatever is there. ``dest`` appears only once the download is complete.
        """
        dest = Path(dest)
        source = full_url(url, params)
        if dest.exists() and not refresh:
            return _reuse(dest, source)
        dest.parent.mkdir(parents=True, exist_ok=True)
        part = dest.with_name(f"{dest.name}.{os.getpid()}.part")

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
            # Drop the old file first, so that a crash here leaves nothing at dest
            # rather than an old file beside a new record.
            dest.unlink(missing_ok=True)
            data = asdict(result)
            del data["path"], data["reused"]
            _record_path(dest).write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
            part.replace(dest)
        finally:
            part.unlink(missing_ok=True)
        return result


def full_url(url: str, params: Params = None) -> str:
    """``url`` with ``params`` encoded into it, as it is sent.

    >>> full_url("https://example.org/search", {"goId": "GO:0005739", "limit": 200})
    'https://example.org/search?goId=GO%3A0005739&limit=200'
    """
    prepared = requests.Request("GET", url, params=params).prepare()  # type: ignore[arg-type]
    assert prepared.url is not None  # prepare() raises on an unusable URL
    return prepared.url
