"""Offline cache-progress and diagnostic regression tests; no upstream calls."""

import http.client
import http.server
import importlib.util
import io
import json
import ssl
import subprocess
import sys
import threading
import urllib.error
from contextlib import contextmanager
from pathlib import Path

import pytest
import yaml

from ai_gene_review import uniprot_http

ROOT = Path(__file__).resolve().parents[1]


def load_file(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


manifest_module = load_file("sequence_cache_manifest", ".github/scripts/sequence_cache_manifest.py")
validator = load_file(
    "sequence_cache_validator_under_test",
    "src/ai_gene_review/validation/family_residue_validator.py",
)


@pytest.fixture
def retry_sleeps(monkeypatch):
    """Record timing only; local-server tests still use real urllib transport."""
    waits = []
    monkeypatch.setattr(uniprot_http, "_sleep", waits.append)
    monkeypatch.setattr(uniprot_http, "MIN_INTERVAL", 0)
    return waits


def test_preserve_download_before_later_failure(tmp_path, monkeypatch, retry_sleeps):
    cache_dir = tmp_path / "cache"
    before = manifest_module.manifest(cache_dir)
    calls = []
    errors = []

    def fetch(req, timeout):
        calls.append((req.full_url, timeout))
        if len(calls) == 1:
            return io.BytesIO(json.dumps({
                "sequence": {"value": "MACDEFGHIK"},
                "entryAudit": {"sequenceVersion": 2},
            }).encode())
        error = urllib.error.HTTPError(req.full_url, 503, "unavailable", {}, None)
        errors.append(error)
        raise error

    monkeypatch.setattr(validator.urllib.request, "urlopen", fetch)
    cache = validator.SequenceCache(cache_dir)
    assert cache.get("UniProtKB:P12345") == "MACDEFGHIK"
    with pytest.raises(RuntimeError, match="P54321.*https://rest.uniprot.org/uniprotkb/P54321.json") as caught:
        cache.get("P54321")
    assert isinstance(caught.value.__cause__, urllib.error.HTTPError)
    assert len(calls) == 6  # successful accession, then five failed attempts
    assert retry_sleeps == [2, 4, 8, 16]
    assert caught.value.__cause__ is errors[-1]
    assert not (cache_dir / "P54321.seq").exists()
    assert not (cache_dir / "P54321.sv").exists()
    after = manifest_module.manifest(cache_dir)
    changed, digest = manifest_module.generation(before, after)
    assert changed and len(digest) == 64
    assert set(after) == {"P12345.seq", "P12345.sv"}
    assert (cache_dir / "P12345.seq").read_bytes() == b"MACDEFGHIK"
    # Reusing the saved generation does not fetch or create another generation.
    assert validator.SequenceCache(cache_dir).get("P12345") == "MACDEFGHIK"
    assert len(calls) == 6
    assert manifest_module.generation(after, after)[0] is False


@pytest.mark.parametrize("error", [TimeoutError("read timed out"), urllib.error.URLError("DNS unavailable")])
def test_failure_context_keeps_original_cause(tmp_path, monkeypatch, error, retry_sleeps):
    calls = []

    def fail(req, timeout):
        calls.append((req.full_url, timeout))
        raise error

    monkeypatch.setattr(validator.urllib.request, "urlopen", fail)
    with pytest.raises(RuntimeError, match="Q12345.*https://") as caught:
        validator.SequenceCache(tmp_path).get("Q12345")
    assert caught.value.__cause__ is error
    assert len(calls) == 5 and all(timeout == 60 for _, timeout in calls)
    assert retry_sleeps == [2, 4, 8, 16]
    assert not list(tmp_path.iterdir())


def test_version_optional_or_independent_and_order_stable(tmp_path):
    (tmp_path / "Q12345.seq").write_bytes(b"MACD\n")
    (tmp_path / "P12345.sv").write_bytes(b"3")
    before = manifest_module.manifest(tmp_path)
    assert len(before) == 2
    assert manifest_module.generation({}, before) == manifest_module.generation({}, dict(reversed(list(before.items()))))
    (tmp_path / "Q12345.sv").write_bytes(b"1")
    assert manifest_module.generation(before, manifest_module.manifest(tmp_path))[0]


@pytest.mark.parametrize("name,content", [
    ("Q12345.seq", b""), ("Q12345.seq", b"{error:503}"),
    ("Q12345.seq", b"MACD*"), ("Q12345.sv", b"0"),
    ("Q12345.sv", b"two"), ("unexpected.txt", b"MACD"),
])
def test_invalid_files_are_not_saved(tmp_path, name, content):
    (tmp_path / name).write_bytes(content)
    with pytest.raises(ValueError):
        manifest_module.manifest(tmp_path)
    assert (tmp_path / name).read_bytes() == content


def test_symlinks_are_not_cached(tmp_path):
    target = tmp_path / "target"
    target.mkdir()
    (target / "P12345.seq").write_text("MACD")
    link = tmp_path / "link"
    link.symlink_to(target, target_is_directory=True)
    with pytest.raises(ValueError):
        manifest_module.manifest(link)
    (target / "Q12345.seq").symlink_to(target / "P12345.seq")
    with pytest.raises(ValueError):
        manifest_module.manifest(target)


@pytest.mark.parametrize("after", [{}, {"P12345.seq": "changed"}])
def test_restored_sequence_deletion_or_replacement_refuses_save(after):
    with pytest.raises(ValueError, match="changed or disappeared"):
        manifest_module.generation({"P12345.seq": "original"}, after)


def test_cli_does_not_write_save_outputs_on_invalid_data(tmp_path):
    cache = tmp_path / "cache"
    cache.mkdir()
    snapshot = tmp_path / "before.json"
    output = tmp_path / "output"
    script = ROOT / ".github/scripts/sequence_cache_manifest.py"
    common = ["--cache-dir", str(cache), "--snapshot", str(snapshot)]
    subprocess.run([sys.executable, str(script), "before", *common], check=True)
    (cache / "P12345.seq").write_text("error503")
    failed = subprocess.run([sys.executable, str(script), "after", *common, "--output", str(output)], capture_output=True)
    assert failed.returncode != 0 and not output.exists()
    assert b"::warning::Sequence cache saving disabled:" in failed.stdout
    assert (cache / "P12345.seq").read_text() == "error503"


def test_workflow_retains_failure_and_isolates_cache_saving_from_tests():
    workflow = yaml.safe_load((ROOT / ".github/workflows/main.yaml").read_text())
    steps = workflow["jobs"]["test"]["steps"]
    by_name = {step["name"]: step for step in steps}
    family = by_name["Validate family reviews (scoped)"]
    assert "just validate-families" in family["run"]
    assert "continue-on-error" not in family
    after = by_name["Inspect downloaded UniProt sequences"]
    save = by_name["Save downloaded UniProt sequences"]
    assert "!cancelled()" in after["if"] and "before.outcome == 'success'" in after["if"]
    assert "!cancelled()" in save["if"] and "after.outcome == 'success'" in save["if"]
    assert "outputs.changed == 'true'" in save["if"]
    assert save["uses"] == "actions/cache/save@v6"
    assert "outputs.digest" in save["with"]["key"]
    assert steps.index(family) < steps.index(after) < steps.index(save)
    # Test fixtures may mutate restored data, so every cache step precedes the suite.
    tests = next(step for step in steps if step.get("run") == "just test")
    for step in steps[steps.index(tests):]:
        assert not step.get("uses", "").startswith("actions/cache")
    restore = by_name["Restore UniProt sequences"]
    assert restore["uses"] == "actions/cache/restore@v6"
    assert restore["if"] == "github.event_name != 'schedule' && github.event_name != 'workflow_dispatch'"
    # Cold full passes still snapshot an empty directory and save valid progress.
    assert "if" not in by_name["Snapshot restored UniProt sequences"]
    assert "event_name" not in after["if"] and "event_name" not in save["if"]
    assert restore["with"]["path"] == save["with"]["path"] == ".cache/uniprot_seq"
    assert "uniprot-seq-${{ runner.os }}-" in restore["with"]["restore-keys"]


@pytest.mark.parametrize("name", ["P12345.seq", "unexpected%file\r\n::error::injected.txt"])
def test_before_refusal_warns_without_changing_files_or_outputs(tmp_path, name):
    cache = tmp_path / "cache"
    cache.mkdir()
    invalid = cache / name
    invalid.write_bytes(b"")
    snapshot = tmp_path / "before.json"
    output = tmp_path / "output"
    script = ROOT / ".github/scripts/sequence_cache_manifest.py"
    failed = subprocess.run([
        sys.executable, str(script), "before", "--cache-dir", str(cache),
        "--snapshot", str(snapshot), "--output", str(output),
    ], capture_output=True, text=True)
    assert failed.returncode != 0
    assert not snapshot.exists() and not output.exists()
    assert list(cache.iterdir()) == [invalid] and invalid.read_bytes() == b""
    assert failed.stdout.startswith("::warning::Sequence cache saving disabled:")
    assert len(failed.stdout.splitlines()) == 1
    assert failed.stderr == ""  # no unescaped filename in a traceback
    if "%" in name:
        assert "unexpected%25file%0D%0A::error::injected.txt" in failed.stdout


@pytest.fixture
def uniprot_server(monkeypatch):
    """Exercise real urllib against deterministic local HTTP responses."""
    @contextmanager
    def serve(responses):
        requests = []

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                index = len(requests)
                requests.append((self.path, self.headers.get("User-Agent")))
                if index >= len(responses):
                    self.send_error(500, "unexpected extra request")
                    return
                status, body, declared_length = responses[index]
                if status is None:
                    # Emit malformed protocol bytes through a real socket.
                    self.wfile.write(body)
                    self.wfile.flush()
                    self.close_connection = True
                    return
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(
                    len(body) if declared_length is None else declared_length
                ))
                self.end_headers()
                self.wfile.write(body)
                self.wfile.flush()
                self.close_connection = True

            def log_message(self, format, *args):
                pass

        with http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
            thread = threading.Thread(
                target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True
            )
            thread.start()
            url = f"http://127.0.0.1:{server.server_port}/uniprotkb/{{acc}}.json"
            monkeypatch.setattr(validator, "UNIPROT_JSON", url)
            try:
                yield requests, url
            finally:
                server.shutdown()
                thread.join(timeout=5)
                assert not thread.is_alive()
    return serve


