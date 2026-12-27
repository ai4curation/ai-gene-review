#!/usr/bin/env python3
"""Attach to an already-submitted OpenScientist job instead of submitting a new one.

Usage:
    uv run python scripts/openscientist_attach_job.py <job_id|submit> \
        <deep-research-client research args...>

With ``submit`` in place of a job id, a new job is submitted normally but is still
polled without the provider's own deadline-and-cancel behaviour, so it can wait out a
busy queue.

The research args are the ones `scripts/gene_hypothesis_deep_research.py run ... --dry-run`
prints after `command=uv run deep-research-client`. This runs the normal
deep-research-client CLI with the OpenScientist provider patched so that:

- the job is not re-submitted (`_submit_job` returns <job_id>);
- the provider's client-side deadline is replaced by this script's own bound, and the
  job is never cancelled by the client. The server queue can hold a job for hours, and
  the provider's normal timeout counts queue time and then cancels the job.

Output format, citations and artifacts are therefore identical to a regular run. Use
this when a local wrapper died (container restart) or timed out while its job was
still queued or running server-side.

Bounding the wait
-----------------
Polling stops after ``--max-wait-seconds`` (default ``DEFAULT_MAX_WAIT_SECONDS``,
6 hours; override with ``OPENSCIENTIST_ATTACH_MAX_WAIT``). On expiry the job id is
printed and the exit status is non-zero, so the run can be re-attached. Because
``_cancel_job`` is a no-op, hitting the bound only stops *polling* -- it never
cancels a queued job, which is the hazard the unbounded wait originally existed to
avoid. A bound matters: a server-side hang otherwise pins the process indefinitely,
and in one session seven consecutive jobs were each abandoned by hand at ~2h after
the server stopped returning reports.

Job identity
------------
The report body comes from whatever the server job ran, while the output path and the
prompt metadata come from the args passed here, so a job id copied from the wrong line
would file one hypothesis' report under another's name. Before polling, this script
fetches the job and prints its query and creation time to stderr so the pairing can be
checked. The lookup is advisory: if it fails, a warning is printed and polling
continues.

List jobs and their status with GET https://www.openscientist.io/api/v1/jobs
(Bearer OPENSCIENTIST_API_KEY). To cancel a job, use the OpenScientist web UI or
DELETE https://www.openscientist.io/api/v1/jobs/<job_id> -- the client's own cancel is
disabled here, so Ctrl-C leaves the job running and still holding a queue slot.
"""

from __future__ import annotations

import inspect
import json
import os
import sys
import urllib.error
import urllib.request

from deep_research_client.providers import openscientist as osp

#: Passed to the provider in place of its own deadline. The provider counts queue time
#: towards its timeout and then cancels the job, which is what this script exists to
#: prevent; this script enforces its own bound instead (see DEFAULT_MAX_WAIT_SECONDS).
NO_PROVIDER_DEADLINE_SECONDS = 10**7

#: Default ceiling on how long to keep polling, in seconds. Six hours: observed queue
#: waits reach ~2.5h, so this leaves headroom while still failing the same day.
DEFAULT_MAX_WAIT_SECONDS = 6 * 60 * 60

API_BASE = "https://www.openscientist.io/api/v1"

#: Fraction of ``max_wait`` that must have elapsed before an ``asyncio.TimeoutError``
#: out of the poll is attributed to this script's bound rather than to a read timeout
#: inside it. Not 1.0: ``asyncio.wait_for`` fires on the first loop iteration at or
#: after the deadline, so the measured elapsed time can sit a hair under it.
ELAPSED_TOLERANCE = 0.99

#: Private provider attributes this script patches. Guarded at startup so that an
#: upstream rename fails loudly here rather than silently doing nothing.
PATCHED_ATTRS = ("_submit_job", "_poll_until_done", "_cancel_job")

PINNED = "deep-research-client[cyberian]==0.2.15 (see pyproject.toml)"


def _check_patch_points() -> str | None:
    """Return an error message if the provider's private API has moved."""
    missing = [a for a in PATCHED_ATTRS if not hasattr(osp.OpenScientistProvider, a)]
    if missing:
        return (
            f"OpenScientistProvider is missing {', '.join(missing)}. This script patches "
            f"private provider methods and was written against {PINNED}. Re-check the "
            "provider before relying on the attach path."
        )
    try:
        params = inspect.signature(osp.OpenScientistProvider._poll_until_done).parameters
    except (TypeError, ValueError):  # pragma: no cover - signature unavailable
        return None
    for name in ("timeout", "poll_interval"):
        if name not in params:
            return (
                f"_poll_until_done no longer takes '{name}'; the deadline patch would "
                f"apply cleanly and do nothing. Written against {PINNED}."
            )
    return None


