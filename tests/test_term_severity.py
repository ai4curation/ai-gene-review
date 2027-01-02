"""Tests for the single term-validation severity policy (issues #8825, PR #8930).

Before this module, whether a linkml-term-validator (LTV) finding blocked CI
depended on which recipe ran it: ``cli.py`` and ``validate-all`` treated GO label
drift as advisory, ``validate-families`` treated any nonzero LTV exit as fatal.

The policy these tests pin is declared in ``conf/oak_config.yaml``: every finding
blocks at the severity declared there (label mismatches are errors), except a GO
label mismatch whose label is known to be current -- a reviewed
``term_label_aliases`` entry, or the label GOA carries for the term. That is
release lag and only warns. So a wrong label blocks on every path, and the gene
and family paths reach the same verdict on the same finding.
"""

from __future__ import annotations

import csv
import re
import subprocess
from pathlib import Path

import pytest

from ai_gene_review.cli import _run_validation_command, _tool_command
from ai_gene_review.validation import ValidationReport
from ai_gene_review.validation.term_severity import (
    EXIT_OUTAGE_SKIP,
    EXIT_OUTAGE_STRICT,
    TermSeverityPolicy,
    classify_finding,
    goa_labels,
    infer_check,
    judge,
    main,
    normalize_label,
)

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OAK_CONFIG = PROJECT_ROOT / "conf" / "oak_config.yaml"
GOA_HEADER = (
    "GENE PRODUCT DB\tGENE PRODUCT ID\tSYMBOL\tQUALIFIER\tGO TERM\tGO NAME\t"
    "GO ASPECT\tECO ID\tGO EVIDENCE CODE\tREFERENCE\tWITH/FROM\tTAXON ID\t"
    "TAXON NAME\tASSIGNED BY\tGENE NAME\tDATE\n"
)


def mismatch(curie: str, expected: str, found: str) -> str:
    """LTV 0.4.5's label-mismatch message."""
    return f"Label mismatch for '{curie}': expected '{expected}', got '{found}'"


def write_goa(
    root: Path, gene: str, rows: list[tuple[str, str]], date: str = "20260727"
) -> Path:
    """Write a minimal ``GENE-goa.tsv`` under ``root/genes/test/GENE``.

    Every row carries ``date``: GOA re-dates its electronic rows each release,
    so a file's newest row date stands for when it was fetched.
    """
    path = root / "genes" / "test" / gene / f"{gene}-goa.tsv"
    path.parent.mkdir(parents=True, exist_ok=True)
    body = "".join(
        f"UniProtKB\tP00000\t{gene}\tenables\t{curie}\t{label}\t"
        "molecular_function\tECO:0000256\tIEA\tGO_REF:0000002\t\t9606\t"
        f"Homo sapiens\tInterPro\t\t{date}\n"
        for curie, label in rows
    )
    path.write_text(GOA_HEADER + body)
    return path


@pytest.fixture
def corpus(tmp_path: Path) -> Path:
    """A GOA corpus where the newest fetch carries GO:0042162's current name.

    An older fetch (TERT) still carries the retired name, as the real corpus does.
    """
    write_goa(
        tmp_path, "TERT", [("GO:0042162", "telomeric DNA binding")], date="20251201"
    )
    write_goa(
        tmp_path,
        "TERF1",
        [
            ("GO:0042162", "telomeric repeat DNA binding"),
            ("GO:0008379", "obsolete thioredoxin peroxidase activity"),
        ],
    )
    return tmp_path


@pytest.fixture
def policy(corpus: Path, tmp_path: Path) -> TermSeverityPolicy:
    """The policy as conf/oak_config.yaml declares it, with its own alias list.

    The live ``term_label_aliases`` is pruned as the label cache catches up, so
    the tests declare the alias they rely on here rather than read that list.
    GOA labels come from the fixture corpus.
    """
    config = tmp_path / "oak_config.yaml"
    config.write_text(
        "severity_overrides:\n"
        "  binding_label_mismatch: ERROR\n"
        "  binding_label_invalid: ERROR\n"
        "label_lag_prefixes:\n"
        "  - GO\n"
        "term_label_aliases:\n"
        "  GO:0008883:\n"
        "    - glutamyl-tRNA reductase (NADP+) activity\n"
    )
    return TermSeverityPolicy.from_config(config, goa_root=corpus)