VALID_RECORD = b'{"sequence":{"value":"MACD"},"entryAudit":{"sequenceVersion":7}}'


@pytest.mark.parametrize("status", [408, 429, 500, 502, 503, 504])
def test_transient_http_recovers_and_populates_cache(tmp_path, uniprot_server, status, retry_sleeps):
    with uniprot_server([(status, b"temporary failure", None), (200, VALID_RECORD, None)]) as (requests, _):
        cache = validator.SequenceCache(tmp_path)
        assert cache.get("P12345") == "MACD"
        assert cache.sequence_version("P12345") == 7
        assert requests == [("/uniprotkb/P12345.json", "ai-gene-review")] * 2
        assert (tmp_path / "P12345.seq").read_text() == "MACD"
        assert (tmp_path / "P12345.sv").read_text() == "7"
        assert cache.get("P12345") == "MACD"
        assert validator.SequenceCache(tmp_path).get("P12345") == "MACD"
        assert validator.SequenceCache(tmp_path).sequence_version("P12345") == 7
        assert len(requests) == 2
        assert retry_sleeps == [2]


def test_transient_http_exhaustion_preserves_final_cause(tmp_path, uniprot_server, retry_sleeps):
    with uniprot_server(
        [(503, b"first", None), (503, b"second", None), (503, b"third", None),
         (503, b"fourth", None), (504, b"final", None)]
    ) as (requests, url):
        with pytest.raises(RuntimeError, match="P12345.*http://127.0.0.1") as caught:
            validator.SequenceCache(tmp_path).get("P12345")
        cause = caught.value.__cause__
        assert isinstance(cause, urllib.error.HTTPError)
        assert cause.code == 504 and cause.url == url.format(acc="P12345")
        try:
            assert cause.read() == b"final"
        finally:
            cause.close()
        assert len(requests) == 5
        assert retry_sleeps == [2, 4, 8, 16]
        assert not list(tmp_path.iterdir())


