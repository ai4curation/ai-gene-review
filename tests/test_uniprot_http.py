"""Retry, back-off and pacing of the shared UniProt HTTP helper (#9517).

These run against a local HTTP server, so both HTTP stacks are exercised for
real; only the waits are recorded instead of slept.
"""

import http.server
import threading
import urllib.error
from contextlib import contextmanager

import pytest

from ai_gene_review import uniprot_http


@pytest.fixture
def waits(monkeypatch):
    recorded: list[float] = []
    monkeypatch.setattr(uniprot_http, "_sleep", recorded.append)
    monkeypatch.setattr(uniprot_http, "MIN_INTERVAL", 0)
    return recorded


@contextmanager
def serve(responses):
    """Serve ``(status, headers, body)`` tuples in order; record request paths."""
    seen: list[str] = []
    queue = list(responses)

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):  # noqa: N802 - http.server API
            seen.append(self.path)
            status, headers, body = queue.pop(0)
            self.send_response(status)
            for key, value in headers.items():
                self.send_header(key, value)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *_args):
            pass

    with http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}", seen
        finally:
            server.shutdown()
            thread.join(timeout=5)


def test_requests_get_honours_retry_after_then_succeeds(waits):
    with serve([(429, {"Retry-After": "30"}, b"slow"), (200, {}, b'{"ok": 1}')]) as (url, seen):
        response = uniprot_http.requests_get(f"{url}/x", params={"q": "a"}, timeout=5)
    assert response.status_code == 200 and response.json() == {"ok": 1}
    assert seen == ["/x?q=a", "/x?q=a"]
    assert waits == [30]


@pytest.mark.parametrize("status", [400, 404])
def test_requests_get_returns_a_non_retryable_error_at_once(waits, status):
    with serve([(status, {}, b"no")]) as (url, seen):
        response = uniprot_http.requests_get(f"{url}/x", timeout=5)
    assert response.status_code == status and len(seen) == 1 and waits == []


def test_requests_get_returns_the_last_response_when_attempts_run_out(waits):
    with serve([(503, {}, b"busy")] * uniprot_http.ATTEMPTS) as (url, seen):
        response = uniprot_http.requests_get(f"{url}/x", timeout=5)
    assert response.status_code == 503
    assert len(seen) == uniprot_http.ATTEMPTS and waits == [2, 4, 8, 16]


def test_urlopen_read_retries_then_returns_body(waits):
    with serve([(502, {}, b"gw"), (200, {"X-Total-Results": "1"}, b"body")]) as (url, seen):
        body, headers = uniprot_http.urlopen_read(f"{url}/y", timeout=5)
    assert body == b"body" and headers["X-Total-Results"] == "1"
    assert len(seen) == 2 and waits == [2]


def test_urlopen_read_raises_the_final_http_error_unchanged(waits):
    with serve([(400, {}, b"bad accession")]) as (url, seen):
        with pytest.raises(urllib.error.HTTPError) as raised:
            uniprot_http.urlopen_read(f"{url}/y", timeout=5)
    assert raised.value.code == 400 and raised.value.read() == b"bad accession"
    assert len(seen) == 1 and waits == []


def test_pacing_spaces_out_consecutive_requests(monkeypatch):
    recorded: list[float] = []
    monkeypatch.setattr(uniprot_http, "_sleep", recorded.append)
    monkeypatch.setattr(uniprot_http, "MIN_INTERVAL", 5.0)
    monkeypatch.setattr(uniprot_http, "_last_start", 0.0)
    with serve([(200, {}, b"a"), (200, {}, b"b")]) as (url, _):
        uniprot_http.urlopen_read(f"{url}/1", timeout=5)
        uniprot_http.urlopen_read(f"{url}/2", timeout=5)
    # The second request waited for most of the 5 s interval.
    assert len(recorded) >= 1 and 4 < recorded[-1] <= 5