# ---------------------------------------------------------------------------
# The declaration in conf/
# ---------------------------------------------------------------------------


def test_policy_is_declared_in_oak_config() -> None:
    declared = TermSeverityPolicy.from_config(OAK_CONFIG)
    assert declared.severity_overrides["binding_label_mismatch"] == "ERROR"
    assert declared.severity_overrides["binding_label_invalid"] == "ERROR"
    assert declared.label_lag_prefixes == frozenset({"GO"})


@pytest.mark.parametrize(
    ("config", "message"),
    [
        ("severity_overrides:\n  binding_label_mismatch: FATAL\n", "FATAL"),
        ("severity_overrides: [binding_label_mismatch]\n", "mapping"),
        ("label_lag_prefixes: GO\n", "list"),
        ("label_lag_prefixes: [GO]\n", "severity_overrides"),
        # A check LTV 0.4.5's console text never names would be a silent no-op.
        ("severity_overrides:\n  permissible_value_obsolete: ERROR\n", "0.4.5"),
        ("severity_overrides:\n  no_such_check: ERROR\n", "unknown check"),
    ],
)
def test_a_malformed_declaration_fails_fast(
    tmp_path: Path, config: str, message: str
) -> None:
    path = tmp_path / "oak_config.yaml"
    path.write_text(config)
    with pytest.raises(ValueError, match=message):
        TermSeverityPolicy.from_config(path, goa_root=tmp_path)


def test_normalize_label_matches_ltv() -> None:
    """The lag check must compare labels exactly as LTV does."""
    from linkml_term_validator.utils.oak_utils import normalize_string

    for label in [
        "Telomeric Repeat DNA-binding",
        "glutamyl-tRNA reductase (NADP+) activity",
        "trans, trans-farnesyl diphosphate biosynthetic process",
        "  Multi   Spaces  ",
    ]:
        assert normalize_label(label) == normalize_string(label)


def test_goa_labels_skip_obsolete_labels(corpus: Path) -> None:
    labels = goa_labels(corpus)
    assert "telomeric repeat dna binding" in labels["GO:0042162"]
    assert "GO:0008379" not in labels


def test_goa_labels_keep_only_the_newest_fetch(corpus: Path) -> None:
    """After a rename, older GOA files still carry the old name; it must not count.

    Otherwise, once the label cache is refreshed to the new name, a stale
    author-written label would be excused as release lag.
    """
    assert set(goa_labels(corpus)["GO:0042162"]) == {"telomeric repeat dna binding"}


def test_goa_labels_accept_a_file_with_no_dates(tmp_path: Path) -> None:
    """A file whose rows carry no DATE still contributes its labels."""
    write_goa(tmp_path, "A", [("GO:0000001", "one name")], date="")
    assert set(goa_labels(tmp_path)["GO:0000001"]) == {"one name"}


def test_goa_labels_keep_both_names_from_equally_new_fetches(tmp_path: Path) -> None:
    write_goa(tmp_path, "A", [("GO:0000001", "one name")], date="20260727")
    write_goa(tmp_path, "B", [("GO:0000001", "another name")], date="20260727")
    assert set(goa_labels(tmp_path)["GO:0000001"]) == {"one name", "another name"}


