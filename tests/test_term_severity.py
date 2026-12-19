"""Tests for the single term-validation severity policy (issue #8825).

Before this module, whether a linkml-term-validator (LTV) finding blocked CI
depended on which recipe ran it: ``cli.py`` and ``validate-all`` treated GO label
drift as advisory, ``validate-families`` treated any nonzero LTV exit as fatal.
These tests pin the one policy every caller now shares, and check that the gene
and family paths reach the same verdict on the same finding.
"""

from __future__ import annotations

import csv
import re
import subprocess
from pathlib import Path

import pytest

from ai_gene_review.cli import _run_validation_command, _tool_command
from ai_gene_review.validation.term_severity import (
    EXIT_OUTAGE_SKIP,
    EXIT_OUTAGE_STRICT,
    classify_finding,
    judge,
    main,
)
from ai_gene_review.validation import ValidationReport

PROJECT_ROOT = Path(__file__).resolve().parents[1]
GO_DRIFT = (
    "Label mismatch for 'GO:0042162': expected 'telomeric DNA binding', "
    "got 'telomeric repeat DNA binding'"
)
TAXON_MISMATCH = (
    "Label mismatch for 'NCBITaxon:3055': expected "
    "'Chlamydomonas reinhardtii', got 'CHLRE'"
)


@pytest.mark.parametrize(
    ("severity", "message", "blocking", "rule"),
    [
        (
            "ERROR",
            "Value GO:0033178 not in dynamic enum GOCellularLocationEnum",
            True,
            "ltv_error",
        ),
        ("ERROR", "Term 'GO:9999999' not found in ontology", True, "ltv_error"),
        ("WARN", GO_DRIFT, False, "advisory_warning"),
        ("WARN", "Label mismatch for GO:0140597", False, "advisory_warning"),
        ("WARN", TAXON_MISMATCH, True, "blocking_label_prefix"),
        (
            "WARN",
            "Label mismatch for NCBITaxon:9606: expected 'Homo sapiens', got 'HUMAN'",
            True,
            "blocking_label_prefix",
        ),
        (
            "WARN",
            "Label field 'label' for 'GO:1' must be a string or list of strings, got int",
            False,
            "advisory_warning",
        ),
        (
            "WARN",
            "ontology service unavailable; term validation skipped (not a data error)",
            False,
            "advisory_warning",
        ),
    ],
)
def test_classify_finding(
    severity: str, message: str, blocking: bool, rule: str
) -> None:
    finding = classify_finding(severity, message)
    assert finding.blocking is blocking
    assert finding.rule == rule


def test_warning_only_run_passes_despite_nonzero_exit() -> None:
    """LTV exits 1 for a warning-only run; that exit alone must not block."""
    verdict = judge(
        f"❌ Validation failed with 1 issue(s):\n\n  ⚠️  WARN: {GO_DRIFT}\n", 1
    )
    assert not verdict.blocks
    assert [f.message for f in verdict.advisory] == [GO_DRIFT]


def test_error_blocks_even_with_zero_exit() -> None:
    verdict = judge("  ❌ ERROR: Term 'GO:9999999' not found in ontology\n", 0)
    assert verdict.blocks
    assert len(verdict.blocking) == 1


def test_findings_are_attributed_to_the_file_ltv_names() -> None:
    output = (
        "✅ a-ai-review.yaml\n"
        "\n❌ b-ai-review.yaml - 2 issue(s):\n"
        f"  ⚠️  WARN: {GO_DRIFT}\n"
        "      path: core_functions[0].molecular_function\n"
        f"  ⚠️  WARN: {TAXON_MISMATCH}\n"
        "\nSummary: 1/2 files failed, 2 total issue(s)\n"
    )
    verdict = judge(output, 1)
    assert verdict.blocks
    assert [(f.file, f.blocking) for f in verdict.findings] == [
        ("b-ai-review.yaml", False),
        ("b-ai-review.yaml", True),
    ]


@pytest.mark.parametrize(
    ("output", "returncode", "reason"),
    [
        ("", 1, "exited 1"),
        ("❌ File not found: x.yaml", 1, "exited 1"),
        ("Error: No such option: --bogus", 2, "exited 2"),
        ("Traceback (most recent call last):\n  ...\nKeyError: 'x'", 1, "Traceback"),
        # A header announcing more findings than this parser recognised means
        # LTV's finding format changed: fail closed rather than pass silently.
        (
            "❌ Validation failed with 2 issue(s):\n  ⚠️  WARN: x\n  ✋ NEW: y\n",
            1,
            "announced 2",
        ),
    ],
)
def test_unexplained_failures_block(output: str, returncode: int, reason: str) -> None:
    verdict = judge(output, returncode)
    assert verdict.blocks
    assert verdict.unexplained is not None and reason in verdict.unexplained


