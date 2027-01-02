#!/usr/bin/env bash
# Run a per-file validator over many files, split across the machine's cores.
#
#   scripts/in_shards.sh COMMAND [ARGS...] -- FILE...
#
# Runs `COMMAND ARGS FILE...` once per core (at most four), each on its share of
# the files, prints every run's output, and fails if any run fails. A short list
# runs as one plain command. Use it only for commands that judge each file on its
# own: a check that compares files with each other would miss pairs in different
# shares. The same goes for one that rewrites a shared file from what it saw, such as
# family_residue_validator --prune-baseline.
#
# Exit status: the highest status of any run, except that 97 (scripts/term_validate.sh:
# "service down, nothing checked") yields to every other failure and never hides one.
set -uo pipefail

MAX_SHARDS=4
MIN_FILES=200   # below this, starting more processes costs more than it saves

cmd=()
while [ $# -gt 0 ] && [ "$1" != "--" ]; do cmd+=("$1"); shift; done
if [ $# -eq 0 ] || [ ${#cmd[@]} -eq 0 ]; then
    echo "usage: in_shards.sh COMMAND [ARGS...] -- FILE..." >&2
    exit 64
fi
shift

shards=$(getconf _NPROCESSORS_ONLN 2>/dev/null)
# An unreadable core count must mean one process, never zero parts and a false pass.
case "$shards" in '' | *[!0-9]*) shards=1 ;; esac
[ "$shards" -gt "$MAX_SHARDS" ] && shards=$MAX_SHARDS
if [ $# -lt "$MIN_FILES" ] || [ "$shards" -lt 2 ]; then
    exec "${cmd[@]}" "$@"
fi

# Opening an ontology database downloads it when it is not cached. Do that once
# here, so that the runs below never download the same file at the same time. If
# it cannot be opened, run unsplit and let the command report the problem.
if ! uv run python -c '
import yaml
from oaklib import get_adapter
adapters = yaml.safe_load(open("conf/oak_config.yaml"))["ontology_adapters"].values()
for adapter in sorted({a for a in adapters if a and a.startswith("sqlite:")}):
    get_adapter(adapter)
'; then
    echo "Could not open the ontology databases; running in one process." >&2
    exec "${cmd[@]}" "$@"
fi

out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
pids=()
for ((s = 0; s < shards; s++)); do
    (
        share=(); i=0
        for file in "$@"; do
            [ $((i % shards)) -eq "$s" ] && share+=("$file")
            i=$((i + 1))
        done
        exec "${cmd[@]}" "${share[@]}"
    ) > "$out/$s" 2>&1 &
    pids+=($!)
done

worst=0; skipped=0
for ((s = 0; s < shards; s++)); do
    wait "${pids[$s]}"; rc=$?
    echo "--- part $((s + 1)) of $shards (exit $rc)"
    cat "$out/$s"
    if [ "$rc" -eq 97 ]; then
        skipped=$((skipped + 1))
    elif [ "$rc" -gt "$worst" ]; then
        worst=$rc
    fi
done
if [ "$skipped" -gt 0 ]; then
    echo "::warning::Service unavailable: $skipped of $shards parts were not checked (not a data error)."
    [ "$worst" -eq 0 ] && worst=97
fi
exit "$worst"