# ---------------------------------------------------------------------------
# One finding at a time
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("severity", "message", "blocking", "rule"),
    [
        # LTV errors block at LTV's own severity.
        (
            "ERROR",
            "Value GO:0033178 not in dynamic enum GOCellularLocationEnum",
            True,
            "ltv_severity",
        ),
        ("ERROR", "Term 'GO:9999999' not found in ontology", True, "ltv_severity"),
        # A label mismatch is an error by declaration ...
        (
            "WARN",
            mismatch(
                "GO:0042162", "telomeric DNA binding", "telomeric DNA-binding thing"
            ),
            True,
            "declared_severity",
        ),
        (
            "WARN",
            mismatch("NCBITaxon:3055", "Chlamydomonas reinhardtii", "CHLRE"),
            True,
            "declared_severity",
        ),
        # ... unless it is release lag: GOA carries the label (compared as LTV compares) ...
        (
            "WARN",
            mismatch(
                "GO:0042162", "telomeric DNA binding", "telomeric repeat DNA binding"
            ),
            False,
            "label_lag",
        ),
        (
            "WARN",
            mismatch(
                "GO:0042162", "telomeric DNA binding", "Telomeric Repeat DNA-binding"
            ),
            False,
            "label_lag",
        ),
        # ... or the label is a reviewed alias in term_label_aliases.
        (
            "WARN",
            mismatch(
                "GO:0008883",
                "glutamyl-tRNA reductase activity",
                "glutamyl-tRNA reductase (NADP+) activity",
            ),
            False,
            "label_lag",
        ),
        # A GOA label that GO has retired is not current.
        (
            "WARN",
            mismatch(
                "GO:0008379",
                "thioredoxin peroxidase activity",
                "obsolete thioredoxin peroxidase activity",
            ),
            True,
            "declared_severity",
        ),
        # Lag is only declared for GO: an NCBITaxon label is never excused.
        (
            "WARN",
            mismatch("NCBITaxon:9606", "Homo sapiens", "telomeric repeat DNA binding"),
            True,
            "declared_severity",
        ),
        # A mismatch whose found label cannot be read cannot be shown to be lag.
        ("WARN", "Label mismatch for GO:0140597", True, "declared_severity"),
        # A label field that is not a string is an error by declaration.
        (
            "WARN",
            "Label field 'label' for 'GO:1' must be a string or list of strings, got int",
            True,
            "declared_severity",
        ),
        # A WARN nothing is declared for keeps LTV's own severity.
        ("WARN", "some future advisory check", False, "ltv_severity"),
    ],
)
def test_classify_finding(
    policy: TermSeverityPolicy, severity: str, message: str, blocking: bool, rule: str
) -> None:
    finding = classify_finding(severity, message, policy=policy)
    assert (finding.blocking, finding.rule) == (blocking, rule)


@pytest.mark.parametrize(
    ("message", "curie", "found"),
    [
        (mismatch("GO:0042162", "a", "b"), "GO:0042162", "b"),
        (
            mismatch("NCBITaxon:9606", "Homo sapiens", "HUMAN"),
            "NCBITaxon:9606",
            "HUMAN",
        ),
        # Three-part CURIEs: a PANTHER subfamily.
        (mismatch("PANTHER:PTHR12604:SF3", "a", "b"), "PANTHER:PTHR12604:SF3", "b"),
        # Labels that contain quotes, colons or commas.
        (
            mismatch("GO:0045337", "trans, trans-x", "5' end: x"),
            "GO:0045337",
            "5' end: x",
        ),
        ("Label mismatch for GO:0140597", "GO:0140597", None),
    ],
)
def test_every_label_mismatch_is_attributed(
    message: str, curie: str, found: str | None
) -> None:
    """A label mismatch the parser missed would keep LTV's advisory WARN silently."""
    check, match = infer_check(message)
    assert check == "binding_label_mismatch"
    assert match is not None
    assert (match.group("quoted") or match.group("bare")) == curie
    assert match.group("found") == found


def test_lag_says_where_the_current_label_came_from(policy: TermSeverityPolicy) -> None:
    goa = classify_finding(
        "WARN",
        mismatch("GO:0042162", "telomeric DNA binding", "telomeric repeat DNA binding"),
        policy=policy,
    )
    assert "genes/test/TERF1/TERF1-goa.tsv" in goa.describe()
    alias = classify_finding(
        "WARN",
        mismatch("GO:0008883", "x", "glutamyl-tRNA reductase (NADP+) activity"),
        policy=policy,
    )
    assert "term_label_aliases" in alias.describe()


