"""The one severity policy for linkml-term-validator findings.

linkml-term-validator (LTV) exits ``1`` for a run whose only findings are
warnings and for a run with real errors alike, so its exit status cannot say
whether a check should block. Its findings do carry a severity: ``validate-data``
prints one line per finding from the finding's own ``Severity``, as
``❌ ERROR: <message>`` or ``⚠️  WARN: <message>``. This module reads those lines
and applies the project's policy to them. Every caller that gates on term
validation -- ``ai-gene-review validate --terms`` (``just validate``,
``just validate-changed``), ``just validate-all``, ``just validate-prediction-terms``
and ``just validate-families`` -- judges LTV's output here, so the same finding
gets the same verdict whichever recipe reaches it (issue #8825; before this the
family path blocked on GO label drift the gene path called advisory).

The policy, in full (``docs/term_validation_severity.md`` gives the reasons):

1. An LTV ``ERROR`` blocks: an id that does not exist, a term outside its
   dynamic enum (wrong GO branch), a cache miss on an offline run.
2. An LTV ``WARN`` that is a label mismatch blocks when the CURIE's prefix is in
   ``BLOCKING_LABEL_MISMATCH_PREFIXES`` (NCBITaxon): taxon labels have no release
   lag, so a mismatch there is a wrong label.
3. Every other ``WARN`` is advisory. For GO this is chiefly label drift: the
   label a curator copied from a current GO release differs from the
   ``sqlite:obo:go`` build LTV reads, or GOA lags GO. LTV cannot tell drift
   from a wrong label, so the finding is shown but does not block.
4. Anything this module cannot account for blocks (fail closed): a nonzero exit
   with no finding to explain it, a ``Traceback``, or a header announcing more
   findings than were recognised (LTV changed its output format).

An ontology-service outage is not a finding. ``scripts/term_validate.sh`` turns
it into exit ``97`` (skip) or ``96`` (strict: block), and ``main`` maps those
codes for the bash callers.

This module parses console text only because LTV 0.4.x offers nothing else. When
LTV reports findings as data (JSON with a severity field) and exits nonzero only
for errors, read severities from that instead and delete the line parsing here.

Usage from bash, with the output and exit status of ``scripts/term_validate.sh``::

    printf '%s\\n' "$out" | uv run python -m ai_gene_review.validation.term_severity \\
        --returncode "$rc" --what "family term validation"
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

#: Label-mismatch prefixes that block. GO is deliberately absent: GO labels lag
#: between the ontology build LTV reads, current GO releases, and GOA.
BLOCKING_LABEL_MISMATCH_PREFIXES: frozenset[str] = frozenset({"NCBITaxon"})

#: Exit codes ``scripts/term_validate.sh`` uses for an ontology-service outage.
EXIT_OUTAGE_STRICT = 96
EXIT_OUTAGE_SKIP = 97

FINDING_LINE = re.compile(
    r"^\s*(?:❌\s+(?P<error>ERROR)|⚠️\s+(?P<warn>WARN)): (?P<message>.+)$"
)
LABEL_MISMATCH = re.compile(
    r"Label mismatch for '?(?P<curie>(?P<prefix>[A-Za-z][\w.-]*):[^'\s]+)'?"
)
# "❌ name.yaml - 2 issue(s):" or "✅ name.yaml" (multi-file runs).
FILE_HEADER = re.compile(
    r"^(?:❌|✅) (?P<name>\S+\.ya?ml)(?: - (?P<issues>\d+) issue\(s\):)?\s*$"
)
# "❌ Validation failed with 2 issue(s):" (single-file runs).
SINGLE_FILE_FAILED = re.compile(
    r"^❌ Validation failed with (?P<issues>\d+) issue\(s\):"
)
TRACEBACK = re.compile(r"^Traceback \(most recent call last\):", re.MULTILINE)

Rule = Literal["ltv_error", "blocking_label_prefix", "advisory_warning"]


@dataclass(frozen=True)
class TermFinding:
    """One LTV finding and the policy's verdict on it."""

    severity: str
    """The severity LTV reported: ``ERROR`` or ``WARN``."""
    message: str
    blocking: bool
    rule: Rule
    """The policy rule that decided ``blocking``."""
    file: str | None = None
    """The file name LTV printed above the finding, when it named one."""

    def describe(self) -> str:
        """Return the finding as one line, prefixed by its file when known.

        >>> classify_finding("WARN", "x", file="a.yaml").describe()
        'a.yaml: WARN: x'

        A warning the policy promotes says why it blocks:

        >>> classify_finding("WARN", "Label mismatch for 'NCBITaxon:9606': expected 'a', got 'b'").describe()
        "WARN, blocking for NCBITaxon labels: Label mismatch for 'NCBITaxon:9606': expected 'a', got 'b'"
        """
        where = f"{self.file}: " if self.file else ""
        severity = self.severity
        if self.rule == "blocking_label_prefix":
            match = LABEL_MISMATCH.search(self.message)
            prefix = match.group("prefix") if match else "this prefix"
            severity += f", blocking for {prefix} labels"
        return f"{where}{severity}: {self.message}"


def label_mismatch_blocks(message: str) -> bool:
    """True when ``message`` is a label mismatch on a blocking prefix.

    >>> label_mismatch_blocks("Label mismatch for 'NCBITaxon:3055': expected 'a', got 'b'")
    True
    >>> label_mismatch_blocks("Label mismatch for 'GO:0042162': expected 'a', got 'b'")
    False
    >>> label_mismatch_blocks("Term 'NCBITaxon:1' not found in offline cache")
    False
    """
    match = LABEL_MISMATCH.search(message)
    return (
        match is not None and match.group("prefix") in BLOCKING_LABEL_MISMATCH_PREFIXES
    )


