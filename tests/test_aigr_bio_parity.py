"""``aigr_bio`` against the code in ``src`` that does the same work.

Both copies exist until ``src`` calls ``aigr_bio`` itself. These tests run old and
new on the same input, so a fix to one that the other lacks shows up here. Every
intended difference has a test of its own.
"""

from __future__ import annotations

import io
import socket
from pathlib import Path
from typing import Any

import pytest
import requests
from aigr_bio import http as new
from aigr_bio import uniprot

from ai_gene_review import uniprot_http
from ai_gene_review.litscan import polite as old
from ai_gene_review.sequence_read.core import read_uniprot
from tests.frozen_repo import FROZEN_REPO

URL = "https://example.org/a"
Reply = tuple[int, dict[str, str]] | Exception
OK: Reply = (200, {})
BUSY: Reply = (503, {})
LONG_AGO = "Wed, 21 Oct 2015 07:28:00 GMT"


@pytest.fixture(autouse=True)
def _no_earlier_requests(monkeypatch: pytest.MonkeyPatch) -> None:
    """Both process-wide records of the last request start empty."""
    monkeypatch.setattr(new, "_last_start", {})
    monkeypatch.setattr(uniprot_http, "_last_start", {})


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


# --- litscan.polite --------------------------------------------------------------


def run(module: Any, replies: list[Reply], calls: int = 1, **options: Any) -> tuple[Any, ...]:
    """What the caller gets, the waits made (whole seconds) and the requests sent."""
    slept: list[float] = []
    if module is new:
        # No time passes in these tests, so its default spacing would add to every wait.
        options.setdefault("default_interval", 0)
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


def test_difference_request_timeout_is_retried() -> None:
    replies: list[Reply] = [(408, {}), OK]
    assert run(old, replies) == ("HTTPError", [], 1)
    assert run(new, replies) == (200, [2], 2)


def test_difference_retry_after_never_shortens_the_wait() -> None:
    replies: list[Reply] = [(503, {"Retry-After": LONG_AGO}), OK]
    assert run(old, replies) == (200, [0], 2)
    assert run(new, replies) == (200, [2], 2)


# --- uniprot_http ----------------------------------------------------------------


def run_uniprot_http(
    monkeypatch: pytest.MonkeyPatch, replies: list[Reply], calls: int = 1
) -> tuple[Any, ...]:
    """The same as :func:`run`, for ``uniprot_http.requests_get``."""
    slept: list[float] = []
    session = ScriptedSession(replies)
    sent: list[str] = []

    def get(url: str, **kwargs: Any) -> requests.Response:
        sent.append(url)
        return session.get(url, **kwargs)

    monkeypatch.setattr(requests, "get", get)
    monkeypatch.setattr(uniprot_http, "_sleep", slept.append)
    outcome: Any = None
    for _ in range(calls):
        try:
            response = uniprot_http.requests_get(URL)
            response.raise_for_status()
            outcome = response.status_code
        except requests.RequestException as error:
            outcome = type(error).__name__
    return outcome, [round(seconds) for seconds in slept], len(sent)


def unknown_host() -> requests.ConnectionError:
    error = requests.ConnectionError()
    error.__cause__ = socket.gaierror(-2, "Name or service not known")
    return error


def test_the_same_statuses_and_limits() -> None:
    assert new.RETRY_STATUSES == uniprot_http.RETRYABLE_STATUS
    assert new.PoliteClient().max_attempts == uniprot_http.ATTEMPTS
    assert new.PoliteClient().default_interval == uniprot_http.DEFAULT_MIN_INTERVAL


@pytest.mark.parametrize(
    ("replies", "expected"),
    [
        ([OK], (200, [], 1)),
        ([(408, {}), BUSY, OK], (200, [2, 4], 3)),
        ([BUSY], ("HTTPError", [2, 4, 8, 16], 5)),
        ([(404, {})], ("HTTPError", [], 1)),
        ([(429, {"Retry-After": "11"}), OK], (200, [11], 2)),
        ([(429, {"Retry-After": "1"}), OK], (200, [2], 2)),
        ([(429, {"Retry-After": "soon"}), OK], (200, [2], 2)),
        ([requests.ConnectionError(), requests.Timeout(), OK], (200, [2, 4], 3)),
        ([requests.Timeout()], ("Timeout", [2, 4, 8, 16], 5)),
        ([requests.exceptions.SSLError()], ("SSLError", [], 1)),
        ([unknown_host()], ("ConnectionError", [], 1)),
    ],
)
def test_uniprot_http_agrees(
    monkeypatch: pytest.MonkeyPatch, replies: list[Reply], expected: tuple[Any, ...]
) -> None:
    assert run_uniprot_http(monkeypatch, replies) == expected
    assert run(new, replies) == expected