@pytest.mark.parametrize("status", [400, 401, 403, 404, 501])
def test_permanent_http_failure_is_not_retried(tmp_path, uniprot_server, status, retry_sleeps):
    with uniprot_server([(status, b"permanent failure", None)]) as (requests, _):
        with pytest.raises(RuntimeError, match="P12345.*http://127.0.0.1") as caught:
            validator.SequenceCache(tmp_path).get("P12345")
        cause = caught.value.__cause__
        assert isinstance(cause, urllib.error.HTTPError) and cause.code == status
        cause.close()
        assert len(requests) == 1
        assert retry_sleeps == []
        assert not list(tmp_path.iterdir())


def test_invalid_json_fails_without_retry_or_cache(tmp_path, uniprot_server, retry_sleeps):
    with uniprot_server([(200, b"<html>not JSON</html>", None)]) as (requests, _):
        with pytest.raises(RuntimeError, match="P12345.*http://127.0.0.1") as caught:
            validator.SequenceCache(tmp_path).get("P12345")
        assert isinstance(caught.value.__cause__, json.JSONDecodeError)
        assert len(requests) == 1
        assert retry_sleeps == []
        assert not list(tmp_path.iterdir())


def test_truncated_response_recovers(tmp_path, uniprot_server, retry_sleeps):
    with uniprot_server([(200, b'{"sequence":', 100), (200, VALID_RECORD, None)]) as (requests, _):
        assert validator.SequenceCache(tmp_path).get("P12345") == "MACD"
        assert len(requests) == 2
        assert (tmp_path / "P12345.seq").read_text() == "MACD"
        assert (tmp_path / "P12345.sv").read_text() == "7"
        assert retry_sleeps == [2]


