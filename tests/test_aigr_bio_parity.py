"""``aigr_bio`` against the code in ``src`` that it is a copy of.

Both copies exist until ``src`` calls ``aigr_bio`` itself. These tests run old and
new on the same input, so a fix to one that the other lacks shows up here. Every
intended difference has a test of its own.
"""

from __future__ import annotations

import io
from typing import Any

import pytest
import requests
from aigr_bio import http as new

from ai_gene_review.litscan import polite as old

URL = "https://example.org/a"
Reply = tuple[int, dict[str, str]] | Exception
OK: Reply = (200, {})
BUSY: Reply = (503, {})


class ScriptedSession:
    """Stands in for ``requests.Session``; the last reply repeats."""

    def __init__(self, replies: list[Reply]) -> None:
        self.replies = list(replies)

    def get(self, url: str, **kwargs: Any) -> requests.Response:
        reply = self.replies.pop(0) if len(self.replies) > 1 else self.replies[0]
        if isinstance(reply, Exception):
            raise reply
        response = requests.Response()
        response.url = url
        response.status_code, headers = reply
        response.headers.update(headers)
        response.raw = io.BytesIO(b"body")
        return response


def run(module: Any, replies: list[Reply], calls: int = 1, **options: Any) -> tuple[Any, ...]:
    """What the caller gets, the waits made (whole seconds) and the requests sent."""
    slept: list[float] = []
    client = module.PoliteClient(session=ScriptedSession(replies), sleep=slept.append, **options)
    outcome: Any = None
    for _ in range(calls):
        try:
            outcome = client.get(URL).status_code
        except requests.RequestException as error:
            outcome = type(error).__name__
    return outcome, [round(seconds) for seconds in slept], client.calls


@pytest.mark.parametrize(
    ("replies", "expected"),
    [
        ([OK], (200, [], 1)),
        ([BUSY, (500, {}), OK], (200, [2, 4], 3)),
        ([BUSY], ("HTTPError", [2, 4, 8, 16], 5)),
        ([(404, {})], ("HTTPError", [], 1)),
        ([(429, {"Retry-After": "11"}), OK], (200, [11], 2)),
        ([(429, {"Retry-After": "soon"}), OK], (200, [2], 2)),
        ([(503, {"Retry-After": "Wed, 21 Oct 2015 07:28:00 GMT"}), OK], (200, [0], 2)),
        ([requests.ConnectionError(), requests.Timeout(), OK], (200, [2, 4], 3)),
        ([requests.Timeout()], ("Timeout", [2, 4, 8, 16], 5)),
    ],
)
def test_polite_client_agrees(replies: list[Reply], expected: tuple[Any, ...]) -> None:
    assert run(old, replies) == run(new, replies) == expected


def test_spacing_agrees() -> None:
    options = {"min_intervals": {"example.org": 1000.0}}
    # The first call is left out: the old client can wait before it on a machine
    # that started less than one interval ago.
    assert run(old, [OK], calls=2, **options)[1][-1] == 1000
    assert run(new, [OK], calls=2, **options) == (200, [1000], 2)


def test_difference_long_retry_after_is_refused() -> None:
    replies: list[Reply] = [(429, {"Retry-After": "86400"}), OK]
    assert run(old, replies) == (200, [86400], 2)
    assert run(new, replies) == ("RetryLater", [], 1)


def test_difference_cut_off_body_is_retried() -> None:
    replies: list[Reply] = [requests.exceptions.ChunkedEncodingError(), OK]
    assert run(old, replies) == ("ChunkedEncodingError", [], 1)
    assert run(new, replies) == (200, [2], 2)