# ---------------------------------------------------------------------------
# Whole runs
# ---------------------------------------------------------------------------


def test_a_wrong_go_label_blocks_a_warning_only_run(policy: TermSeverityPolicy) -> None:
    """LTV 0.4.5 calls every label mismatch a WARN; a wrong GO label still blocks."""
    wrong = mismatch("GO:0042162", "telomeric DNA binding", "telomerase activity")
    verdict = judge(
        f"❌ Validation failed with 1 issue(s):\n\n  ⚠️  WARN: {wrong}\n", 1, policy
    )
    assert verdict.blocks and [f.rule for f in verdict.blocking] == [
        "declared_severity"
    ]


def test_release_lag_alone_passes(policy: TermSeverityPolicy) -> None:
    lag = mismatch(
        "GO:0042162", "telomeric DNA binding", "telomeric repeat DNA binding"
    )
    verdict = judge(
        f"❌ Validation failed with 1 issue(s):\n\n  ⚠️  WARN: {lag}\n", 1, policy
    )
    assert not verdict.blocks and [f.rule for f in verdict.advisory] == ["label_lag"]


def test_findings_are_attributed_to_the_file_ltv_names(
    policy: TermSeverityPolicy,
) -> None:
    output = (
        "✅ a-ai-review.yaml\n"
        "\n❌ b-ai-review.yaml - 2 issue(s):\n"
        f"  ⚠️  WARN: {mismatch('GO:0042162', 'telomeric DNA binding', 'telomeric repeat DNA binding')}\n"
        "      path: core_functions[0].molecular_function\n"
        f"  ⚠️  WARN: {mismatch('NCBITaxon:3055', 'Chlamydomonas reinhardtii', 'CHLRE')}\n"
        "\nSummary: 1/2 files failed, 2 total issue(s)\n"
    )
    verdict = judge(output, 1, policy)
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
        # scripts/in_shards.sh returns the worst part's status: one part killed
        # (137) beside another that only found advisory lag must still block,
        # although the combined output does contain findings.
        (
            "--- part 1 of 2 (exit 1)\n❌ a-ai-review.yaml - 1 issue(s):\n"
            "  ⚠️  WARN: Label mismatch for 'GO:0042162': expected 'telomeric DNA "
            "binding', got 'telomeric repeat DNA binding'\n--- part 2 of 2 (exit 137)\n",
            137,
            "exited 137",
        ),
        # LTV exits 3 for a setup error (a missing or broken ontology database).
        ("❌ File not found: conf/oak_config.yaml", 3, "exited 3"),
    ],
)
def test_unexplained_failures_block(
    policy: TermSeverityPolicy, output: str, returncode: int, reason: str
) -> None:
    verdict = judge(output, returncode, policy)
    assert verdict.blocks
    assert verdict.unexplained is not None and reason in verdict.unexplained


@pytest.mark.parametrize(
    ("returncode", "blocks", "outage"),
    [(EXIT_OUTAGE_SKIP, False, "skipped"), (EXIT_OUTAGE_STRICT, True, "strict")],
)
def test_outage_codes(
    policy: TermSeverityPolicy, returncode: int, blocks: bool, outage: str
) -> None:
    verdict = judge(
        "🌐 Unable to validate at this time: ontology service unavailable.\n",
        returncode,
        policy,
    )
    assert (verdict.blocks, verdict.outage, verdict.findings) == (blocks, outage, ())


# ---------------------------------------------------------------------------
# The gene path (cli.py) and the bash entry point
# ---------------------------------------------------------------------------


def _run_cli_term_phase(
    output: str, returncode: int, tmp_path: Path
) -> ValidationReport:
    report = ValidationReport(file_path=tmp_path / "fixture.yaml", is_valid=True)
    _run_validation_command(
        report,
        "Term validation",
        ["bash", "-c", 'printf "%s" "$0"; exit "$1"', output, str(returncode)],
        "TermValidator",
        "linkml_term_validator",
        PROJECT_ROOT,
    )
    return report


