"""The one severity policy for linkml-term-validator findings.

linkml-term-validator (LTV) 0.4.5 exits ``1`` for a run whose only findings are
warnings and for a run with real errors alike, so its exit status cannot say
whether a check should block. Its findings do carry a severity: ``validate-data``
prints one line per finding from the finding's own ``Severity``, as
``❌ ERROR: <message>`` or ``⚠️  WARN: <message>``. This module reads those lines
and applies the project's policy to them. Every caller that gates on term
validation -- ``ai-gene-review validate --terms`` (``just validate``,
``just validate-changed``), ``just validate-all``, ``just validate-prediction-terms``,
``just validate-families`` and the valid half of ``just test-examples`` -- judges
LTV's output here, so the same finding gets the same verdict whichever recipe
reaches it (#8825).

The policy is declared in ``conf/oak_config.yaml``, not here; this module only
applies it (``docs/term_validation_severity.md`` gives the reasons):

1. Every finding blocks at its severity: LTV's own, or the one the config's
   ``severity_overrides`` declares for that check (LTV's keys, e.g.
   ``binding_label_mismatch: ERROR``). An ``ERROR`` blocks; a ``WARN`` or ``INFO``
   does not.
2. The one exception: a label mismatch on a prefix listed in
   ``label_lag_prefixes`` (GO) only warns when the label the data uses is known to
   be current -- a reviewed ``term_label_aliases`` entry, or the label GOA carries
   for the term in one of the corpus's ``genes/**/*-goa.tsv`` files. That is
   release lag between GO, GOA and the committed label cache LTV compares
   against, not a wrong label. Any other label mismatch blocks.
3. Anything this module cannot account for blocks (fail closed): an exit status
   other than 0 or 1 (after the outage codes below), a nonzero exit with no
   finding to explain it, a ``Traceback``, or a header announcing more findings
   than were recognised (LTV changed its output format).

An ontology-service outage is not a finding. ``scripts/term_validate.sh`` turns
it into exit ``97`` (skipped) or ``96`` (strict: blocks), and ``judge`` maps those
codes for every caller.

This module parses console text because LTV 0.4.5 offers nothing else.
``validate-data --report-file`` (linkml/linkml-term-validator#87) writes the
findings as JSON with their severity and check name, and LTV applies
``severity_overrides`` itself; once a release carries it (requested in #91), read
the report and delete the line parsing. The lag rule stays here until LTV can
tell a stale label from a wrong one (linkml/linkml-term-validator#90).

Usage from bash, with the output and exit status of ``scripts/term_validate.sh``::

    printf '%s\\n' "$out" | uv run python -m ai_gene_review.validation.term_severity \\
        --returncode "$rc" --what "family term validation"
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path
from types import MappingProxyType
from typing import Literal, Mapping, Optional

import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_CONFIG = PROJECT_ROOT / "conf" / "oak_config.yaml"

#: Exit codes ``scripts/term_validate.sh`` uses for an ontology-service outage.
EXIT_OUTAGE_STRICT = 96
EXIT_OUTAGE_SKIP = 97

#: LTV's check names (``ErrorMode`` on LTV main). A ``severity_overrides`` key
#: outside this set is a typo and fails fast.
KNOWN_CHECKS = frozenset(
    {
        "binding_validation",
        "binding_label_invalid",
        "binding_label_mismatch",
        "binding_not4curation",
        "term_not_found",
        "dynamic_enum_validation",
        "dynamic_enum_not4curation",
        "permissible_value_meaning",
        "permissible_value_obsolete",
        "permissible_value_not4curation",
        "permissible_value_label_mismatch",
    }
)
SEVERITIES = ("ERROR", "WARN", "INFO")
LABEL_MISMATCH_CHECK = "binding_label_mismatch"
#: The checks ``infer_check`` can name from LTV 0.4.5's console text. Declaring
#: any other check would validate and then silently do nothing, so it fails
#: fast until LTV reports findings as data (linkml/linkml-term-validator#87).
INFERABLE_CHECKS = frozenset({LABEL_MISMATCH_CHECK, "binding_label_invalid"})

FINDING_LINE = re.compile(
    r"^\s*(?:❌\s+(?P<error>ERROR)|⚠️\s+(?P<warn>WARN)): (?P<message>.+)$"
)
# LTV quotes the CURIE, which may have more than one colon (a PANTHER
# subfamily, PANTHER:PTHR12604:SF3); older output left it bare.
LABEL_MISMATCH = re.compile(
    r"^Label mismatch for (?:'(?P<quoted>[^']+)'|(?P<bare>[^'\s]+))"
    r"(?:: expected '(?P<expected>.*)', got '(?P<found>.*)')?$"
)
LABEL_INVALID = re.compile(r"^Label field '[^']*' for '[^']+' must be ")
# "❌ name.yaml - 2 issue(s):" or "✅ name.yaml" (multi-file runs).
FILE_HEADER = re.compile(
    r"^(?:❌|✅) (?P<name>\S+\.ya?ml)(?: - (?P<issues>\d+) issue\(s\):)?\s*$"
)
# "❌ Validation failed with 2 issue(s):" (single-file runs).
SINGLE_FILE_FAILED = re.compile(
    r"^❌ Validation failed with (?P<issues>\d+) issue\(s\):"
)
TRACEBACK = re.compile(r"^Traceback \(most recent call last\):", re.MULTILINE)

Rule = Literal["ltv_severity", "declared_severity", "label_lag"]
Outage = Literal["skipped", "strict"]


def normalize_label(label: str) -> str:
    """Normalise a label the way LTV does before comparing labels.

    A copy of ``linkml_term_validator.utils.oak_utils.normalize_string``, which
    takes seconds to import; ``tests/test_term_severity.py`` pins the two together.

    >>> normalize_label("Telomeric Repeat DNA-binding")
    'telomeric repeat dna binding'
    """
    normalized = re.sub(r"[^\w\s]", " ", label.lower())
    return re.sub(r"\s+", " ", normalized).strip()


def is_obsolete_label(label: str) -> bool:
    """True when a GO label marks a retired term.

    >>> is_obsolete_label("obsolete thioredoxin peroxidase activity")
    True
    """
    return label.lower().startswith("obsolete ")


def goa_labels(root: Path) -> Mapping[str, Mapping[str, str]]:
    """Map each GO id to the label its newest GOA fetch carries in ``root``'s corpus.

    Returns ``{curie: {normalised label: GOA file carrying it}}`` over every
    ``genes/**/*-goa.tsv`` under ``root``. Each file is a separate GOA fetch, made
    at a different time, so after GO renames a term the corpus holds both names:
    older fetches keep the retired one. Only the label carried by the most
    recently fetched files for that id is kept, so a rename is excused forwards
    and never backwards. A file's fetch is dated by its newest row: GOA re-dates
    its electronic rows every release. Files dated the same keep all their
    labels. A file with no recent rows looks older than it is, which can only
    drop a current label (the mismatch then blocks, and a reviewed
    ``term_label_aliases`` entry excuses it), never excuse a stale one. A label
    GOA marks ``obsolete`` is left out. Memoised per resolved root, so a batch
    run reads the corpus once.
    """
    return _goa_labels(root.resolve())


@lru_cache(maxsize=4)
def _goa_labels(root: Path) -> Mapping[str, Mapping[str, str]]:
    newest: dict[str, str] = {}  # curie -> fetch date of the labels kept
    found: dict[str, dict[str, str]] = {}
    for goa in sorted((root / "genes").rglob("*-goa.tsv")):
        source = goa.relative_to(root).as_posix()
        fetched = ""
        labels: dict[str, set[str]] = {}
        with goa.open(newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle, delimiter="\t"):
                fetched = max(fetched, (row.get("DATE") or "").strip())
                curie = (row.get("GO TERM") or "").strip()
                label = (row.get("GO NAME") or "").strip()
                if curie and label and not is_obsolete_label(label):
                    labels.setdefault(curie, set()).add(normalize_label(label))
        for curie, names in labels.items():
            if curie not in newest or fetched > newest[curie]:
                newest[curie] = fetched
                found[curie] = {}
            if fetched == newest[curie]:
                for name in names:
                    found[curie].setdefault(name, source)
    return MappingProxyType(
        {curie: MappingProxyType(labels) for curie, labels in found.items()}
    )


@dataclass(frozen=True)
class TermSeverityPolicy:
    """The term-validation severity policy declared in ``conf/oak_config.yaml``."""

    severity_overrides: Mapping[str, str]
    """Declared severity per LTV check name (``severity_overrides``)."""
    label_lag_prefixes: frozenset[str]
    """Prefixes on which a known-current label only warns (``label_lag_prefixes``)."""
    label_aliases: Mapping[str, frozenset[str]]
    """Reviewed current labels per CURIE, normalised (``term_label_aliases``)."""
    goa_root: Optional[Path] = field(default=None)
    """Repository whose ``genes/**/*-goa.tsv`` files say which labels GOA carries."""
    config_name: str = "conf/oak_config.yaml"
    """The file the policy was read from, as messages name it."""

    @classmethod
    def from_config(
        cls, path: Path = DEFAULT_CONFIG, goa_root: Optional[Path] = PROJECT_ROOT
    ) -> "TermSeverityPolicy":
        """Read and check the declaration; a malformed one raises ``ValueError``.

        >>> policy = TermSeverityPolicy.from_config()
        >>> policy.severity_overrides["binding_label_mismatch"], sorted(policy.label_lag_prefixes)
        ('ERROR', ['GO'])
        """
        from ai_gene_review.validation.module_validator import load_term_label_aliases

        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        overrides = data.get("severity_overrides") or {}
        if not isinstance(overrides, dict):
            raise ValueError(
                f"{path}: severity_overrides must be a mapping of check name to severity"
            )
        for check, severity in overrides.items():
            if check not in KNOWN_CHECKS:
                raise ValueError(
                    f"{path}: severity_overrides names an unknown check {check!r}"
                )
            if check not in INFERABLE_CHECKS:
                raise ValueError(
                    f"{path}: severity_overrides declares {check}, which LTV 0.4.5's "
                    "console output never names, so the declaration would do nothing; "
                    f"only {', '.join(sorted(INFERABLE_CHECKS))} can be declared until "
                    "LTV reports findings as data"
                )
            if severity not in SEVERITIES:
                raise ValueError(
                    f"{path}: severity_overrides gives {check} severity {severity!r}; "
                    f"use one of {', '.join(SEVERITIES)}"
                )
        prefixes = data.get("label_lag_prefixes") or []
        if not isinstance(prefixes, list) or not all(
            isinstance(p, str) for p in prefixes
        ):
            raise ValueError(
                f"{path}: label_lag_prefixes must be a list of CURIE prefixes"
            )
        if prefixes and overrides.get(LABEL_MISMATCH_CHECK) != "ERROR":
            raise ValueError(
                f"{path}: label_lag_prefixes excuses label mismatches, which only "
                f"means something when severity_overrides makes {LABEL_MISMATCH_CHECK} an ERROR"
            )
        aliases = load_term_label_aliases(path)
        return cls(
            severity_overrides=MappingProxyType(dict(overrides)),
            label_lag_prefixes=frozenset(prefixes),
            label_aliases=MappingProxyType(
                {
                    curie: frozenset(normalize_label(label) for label in labels)
                    for curie, labels in aliases.items()
                }
            ),
            goa_root=goa_root,
            config_name=_display_path(path),
        )

    def current_label_source(self, curie: str, label: str) -> Optional[str]:
        """Say where ``label`` is known to be current for ``curie``, or None.

        Current means a reviewed alias, or the label the newest GOA fetch for
        ``curie`` carries (``goa_labels``). The aliases are checked first; the
        GOA corpus is read only when they do not settle it.
        """
        wanted = normalize_label(label)
        if wanted in self.label_aliases.get(curie, frozenset()):
            return f"term_label_aliases in {self.config_name}"
        if self.goa_root is None:
            return None
        return goa_labels(self.goa_root).get(curie, {}).get(wanted)


def _display_path(path: Path) -> str:
    """Name a config file relative to the repository when it is inside it.

    >>> _display_path(DEFAULT_CONFIG)
    'conf/oak_config.yaml'
    """
    resolved = path.resolve()
    if resolved.is_relative_to(PROJECT_ROOT):
        return resolved.relative_to(PROJECT_ROOT).as_posix()
    return str(path)


@lru_cache(maxsize=1)
def default_policy() -> TermSeverityPolicy:
    """The policy declared in the repository's ``conf/oak_config.yaml``."""
    return TermSeverityPolicy.from_config()


