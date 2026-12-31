"""PoliteClient against a real local server, so that truncation and retries are genuine."""

from __future__ import annotations

import gzip
import json
import re
import socket
import threading
from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest
import requests

from aigr_bio import http
from aigr_bio.http import CacheMismatch, PoliteClient, RetryLater

#: Status, extra headers, body.
Reply = tuple[int, dict[str, str], bytes]


class Server:
    """Answers each path with a scripted list of replies; the last one repeats."""

    def __init__(self) -> None:
        self.replies: dict[str, list[Reply]] = {}
        self.seen: list[tuple[str, dict[str, str]]] = []
        outer = self

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self) -> None:
                outer.seen.append((self.path, dict(self.headers)))
                queue = outer.replies[self.path.split("?")[0]]
                status, headers, body = queue.pop(0) if len(queue) > 1 else queue[0]
                self.send_response(status)
                for name, value in {"Content-Length": str(len(body)), **headers}.items():
                    self.send_header(name, value)
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *args: object) -> None:
                pass

        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.host = f"127.0.0.1:{self.httpd.server_port}"
        self.url = f"http://{self.host}"

    def script(self, path: str, *replies: Reply) -> str:
        self.replies[path] = list(replies)
        return self.url + path


@pytest.fixture
def server() -> Iterator[Server]:
    server = Server()
    # The default poll makes every shutdown take half a second.
    thread = threading.Thread(target=server.httpd.serve_forever, args=(0.01,), daemon=True)
    thread.start()
    yield server
    server.httpd.shutdown()
    server.httpd.server_close()
    thread.join()


@pytest.fixture(autouse=True)
def _no_earlier_requests(monkeypatch: pytest.MonkeyPatch) -> None:
    """Spacing is kept for the whole process; start each test with none."""
    monkeypatch.setattr(http, "_last_start", {})


@pytest.fixture
def slept() -> list[float]:
    return []


@pytest.fixture
def client(slept: list[float]) -> PoliteClient:
    session = requests.Session()
    session.trust_env = False  # a proxy set in the environment must not see localhost
    return PoliteClient(sleep=slept.append, session=session, timeout=5, default_interval=0)


OK: Reply = (200, {}, b"hello")
BUSY: Reply = (503, {}, b"busy")
#: Announces ten bytes and sends five.
CUT_OFF: Reply = (200, {"Content-Length": "10"}, b"hello")
#: The right length, but its checksum at the end is wrong.
DAMAGED: Reply = (200, {"Content-Encoding": "gzip"}, gzip.compress(b"hello")[:-8] + b"\0" * 8)


def test_get_names_the_software_and_nothing_else(server: Server, client: PoliteClient) -> None:
    assert client.get(server.script("/a", OK), {"q": "x y"}).text == "hello"
    path, headers = server.seen[0]
    assert path == "/a?q=x+y"
    assert re.fullmatch(r"aigr-bio/[\w.+]+", headers["User-Agent"])


def test_transient_errors_are_retried_with_doubling_waits(
    server: Server, client: PoliteClient, slept: list[float]
) -> None:
    assert client.get(server.script("/a", BUSY, BUSY, OK)).text == "hello"
    assert (slept, client.calls) == ([2.0, 4.0], 3)


@pytest.mark.parametrize("status", [408, 429, 500, 502, 503, 504])
def test_which_statuses_are_retried(server: Server, client: PoliteClient, status: int) -> None:
    assert client.get(server.script("/a", (status, {}, b""), OK)).text == "hello"


def test_retries_run_out(server: Server, client: PoliteClient, slept: list[float]) -> None:
    with pytest.raises(requests.HTTPError, match="503"):
        client.get(server.script("/a", BUSY))
    assert (slept, client.calls) == ([2.0, 4.0, 8.0, 16.0], 5)


def test_other_errors_raise_at_once(
    server: Server, client: PoliteClient, slept: list[float]
) -> None:
    with pytest.raises(requests.HTTPError, match="404"):
        client.get(server.script("/a", (404, {}, b"no")))
    assert (slept, client.calls) == ([], 1)


