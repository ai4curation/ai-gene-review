"""Index agent session logs for history-record provenance (stdlib only).

This module reads Codex rollout logs (``~/.codex/sessions/**/rollout-*.jsonl``)
and Claude Code transcripts (``~/.claude/projects/**/*.jsonl``) and emits one
compact JSON line per session: where it ran (cwd, git branch, commit), the
model and reasoning effort it ran with over time, and every history record
path it created or mentioned, with the effort in force at that moment.

It deliberately imports nothing outside the standard library, so it can be
streamed to a remote host and run there without installing anything::

    ssh HOST python3 - codex '~/.codex/sessions' < session_index.py > codex.jsonl

The index is the evidence the backfill (``ai-gene-review history-effort``)
matches history records against. It only reads the logs.

>>> extract_record_refs('*** Add File: /w/aigr/history/genes/human/TP53/2026-10-01T063146Z-codex-841258.yaml')
[('history/genes/human/TP53/2026-10-01T063146Z-codex-841258.yaml', True)]
>>> extract_record_refs('cat history/modules/foo/2026-10-01T063146Z-claude-code-aaaaaa.yaml')
[('history/modules/foo/2026-10-01T063146Z-claude-code-aaaaaa.yaml', False)]
>>> extract_record_refs('"name":"Write","input":{"file_path":"/w/history/other/x/a.yaml"')
[('history/other/x/a.yaml', True)]
>>> extract_record_refs('"name":"Read","input":{"file_path":"/w/history/other/x/a.yaml"')
[('history/other/x/a.yaml', False)]
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

LINE_TIMESTAMP = re.compile(r'\{"timestamp":"([^"]+)"')
RECORD_PATH = re.compile(
    r"history/(?:genes|modules|gocams|projects|schema|other)/[^\s\"'\\,;:()\[\]{}<>|*]+?\.yaml"
)
# Text that precedes a record path when the session itself wrote the file:
# the new_history.py banner, a Codex apply_patch ``Add File`` hunk header, or a
# Claude Code Write tool call (absolute or relative path). Read and Edit calls
# also carry ``file_path`` but do not create the file, so they are mentions.
CREATE_MARKER = re.compile(
    r"(?:Wrote history record: |Add File: |\"name\":\"Write\",\"input\":\{\"file_path\":\")[^\s\"\\]*?"
    r"(history/(?:genes|modules|gocams|projects|schema|other)/[^\s\"'\\,;:()\[\]{}<>|*]+?\.yaml)"
)


def extract_record_refs(text: str) -> list[tuple[str, bool]]:
    """Return ``(record_path, created)`` pairs found in one log line.

    ``created`` is true when the path follows a creation marker.

    >>> extract_record_refs('Wrote history record: history/other/x/a.yaml and history/other/x/b.yaml')
    [('history/other/x/a.yaml', True), ('history/other/x/b.yaml', False)]
    >>> extract_record_refs('nothing here')
    []
    """
    created = set(CREATE_MARKER.findall(text))
    seen: dict[str, bool] = {}
    for path in RECORD_PATH.findall(text):
        seen[path] = seen.get(path, False) or path in created
    return list(seen.items())


def parse_line(line: str, session: "SessionIndex") -> dict | None:
    """Parse one JSONL line; count and skip lines that are not JSON objects.

    Logs written by a live or crashed process can end in a blank or truncated
    line. Such lines are counted in ``bad_lines`` rather than guessed at
    (only lines the indexer needed to parse are counted).

    >>> s = SessionIndex("codex", "f")
    >>> parse_line('{"a": 1}', s), parse_line('{"a": ', s), parse_line('', s), s.bad_lines
    ({'a': 1}, None, None, 2)
    """
    try:
        value = json.loads(line)
    except json.JSONDecodeError:  # external log data: record, do not guess
        session.bad_lines += 1
        return None
    return value if isinstance(value, dict) else None


class SessionIndex:
    """Accumulates one session's metadata, effort timeline and record refs."""

    def __init__(self, tool: str, file: str) -> None:
        self.tool = tool
        self.file = file
        self.meta: dict = {}
        self.start: str | None = None
        self.end: str | None = None
        # (model, effort) per chain: Claude Code can interleave sub-agent
        # (sidechain) turns, which run at their own effort, with the main loop.
        self.state: dict[bool, tuple[str | None, str | None]] = {}
        self.efforts: list[list] = []
        self.refs: dict[str, list] = {}
        self.bad_lines = 0

    def set_effort(
        self, ts: str | None, model: str | None, effort: str | None, sidechain: bool = False
    ) -> None:
        """Record a (model, effort) state for one chain, keeping only changes.

        Effort values are normalized to lowercase.

        >>> s = SessionIndex("codex", "f")
        >>> s.set_effort("t1", "m", "high"); s.set_effort("t2", "m", "High"); s.set_effort("t3", "m", "xhigh")
        >>> s.efforts
        [['t1', 'm', 'high', False], ['t3', 'm', 'xhigh', False]]
        """
        old_model, old_effort = self.state.get(sidechain, (None, None))
        model = model or old_model
        effort = effort.strip().lower() if effort else None
        if (model, effort) != (old_model, old_effort) or sidechain not in self.state:
            self.efforts.append([ts, model, effort, sidechain])
        self.state[sidechain] = (model, effort)

    def see(self, ts: str | None) -> None:
        if ts:
            if self.start is None or ts < self.start:
                self.start = ts
            if self.end is None or ts > self.end:
                self.end = ts

    def add_refs(
        self,
        ts: str | None,
        text: str,
        sidechain: bool = False,
        written: frozenset[str] = frozenset(),
    ) -> None:
        """Note record paths in ``text``; a creation supersedes a mention.

        ``written`` holds paths the caller already knows this line wrote
        (parsed tool calls). The ref takes the effort of the line's own chain.

        >>> s = SessionIndex("codex", "f"); s.set_effort("t0", "m", "high")
        >>> s.set_effort("t0", "m", "low", sidechain=True)
        >>> s.add_refs("t1", "cat history/other/x/a.yaml"); s.add_refs("t2", "Add File: history/other/x/a.yaml")
        >>> s.add_refs("t3", "history/other/x/b.yaml", sidechain=True, written=frozenset({"history/other/x/b.yaml"}))
        >>> s.refs
        {'history/other/x/a.yaml': ['create', 't2', 'm', 'high'], 'history/other/x/b.yaml': ['create', 't3', 'm', 'low']}
        """
        if "history/" not in text:
            return
        model, effort = self.state.get(sidechain, (None, None))
        for path, created in extract_record_refs(text):
            kind = "create" if created or path in written else "mention"
            old = self.refs.get(path)
            if old is None or (kind == "create" and old[0] == "mention"):
                self.refs[path] = [kind, ts, model, effort]

    def as_dict(self) -> dict:
        return {
            "tool": self.tool,
            "file": self.file,
            **self.meta,
            "start": self.start,
            "end": self.end,
            "efforts": self.efforts,
            "refs": self.refs,
            "bad_lines": self.bad_lines,
        }


