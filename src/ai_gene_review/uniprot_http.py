"""Polite HTTP access to the UniProt REST API, shared by every caller (#9517).

UniProt throttles clients that send many requests quickly (HTTP 429), and a
validation or curation run here can send hundreds. Each caller used to carry its
own retry loop, or none, so how hard we pushed the API depended on which code
path ran. This module gives them one behaviour:

* **Retries** on transient failures only: 408, 429, 500, 502, 503, 504, and
  connection resets and timeouts. A 4xx that says the request itself is wrong
  (400, 404, ...) is returned at once.
* **Back-off** of 2, 4, 8, 16 s between attempts, lengthened to a numeric
  ``Retry-After`` when the server asks for longer (capped at
  :data:`MAX_RETRY_WAIT`).
* **Pacing**: at least :data:`MIN_INTERVAL` seconds between the starts of two
  requests from one process, so a loop over accessions cannot burst.

Two entry points, because callers use both HTTP stacks:

* :func:`requests_get` wraps ``requests.get`` and returns the final
  ``Response``, so existing ``raise_for_status()`` / status checks keep working.
* :func:`urlopen_read` wraps ``urllib.request.urlopen`` and returns
  ``(body, headers)``; on failure it raises the final ``HTTPError`` (or network
  error) unchanged, so existing ``except HTTPError`` handlers keep working.

Batch where you can: ``/uniprotkb/accessions`` takes up to 1,000 accessions per
request. Retrying makes single requests survivable, not cheap.
"""

from __future__ import annotations

import http.client
import os
import ssl
import threading
import time
import urllib.error
import urllib.request
from typing import Any, Mapping

import requests

RETRYABLE_STATUS = frozenset({408, 429, 500, 502, 503, 504})
ATTEMPTS = 5
MAX_RETRY_WAIT = 120
MIN_INTERVAL = float(os.environ.get("AIGR_UNIPROT_MIN_INTERVAL", "0.1"))

# Indirection so tests can stub the waits without patching time.sleep globally.
_sleep = time.sleep
_lock = threading.Lock()
_last_start = 0.0


def retry_wait(attempt: int, retry_after: str | None = None) -> float:
    """Seconds to wait after failed attempt ``attempt`` (1-based).

    >>> [retry_wait(n) for n in (1, 2, 3, 4)]
    [2, 4, 8, 16]
    >>> retry_wait(1, "30"), retry_wait(3, "1"), retry_wait(1, "9999")
    (30, 8, 120)
    >>> retry_wait(1, "Wed, 21 Oct 2026 07:28:00 GMT")  # HTTP dates are not parsed
    2
    """
    wait: float = 2**attempt
    if retry_after and retry_after.strip().isdigit():
        wait = max(wait, min(int(retry_after.strip()), MAX_RETRY_WAIT))
    return wait


def _pace() -> None:
    """Hold this request until ``MIN_INTERVAL`` has passed since the last one."""
    global _last_start
    if MIN_INTERVAL <= 0:
        return
    with _lock:
        delay = _last_start + MIN_INTERVAL - time.monotonic()
        if delay > 0:
            _sleep(delay)
        _last_start = time.monotonic()


def _header(headers: Any, name: str) -> str | None:
    if headers is None:
        return None
    try:
        return headers.get(name)
    except AttributeError:
        return None


def requests_get(
    url: str,
    *,
    params: Mapping[str, Any] | None = None,
    headers: Mapping[str, str] | None = None,
    timeout: float = 60,
    attempts: int = ATTEMPTS,
    **kwargs: Any,
) -> requests.Response:
    """``requests.get`` with UniProt retry, back-off and pacing.

    Returns the last response: a success, a non-retryable error, or the final
    retryable error once attempts run out. Connection errors and timeouts are
    retried too; the last one is re-raised. ``params`` and ``headers`` are passed
    on only when given, so the call ``requests.get`` sees is the caller's own.
    """
    if params is not None:
        kwargs["params"] = params
    if headers is not None:
        kwargs["headers"] = headers
    for attempt in range(1, attempts + 1):
        _pace()
        try:
            response = requests.get(url, timeout=timeout, **kwargs)
        except (requests.ConnectionError, requests.Timeout) as exc:
            if attempt == attempts or isinstance(exc, requests.exceptions.SSLError):
                raise
            _sleep(retry_wait(attempt))
            continue
        if response.status_code not in RETRYABLE_STATUS or attempt == attempts:
            return response
        wait = retry_wait(attempt, _header(response.headers, "Retry-After"))
        response.close()
        _sleep(wait)
    raise AssertionError("unreachable")


def is_retryable(exc: BaseException) -> bool:
    """Whether a urllib/network failure is transient and worth another attempt."""
    if isinstance(exc, urllib.error.HTTPError):
        return exc.code in RETRYABLE_STATUS
    if isinstance(exc, urllib.error.URLError):
        return not isinstance(exc.reason, (ssl.SSLError, PermissionError))
    return isinstance(
        exc, (TimeoutError, ConnectionError, http.client.IncompleteRead)
    )


def urlopen_read(
    request: str | urllib.request.Request,
    *,
    timeout: float = 60,
    attempts: int = ATTEMPTS,
) -> tuple[bytes, Any]:
    """``urlopen(...).read()`` with UniProt retry, back-off and pacing.

    ``request`` is passed to ``urlopen`` as given (a URL string or a
    ``Request`` carrying the caller's headers). Returns ``(body, headers)``. The
    final failure is raised unchanged: an ``HTTPError`` keeps its code and body,
    so callers that branch on ``.code`` behave as before.
    """
    for attempt in range(1, attempts + 1):
        _pace()
        try:
            with urllib.request.urlopen(request, timeout=timeout) as handle:
                return handle.read(), getattr(handle, "headers", None)
        except (OSError, http.client.HTTPException) as exc:
            if attempt == attempts or not is_retryable(exc):
                raise
            retry_after = (
                _header(exc.headers, "Retry-After")
                if isinstance(exc, urllib.error.HTTPError)
                else None
            )
            if isinstance(exc, urllib.error.HTTPError):
                exc.close()
            _sleep(retry_wait(attempt, retry_after))
    raise AssertionError("unreachable")
