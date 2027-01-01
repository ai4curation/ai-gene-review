"""Offline tests for scripts/openscientist_attach_job.py.

The script patches three private methods on the installed OpenScientist provider. The
pin in pyproject.toml is the only thing holding those names, and the quiet failure mode
is an upstream *refactor*: the patch still applies cleanly and does nothing, which
brings back the bug the script exists to prevent without a traceback. These tests fire
on that, and they run with no network and without deep-research-client installed.
"""

from __future__ import annotations

import importlib.util
import inspect
import sys
import types
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "openscientist_attach_job.py"


def _load(provider_cls: type) -> types.ModuleType:
    """Import the script with a stub provider module, so no package is needed."""
    pkg = types.ModuleType("deep_research_client")
    providers = types.ModuleType("deep_research_client.providers")
    osp = types.ModuleType("deep_research_client.providers.openscientist")
    osp.OpenScientistProvider = provider_cls  # type: ignore[attr-defined]
    providers.openscientist = osp  # type: ignore[attr-defined]
    pkg.providers = providers  # type: ignore[attr-defined]
    saved = {
        k: sys.modules.get(k)
        for k in (
            "deep_research_client",
            "deep_research_client.providers",
            "deep_research_client.providers.openscientist",
        )
    }
    sys.modules.update(
        {
            "deep_research_client": pkg,
            "deep_research_client.providers": providers,
            "deep_research_client.providers.openscientist": osp,
        }
    )
    try:
        spec = importlib.util.spec_from_file_location("_attach_under_test", SCRIPT)
        assert spec and spec.loader
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod
    finally:
        for k, v in saved.items():
            if v is None:
                sys.modules.pop(k, None)
            else:
                sys.modules[k] = v


class _GoodProvider:
    """Stands in for the pinned provider: the three patch points, right signature."""

    async def _submit_job(self, client, query, max_iterations):  # noqa: D102
        ...

    async def _poll_until_done(self, client, job_id, timeout, poll_interval):  # noqa: D102
        ...

    async def _cancel_job(self, client, job_id):  # noqa: D102
        ...


def test_patch_points_present_on_good_provider() -> None:
    mod = _load(_GoodProvider)
    assert mod._check_patch_points() is None


def test_missing_patch_point_is_reported() -> None:
    """Upstream renames or drops a patch point: must fail loudly at startup."""

    class Renamed:
        async def _submit_job(self, client, query, max_iterations): ...

        async def _poll_until_done(self, client, job_id, timeout, poll_interval): ...

        # _cancel_job renamed upstream

    mod = _load(Renamed)
    problem = mod._check_patch_points()
    assert problem and "_cancel_job" in problem


def test_refactored_poll_signature_is_reported() -> None:
    """The quiet failure: timeout enforcement moves up and the patch becomes a no-op."""

    class Refactored(_GoodProvider):
        async def _poll_until_done(self, client, job_id, poll_interval):  # no timeout
            ...

    mod = _load(Refactored)
    problem = mod._check_patch_points()
    assert problem and "timeout" in problem


@pytest.mark.parametrize(
    "argv,expected,remaining",
    [
        (["research", "--x", "1"], 6 * 60 * 60, ["research", "--x", "1"]),
        (["--max-wait-seconds", "60", "research"], 60, ["research"]),
        (["--max-wait-seconds=120", "research"], 120, ["research"]),
        (["research", "--max-wait-seconds", "30", "--y"], 30, ["research", "--y"]),
    ],
)
def test_max_wait_parsing(argv, expected, remaining, monkeypatch) -> None:
    monkeypatch.delenv("OPENSCIENTIST_ATTACH_MAX_WAIT", raising=False)
    mod = _load(_GoodProvider)
    value, rest = mod._max_wait_from(list(argv))
    assert value == expected
    assert rest == remaining


def test_max_wait_env_override(monkeypatch) -> None:
    monkeypatch.setenv("OPENSCIENTIST_ATTACH_MAX_WAIT", "99")
    mod = _load(_GoodProvider)
    value, _ = mod._max_wait_from(["research"])
    assert value == 99


@pytest.mark.parametrize("argv", [["--max-wait-seconds"], ["--max-wait-seconds", "0"]])
def test_max_wait_rejects_bad_values(argv) -> None:
    mod = _load(_GoodProvider)
    with pytest.raises(SystemExit):
        mod._max_wait_from(list(argv))