def infer_check(message: str) -> tuple[Optional[str], Optional[re.Match[str]]]:
    """Name the LTV check behind a 0.4.5 console message, when it can be told.

    >>> infer_check("Label mismatch for 'GO:1': expected 'a', got 'b'")[0]
    'binding_label_mismatch'
    >>> infer_check("Term 'GO:1' not found in offline cache")
    (None, None)
    """
    if match := LABEL_MISMATCH.match(message):
        return LABEL_MISMATCH_CHECK, match
    if LABEL_INVALID.match(message):
        return "binding_label_invalid", None
    return None, None


def mismatch_curie(match: re.Match[str]) -> str:
    """The CURIE a ``LABEL_MISMATCH`` match names, quoted or bare.

    >>> mismatch_curie(LABEL_MISMATCH.match("Label mismatch for 'PANTHER:PTHR1:SF3': expected 'a', got 'b'"))
    'PANTHER:PTHR1:SF3'
    """
    return match.group("quoted") or match.group("bare")


def curie_prefix(match: re.Match[str]) -> str:
    """The prefix of the CURIE a ``LABEL_MISMATCH`` match names.

    >>> curie_prefix(LABEL_MISMATCH.match("Label mismatch for GO:0140597"))
    'GO'
    """
    return mismatch_curie(match).split(":", 1)[0]


