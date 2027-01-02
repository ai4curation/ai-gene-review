#!/usr/bin/env bash
# Wrapper for linkml-reference-validator, run through the project entry point
# ai_gene_review.validation.reference_cli.
#
# Data files are validated as they are; nothing is rewritten. Any quote or title that does
# not match its cached source, or whose source cannot be fetched, is an error.
#
# Accepts one OR many data files, passed in a single `validate data F1 F2 ...`
# call. The validator builds/parses the schema once, which is dramatically
# faster than one process per file.
# Requires linkml-reference-validator >= 0.3.0 (multi-file `validate data`);
# pyproject.toml pins the version actually used.
#
# Usage: scripts/run_reference_validator.sh validate data F1 [F2 ...] --schema S --target-class C --config CFG

set -euo pipefail

exec uv run python -m ai_gene_review.validation.reference_cli "$@"