def index_codex_rollout(path: Path) -> dict:
    """Index one Codex rollout file.

    ``turn_context`` entries carry ``model`` and ``effort``; ``session_meta``
    carries cwd and git state.
    """
    s = SessionIndex("codex", str(path))
    with path.open(encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if line.startswith('{"timestamp"') and '"type":"session_meta"' in line[:200]:
                d = parse_line(line, s)
                if d is None:
                    continue
                p = d.get("payload", {})
                git = p.get("git") or {}
                if not s.meta:
                    s.meta = {
                        "session_id": p.get("id"),
                        "parent_id": p.get("parent_thread_id"),
                        "cwd": p.get("cwd"),
                        "branch": git.get("branch"),
                        "commit": git.get("commit_hash"),
                        "repo": git.get("repository_url"),
                        "cli_version": p.get("cli_version"),
                    }
                s.see(d.get("timestamp"))
                continue
            if '"type":"turn_context"' in line[:200]:
                d = parse_line(line, s)
                if d is None:
                    continue
                p = d.get("payload", {})
                s.see(d.get("timestamp"))
                s.set_effort(d.get("timestamp"), p.get("model"), p.get("effort"))
                continue
            if "history/" in line:
                m = LINE_TIMESTAMP.match(line)
                ts = m.group(1) if m else None
                s.see(ts)
                s.add_refs(ts, line)
    return s.as_dict()


def index_claude_transcript(path: Path) -> dict:
    """Index one Claude Code transcript.

    Assistant messages carry ``message.model`` and (in recent Claude Code
    versions) a top-level ``effort``; older transcripts have no effort.
    """
    s = SessionIndex("claude-code", str(path))
    with path.open(encoding="utf-8", errors="replace") as fh:
        for line in fh:
            is_assistant = '"assistant"' in line  # cheap prefilter; parsed below
            if not is_assistant and "history/" not in line:
                continue
            d = parse_line(line, s)
            if d is None:
                continue
            ts = d.get("timestamp")
            s.see(ts)
            if not s.meta and d.get("sessionId"):
                s.meta = {
                    "session_id": d.get("sessionId"),
                    "parent_id": None,
                    "cwd": d.get("cwd"),
                    "branch": d.get("gitBranch"),
                    "commit": None,
                    "repo": None,
                    "cli_version": d.get("version"),
                }
            sidechain = bool(d.get("isSidechain"))
            message = d.get("message") or {}
            if d.get("type") == "assistant":
                model = message.get("model")
                if model and not model.startswith("<"):
                    s.set_effort(ts, model, d.get("effort"), sidechain)
            if "history/" in line:
                s.add_refs(ts, line, sidechain, written_paths(message))
    return s.as_dict()


def written_paths(message: dict) -> frozenset[str]:
    """Record paths written by ``Write`` tool calls in a Claude message.

    >>> written_paths({"content": [{"type": "tool_use", "name": "Write",
    ...     "input": {"content": "x", "file_path": "/w/history/other/x/a.yaml"}}]})
    frozenset({'history/other/x/a.yaml'})
    >>> written_paths({"content": "text"})
    frozenset()
    """
    content = message.get("content")
    if not isinstance(content, list):
        return frozenset()
    found = set()
    for item in content:
        if isinstance(item, dict) and item.get("type") == "tool_use" and item.get("name") == "Write":
            found.update(RECORD_PATH.findall(str((item.get("input") or {}).get("file_path", ""))))
    return frozenset(found)


def iter_session_files(tool: str, root: Path):
    pattern = "rollout-*.jsonl" if tool == "codex" else "*.jsonl"
    yield from sorted(root.rglob(pattern))


def write_index(tool: str, root: Path, host: str, out) -> None:
    """Write one JSON line per session file under ``root`` to ``out``."""
    if tool not in ("codex", "claude-code"):
        raise ValueError(f"unknown log family {tool!r}; expected codex or claude-code")
    indexer = index_codex_rollout if tool == "codex" else index_claude_transcript
    for path in iter_session_files(tool, root):
        record = indexer(path)
        record["host"] = host
        out.write(json.dumps(record, separators=(",", ":")) + "\n")


def main(argv: list[str]) -> int:
    """``python3 session_index.py {codex|claude-code} ROOT [HOST_LABEL]``."""
    host = argv[2] if len(argv) > 2 else os.uname().nodename
    write_index(argv[0], Path(os.path.expanduser(argv[1])), host, sys.stdout)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