def test_uniprot_http_spacing_agrees(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(uniprot_http, "MIN_INTERVAL", 1000.0)
    # Its first call can wait too; see test_spacing_agrees.
    assert run_uniprot_http(monkeypatch, [OK], calls=2)[1][-1] == 1000
    assert run(new, [OK], calls=2, default_interval=1000.0) == (200, [1000], 2)


def test_difference_uniprot_http_asks_again_too_early(monkeypatch: pytest.MonkeyPatch) -> None:
    replies: list[Reply] = [(429, {"Retry-After": "86400"}), OK]
    assert run_uniprot_http(monkeypatch, replies) == (200, [120], 2)
    assert run(new, replies) == ("RetryLater", [], 1)


def test_difference_uniprot_http_does_not_read_dates(monkeypatch: pytest.MonkeyPatch) -> None:
    replies: list[Reply] = [(429, {"Retry-After": "Fri, 31 Dec 9999 23:59:59 GMT"}), OK]
    assert run_uniprot_http(monkeypatch, replies) == (200, [2], 2)
    assert run(new, replies) == ("RetryLater", [], 1)


def test_difference_uniprot_http_does_not_retry_a_cut_off_body(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    replies: list[Reply] = [requests.exceptions.ChunkedEncodingError(), OK]
    assert run_uniprot_http(monkeypatch, replies) == ("ChunkedEncodingError", [], 1)
    assert run(new, replies) == (200, [2], 2)


# --- sequence_read.core.read_uniprot ---------------------------------------------

RECORDS = sorted(FROZEN_REPO.glob("genes/*/*/*-uniprot.txt"))
PTEN = FROZEN_REPO / "genes/human/PTEN/PTEN-uniprot.txt"


@pytest.mark.parametrize("path", RECORDS, ids=lambda path: path.stem)
def test_read_uniprot_agrees(path: Path) -> None:
    after = uniprot.read(path)
    try:
        before = read_uniprot(path)
    except TypeError:  # see test_difference_unknown_positions
        assert any(None in (f.start, f.end) for f in after.all_features)
        return
    assert (before.accession, before.sequence) == (after.accession, after.sequence)
    assert (before.crc64, before.sequence_version) == (after.crc64, after.sequence_version)
    assert before.protein_existence == after.protein_existence
    assert before.pfam_accessions == [ref.id for ref in after.xrefs("Pfam")]
    assert [(f.type, f.start, f.end, f.note, f.evidence) for f in before.features] == [
        (f.type, f.start, f.end, f.note, f.qualifiers.get("evidence", ""))
        for f in after.all_features
    ]


def edited_pten(tmp_path: Path, old_text: str, new_text: str) -> Path:
    text = PTEN.read_text(encoding="utf-8")
    assert old_text in text
    path = tmp_path / "edited.txt"
    path.write_text(text.replace(old_text, new_text), encoding="utf-8")
    return path


def test_difference_features_of_another_isoform(tmp_path: Path) -> None:
    path = edited_pten(
        tmp_path, "FT   ACT_SITE        124\n", "FT   ACT_SITE        P60484-2:124\n"
    )
    assert [f.start for f in read_uniprot(path).of_type("ACT_SITE")] == [124], "isoform not said"
    assert uniprot.read(path).features("ACT_SITE") == []
    assert [f.start for f in uniprot.read(path).features("ACT_SITE", isoform="P60484-2")] == [124]


def test_difference_unknown_positions(tmp_path: Path) -> None:
    path = edited_pten(tmp_path, "FT   ACT_SITE        124\n", "FT   ACT_SITE        124..?\n")
    with pytest.raises(TypeError):
        read_uniprot(path)
    (site,) = uniprot.read(path).features("ACT_SITE")
    assert (site.start, site.end) == (124, None)


def test_difference_blank_line_at_the_end(tmp_path: Path) -> None:
    path = edited_pten(tmp_path, "\n//\n", "\n//\n\n")
    with pytest.raises(ValueError):
        read_uniprot(path)
    assert uniprot.read(path) == uniprot.read(PTEN)