@dataclass(frozen=True)
class TermFinding:
    """One LTV finding and the policy's verdict on it."""

    severity: str
    """The severity LTV reported: ``ERROR`` or ``WARN``."""
    effective: str
    """The severity the policy judged it at (declared, or LTV's own)."""
    message: str
    blocking: bool
    rule: Rule
    """The policy rule that decided ``blocking``."""
    file: Optional[str] = None
    """The file name LTV printed above the finding, when it named one."""
    current_label_source: Optional[str] = None
    """For release lag, where the label is known to be current: the reviewed
    alias list, or the newest GOA file carrying it."""

    def describe(self) -> str:
        """Return the finding as one line, prefixed by its file when known.

        >>> classify_finding("WARN", "x", file="a.yaml").describe()
        'a.yaml: WARN: x'
        """
        where = f"{self.file}: " if self.file else ""
        if self.rule == "label_lag":
            return (
                f"{where}WARN, release lag: {self.message} "
                f"(the label GOA's newest fetch or a reviewed alias carries: "
                f"{self.current_label_source}; refresh the cache row to clear this)"
            )
        text = f"{where}{self.effective}: {self.message}"
        if self.rule == "declared_severity" and self.blocking:
            text += " (declared in severity_overrides)"
        return text


def classify_finding(
    severity: str,
    message: str,
    file: Optional[str] = None,
    policy: Optional[TermSeverityPolicy] = None,
) -> TermFinding:
    """Apply the policy to one finding.

    >>> classify_finding("ERROR", "Value GO:1 not in dynamic enum E").rule
    'ltv_severity'
    >>> classify_finding("WARN", "Label mismatch for 'NCBITaxon:1': expected 'a', got 'b'").blocking
    True
    """
    policy = policy or default_policy()
    check, match = infer_check(message)
    declared = policy.severity_overrides.get(check) if check else None
    effective = declared or severity
    rule: Rule = "declared_severity" if declared else "ltv_severity"
    if (
        check == LABEL_MISMATCH_CHECK
        and effective == "ERROR"
        and match is not None
        and curie_prefix(match) in policy.label_lag_prefixes
        and match.group("found") is not None
    ):
        source = policy.current_label_source(
            mismatch_curie(match), match.group("found")
        )
        if source is not None:
            return TermFinding(
                severity, "WARN", message, False, "label_lag", file, source
            )
    return TermFinding(severity, effective, message, effective == "ERROR", rule, file)