def test_retry_after_is_honoured_up_to_the_limit(
    server: Server, client: PoliteClient, slept: list[float]
) -> None:
    url = server.script("/a", (429, {"Retry-After": "120"}, b""), OK)
    assert client.get(url).text == "hello"
    assert slept == [120.0]
    slept.clear()

    url = server.script("/b", (429, {"Retry-After": "3600"}, b""), OK)
    with pytest.raises(RetryLater, match="3600 s, over the limit of 300 s") as caught:
        client.get(url)
    assert caught.value.seconds == 3600
    assert slept == [], "it must not wait at all if it will not wait long enough"

    assert client.get(server.script("/c", (429, {"Retry-After": "1"}, b""), OK)).text == "hello"
    assert slept == [2.0], "a short Retry-After does not shorten our own wait"


def test_our_own_waits_are_capped_rather_than_refused(
    server: Server, client: PoliteClient, slept: list[float]
) -> None:
    client.backoff_seconds, client.max_wait = 200.0, 300.0
    assert client.get(server.script("/a", BUSY, BUSY, OK)).text == "hello"
    assert slept == [200.0, 300.0]


def test_a_refused_connection_is_retried_then_raised(
    client: PoliteClient, slept: list[float]
) -> None:
    with socket.socket() as unused:  # bound but not listening, so it refuses
        unused.bind(("127.0.0.1", 0))
        client.max_attempts = 2
        with pytest.raises(requests.ConnectionError):
            client.get(f"http://127.0.0.1:{unused.getsockname()[1]}/a")
    assert (slept, client.calls) == ([2.0], 2)


def test_an_unknown_host_fails_at_once(
    client: PoliteClient, slept: list[float], monkeypatch: pytest.MonkeyPatch
) -> None:
    def not_found(*args: object, **kwargs: object) -> None:
        raise socket.gaierror(-2, "Name or service not known")

    monkeypatch.setattr(socket, "getaddrinfo", not_found)
    with pytest.raises(requests.ConnectionError):
        client.get("http://no-such-host.invalid/")
    assert (slept, client.calls) == ([], 1)


def test_a_failed_tls_handshake_fails_at_once(
    server: Server, client: PoliteClient, slept: list[float]
) -> None:
    with pytest.raises(requests.exceptions.SSLError):
        client.get(server.url.replace("http:", "https:"))  # the server speaks plain HTTP
    assert (slept, client.calls) == ([], 1)


@pytest.mark.parametrize(
    ("bad", "error"),
    [
        (CUT_OFF, requests.exceptions.ChunkedEncodingError),
        (DAMAGED, requests.exceptions.ContentDecodingError),
    ],
)
def test_an_incomplete_body_is_fetched_again_and_never_returned(
    server: Server, client: PoliteClient, slept: list[float], bad: Reply, error: type[Exception]
) -> None:
    assert client.get(server.script("/a", bad, OK)).text == "hello"
    assert slept == [2.0]
    client.max_attempts = 2
    with pytest.raises(error):
        client.get(server.script("/b", bad))


def test_calls_to_one_host_are_spaced_across_clients(
    server: Server, client: PoliteClient, slept: list[float]
) -> None:
    client.min_intervals = {server.host: 600.0}
    url = server.script("/a", OK)
    client.get(url)
    assert slept == [], "the first call has nothing to wait for"
    client.get(url)
    assert len(slept) == 1 and 0 < slept[0] <= 600
    other = PoliteClient(sleep=slept.append, session=client.session, default_interval=600.0)
    other.get(url)
    assert len(slept) == 2 and slept[1] > slept[0], "a second client queues behind the first"


def test_threads_get_different_turns() -> None:
    with ThreadPoolExecutor(8) as pool:
        waits = sorted(pool.map(lambda _: http._claim_turn("example.org", 60.0), range(40)))
    gaps = [later - earlier for earlier, later in zip(waits, waits[1:])]
    assert len(gaps) == 39 and min(gaps) > 50, "no two threads may start together"
    assert http._claim_turn("another.org", 60.0) == 0, "hosts do not wait for each other"


def test_get_json(server: Server, client: PoliteClient) -> None:
    assert client.get_json(server.script("/a", (200, {}, b'{"n": 1}'))) == {"n": 1}
    assert server.seen[0][1]["Accept"] == "application/json"
    with pytest.raises(ValueError, match=r"/b did not return JSON; it starts '<html>"):
        client.get_json(server.script("/b", (200, {}, b"<html>down</html>")))