def test_cached_sequence_stays_offline_and_version_fetch_retries(tmp_path, uniprot_server, retry_sleeps):
    (tmp_path / "P12345.seq").write_bytes(b"MACD\n")
    with uniprot_server([(503, b"temporary", None), (200, VALID_RECORD, None)]) as (requests, _):
        cache = validator.SequenceCache(tmp_path)
        assert cache.get("P12345") == "MACD"
        assert requests == []
        assert retry_sleeps == []
        assert cache.sequence_version("P12345") == 7
        assert len(requests) == 2
        assert (tmp_path / "P12345.seq").read_bytes() == b"MACD\n"
        assert validator.SequenceCache(tmp_path).sequence_version("P12345") == 7
        assert len(requests) == 2
        assert retry_sleeps == [2]


@pytest.mark.parametrize("error, retry", [
    (TimeoutError("read timed out"), True),
    (ConnectionResetError("connection reset"), True),
    (http.client.IncompleteRead(b"partial", 100), True),
    (http.client.BadStatusLine("not HTTP"), False),
    (http.client.LineTooLong("status line"), False),
    (urllib.error.URLError("DNS unavailable"), True),
    (ssl.SSLCertVerificationError("certificate invalid"), False),
    (urllib.error.URLError(ssl.SSLCertVerificationError("certificate invalid")), False),
    (PermissionError("not a transient network failure"), False),
])
def test_network_exception_classification(error, retry):
    assert validator._retryable_uniprot_error(error) is retry


@pytest.mark.parametrize("body, error_type", [
    (b"not-an-http-response\r\n\r\n", http.client.BadStatusLine),
    (b"HTTP/1.1 200 " + b"x" * 65537 + b"\r\n\r\n", http.client.LineTooLong),
], ids=["bad-status-line", "overlong-status-line"])
def test_malformed_http_preserves_context_without_retry(
    tmp_path, uniprot_server, retry_sleeps, body, error_type
):
    with uniprot_server([(None, body, None)]) as (requests, url):
        with pytest.raises(RuntimeError, match="P12345.*http://127.0.0.1") as caught:
            validator.SequenceCache(tmp_path).get("P12345")
        assert url.format(acc="P12345") in str(caught.value)
        assert isinstance(caught.value.__cause__, error_type)
        assert len(requests) == 1 and retry_sleeps == []
        assert not list(tmp_path.iterdir())


# --- Batched prefetch and Retry-After (#9517) ---------------------------------


class _Response(io.BytesIO):
    """A urlopen() result: a readable body with response headers."""

    def __init__(self, payload, headers=None):
        super().__init__(json.dumps(payload).encode())
        self.headers = headers or {}


