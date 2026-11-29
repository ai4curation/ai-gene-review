#!/usr/bin/env bash
# Wrapper for linkml-reference-validator, run through the project entry point
# ai_gene_review.validation.reference_cli.
#
# Data files are validated as they are; nothing is rewritten. A supported_by
# quote flagged full_text_unavailable: true is still checked: reference_cli
# grades it against the cache (ai_gene_review.validation.full_text_flag), so a
# miss on an abstract-only record is a warning, a verified quote whose record
# holds full text warns that the flag is stale, and a quote missing from a
# record that holds full text is an error (issue #3125). The quote used to be
# deleted from a temporary copy before validation, so it was never checked.
#
# Accepts one OR many data files, passed in a single `validate data F1 F2 ...`
# call. The validator builds/parses the schema once, which is dramatically
# faster than one process per file.
# Requires linkml-reference-validator >= 0.3.0 (multi-file `validate data`);
# pyproject.toml pins the version actually used.
#
# Usage: scripts/run_reference_validator.sh validate data F1 [F2 ...] --schema S --target-class C --config CFG

set -euo pipefail

run_lrv() {
    set +e
    output="$(uv run python -m ai_gene_review.validation.reference_cli "$@" 2>&1)"
    exit_code=$?
    set -e

    printf '%s\n' "$output"

    if [[ $exit_code -eq 0 ]]; then
        return 0
    fi

    # linkml-reference-validator currently exits nonzero when it emits warning
    # results. Keep warning-only results advisory so unknown/unfetchable
    # references do not block validation.
    if grep -Eq '^[[:space:]]*\[WARN(ING)?\]' <<<"$output" \
        && ! grep -Eq '^[[:space:]]*\[ERROR\]|Traceback|^Error:' <<<"$output"; then
        return 0
    fi

    return "$exit_code"
}

run_lrv "$@"