def test_download_records_its_source_and_is_reused(
    server: Server, client: PoliteClient, tmp_path: Path
) -> None:
    headers = {"X-UniProt-Release": "2026_04", "ETag": '"abc"', "X-Other": "1"}
    url = server.script("/a", (200, headers, b"hello"))
    dest = tmp_path / "deep" / "a.txt"
    first = client.download(url, dest, {"id": "P1"})
    assert dest.read_bytes() == b"hello"
    assert first.url == url + "?id=P1"
    assert first.sha256 == "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"
    assert first.headers == {"x-uniprot-release": "2026_04", "etag": '"abc"'}
    assert sorted(p.name for p in dest.parent.iterdir()) == ["a.txt", "a.txt.source.json"]
    assert json.loads((dest.parent / "a.txt.source.json").read_text())["size"] == 5

    again = client.download(url, dest, {"id": "P1"})
    assert again == first and again.reused and not first.reused
    assert client.calls == 1


def test_a_file_that_is_not_this_url_is_never_reused(
    server: Server, client: PoliteClient, tmp_path: Path
) -> None:
    dest = tmp_path / "a.txt"
    url = server.script("/a", OK)
    client.download(url, dest)
    with pytest.raises(CacheMismatch, match="was downloaded from .*/a, not .*/b"):
        client.download(server.script("/b", OK), dest)
    dest.write_bytes(b"hel")
    with pytest.raises(CacheMismatch, match="has 3 bytes but 5 were downloaded"):
        client.download(url, dest)
    for unreadable in ("{", "[]", '{"url": "x"}'):
        (tmp_path / "a.txt.source.json").write_text(unreadable)
        with pytest.raises(CacheMismatch, match="not a readable source record"):
            client.download(url, dest)
    (tmp_path / "a.txt.source.json").unlink()
    with pytest.raises(CacheMismatch, match="its source is unknown"):
        client.download(url, dest)
    assert client.download(url, dest, refresh=True).size == 5
    assert dest.read_bytes() == b"hello"


@pytest.mark.parametrize("reply", [CUT_OFF, (200, {}, b""), (404, {}, b"no")])
def test_a_failed_download_leaves_nothing_new(
    server: Server, client: PoliteClient, tmp_path: Path, reply: Reply
) -> None:
    client.max_attempts = 2
    with pytest.raises((requests.RequestException, ValueError)):
        client.download(server.script("/a", reply), tmp_path / "a.txt")
    assert list(tmp_path.iterdir()) == []


def test_a_failed_refresh_keeps_the_old_file(
    server: Server, client: PoliteClient, tmp_path: Path
) -> None:
    client.max_attempts = 1
    dest = tmp_path / "a.txt"
    url = server.script("/a", OK, CUT_OFF)
    client.download(url, dest)
    with pytest.raises(requests.RequestException):
        client.download(url, dest, refresh=True)
    assert dest.read_bytes() == b"hello"
    assert client.download(url, dest).reused


def test_a_record_that_cannot_be_written_keeps_the_old_file(
    server: Server, client: PoliteClient, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    dest = tmp_path / "a.txt"
    url = server.script("/a", OK, (200, {}, b"newer"))
    client.download(url, dest)

    def disk_full(*args: object, **kwargs: object) -> None:
        raise OSError("No space left on device")

    with monkeypatch.context() as patch:
        patch.setattr(Path, "write_text", disk_full)
        with pytest.raises(OSError, match="No space"):
            client.download(url, dest, refresh=True)
    assert client.download(url, dest).reused and dest.read_bytes() == b"hello"
    assert sorted(p.name for p in tmp_path.iterdir()) == ["a.txt", "a.txt.source.json"]


def test_threads_can_download_to_the_same_path(server: Server, tmp_path: Path) -> None:
    dest = tmp_path / "a.txt"
    url = server.script("/a", OK)

    def download(_: int) -> None:
        PoliteClient(default_interval=0, timeout=5).download(url, dest, refresh=True)

    with ThreadPoolExecutor(8) as pool:
        list(pool.map(download, range(40)))
    assert dest.read_bytes() == b"hello"
    assert sorted(p.name for p in tmp_path.iterdir()) == ["a.txt", "a.txt.source.json"]


def test_at_least_one_attempt() -> None:
    with pytest.raises(ValueError, match="max_attempts"):
        PoliteClient(max_attempts=0)