def _record(acc, seq, version):
    return {
        "primaryAccession": acc,
        "entryType": "UniProtKB reviewed (Swiss-Prot)",
        "sequence": {"value": seq},
        "entryAudit": {"sequenceVersion": version},
    }


def test_prefetch_batches_follows_pagination_and_leaves_missing_to_get(
    tmp_path, monkeypatch, retry_sleeps
):
    (tmp_path / "P00003.seq").write_text("MCACHED")  # already cached: not requested
    calls = []

    def fetch(req, timeout):
        calls.append(req.full_url)
        if len(calls) == 1:
            assert req.full_url.startswith(validator.UNIPROT_BATCH + "?accessions=")
            assert "P00001,P00002,P00004-2,P00005" in req.full_url
            assert "P00003" not in req.full_url
            return _Response(
                {"results": [_record("P00001", "MAAA", 2)]},
                # UniProt echoes the comma-separated accessions in the next link.
                {"Link": '<https://rest.uniprot.org/next?accessions=P00002,P00005&cursor=x>; rel="next"'},
            )
        if len(calls) == 2:
            assert req.full_url == "https://rest.uniprot.org/next?accessions=P00002,P00005&cursor=x"
            return _Response({"results": [
                _record("P00002", "MBBB", 1),
                _record("P00004-2", "MDDD", 4),
                _record("P99999", "MZZZ", 1),  # not requested: ignored
            ]})
        # P00005 was not in the batch response (inactive in real UniProt), so
        # get() falls back to the single-record endpoint.
        assert req.full_url.endswith("/P00005.json")
        return _Response({"sequence": {"value": "MEEE"}, "entryAudit": {"sequenceVersion": 3}})

    monkeypatch.setattr(validator.urllib.request, "urlopen", fetch)
    cache = validator.SequenceCache(tmp_path)
    written = cache.prefetch(
        ["UniProtKB:P00001", "P00002", "UniProtKB:P00003", "UniProtKB:P00004-2",
         "P00005", "UniProtKB:P00001"]
    )
    assert written == 3 and len(calls) == 2
    assert (tmp_path / "P00002.seq").read_text() == "MBBB"
    assert (tmp_path / "P00004-2.sv").read_text() == "4"
    assert not (tmp_path / "P99999.seq").exists()
    # Prefetched sequences and versions are served without another request.
    fresh = validator.SequenceCache(tmp_path)
    assert fresh.get("UniProtKB:P00001") == "MAAA"
    assert fresh.sequence_version("P00001") == 2
    assert len(calls) == 2
    assert fresh.get("P00005") == "MEEE" and len(calls) == 3
    assert retry_sleeps == []
    # A fully cached set costs nothing.
    assert validator.SequenceCache(tmp_path).prefetch(["P00001", "P00005"]) == 0
    assert len(calls) == 3


def test_prefetch_chunks_large_requests(tmp_path, monkeypatch, retry_sleeps):
    monkeypatch.setattr(validator, "BATCH_SIZE", 2)
    seen = []

    def fetch(req, timeout):
        accs = req.full_url.split("accessions=")[1].split("&")[0].split(",")
        seen.append(accs)
        return _Response({"results": [_record(a, "MK", 1) for a in accs]})

    monkeypatch.setattr(validator.urllib.request, "urlopen", fetch)
    accs = ["P10001", "P10002", "P10003"]
    assert validator.SequenceCache(tmp_path).prefetch(accs) == 3
    assert seen == [["P10001", "P10002"], ["P10003"]]


def test_failed_batch_falls_back_to_single_fetches(tmp_path, monkeypatch, retry_sleeps, capsys):
    calls = []

    def fetch(req, timeout):
        calls.append(req.full_url)
        if "accessions=" in req.full_url:
            raise urllib.error.HTTPError(req.full_url, 400, "bad request", {}, None)
        return _Response({"sequence": {"value": "MACD"}, "entryAudit": {"sequenceVersion": 1}})

    monkeypatch.setattr(validator.urllib.request, "urlopen", fetch)
    cache = validator.SequenceCache(tmp_path)
    assert cache.prefetch(["P12345"]) == 0
    assert "falling back to single-record fetches" in capsys.readouterr().err
    assert cache.get("P12345") == "MACD"
    assert len(calls) == 2 and retry_sleeps == []