def test_unexplained_block_shows_the_validator_output(tmp_path: Path) -> None:
    """An unexplained block must carry the lines that explain it.

    ``verdict.unexplained`` has no findings by definition, so without the raw
    output the ERROR reads only "validator exited 2 without a finding to explain
    it" -- and ``ValidationReport.summary()`` renders the message alone, never
    ``details``. The failing lines must reach the message itself.
    """
    output = "Error: No such option: --bogus\n"
    report = ValidationReport(file_path=tmp_path / "fixture.yaml", is_valid=True)
    _run_validation_command(
        report,
        "Term validation",
        ["bash", "-c", 'printf "%s" "$0"; exit 2', output],
        "TermValidator",
        "linkml_term_validator",
        PROJECT_ROOT,
    )

    assert not report.is_valid and report.error_count == 1
    assert "No such option: --bogus" in report.summary()


def test_extra_wrapper_warning_beyond_announced_count_is_fine() -> None:
    """run_term_validator.sh adds its own outage WARN line, which LTV did not announce."""
    verdict = judge(
        "🌐 Unable to validate at this time: ontology service unavailable.\n"
        "⚠️  WARN: ontology service unavailable; term validation skipped (not a data error)\n",
        0,
    )
    assert not verdict.blocks
    assert len(verdict.advisory) == 1


@pytest.mark.parametrize(
    ("returncode", "expected_exit", "expected_text"),
    [
        (
            EXIT_OUTAGE_SKIP,
            0,
            "::warning::Ontology service unavailable; family term validation skipped",
        ),
        (
            EXIT_OUTAGE_STRICT,
            1,
            "Ontology service unavailable during strict family term validation",
        ),
    ],
)
def test_main_maps_outage_codes(
    returncode: int, expected_exit: int, expected_text: str, tmp_path: Path, capsys
) -> None:
    output = tmp_path / "out.txt"
    output.write_text(
        "🌐 Unable to validate at this time: ontology service unavailable.\n"
    )
    assert (
        main(
            [
                str(output),
                "--returncode",
                str(returncode),
                "--what",
                "family term validation",
            ]
        )
        == expected_exit
    )
    assert expected_text in capsys.readouterr().out


@pytest.mark.parametrize(
    ("text", "returncode", "expected_exit"),
    [
        (f"❌ Validation failed with 1 issue(s):\n  ⚠️  WARN: {GO_DRIFT}\n", 1, 0),
        (f"❌ Validation failed with 1 issue(s):\n  ⚠️  WARN: {TAXON_MISMATCH}\n", 1, 1),
        ("✅ Validation passed\n", 0, 0),
        ("", 1, 1),
    ],
)
def test_main_exit_status(
    text: str, returncode: int, expected_exit: int, tmp_path: Path
) -> None:
    output = tmp_path / "out.txt"
    output.write_text(text)
    assert main([str(output), "--returncode", str(returncode)]) == expected_exit


# ---------------------------------------------------------------------------
# The regression in #8825: one finding, two paths, two verdicts.
# ---------------------------------------------------------------------------


def _cached_go_label(curie: str) -> str:
    """Return the label the committed LTV cache holds for a GO term."""
    with (PROJECT_ROOT / "cache" / "go" / "terms.csv").open(newline="") as handle:
        for row in csv.DictReader(handle):
            if row["curie"] == curie:
                return row["label"]
    raise AssertionError(f"{curie} is not in cache/go/terms.csv")