def label_mismatch_blocks(
    message: str, policy: Optional[TermSeverityPolicy] = None
) -> bool:
    """True when a label-mismatch message blocks under the policy.

    >>> label_mismatch_blocks("Label mismatch for 'NCBITaxon:3055': expected 'a', got 'b'")
    True
    """
    return classify_finding("WARN", message, policy=policy).blocking


@dataclass(frozen=True)
class TermVerdict:
    """The policy's verdict on one LTV run."""

    findings: tuple[TermFinding, ...]
    unexplained: Optional[str]
    """Why the run blocks when no finding explains it, else None."""
    outage: Optional[Outage] = None
    """``skipped`` or ``strict`` when the ontology service was unreachable."""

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
        return (
            self.outage == "strict"
            or bool(self.blocking)
            or self.unexplained is not None
        )


def judge(
    output: str, returncode: int, policy: Optional[TermSeverityPolicy] = None
) -> TermVerdict:
    """Judge one ``scripts/term_validate.sh validate-data`` run.

    ``output`` is its stdout and stderr; ``returncode`` its exit status.

    A wrong label blocks though LTV 0.4.5 calls it a warning:

    >>> judge("❌ Validation failed with 1 issue(s):\\n"
    ...       "  ⚠️  WARN: Label mismatch for 'GO:1': expected 'a', got 'b'", 1).blocks
    True

    An exit LTV's findings do not explain blocks, and an outage is not a finding:

    >>> judge("", 1).unexplained
    'validator exited 1 without a finding to explain it'
    >>> judge("", EXIT_OUTAGE_SKIP).blocks
    False
    """
    if returncode == EXIT_OUTAGE_SKIP:
        return TermVerdict((), None, "skipped")
    if returncode == EXIT_OUTAGE_STRICT:
        return TermVerdict((), None, "strict")
    policy = policy or default_policy()
    findings: list[TermFinding] = []
    announced = 0
    current: Optional[str] = None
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
            message = finding.group("message").strip()
            findings.append(classify_finding(severity, message, current, policy))

    unexplained = None
    if TRACEBACK.search(output):
        unexplained = "validator crashed (Traceback in output)"
    elif returncode not in (0, 1):
        # LTV exits 0 or 1 when it finishes. Anything else (a usage or setup
        # error, a killed process) means it did not, and scripts/in_shards.sh
        # reports the worst part's status beside the other parts' findings, so
        # the findings present cannot vouch for the run.
        unexplained = (
            f"validator exited {returncode}, so it did not finish; "
            "the findings shown may not be all of them"
        )
    elif announced > len(findings):
        unexplained = (
            f"validator announced {announced} finding(s) but only "
            f"{len(findings)} were recognised; has LTV's output format changed?"
        )
    elif returncode != 0 and not findings:
        unexplained = f"validator exited {returncode} without a finding to explain it"
    return TermVerdict(tuple(findings), unexplained)


