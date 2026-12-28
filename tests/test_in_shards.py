"""scripts/in_shards.sh must check every file once and never hide a failure."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/in_shards.sh"

# Records its arguments, then exits with the status named by a file it was given.
COMMAND = f"""#!{sys.executable}
import json, os, sys
with open(os.path.join(os.environ["CALLS"], str(os.getpid())), "w") as out:
    json.dump(sys.argv[1:], out)
print("checked", len(sys.argv) - 3)
sys.exit(max([int(a.split("=")[1]) for a in sys.argv if a.startswith("exit=")], default=0))
"""


def _run(tmp_path, files, databases_open=True, cores="4"):
    """Run the script on *files*; return its result and the arguments of each run."""
    bin_dir, calls = tmp_path / "bin", tmp_path / "calls"
    bin_dir.mkdir()
    calls.mkdir()
    stubs = {
        "command": COMMAND,
        "uv": f"#!/bin/sh\nexit {0 if databases_open else 1}\n",
        "getconf": f"#!/bin/sh\necho '{cores}'\n",
    }
    for name, text in stubs.items():
        (bin_dir / name).write_text(text)
        (bin_dir / name).chmod(0o755)
    result = subprocess.run(
        [str(SCRIPT), "command", "--option", "a value", "--", *files],
        capture_output=True, text=True, timeout=60, cwd=ROOT,
        env={**os.environ, "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}", "CALLS": str(calls)},
    )
    return result, [json.loads(p.read_text()) for p in calls.iterdir()]


FILES = [f"genes/a b/{n}.yaml" for n in range(203)]


def test_every_file_is_checked_exactly_once(tmp_path):
    result, calls = _run(tmp_path, FILES)
    assert result.returncode == 0, result.stderr
    assert len(calls) == 4
    assert all(call[:2] == ["--option", "a value"] for call in calls)
    assert sorted(f for call in calls for f in call[2:]) == sorted(FILES)
    assert result.stdout.count("checked") == 4


@pytest.mark.parametrize(
    "count,databases_open,cores",
    [(3, True, "4"), (203, False, "4"), (203, True, "1"), (203, True, ""), (203, True, "undefined")],
)
def test_runs_as_one_command_when_it_cannot_or_need_not_split(tmp_path, count, databases_open, cores):
    result, calls = _run(tmp_path, FILES[:count], databases_open, cores)
    assert result.returncode == 0, result.stderr
    assert calls == [["--option", "a value", *FILES[:count]]]


@pytest.mark.parametrize(
    "statuses,expected,warned",
    [
        ([1], 1, False),
        ([97], 97, True),
        ([97, 1], 1, True),  # a skipped part must not hide errors found by another
        ([96, 1], 96, False),
        ([137, 1], 137, False),  # a killed part must not read as "issues found"
    ],
)
def test_the_worst_status_wins(tmp_path, statuses, expected, warned):
    # The first files go to different parts, so each status comes from its own run.
    files = [f"exit={s}" for s in statuses] + FILES
    result, calls = _run(tmp_path, files)
    assert len(calls) == 4
    assert result.returncode == expected
    assert ("::warning::Service unavailable" in result.stdout) is warned


def test_reference_validation_has_no_limit_that_spans_files():
    """These limits add up quotes across files, so splitting the files would weaken them."""
    config = yaml.safe_load((ROOT / "conf/reference_validator_config.yaml").read_text())
    assert not {"max_total_chars_per_reference", "max_reference_fraction"} & set(config)