def test_no_provider_deadline_is_named() -> None:
    """The magic number should be a named constant, not inline in the poll call."""
    mod = _load(_GoodProvider)
    assert mod.NO_PROVIDER_DEADLINE_SECONDS == 10**7
    assert "10**7" not in SCRIPT.read_text().split('"""', 2)[2].replace(
        "NO_PROVIDER_DEADLINE_SECONDS = 10**7", ""
    )


def _run(coro):
    import asyncio

    return asyncio.run(coro)


def test_bound_expiry_reports_the_bound_and_exits_4(capsys) -> None:
    """The bound really elapsed: name it, print the job id, exit 4."""
    mod = _load(_GoodProvider)

    async def never_finishes(self, client, jid, timeout, poll_interval):
        import asyncio

        await asyncio.sleep(3600)

    poll = mod._bounded_poll(never_finishes, 0.05)
    with pytest.raises(SystemExit) as exc:
        _run(poll(_GoodProvider(), None, "job-123", None, 0.01))
    assert exc.value.code == 4
    err = capsys.readouterr().err
    assert "stopped polling job job-123" in err
    assert "NOT" in err  # the job was not cancelled


def test_read_timeout_inside_the_poll_is_not_the_bound(capsys) -> None:
    """A transport timeout 'early' must propagate, not be misreported as the bound.

    On 3.11+ ``asyncio.TimeoutError`` is ``TimeoutError``, which aiohttp raises on a
    read timeout. Discriminating on elapsed time is the only thing separating the two.
    """
    mod = _load(_GoodProvider)

    async def read_timeout(self, client, jid, timeout, poll_interval):
        raise TimeoutError("read timeout")

    poll = mod._bounded_poll(read_timeout, 21600)
    with pytest.raises(TimeoutError):
        _run(poll(_GoodProvider(), None, "job-123", None, 0.01))
    assert "stopped polling" not in capsys.readouterr().err


def test_the_poll_passes_the_no_provider_deadline_through() -> None:
    """The provider must never see a deadline it would cancel the job on."""
    mod = _load(_GoodProvider)
    seen = {}

    async def record(self, client, jid, timeout, poll_interval):
        seen["timeout"] = timeout
        return "report"

    poll = mod._bounded_poll(record, 60)
    assert _run(poll(_GoodProvider(), None, "job-123", 5, 0.01)) == "report"
    assert seen["timeout"] == mod.NO_PROVIDER_DEADLINE_SECONDS


@pytest.mark.parametrize("payload", [{"job": None}, {"job": [1, 2]}, [1, 2], "nope"])
def test_describe_job_survives_an_unknown_response_shape(
    payload, monkeypatch, capsys
) -> None:
    """The identity check is advisory: no response shape may abort before polling."""
    import contextlib
    import io
    import json as _json

    mod = _load(_GoodProvider)
    monkeypatch.setenv("OPENSCIENTIST_API_KEY", "k")

    @contextlib.contextmanager
    def fake_urlopen(req, timeout=None):
        yield io.BytesIO(_json.dumps(payload).encode())

    monkeypatch.setattr(mod.urllib.request, "urlopen", fake_urlopen)
    mod._describe_job("job-123")  # must return, not raise
    assert "job-123" in capsys.readouterr().err


def test_describe_job_prints_the_query_when_the_shape_is_known(
    monkeypatch, capsys
) -> None:
    """The pairing check still has to work for the shape the server does return."""
    import contextlib
    import io
    import json as _json

    mod = _load(_GoodProvider)
    monkeypatch.setenv("OPENSCIENTIST_API_KEY", "k")

    @contextlib.contextmanager
    def fake_urlopen(req, timeout=None):
        yield io.BytesIO(
            _json.dumps({"job": {"query": "does lys-1 hydrolyse X", "status": "running"}}).encode()
        )

    monkeypatch.setattr(mod.urllib.request, "urlopen", fake_urlopen)
    mod._describe_job("job-123")
    err = capsys.readouterr().err
    assert "does lys-1 hydrolyse X" in err
    assert "running" in err


@pytest.mark.integration
def test_real_provider_still_matches_the_patch() -> None:
    """Runs only where deep-research-client is installed; fires on a version bump."""
    osp = pytest.importorskip("deep_research_client.providers.openscientist")
    cls = osp.OpenScientistProvider
    for attr in ("_submit_job", "_poll_until_done", "_cancel_job"):
        assert hasattr(cls, attr), f"provider lost {attr}"
    params = inspect.signature(cls._poll_until_done).parameters
    assert {"timeout", "poll_interval"} <= set(params)
