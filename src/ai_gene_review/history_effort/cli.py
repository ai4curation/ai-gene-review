"""``ai-gene-review history-effort``: backfill reasoning effort on history records."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Annotated, Optional

import typer
import yaml

from ai_gene_review.history_effort import backfill, session_index

history_effort_app = typer.Typer(
    help="Backfill history records' reasoning_effort from agent session logs."
)


@history_effort_app.command("index")
def index_cmd(
    tool: Annotated[str, typer.Argument(help="Log family: codex or claude-code")],
    root: Annotated[Path, typer.Argument(help="~/.codex/sessions or ~/.claude/projects")],
    host: Annotated[str, typer.Option(help="Host label stored with each session")] = "local",
    output: Annotated[Optional[Path], typer.Option("-o", "--output")] = None,
) -> None:
    """Index local session logs into compact JSONL (one line per session).

    For a remote host, stream the stdlib-only module instead:
    ``ssh HOST python3 - codex ~/.codex/sessions LABEL < session_index.py``
    (see ``just history-effort-index-remote``).
    """
    out = output.open("w", encoding="utf-8") if output else sys.stdout
    session_index.write_index(tool, root.expanduser(), host, out)
    if output:
        out.close()


@history_effort_app.command("backfill")
def backfill_cmd(
    index: Annotated[
        list[Path], typer.Option("--index", "-i", help="Session index JSONL (repeatable)")
    ],
    history_dir: Annotated[Path, typer.Option(help="History directory")] = Path("history"),
    month: Annotated[
        Optional[list[str]],
        typer.Option(help="Only records whose session timestamp starts with YYYY-MM (repeatable)"),
    ] = None,
    agent: Annotated[
        Optional[str],
        typer.Option(help="Only records whose agent maps to this log family: codex, claude-code or other"),
    ] = None,
    apply: Annotated[bool, typer.Option(help="Write reasoning_effort into the records")] = False,
    report: Annotated[
        Optional[Path], typer.Option(help="Write a YAML coverage report here")
    ] = None,
    model_report: Annotated[
        Optional[Path],
        typer.Option(help="Write records whose model field disagrees with their matched log (YAML)"),
    ] = None,
    matches_out: Annotated[
        Optional[Path], typer.Option(help="Write per-record matches as JSONL here")
    ] = None,
) -> None:
    """Match history records to sessions and set (or report) reasoning_effort.

    Records that already carry ``reasoning_effort`` are left alone. Without
    ``--apply`` nothing is written.
    """
    refs = backfill.load_refs(index)
    root = history_dir.resolve().parent
    matches: list[backfill.Match] = []
    match_fh = matches_out.open("w", encoding="utf-8") if matches_out else None
    for f, record, match in backfill.match_records(history_dir.resolve(), refs, root):
        if match is None:
            continue
        if month and not any(record["session"]["timestamp"].startswith(m) for m in month):
            continue
        if agent and (backfill.record_family(record) or "other") != agent:
            continue
        matches.append(match)
        if match_fh:
            match_fh.write(
                json.dumps({**match.__dict__, "log_source": match.log_source}) + "\n"
            )
        if apply:
            backfill.apply_match(f, record, match)
    if match_fh:
        match_fh.close()
    summary = backfill.summarize(matches)
    if model_report:
        model_report.write_text(
            yaml.safe_dump(backfill.model_disagreements(matches), sort_keys=False),
            encoding="utf-8",
        )
    summary["months"] = month or "all"
    summary["agent"] = agent or "all"
    summary["applied"] = apply
    text = yaml.safe_dump(summary, sort_keys=False)
    if report:
        report.write_text(text, encoding="utf-8")
    typer.echo(text)