def _offline_ltv(path: Path, schema: str, target_class: str) -> tuple[str, int]:
    """Run real LTV on ``path`` against the committed cache only (no network)."""
    completed = subprocess.run(
        [
            *_tool_command("linkml-term-validator"),
            "validate-data",
            str(path),
            "-s",
            str(PROJECT_ROOT / "src" / "ai_gene_review" / "schema" / schema),
            "-t",
            target_class,
            "--labels",
            "-c",
            str(PROJECT_ROOT / "conf" / "oak_config.yaml"),
            "--offline",
        ],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    return completed.stdout + completed.stderr, completed.returncode


def test_gene_and_family_paths_agree_on_go_label_drift(tmp_path: Path) -> None:
    """The same GO label drift gets the same verdict in a gene and a family review.

    Real LTV, offline against the committed cache. The label is the cached one
    with a suffix, so the test does not depend on which GO build the cache holds.
    """
    drifted = _cached_go_label("GO:0042162") + " [drifted]"
    gene = tmp_path / "T-ai-review.yaml"
    gene.write_text(
        "id: Q99999\ngene_symbol: TEST\n"
        "taxon:\n  id: NCBITaxon:9606\n  label: Homo sapiens\n"
        "description: fixture\n"
        "core_functions:\n- description: fixture\n  molecular_function:\n"
        f"    id: GO:0042162\n    label: {drifted}\n"
    )
    family = tmp_path / "PTHR00000-review.yaml"
    family.write_text(
        "id: PANTHER:PTHR00000\ntitle: fixture\n"
        "node_assessments:\n- node_id: PTN000000001\n  asserted_term:\n"
        f"    id: GO:0042162\n    label: {drifted}\n"
    )

    gene_out, gene_rc = _offline_ltv(gene, "gene_review.yaml", "GeneReview")
    family_out, family_rc = _offline_ltv(family, "family_review.yaml", "FamilyReview")

    # LTV itself reports the drift as a warning and exits 1 on both.
    for out, rc in [(gene_out, gene_rc), (family_out, family_rc)]:
        assert rc == 1, out
        assert re.search(r"⚠️\s+WARN: Label mismatch for 'GO:0042162'", out), out

    gene_verdict = judge(gene_out, gene_rc)
    family_verdict = judge(family_out, family_rc)
    assert not gene_verdict.blocks and not family_verdict.blocks
    assert [f.rule for f in gene_verdict.findings] == [
        f.rule for f in family_verdict.findings
    ]

    # The gene path proper (cli.py) agrees: advisory, report stays valid.
    report = ValidationReport(file_path=gene, is_valid=True)
    _run_validation_command(
        report,
        "Term validation",
        ["bash", "-c", 'printf "%s" "$0"; exit "$1"', gene_out, str(gene_rc)],
        "TermValidator",
        "linkml_term_validator",
        PROJECT_ROOT,
    )
    assert report.is_valid
    assert report.error_count == 0 and report.warning_count == 1

    # The family path proper (validate-families' call) agrees: exit 0.
    saved = tmp_path / "family-ltv.txt"
    saved.write_text(family_out)
    assert (
        main(
            [
                str(saved),
                "--returncode",
                str(family_rc),
                "--what",
                "family term validation",
            ]
        )
        == 0
    )


# ---------------------------------------------------------------------------
# Guard: no recipe may reinvent the policy.
# ---------------------------------------------------------------------------

# Recipes that call scripts/term_validate.sh without the shared policy, each with
# the reason. test-examples is no longer among them: its *invalid* loop asks
# whether LTV detects a defect in a fixture
# (tests/data/invalid/GeneReview-label_mismatch.yaml must be reported), so any
# finding counts there, but its *valid* loop is a gate like the others and now
# judges findings with term_severity, so the recipe does reference the policy.
POLICY_EXEMPT: set[str] = set()


def _recipes(justfile: Path) -> dict[str, str]:
    """Split a justfile into ``{recipe name: body}``.

    A recipe starts at a column-0 ``name ...:`` line (not ``:=``) and its body is
    the indented lines that follow. A blank line does **not** end the body: just
    allows them inside a recipe, and treating one as a terminator truncated
    ``test-examples`` at its first paragraph break, so the guard below saw only
    the comment naming ``scripts/term_validate.sh`` and none of the calls.
    """
    recipes: dict[str, str] = {}
    current: str | None = None
    header = re.compile(r"^@?(?P<name>[A-Za-z_][\w-]*)\b[^:=]*:(?!=)")
    for line in justfile.read_text(encoding="utf-8").splitlines():
        if line[:1] in (" ", "\t") or not line.strip():
            if current is not None:
                recipes[current] += line + "\n"
            continue
        match = header.match(line)
        current = match.group("name") if match else None
        if current is not None:
            recipes[current] = ""
    return recipes


def test_every_term_validation_recipe_uses_the_shared_policy() -> None:
    recipes = {
        **_recipes(PROJECT_ROOT / "justfile"),
        **_recipes(PROJECT_ROOT / "project.justfile"),
    }
    callers = {
        name for name, body in recipes.items() if "scripts/term_validate.sh" in body
    }
    # The family path is the one that diverged; make sure the parser sees it.
    assert {"validate-all", "validate-families", "validate-prediction-terms"} <= callers
    unruled = {
        name
        for name in callers - POLICY_EXEMPT
        if "ai_gene_review.validation.term_severity" not in recipes[name]
    }
    assert not unruled, (
        f"{sorted(unruled)} call scripts/term_validate.sh but do not judge its output "
        "with ai_gene_review.validation.term_severity (see docs/term_validation_severity.md)"
    )