def test_retry_after_is_honoured(tmp_path, monkeypatch, retry_sleeps):
    calls = []

    def fetch(req, timeout):
        calls.append(req.full_url)
        if len(calls) == 1:
            raise urllib.error.HTTPError(
                req.full_url, 429, "too many requests", {"Retry-After": "45"}, None
            )
        return _Response({"sequence": {"value": "MACD"}, "entryAudit": {"sequenceVersion": 1}})

    monkeypatch.setattr(validator.urllib.request, "urlopen", fetch)
    assert validator.SequenceCache(tmp_path).get("P12345") == "MACD"
    assert retry_sleeps == [45]


def test_rejected_chunk_is_bisected_to_isolate_the_bad_accession(
    tmp_path, monkeypatch, retry_sleeps
):
    """One accession UniProt rejects costs one fallback, not the whole chunk."""
    seen = []

    def fetch(req, timeout):
        accs = req.full_url.split("accessions=")[1].split("&")[0].split(",")
        seen.append(accs)
        if "P20003" in accs:
            raise urllib.error.HTTPError(req.full_url, 400, "bad accession", {}, None)
        return _Response({"results": [_record(a, "MK", 1) for a in accs]})

    monkeypatch.setattr(validator.urllib.request, "urlopen", fetch)
    accs = [f"P2{n:04d}" for n in range(1, 17)]  # P20003 is the bad one
    assert validator.SequenceCache(tmp_path).prefetch(accs) == 8
    # 16 -> two halves of 8; the half holding P20003 is at MIN_BISECT, so it goes
    # to single fetches instead of being split further.
    assert seen == [accs, accs[:8], accs[8:]]
    assert not (tmp_path / "P20003.seq").exists()
    assert (tmp_path / "P20009.seq").exists()


def test_a_chunk_of_bad_accessions_does_not_cost_more_than_single_fetches(
    tmp_path, monkeypatch, retry_sleeps
):
    calls = []

    def fetch(req, timeout):
        calls.append(req.full_url)
        raise urllib.error.HTTPError(req.full_url, 400, "bad accession", {}, None)

    monkeypatch.setattr(validator.urllib.request, "urlopen", fetch)
    accs = [f"P2{n:04d}" for n in range(1, 65)]
    assert validator.SequenceCache(tmp_path).prefetch(accs) == 0
    # 1 + 2 + 4 + 8 requests down to chunks of 8: well under the 64 singles.
    assert len(calls) == 15


def test_malformed_accessions_are_kept_out_of_the_batch(tmp_path, monkeypatch, retry_sleeps):
    seen = []

    def fetch(req, timeout):
        seen.append(req.full_url)
        return _Response({"results": [_record("P30001", "MK", 1)]})

    monkeypatch.setattr(validator.urllib.request, "urlopen", fetch)
    assert validator.SequenceCache(tmp_path).prefetch(["P30001", "NOT_AN_ACC", "p30002"]) == 1
    assert len(seen) == 1 and "accessions=P30001&" in seen[0]


def test_throttled_batch_raises_instead_of_fanning_out(tmp_path, monkeypatch, retry_sleeps):
    calls = []

    def fetch(req, timeout):
        calls.append(req.full_url)
        raise urllib.error.HTTPError(req.full_url, 429, "too many requests", {}, None)

    monkeypatch.setattr(validator.urllib.request, "urlopen", fetch)
    with pytest.raises(validator.UniProtThrottled):
        validator.SequenceCache(tmp_path).prefetch(["P40001", "P40002", "P40003"])
    assert len(calls) == validator.RETRY_ATTEMPTS  # one batch request, retried; no singles


def test_non_dict_payload_and_repeated_cursor_terminate(tmp_path, monkeypatch, retry_sleeps, capsys):
    calls = []

    def fetch(req, timeout):
        calls.append(req.full_url)
        if len(calls) == 1:
            return _Response({"results": [_record("P50001", "MK", 1)]},
                             {"Link": '<https://rest.uniprot.org/same>; rel="next"'})
        if len(calls) == 2:
            return _Response({"results": [_record("P50001", "MK", 1)]},
                             {"Link": '<https://rest.uniprot.org/same>; rel="next"'})
        return _Response(["not", "a", "dict"])

    monkeypatch.setattr(validator.urllib.request, "urlopen", fetch)
    assert validator.SequenceCache(tmp_path).prefetch(["P50001", "P50002"]) == 1
    # Page 2 adds nothing new, so pagination stops instead of looping.
    assert len(calls) == 2
    assert "UniProt prefetch: 1 of 2 sequences in 2 request(s)" in capsys.readouterr().err