def classify_finding(
    severity: str, message: str, file: str | None = None
) -> TermFinding:
    """Apply the policy to one finding.

    >>> classify_finding("ERROR", "Value GO:1 not in dynamic enum E").rule
    'ltv_error'
    >>> classify_finding("WARN", "Label mismatch for 'GO:1': expected 'a', got 'b'").blocking
    False
    >>> classify_finding("WARN", "Label mismatch for 'NCBITaxon:1': expected 'a', got 'b'").rule
    'blocking_label_prefix'
    """
    if severity == "ERROR":
        return TermFinding(severity, message, True, "ltv_error", file)
    if label_mismatch_blocks(message):
        return TermFinding(severity, message, True, "blocking_label_prefix", file)
    return TermFinding(severity, message, False, "advisory_warning", file)


@dataclass(frozen=True)
class TermVerdict:
    """The policy's verdict on one LTV run."""

    findings: tuple[TermFinding, ...]
    unexplained: str | None
    """Why the run blocks when no finding explains it, else None."""

    @property
    def blocking(self) -> list[TermFinding]:
        """The findings that block."""
        return [f for f in self.findings if f.blocking]

    @property
    def advisory(self) -> list[TermFinding]:
        """The findings shown but not blocking."""
        return [f for f in self.findings if not f.blocking]

    @property
    def blocks(self) -> bool:
        """True when the run must fail the check."""
        return bool(self.blocking) or self.unexplained is not None


def judge(output: str, returncode: int) -> TermVerdict:
    """Judge one ``linkml-term-validator validate-data`` run.

    ``output`` is its stdout and stderr; ``returncode`` its exit status (or
    that of a wrapper that passes LTV's status through).

    A warning-only run exits 1 and passes:

    >>> v = judge("❌ Validation failed with 1 issue(s):\\n"
    ...           "  ⚠️  WARN: Label mismatch for 'GO:1': expected 'a', got 'b'", 1)
    >>> v.blocks, len(v.advisory)
    (False, 1)

    An exit LTV's findings do not explain blocks:

    >>> judge("", 1).unexplained
    'validator exited 1 without a finding to explain it'
    """
    findings: list[TermFinding] = []
    announced = 0
    current: str | None = None
    for line in output.splitlines():
        if header := FILE_HEADER.match(line):
            current = header.group("name")
            announced += int(header.group("issues") or 0)
            continue
        if single := SINGLE_FILE_FAILED.match(line):
            announced += int(single.group("issues"))
            continue
        if finding := FINDING_LINE.match(line):
            severity = finding.group("error") or finding.group("warn")
            findings.append(
                classify_finding(severity, finding.group("message").strip(), current)
            )

    unexplained = None
    if TRACEBACK.search(output):
        unexplained = "validator crashed (Traceback in output)"
    elif announced > len(findings):
        unexplained = (
            f"validator announced {announced} finding(s) but only "
            f"{len(findings)} were recognised; has LTV's output format changed?"
        )
    elif returncode != 0 and not findings:
        unexplained = f"validator exited {returncode} without a finding to explain it"
    return TermVerdict(tuple(findings), unexplained)


def summary(verdict: TermVerdict, limit: int = 20) -> list[str]:
    """Return the lines that explain a verdict, blocking findings first.

    >>> summary(judge("  ⚠️  WARN: Label mismatch for 'GO:1': expected 'a', got 'b'", 1))
    ['1 advisory finding(s), not blocking (see docs/term_validation_severity.md)']
    """
    lines: list[str] = []
    if verdict.unexplained:
        lines.append(verdict.unexplained)
    blocking = verdict.blocking
    if blocking:
        lines.append(f"{len(blocking)} blocking finding(s):")
        lines.extend(f"  {f.describe()}" for f in blocking[:limit])
        if len(blocking) > limit:
            lines.append(f"  ... and {len(blocking) - limit} more (see above)")
    if verdict.advisory:
        lines.append(
            f"{len(verdict.advisory)} advisory finding(s), not blocking "
            "(see docs/term_validation_severity.md)"
        )
    return lines


def main(argv: list[str] | None = None) -> int:
    """Judge saved LTV output for a bash caller; exit 0 to pass, 1 to block."""
    parser = argparse.ArgumentParser(
        description=(
            "Apply the project's term-validation severity policy to the output "
            "of scripts/term_validate.sh validate-data."
        )
    )
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        help="File holding the validator's stdout+stderr (default: read stdin)",
    )
    parser.add_argument(
        "--returncode",
        type=int,
        required=True,
        help="Exit status of scripts/term_validate.sh",
    )
    parser.add_argument(
        "--what",
        default="term validation",
        help="What was validated, for messages (e.g. 'family term validation')",
    )
    args = parser.parse_args(argv)
    text = args.output.read_text(encoding="utf-8") if args.output else sys.stdin.read()

    if args.returncode == EXIT_OUTAGE_SKIP:
        print(
            f"::warning::Ontology service unavailable; {args.what} skipped (not a data error)."
        )
        return 0
    if args.returncode == EXIT_OUTAGE_STRICT:
        print(
            f"✗ Ontology service unavailable during strict {args.what} (full pass blocks)"
        )
        return 1

    verdict = judge(text, args.returncode)
    lines = summary(verdict)
    if verdict.blocks:
        print(f"✗ {args.what.capitalize()} found blocking problems:")
        for line in lines:
            print(f"  {line}")
        return 1
    print(f"✓ {args.what.capitalize()}: nothing blocking")
    for line in lines:
        print(f"  {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