def _max_wait_from(argv: list[str]) -> tuple[int, list[str]]:
    """Pull --max-wait-seconds out of argv; fall back to env then the default."""
    out: list[str] = []
    value: int | None = None
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--max-wait-seconds":
            if i + 1 >= len(argv):
                raise SystemExit("--max-wait-seconds needs a value")
            value = int(argv[i + 1])
            i += 2
            continue
        if arg.startswith("--max-wait-seconds="):
            value = int(arg.split("=", 1)[1])
            i += 1
            continue
        out.append(arg)
        i += 1
    if value is None:
        env = os.environ.get("OPENSCIENTIST_ATTACH_MAX_WAIT")
        value = int(env) if env else DEFAULT_MAX_WAIT_SECONDS
    if value <= 0:
        raise SystemExit("--max-wait-seconds must be positive")
    return value, out


def _describe_job(job_id: str) -> None:
    """Print the server's record of the job, so the operator can check the pairing.

    Advisory only: any failure warns and returns.
    """
    key = os.environ.get("OPENSCIENTIST_API_KEY")
    if not key:
        print(
            "attach: OPENSCIENTIST_API_KEY not set, cannot confirm the job matches these args",
            file=sys.stderr,
        )
        return
    req = urllib.request.Request(
        f"{API_BASE}/jobs/{job_id}",
        headers={"Authorization": f"Bearer {key}", "Accept": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:  # noqa: S310 - fixed https host
            payload = json.load(resp)
    except (urllib.error.URLError, OSError, ValueError) as exc:
        print(f"attach: could not fetch job {job_id} ({exc}); polling anyway", file=sys.stderr)
        return
    body = payload.get("job", payload) if isinstance(payload, dict) else payload
    if not isinstance(body, dict):
        # Advisory means advisory: a response shape we do not recognise
        # ({"job": null}, {"job": [...]}, a bare list) must not cost the job.
        print(
            f"attach: job {job_id} lookup returned {type(body).__name__}, not an object; "
            "cannot confirm the pairing. Polling anyway",
            file=sys.stderr,
        )
        return
    query = body.get("query") or body.get("prompt") or "(no query field in response)"
    if isinstance(query, str) and len(query) > 600:
        query = query[:600] + " ...[truncated]"
    print(f"attach: job {job_id}", file=sys.stderr)
    for field in ("status", "created_at", "updated_at"):
        if body.get(field):
            print(f"attach:   {field}: {body[field]}", file=sys.stderr)
    print(f"attach:   query: {query}", file=sys.stderr)
    print(
        "attach: check the query above matches the hypothesis these args render, "
        "since the report body comes from the job and the output path from the args",
        file=sys.stderr,
    )


def _bounded_poll(orig_poll, max_wait: int):
    """Wrap the provider's poll in our own bound, replacing its deadline-and-cancel.

    Module level, not a closure in ``main``, so both exits can be tested offline.
    """

    async def _poll(self, client, jid, timeout, poll_interval):
        import asyncio
        import time

        started = time.monotonic()
        try:
            return await asyncio.wait_for(
                orig_poll(self, client, jid, NO_PROVIDER_DEADLINE_SECONDS, poll_interval),
                timeout=max_wait,
            )
        except asyncio.TimeoutError:
            # On 3.11+ asyncio.TimeoutError *is* TimeoutError, which aiohttp raises on a
            # read timeout inside the poll. Only our own bound can have elapsed by now;
            # anything earlier is a transport timeout and must not be reported as the
            # bound, or the tool that exists to separate "queued" from "hung" gives a
            # false diagnosis and loses the job id.
            if time.monotonic() - started < max_wait * ELAPSED_TOLERANCE:
                raise
            print(
                f"attach: stopped polling job {jid} after {max_wait}s "
                f"(--max-wait-seconds / OPENSCIENTIST_ATTACH_MAX_WAIT). The job was NOT "
                f"cancelled and may still be running; re-attach with:\n"
                f"  uv run python scripts/openscientist_attach_job.py {jid} <same args>",
                file=sys.stderr,
            )
            raise SystemExit(4) from None

    return _poll


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__, file=sys.stderr)
        return 2

    problem = _check_patch_points()
    if problem:
        print(f"attach: {problem}", file=sys.stderr)
        return 3

    job_id = sys.argv.pop(1)
    if job_id != "submit" and not any(c.isdigit() for c in job_id):
        print(
            f"attach: first argument must be a job id or the literal 'submit', got {job_id!r}. "
            "A missing job id silently turns the next argument into one.",
            file=sys.stderr,
        )
        return 2

    max_wait, rest = _max_wait_from(sys.argv[1:])
    sys.argv[1:] = rest

    if job_id != "submit":
        _describe_job(job_id)

    orig_poll = osp.OpenScientistProvider._poll_until_done

    async def _submit(self, client, query, max_iterations, *args, **kwargs):
        return job_id

    async def _no_cancel(self, client, jid):
        return None

    if job_id != "submit":
        osp.OpenScientistProvider._submit_job = _submit
    osp.OpenScientistProvider._poll_until_done = _bounded_poll(orig_poll, max_wait)
    osp.OpenScientistProvider._cancel_job = _no_cancel

    from deep_research_client.cli import main as cli_main

    sys.argv[0] = "deep-research-client"
    rc = cli_main()
    return 0 if rc is None else int(rc)


if __name__ == "__main__":
    sys.exit(main())