def outage_message(outage: Outage, what: str) -> str:
    """Say what an ontology-service outage meant for this run.

    >>> outage_message("skipped", "term validation")
    'Ontology service unavailable; term validation skipped (not a data error).'
    """
    if outage == "skipped":
        return f"Ontology service unavailable; {what} skipped (not a data error)."
    return f"Ontology service unavailable during strict {what} (full pass blocks)."


def summary(verdict: TermVerdict, limit: int = 20) -> list[str]:
    """Return the lines that explain a verdict, blocking findings first.

    >>> summary(judge("  ⚠️  WARN: some future advisory check", 1))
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
    lag = [f for f in verdict.advisory if f.rule == "label_lag"]
    other = [f for f in verdict.advisory if f.rule != "label_lag"]
    if lag:
        lines.append(
            f"{len(lag)} label mismatch(es) are release lag, not blocking: the label "
            "is current per GOA or term_label_aliases, and the committed label cache "
            "is older (just refresh-ontology-cache)"
        )
    if other:
        lines.append(
            f"{len(other)} advisory finding(s), not blocking "
            "(see docs/term_validation_severity.md)"
        )
    return lines


def main(argv: Optional[list[str]] = None) -> int:
    """Judge saved LTV output for a bash caller; exit 0 to pass, 1 to block."""
    parser = argparse.ArgumentParser(
        description=(
            "Apply the term-validation severity policy declared in "
            "conf/oak_config.yaml to the output of scripts/term_validate.sh validate-data."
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
    parser.add_argument(
        "--config",
        type=Path,
        default=DEFAULT_CONFIG,
        help="The oak_config.yaml declaring the policy (default: conf/oak_config.yaml)",
    )
    parser.add_argument(
        "--goa-root",
        type=Path,
        default=PROJECT_ROOT,
        help="Repository whose genes/**/*-goa.tsv files say which GO labels are current",
    )
    args = parser.parse_args(argv)
    text = args.output.read_text(encoding="utf-8") if args.output else sys.stdin.read()
    policy = TermSeverityPolicy.from_config(args.config, goa_root=args.goa_root)

    verdict = judge(text, args.returncode, policy)
    if verdict.outage == "skipped":
        print(f"::warning::{outage_message('skipped', args.what)}")
        return 0
    if verdict.outage == "strict":
        print(f"✗ {outage_message('strict', args.what)}")
        return 1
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