def test_unexplained_block_shows_the_validator_output(tmp_path: Path) -> None:
    """An unexplained block must carry the lines that explain it.

    ``verdict.unexplained`` has no findings by definition, so without the raw
    output the ERROR reads only "validator exited 2 without a finding to explain
    it" -- and ``ValidationReport.summary()`` renders the message alone, never
    ``details``. The failing lines must reach the message itself.
    """
    report = _run_cli_term_phase("Error: No such option: --bogus\n", 2, tmp_path)
    assert not report.is_valid and report.error_count == 1
    assert "No such option: --bogus" in report.summary()


@pytest.mark.parametrize(
    ("returncode", "valid", "severity"),
    [(EXIT_OUTAGE_SKIP, True, "warning"), (EXIT_OUTAGE_STRICT, False, "error")],
)
def test_cli_records_an_outage(
    tmp_path: Path, returncode: int, valid: bool, severity: str
) -> None:
    """The gene path calls scripts/term_validate.sh and maps its outage codes itself."""
    report = _run_cli_term_phase(
        "🌐 Unable to validate at this time.\n", returncode, tmp_path
    )
    assert report.is_valid is valid
    assert "ontology service unavailable" in report.summary().lower()
    assert (report.warning_count, report.error_count) == (
        (1, 0) if severity == "warning" else (0, 1)
    )


def test_cli_calls_the_outage_wrapper_not_the_strict_one() -> None:
    """One severity layer on the gene path: cli.py judges LTV's output itself.

    scripts/run_term_validator.sh promotes every warning to a failure (it backs
    the deliberately strict ``just validate-terms``); cli.py must not also run it
    and then re-judge the result.
    """
    source = (PROJECT_ROOT / "src" / "ai_gene_review" / "cli.py").read_text()
    assert '"scripts" / "term_validate.sh"' in source
    assert '"run_term_validator.sh"' not in source


@pytest.mark.parametrize(
    ("text", "returncode", "expected_exit"),
    [
        (
            f"❌ Validation failed with 1 issue(s):\n  ⚠️  WARN: {mismatch('GO:0042162', 'a', 'telomeric repeat DNA binding')}\n",
            1,
            0,
        ),
        (
            f"❌ Validation failed with 1 issue(s):\n  ⚠️  WARN: {mismatch('GO:0042162', 'a', 'telomerase activity')}\n",
            1,
            1,
        ),
        (
            f"❌ Validation failed with 1 issue(s):\n  ⚠️  WARN: {mismatch('NCBITaxon:3055', 'a', 'CHLRE')}\n",
            1,
            1,
        ),
        ("✅ Validation passed\n", 0, 0),
        ("", 1, 1),
        ("🌐 outage\n", EXIT_OUTAGE_SKIP, 0),
        ("🌐 outage\n", EXIT_OUTAGE_STRICT, 1),
    ],
)
def test_main_exit_status(
    corpus: Path, text: str, returncode: int, expected_exit: int, tmp_path: Path
) -> None:
    output = tmp_path / "out.txt"
    output.write_text(text)
    argv = [str(output), "--returncode", str(returncode), "--goa-root", str(corpus)]
    assert main(argv) == expected_exit


def test_main_reports_an_outage(corpus: Path, tmp_path: Path, capsys) -> None:
    output = tmp_path / "out.txt"
    output.write_text("🌐 outage\n")
    main(
        [
            str(output),
            "--returncode",
            str(EXIT_OUTAGE_SKIP),
            "--what",
            "family term validation",
            "--goa-root",
            str(corpus),
        ]
    )
    assert (
        "::warning::Ontology service unavailable; family term validation skipped"
        in capsys.readouterr().out
    )


# ---------------------------------------------------------------------------
# The regression in #8825, with real LTV: one finding, two paths, one verdict.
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
            str(OAK_CONFIG),
            "--offline",
        ],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    return completed.stdout + completed.stderr, completed.returncode