def test_bare_503_degrades_but_503_with_retry_after_is_terminal(tmp_path, monkeypatch, retry_sleeps):
    def fetch_with(headers):
        def fetch(req, timeout):
            raise urllib.error.HTTPError(req.full_url, 503, "unavailable", headers, None)
        return fetch

    monkeypatch.setattr(validator.urllib.request, "urlopen", fetch_with({}))
    assert validator.SequenceCache(tmp_path / "a").prefetch(["P60001", "P60002"]) == 0
    monkeypatch.setattr(validator.urllib.request, "urlopen", fetch_with({"Retry-After": "5"}))
    with pytest.raises(validator.UniProtThrottled):
        validator.SequenceCache(tmp_path / "b").prefetch(["P60001", "P60002"])


def test_non_dict_payload_degrades(tmp_path, monkeypatch, retry_sleeps, capsys):
    monkeypatch.setattr(
        validator.urllib.request, "urlopen", lambda req, timeout: _Response(["not", "a", "dict"])
    )
    assert validator.SequenceCache(tmp_path).prefetch(["P70001"]) == 0
    assert "UniProt prefetch: 0 of 1 sequences in 1 request(s)" in capsys.readouterr().err


def test_a_repeated_cursor_is_reported_as_degraded(tmp_path, monkeypatch, retry_sleeps, capsys):
    """A next link pointing back at a fetched page stops pagination as a degradation."""
    calls = []

    def fetch(req, timeout):
        calls.append(req.full_url)
        if len(calls) == 1:
            return _Response({"results": [_record("P80001", "MK", 1)]},
                             {"Link": '<https://rest.uniprot.org/next>; rel="next"'})
        return _Response({"results": [_record("P80002", "MK", 1)]},
                         {"Link": '<https://rest.uniprot.org/next>; rel="next"'})

    monkeypatch.setattr(validator.urllib.request, "urlopen", fetch)
    assert validator.SequenceCache(tmp_path).prefetch(["P80001", "P80002", "P80003"]) == 2
    assert len(calls) == 2  # the repeated cursor is not fetched again
    err = capsys.readouterr().err
    assert "repeated cursor" in err
    assert "::warning title=UniProt prefetch degraded::" in err and "1 accession(s) left" in err


def test_the_page_limit_is_reported_as_degraded(tmp_path, monkeypatch, retry_sleeps, capsys):
    """A server that drip-feeds one record per page hits the page bound and says so."""
    calls = []

    def fetch(req, timeout):
        calls.append(req.full_url)
        n = len(calls)
        return _Response({"results": [_record(f"P9000{n}", "MK", 1)]},
                         {"Link": f'<https://rest.uniprot.org/page{n + 1}>; rel="next"'})

    monkeypatch.setattr(validator.urllib.request, "urlopen", fetch)
    accs = [f"P9000{n}" for n in range(1, 6)]
    # One record per page, and always another page offered: the bound for a
    # chunk smaller than BATCH_SIZE is 3 pages, after which the rest is reported.
    assert validator.SequenceCache(tmp_path).prefetch(accs) == 3
    err = capsys.readouterr().err
    assert len(calls) == 3
    assert "page limit" in err and "2 accession(s) left" in err


def test_a_page_with_nothing_new_is_a_normal_hand_off(tmp_path, monkeypatch, retry_sleeps, capsys):
    """Accessions UniProt does not return (inactive, merged) are not a degradation."""
    def fetch(req, timeout):
        return _Response({"results": [_record("P80001", "MK", 1)]},
                         {"Link": '<https://rest.uniprot.org/same>; rel="next"'})

    monkeypatch.setattr(validator.urllib.request, "urlopen", fetch)
    assert validator.SequenceCache(tmp_path).prefetch(["P80001", "P80002"]) == 1
    err = capsys.readouterr().err
    assert "UniProt prefetch: 1 of 2 sequences" in err and "::warning" not in err
