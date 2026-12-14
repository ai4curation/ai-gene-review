"""Tests for the reasoning-effort backfill (``ai-gene-review history-effort``).

Synthetic Codex rollouts and Claude Code transcripts stand in for real logs;
each test builds the logs, indexes them with the real indexer, and runs the
real matcher and CLI over real history record files.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from ai_gene_review.cli import app
from ai_gene_review.history_effort import backfill, session_index

RECORD_TEMPLATE = """history_version: 1
target:
  kind: module
  slug: {slug}
  path: modules/{slug}.yaml
session:
  id: {sid}
  timestamp: '{ts}'
  actors:
  - type: ai_agent
    name: {name}
{extra}    agent_tool: {tool}
links:
  issues: []
  prs: []
  urls: []
events:
- type: EDIT
  outcome: changed
  summary: s
  details: d
"""


def write_record(root: Path, slug: str, ts: str, tool: str, model: str | None = None) -> str:
    stamp = ts.replace(":", "").replace("-", "")[:15]
    sid = f"{ts[:10]}T{stamp[9:15]}Z-{tool}-abc123"
    rel = f"history/modules/{slug}/{sid}.yaml"
    extra = f"    model: {model}\n" if model else ""
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        RECORD_TEMPLATE.format(slug=slug, sid=sid, ts=ts, name=tool, tool=tool, extra=extra),
        encoding="utf-8",
    )
    return rel


def codex_rollout(path: Path, lines: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    meta = {
        "timestamp": "2026-10-01T00:00:00.000Z",
        "type": "session_meta",
        "payload": {"id": path.stem, "cwd": "/w", "git": {"branch": "b", "commit_hash": "c"}},
    }
    with path.open("w", encoding="utf-8") as fh:
        for d in [meta, *lines]:
            fh.write(json.dumps(d, separators=(",", ":")) + "\n")


def turn(ts: str, effort: str, model: str = "gpt-6") -> dict:
    return {"timestamp": ts, "type": "turn_context", "payload": {"model": model, "effort": effort}}


def output(ts: str, text: str) -> dict:
    return {"timestamp": ts, "type": "response_item", "payload": {"type": "function_call_output", "output": text}}


def claude_line(ts: str, effort: str | None, content: str, kind: str = "assistant") -> dict:
    d: dict = {
        "type": kind,
        "timestamp": ts,
        "sessionId": "cs1",
        "cwd": "/w",
        "gitBranch": "b",
        "message": {"model": "claude-opus-5-5", "content": content},
    }
    if effort:
        d["effort"] = effort
    return d


@pytest.fixture
def world(tmp_path: Path) -> dict:
    """A repo with five records and logs covering four of them."""
    repo = tmp_path / "repo"
    recs = {
        "created": write_record(repo, "a", "2026-10-01T01:00:00Z", "codex", "gpt-6"),
        "mention": write_record(repo, "b", "2026-10-01T02:00:00Z", "codex"),
        "late": write_record(repo, "c", "2026-10-01T03:00:00Z", "codex"),
        "claude": write_record(repo, "d", "2026-10-01T04:00:00Z", "claude-code"),
        "nolog": write_record(repo, "e", "2026-10-01T05:00:00Z", "claude-code"),
    }
    logs = tmp_path / "logs"
    codex_rollout(
        logs / "codex" / "rollout-1.jsonl",
        [
            turn("2026-10-01T00:59:00.000Z", "xhigh"),
            output("2026-10-01T01:00:01.000Z", f"Wrote history record: {recs['created']}"),
            turn("2026-10-01T01:59:00.000Z", "high"),
            output("2026-10-01T02:30:00.000Z", f"?? {recs['mention']}"),
            # Named a day later: too far from the record's time to be its writer.
            output("2026-10-02T03:00:00.000Z", f"cat {recs['late']}"),
        ],
    )
    transcript = logs / "claude" / "proj" / "cs1.jsonl"
    transcript.parent.mkdir(parents=True)
    with transcript.open("w", encoding="utf-8") as fh:
        call = f'"name":"Write","input":{{"file_path":"/w/{recs["claude"]}"'
        fh.write(json.dumps(claude_line("2026-10-01T04:00:01.000Z", "medium", "x")) + "\n")
        fh.write(
            json.dumps(claude_line("2026-10-01T04:00:02.000Z", "medium", "x"))[:-1]
            + f",{call}}}}}\n"
        )
        fh.write('{"type":"assistant","timestamp":"2026-10-01T04:00:03' + "\n")  # cut off mid-write
    index = tmp_path / "index.jsonl"
    with index.open("w", encoding="utf-8") as out:
        session_index.write_index("codex", logs / "codex", "t", out)
        session_index.write_index("claude-code", logs / "claude", "t", out)
    return {"repo": repo, "recs": recs, "index": index}


def test_index_records_effort_and_bad_lines(world):
    sessions = [json.loads(line) for line in world["index"].read_text().splitlines()]
    codex = next(s for s in sessions if s["tool"] == "codex")
    assert [e[2] for e in codex["efforts"]] == ["xhigh", "high"]
    assert codex["refs"][world["recs"]["created"]][0] == "create"
    claude = next(s for s in sessions if s["tool"] == "claude-code")
    assert claude["refs"][world["recs"]["claude"]] == ["create", "2026-10-01T04:00:02.000Z", "claude-opus-5-5", "medium"]
    assert claude["bad_lines"] == 1


def test_matches(world):
    refs = backfill.load_refs([world["index"]])
    got = {
        Path(f).parent.name: m
        for f, _, m in backfill.match_records(world["repo"] / "history", refs, world["repo"])
    }
    assert (got["a"].effort, got["a"].method) == ("xhigh", "created")
    assert (got["b"].effort, got["b"].method) == ("high", "active_mention")
    assert (got["c"].effort, got["c"].method) == ("unknown", "no_log")
    assert (got["d"].effort, got["d"].method) == ("medium", "created")
    assert (got["e"].effort, got["e"].method) == ("unknown", "no_log")


def test_cli_backfill_applies_and_is_idempotent(world):
    runner = CliRunner()
    args = ["history-effort", "backfill", "--index", str(world["index"]), "--history-dir", str(world["repo"] / "history")]
    dry = runner.invoke(app, args)
    assert dry.exit_code == 0, dry.output
    assert "set_from_logs: 3" in dry.output and "unknown: 2" in dry.output
    before = (world["repo"] / world["recs"]["created"]).read_text()
    applied = runner.invoke(app, [*args, "--apply"])
    assert applied.exit_code == 0, applied.output
    after = (world["repo"] / world["recs"]["created"]).read_text()
    assert after.replace("    reasoning_effort: xhigh\n", "") == before
    assert yaml.safe_load(after)["session"]["actors"][0]["reasoning_effort"] == "xhigh"
    again = runner.invoke(app, [*args, "--apply"])
    assert "records: 0" in again.output


def test_cli_backfill_month_filter(world):
    runner = CliRunner()
    result = runner.invoke(
        app,
        ["history-effort", "backfill", "--index", str(world["index"]), "--history-dir", str(world["repo"] / "history"), "--month", "2026-11"],
    )
    assert result.exit_code == 0, result.output
    assert "records: 0" in result.output


def test_conflicting_sessions_give_unknown():
    refs = [
        backfill.Ref("h:1", "codex", "h", "create", "2026-10-01T01:00:00Z", "gpt-6", "high", None, None),
        backfill.Ref("h:2", "codex", "h", "create", "2026-10-01T01:00:05Z", "gpt-6", "xhigh", None, None),
    ]
    m = backfill.decide("p", "codex", None, "2026-10-01T01:00:00Z", refs)
    assert (m.effort, m.method) == ("unknown", "conflict")


def test_model_mismatch_gives_unknown():
    refs = [backfill.Ref("h:1", "codex", "h", "create", "2026-10-01T01:00:00Z", "gpt-rosalind-5.5", "xhigh", None, None)]
    m = backfill.decide("p", "codex", "gpt-5", "2026-10-01T01:00:00Z", refs)
    assert (m.effort, m.method) == ("unknown", "model_mismatch")


def test_log_without_effort_gives_unknown():
    refs = [backfill.Ref("h:1", "claude-code", "h", "create", "2026-10-01T01:00:00Z", "claude-opus-4-8", None, None, None)]
    m = backfill.decide("p", "claude-code", None, "2026-10-01T01:00:00Z", refs)
    assert (m.effort, m.method) == ("unknown", "no_effort_in_log")


@pytest.mark.parametrize("agent,expected", [("codex", 3), ("claude-code", 2), ("other", 0)])
def test_cli_backfill_agent_filter(world, agent, expected):
    result = CliRunner().invoke(
        app,
        ["history-effort", "backfill", "--index", str(world["index"]), "--history-dir", str(world["repo"] / "history"), "--agent", agent],
    )
    assert result.exit_code == 0, result.output
    assert f"records: {expected}" in result.output


def test_effort_levels_match_schema_enum():
    from linkml_runtime.utils.schemaview import SchemaView  # type: ignore[import-untyped]

    schema = Path(__file__).parent.parent / "src" / "ai_gene_review" / "schema" / "history.yaml"
    enum = SchemaView(str(schema)).get_enum("HistoryReasoningEffortEnum")
    assert tuple(enum.permissible_values) == backfill.EFFORT_LEVELS


def test_report_splits_by_log_source_and_lists_model_disagreements(world, tmp_path):
    """Codex records are reported by the host whose log matched them, and a
    record whose model differs from its matched log is listed, not changed."""
    rec = world["repo"] / world["recs"]["created"]
    rec.write_text(rec.read_text().replace("model: gpt-6", "model: gpt-rosalind-5.5"))
    report = tmp_path / "models.yaml"
    result = CliRunner().invoke(
        app,
        ["history-effort", "backfill", "--index", str(world["index"]), "--history-dir", str(world["repo"] / "history"), "--model-report", str(report)],
    )
    assert result.exit_code == 0, result.output
    summary = yaml.safe_load(result.output)
    assert summary["by_log_source"]["codex/t"] == {"high": 1, "unknown": 1}
    assert summary["by_log_source"]["codex/unmatched"] == {"unknown": 1}
    listed = yaml.safe_load(report.read_text())
    assert [(d["record_model"], d["log_models"], d["effort"]) for d in listed] == [
        ("gpt-rosalind-5.5", ["gpt-6"], "unknown")
    ]


def test_apply_targets_the_ai_agent_actor_not_the_first(tmp_path):
    """With [human, ai_agent] the effort must land on the agent, and the guard
    compares against the whole expected record."""
    rec = tmp_path / "r.yaml"
    rec.write_text(
        RECORD_TEMPLATE.format(
            slug="m", sid="s", ts="2026-10-01T00:00:00Z", name="codex", tool="codex", extra=""
        ).replace("  actors:\n", "  actors:\n  - type: human\n    name: cjm\n"),
        encoding="utf-8",
    )
    record = yaml.safe_load(rec.read_text())
    backfill.apply_match(rec, record, backfill.Match("r", "xhigh", "created"))
    human, agent = yaml.safe_load(rec.read_text())["session"]["actors"]
    assert "reasoning_effort" not in human
    assert agent["reasoning_effort"] == "xhigh"


def test_revisit_unknown_upgrades_only_with_new_evidence(world):
    runner = CliRunner()
    base = ["history-effort", "backfill", "--history-dir", str(world["repo"] / "history")]
    empty = world["index"].parent / "empty.jsonl"
    empty.write_text("", encoding="utf-8")
    # First pass without logs: every record gets unknown.
    assert runner.invoke(app, [*base, "--index", str(empty), "--apply"]).exit_code == 0
    created = world["repo"] / world["recs"]["created"]
    assert yaml.safe_load(created.read_text())["session"]["actors"][0]["reasoning_effort"] == "unknown"
    # Without --revisit-unknown the records are settled.
    assert "records: 0" in runner.invoke(app, [*base, "--index", str(world["index"])]).output
    # With it, the logs upgrade what they cover and leave the rest unchanged.
    result = runner.invoke(app, [*base, "--index", str(world["index"]), "--revisit-unknown", "--apply"])
    assert result.exit_code == 0, result.output
    assert "applied: 3" in result.output
    assert yaml.safe_load(created.read_text())["session"]["actors"][0]["reasoning_effort"] == "xhigh"
    assert created.read_text().count("reasoning_effort") == 1


def test_claude_sidechain_effort_does_not_leak_into_main_loop(tmp_path):
    """A main-loop tool result that follows a sub-agent turn takes the main
    loop's effort, not the sub-agent's."""
    transcript = tmp_path / "t.jsonl"
    main = claude_line("2026-10-01T03:59:00.000Z", "xhigh", "x")
    side = claude_line("2026-10-01T04:00:00.000Z", "low", "x")
    side["isSidechain"] = True
    result = claude_line("2026-10-01T04:00:01.000Z", None, "Wrote history record: history/other/x/a.yaml", kind="user")
    transcript.write_text("\n".join(json.dumps(d) for d in (main, side, result)) + "\n", encoding="utf-8")
    refs = session_index.index_claude_transcript(transcript)["refs"]
    assert refs["history/other/x/a.yaml"] == ["create", "2026-10-01T04:00:01.000Z", "claude-opus-5-5", "xhigh"]


def test_correct_models_sets_log_model_and_effort(world):
    """--correct-models takes both effort and model from a single matched log."""
    rec = world["repo"] / world["recs"]["created"]
    rec.write_text(rec.read_text().replace("model: gpt-6", "model: GPT-5"))
    base = ["history-effort", "backfill", "--index", str(world["index"]), "--history-dir", str(world["repo"] / "history")]
    plain = CliRunner().invoke(app, base)
    assert "models_corrected: 0" in plain.output
    result = CliRunner().invoke(app, [*base, "--correct-models", "--apply"])
    assert result.exit_code == 0, result.output
    assert "models_corrected: 1" in result.output
    actor = yaml.safe_load(rec.read_text())["session"]["actors"][0]
    assert (actor["model"], actor["reasoning_effort"]) == ("gpt-6", "xhigh")
    assert rec.read_text().count("model:") == 1


def test_correct_models_leaves_multi_host_matches_unknown():
    refs = [
        backfill.Ref("a:1", "codex", "a", "create", "2026-10-01T01:00:00Z", "gpt-6-astra", "high", None, None),
        backfill.Ref("b:2", "codex", "b", "create", "2026-10-01T01:00:05Z", "gpt-rosalind-5.5", "high", None, None),
    ]
    m = backfill.decide("p", "codex", "gpt-6", "2026-10-01T01:00:00Z", refs, correct_models=True)
    assert (m.effort, m.method, m.corrected_model) == ("unknown", "model_mismatch", None)


def test_correct_models_skips_active_mention():
    """A differing model on a mention-only match means the session may be a
    reader: the model is not rewritten and the effort falls back to unknown."""
    r = backfill.Ref("h:1", "codex", "h", "mention", "2026-10-01T01:10:00Z", "gpt-rosalind-5.5", "xhigh", None, None)
    m = backfill.decide("p", "codex", "gpt-5", "2026-10-01T01:00:00Z", [r], correct_models=True)
    assert (m.effort, m.method, m.corrected_model) == ("unknown", "model_mismatch", None)


def test_correct_models_reexamines_records_with_effort_set(world):
    """A record whose effort was set on an earlier run without the flag can
    still get its model corrected, and its effort is left alone."""
    rec = world["repo"] / world["recs"]["created"]
    rec.write_text(rec.read_text().replace("model: gpt-6", "model: gpt"))
    base = ["history-effort", "backfill", "--index", str(world["index"]), "--history-dir", str(world["repo"] / "history")]
    assert CliRunner().invoke(app, [*base, "--apply"]).exit_code == 0
    actor = yaml.safe_load(rec.read_text())["session"]["actors"][0]
    assert (actor["model"], actor["reasoning_effort"]) == ("gpt", "unknown")  # gpt vs gpt-6 is a mismatch
    # Force a set effort with a variant model, as a run without the flag would leave it.
    rec.write_text(rec.read_text().replace("model: gpt\n", "model: gpt-6-mini\n").replace("reasoning_effort: unknown", "reasoning_effort: xhigh"))
    result = CliRunner().invoke(app, [*base, "--correct-models", "--apply"])
    assert result.exit_code == 0, result.output
    actor = yaml.safe_load(rec.read_text())["session"]["actors"][0]
    assert (actor["model"], actor["reasoning_effort"]) == ("gpt-6", "xhigh")