def _gene_and_family(tmp_path: Path, label: str) -> list[tuple[str, int]]:
    """Real-LTV output for a gene and a family review using ``label`` for GO:0042162."""
    gene = tmp_path / "T-ai-review.yaml"
    gene.write_text(
        "id: Q99999\ngene_symbol: TEST\n"
        "taxon:\n  id: NCBITaxon:9606\n  label: Homo sapiens\n"
        "description: fixture\n"
        "core_functions:\n- description: fixture\n  molecular_function:\n"
        f"    id: GO:0042162\n    label: {label}\n"
    )
    family = tmp_path / "PTHR00000-review.yaml"
    family.write_text(
        "id: PANTHER:PTHR00000\ntitle: fixture\n"
        "node_assessments:\n- node_id: PTN000000001\n  asserted_term:\n"
        f"    id: GO:0042162\n    label: {label}\n"
    )
    runs = [
        _offline_ltv(gene, "gene_review.yaml", "GeneReview"),
        _offline_ltv(family, "family_review.yaml", "FamilyReview"),
    ]
    # LTV 0.4.5 reports the mismatch as a warning and exits 1 on both.
    for out, rc in runs:
        assert rc == 1, out
        assert re.search(r"⚠️\s+WARN: Label mismatch for 'GO:0042162'", out), out
    return runs


def test_gene_and_family_paths_block_the_same_wrong_label(tmp_path: Path) -> None:
    """A wrong GO label blocks in a gene review and a family review alike.

    The label is the cached one with a suffix, so no GOA file or alias can carry
    it whatever GO build the cache holds. This is the check validate-families
    used to make alone; the gene path, cli.py included, now makes it too.
    """
    wrong = _cached_go_label("GO:0042162") + " [wrong]"
    (gene_out, gene_rc), (family_out, family_rc) = _gene_and_family(tmp_path, wrong)

    assert judge(gene_out, gene_rc).blocks
    assert judge(family_out, family_rc).blocks

    report = _run_cli_term_phase(gene_out, gene_rc, tmp_path)
    assert not report.is_valid and report.error_count == 1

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
        == 1
    )


def test_gene_and_family_paths_excuse_the_same_release_lag(tmp_path: Path) -> None:
    """A label GOA carries but the cache lacks warns in both, and blocks in neither.

    The fixture corpus carries a label newer than the committed cache row, so
    the test stays meaningful after the cache is refreshed.
    """
    newer = _cached_go_label("GO:0042162") + " [renamed]"
    corpus = tmp_path / "corpus"
    write_goa(corpus, "TERF1", [("GO:0042162", newer)])
    lagging = TermSeverityPolicy.from_config(OAK_CONFIG, goa_root=corpus)

    (gene_out, gene_rc), (family_out, family_rc) = _gene_and_family(tmp_path, newer)
    gene_verdict = judge(gene_out, gene_rc, lagging)
    family_verdict = judge(family_out, family_rc, lagging)
    assert not gene_verdict.blocks and not family_verdict.blocks
    assert [f.rule for f in gene_verdict.findings] == ["label_lag"]
    assert [f.rule for f in family_verdict.findings] == ["label_lag"]

    saved = tmp_path / "family-ltv.txt"
    saved.write_text(family_out)
    argv = [str(saved), "--returncode", str(family_rc), "--goa-root", str(corpus)]
    assert main(argv) == 0


# ---------------------------------------------------------------------------
# Guard: no recipe may reinvent the policy.
# ---------------------------------------------------------------------------

# Recipes that call scripts/term_validate.sh without the shared policy, each with
# the reason. test-examples is not among them: its *invalid* loop asks whether
# LTV detects a defect in a fixture, so any finding counts there, but its *valid*
# loop is a gate like the others and judges findings with term_severity, so the
# recipe does reference the policy.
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
    assert {
        "validate-all",
        "validate-families",
        "validate-prediction-terms",
        "test-examples",
    } <= callers
    unruled = {
        name
        for name in callers - POLICY_EXEMPT
        if "ai_gene_review.validation.term_severity" not in recipes[name]
    }
    assert not unruled, (
        f"{sorted(unruled)} call scripts/term_validate.sh but do not judge its output "
        "with ai_gene_review.validation.term_severity (see docs/term_validation_severity.md)"
    )
