"""CLI interface for ai-gene-review."""

import multiprocessing
import os
import re
import shlex
import shutil
import subprocess
import sys
import time
from functools import partial
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import TYPE_CHECKING, List, Optional

import typer
from typing_extensions import Annotated, assert_never

if TYPE_CHECKING:
    from ai_gene_review.etl.arba_match import RuleMatch

from ai_gene_review.etl.gene import fetch_gene_data, fetch_gene_data_ncRNA, expand_organism_name
from ai_gene_review.etl.publication import (
    cache_publications,
    convert_doi_publication,
    doi_to_pmid,
    extract_pmids_from_yaml,
)
from ai_gene_review.etl.publication_refresh import (
    find_pmc_candidates,
    refetch_publications,
    get_refresh_summary,
    find_active_review_pmids,
)
from ai_gene_review.evaluation.cafa import (
    CafaInputError,
    evaluate_cafa_predictions,
    format_cafa_rows_tsv,
)
from ai_gene_review.validation import (
    BatchValidationReport,
    ValidationReport,
    validate_gene_review,
    ValidationSeverity,
)
from ai_gene_review.defense_go import DEFAULT_SOURCE_METHOD as DEFENSE_DEFAULT_SOURCE_METHOD
from ai_gene_review.validation.goa_validator import GOAValidator
from ai_gene_review.validation.term_severity import judge as judge_term_validation
from ai_gene_review.validation.term_severity import outage_message
from ai_gene_review.validation.validator import get_project_root, get_schema_path
from ai_gene_review.draw import ReviewVisualizer
from aigr_benchmark.cli import benchmark_app
from ai_gene_review.litscan.cli import litscan_app
from ai_gene_review.shadow_issues.cli import shadow_issues_app
from ai_gene_review.sequence_read.cli import sequence_read_app
from ai_gene_review.alphafold.cli import alphafold_app
from ai_gene_review.tools.full_text_requests import app as full_text_requests_app
from ai_gene_review.history_effort.cli import history_effort_app

app = typer.Typer(help="ai-gene-review: Gene data ETL and review tool.")
app.add_typer(litscan_app, name="litscan")
app.add_typer(benchmark_app, name="benchmark")
app.add_typer(shadow_issues_app, name="shadow-issues")
app.add_typer(sequence_read_app, name="sequence-read")
app.add_typer(alphafold_app, name="alphafold")
app.add_typer(full_text_requests_app, name="full-text-requests")
app.add_typer(history_effort_app, name="history-effort")


@app.command()
def fetch_gene(
    organism: Annotated[
        str, typer.Argument(help="Organism name (e.g., human, mouse, yeast)")
    ],
    gene: Annotated[
        str, typer.Argument(help="Gene symbol (e.g., CFAP300, TP53, BRCA1)")
    ],
    uniprot_id: Annotated[
        Optional[str],
        typer.Option(
            "--uniprot-id",
            "-u",
            help="UniProt accession ID (optional, will be resolved if not provided)",
        ),
    ] = None,
    output_dir: Annotated[
        Optional[Path],
        typer.Option(
            "--output-dir", "-o", help="Output directory (default: current directory)"
        ),
    ] = None,
    no_seed: Annotated[
        bool,
        typer.Option(
            "--no-seed", help="Skip seeding ai-review.yaml with GOA annotations"
        ),
    ] = False,
    fetch_titles: Annotated[
        bool,
        typer.Option(
            "--fetch-titles/--no-fetch-titles",
            help="Fetch actual titles from PubMed when seeding (default: True)",
        ),
    ] = True,
    alias: Annotated[
        Optional[str],
        typer.Option(
            "--alias",
            "-a",
            help="Alias to use for directory name and file prefixes instead of gene symbol",
        ),
    ] = None,
    force: Annotated[
        bool,
        typer.Option(
            "--force",
            "-f",
            help="Force overwrite existing UniProt and GOA files even if they differ from remote sources",
        ),
    ] = False,
):
    """Fetch gene data from UniProt and GOA databases.

    Creates a directory structure:
    genes/<organism>/<gene>/
        <gene>-uniprot.txt
        <gene>-goa.tsv
        <gene>-ai-review.yaml (seeded with GOA annotations and reference titles)

    By default, compares remote data with existing files and only overwrites if content differs.
    Existing files are preserved unless --force is used to override this protection.

    Use --no-fetch-titles to skip title fetching for faster execution.
    Use --alias to specify a custom name for the directory and file prefixes.

    Examples:
        ai-gene-review fetch-gene human TP53
        ai-gene-review fetch-gene human TP53 --force  # Force overwrite existing files
        ai-gene-review fetch-gene 9BACT F0JBF1 --alias HgcB
    """
    try:
        typer.echo(f"Fetching data for {gene} ({organism})...")

        result = fetch_gene_data(
            gene_info=(organism, gene),
            uniprot_id=uniprot_id,
            base_path=output_dir,
            seed_annotations=not no_seed,
            fetch_titles=fetch_titles,
            alias=alias,
            force=force,
        )

        # Show where files were created
        base_path = output_dir or Path.cwd()
        dir_name = alias if alias else gene
        file_prefix = alias if alias else gene
        gene_dir = base_path / "genes" / organism / dir_name

        typer.echo("✓ Gene data fetch completed!")
        typer.echo(f"Location: {gene_dir}")

        # Report any differences found that weren't updated
        differences_not_updated = []
        if not force:
            if result.get("uniprot_differences") and not result.get("uniprot_updated"):
                differences_not_updated.append(f"{file_prefix}-uniprot.txt differs from remote")
            if result.get("goa_differences") and not result.get("goa_updated"):
                differences_not_updated.append(f"{file_prefix}-goa.tsv differs from remote")

        if differences_not_updated:
            typer.echo("")
            typer.echo("⚠ Some files have differences but were not updated:")
            for diff in differences_not_updated:
                typer.echo(f"  - {diff}")
            typer.echo("Use --force to overwrite existing files")

        # Display appropriate message for ai-review.yaml
        if not no_seed:
            if result["yaml_created"]:
                typer.echo(
                    f"  - {file_prefix}-ai-review.yaml (created with {result['annotations_added']} GOA annotations)"
                )
            elif result["yaml_existed"]:
                if (
                    result["annotations_added"] > 0
                    or result.get("references_added", 0) > 0
                    or result.get("qualifiers_backfilled", 0) > 0
                    or result.get("supporting_entities_backfilled", 0) > 0
                ):
                    parts = []
                    if result["annotations_added"] > 0:
                        parts.append(f"{result['annotations_added']} annotations")
                    if result.get("references_added", 0) > 0:
                        parts.append(f"{result.get('references_added', 0)} references")
                    if result.get("qualifiers_backfilled", 0) > 0:
                        parts.append(
                            f"qualifiers on {result.get('qualifiers_backfilled', 0)} annotations"
                        )
                    if result.get("supporting_entities_backfilled", 0) > 0:
                        parts.append(
                            "supporting entities on "
                            f"{result.get('supporting_entities_backfilled', 0)} annotations"
                        )
                    typer.echo(
                        f"  - {file_prefix}-ai-review.yaml (added {' and '.join(parts)})"
                    )
                else:
                    typer.echo(f"  - {file_prefix}-ai-review.yaml (unmodified)")

    except ValueError as e:
        typer.echo(f"Error: {e}", err=True)
        raise typer.Exit(code=1)
    except Exception as e:
        typer.echo(f"Unexpected error: {e}", err=True)
        raise typer.Exit(code=1)


@app.command()
def fetch_ncrna(
    organism: Annotated[
        str, typer.Argument(help="Organism name (e.g., human, mouse, yeast)")
    ],
    gene: Annotated[
        str, typer.Argument(help="Gene symbol (e.g., SNORD3A, XIST, H19)")
    ],
    rnacentral_id: Annotated[
        Optional[str],
        typer.Option(
            "--rnacentral-id",
            "-r",
            help="RNAcentral ID (optional, will be resolved if not provided)",
        ),
    ] = None,
    output_dir: Annotated[
        Optional[Path],
        typer.Option(
            "--output-dir", "-o", help="Output directory (default: current directory)"
        ),
    ] = None,
    no_seed: Annotated[
        bool,
        typer.Option(
            "--no-seed", help="Skip creating ai-review.yaml structure"
        ),
    ] = False,
    alias: Annotated[
        Optional[str],
        typer.Option(
            "--alias",
            "-a",
            help="Alias to use for directory name and file prefixes instead of gene symbol",
        ),
    ] = None,
    force: Annotated[
        bool,
        typer.Option(
            "--force",
            "-f",
            help="Force overwrite existing RNAcentral files even if they exist",
        ),
    ] = False,
):
    """Fetch ncRNA gene data from RNAcentral database.

    Creates a directory structure:
    genes/<organism>/<gene>/
        <gene>-rnacentral.json
        <gene>-ai-review.yaml (with ncRNA-specific structure)

    This command is designed for non-coding RNA genes and uses RNAcentral
    as the primary data source instead of UniProt.

    Use --alias to specify a custom name for the directory and file prefixes.
    """
    try:
        typer.echo(f"Fetching ncRNA data for {gene} ({organism})...")

        result = fetch_gene_data_ncRNA(
            gene_info=(organism, gene),
            rnacentral_id=rnacentral_id,
            base_path=output_dir,
            seed_annotations=not no_seed,
            alias=alias,
            force=force,
        )

        # Show where files were created
        base_path = output_dir or Path.cwd()
        dir_name = alias if alias else gene
        file_prefix = alias if alias else gene
        gene_dir = base_path / "genes" / organism / dir_name

        typer.echo("✓ ncRNA data fetch completed!")
        typer.echo(f"Location: {gene_dir}")

        # Report any differences found that weren't updated
        differences_not_updated = []
        if not force:
            if result.get("rnacentral_differences") and not result.get("rnacentral_updated"):
                differences_not_updated.append(f"{file_prefix}-rnacentral.json differs from remote")
            if result.get("goa_differences") and not result.get("goa_updated"):
                differences_not_updated.append(f"{file_prefix}-goa.tsv differs from remote")

        if differences_not_updated:
            typer.echo("")
            typer.echo("⚠ Some files have differences but were not updated:")
            for diff in differences_not_updated:
                typer.echo(f"  - {diff}")
            typer.echo("Use --force to overwrite existing files")

        # Display appropriate message for ai-review.yaml
        if not no_seed:
            if result["yaml_created"]:
                typer.echo(
                    f"  - {file_prefix}-ai-review.yaml (created with ncRNA structure)"
                )
            elif result["yaml_existed"]:
                typer.echo(f"  - {file_prefix}-ai-review.yaml (already exists)")

    except ValueError as e:
        typer.echo(f"Error: {e}", err=True)
        raise typer.Exit(code=1)
    except Exception as e:
        typer.echo(f"Unexpected error: {e}", err=True)
        raise typer.Exit(code=1)


@app.command()
def batch_fetch(
    input_file: Annotated[
        Path, typer.Argument(help="File containing organism,gene pairs (one per line)")
    ],
    output_dir: Annotated[
        Optional[Path],
        typer.Option(
            "--output-dir", "-o", help="Output directory (default: current directory)"
        ),
    ] = None,
):
    """Fetch gene data for multiple genes from a file.

    Input file format (CSV or TSV):
    human,CFAP300
    human,TP53
    mouse,Trp53

    Or with UniProt IDs:
    human,CFAP300,Q9BRQ4
    human,TP53,P04637
    """
    if not input_file.exists():
        typer.echo(f"Error: Input file {input_file} not found", err=True)
        raise typer.Exit(code=1)

    lines = input_file.read_text().strip().split("\n")

    success_count = 0
    error_count = 0

    for line_num, line in enumerate(lines, 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue

        parts = [p.strip() for p in line.replace("\t", ",").split(",")]

        if len(parts) < 2:
            typer.echo(f"Line {line_num}: Invalid format, skipping: {line}", err=True)
            error_count += 1
            continue

        organism = parts[0]
        gene = parts[1]
        uniprot_id = parts[2] if len(parts) > 2 else None

        try:
            typer.echo(f"[{line_num}] Fetching {gene} ({organism})...")
            fetch_gene_data(
                gene_info=(organism, gene), uniprot_id=uniprot_id, base_path=output_dir
            )
            success_count += 1
            typer.echo("  ✓ Success")
        except Exception as e:
            typer.echo(f"  ✗ Failed: {e}", err=True)
            error_count += 1

    typer.echo(f"\nCompleted: {success_count} successful, {error_count} failed")

    if error_count > 0:
        raise typer.Exit(code=1)


def _tool_command(command_name: str) -> list[str]:
    """Return a command prefix for an installed validation CLI."""
    resolved = shutil.which(command_name)
    if resolved:
        return [resolved]

    uv = shutil.which("uv")
    if uv:
        return [uv, "run", command_name]

    return [command_name]


def _summarize_validator_output(output: str, max_chars: int = 1800) -> str:
    """Keep the actionable lines from external validator output."""
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    if not lines:
        return "no output"

    interesting = [
        line
        for line in lines
        if re.search(
            r"error|warn|mismatch|required|not of type|additional propert"
            r"|invalid|failed|not valid|not found",
            line,
            re.IGNORECASE,
        )
    ]
    selected = interesting or lines[-8:]
    summary = "; ".join(selected)
    if len(summary) > max_chars:
        return summary[: max_chars - 3] + "..."
    return summary


def _warning_lines(output: str) -> list[str]:
    # Matches the linkml-reference-validator "[WARN]" / leading "WARN" style and
    # any "⚠" line. Not used for linkml-term-validator, whose findings are judged
    # by ai_gene_review.validation.term_severity (#8825).
    return [
        line.strip()
        for line in output.splitlines()
        if re.search(r"(^|\[)(WARN|WARNING)\b", line.strip(), re.IGNORECASE)
        or "⚠" in line
    ]


def _has_error_output(output: str) -> bool:
    # Error markers of the non-term validators ("[ERROR]", "❌ ERROR", a crash or
    # a click usage error); the "❌ ... issue(s):" header does not match.
    return bool(
        re.search(
            r"^\s*\[ERROR\]|❌\s*ERROR|Traceback|^Error:",
            output,
            re.IGNORECASE | re.MULTILINE,
        )
    )


def _report_term_validation(
    report: ValidationReport,
    phase: str,
    output: str,
    returncode: int,
    details: dict,
    validation_category: str,
) -> None:
    """Record a linkml-term-validator run under the shared severity policy.

    The verdict comes from ``term_severity.judge``, the same function the bash
    term-validation recipes call, so ``validate-changed`` and
    ``validate-families`` cannot disagree about one finding (#8825). It also
    maps ``scripts/term_validate.sh``'s outage codes: a skipped check is a
    warning, a strict-pass outage an error.
    """
    verdict = judge_term_validation(output, returncode)
    path = str(report.file_path) if report.file_path else None

    def joined(lines: list[str], max_chars: int = 1800) -> str:
        text = "; ".join(lines)
        return text if len(text) <= max_chars else text[: max_chars - 3] + "..."

    if verdict.outage is not None:
        report.add_issue(
            ValidationSeverity.ERROR
            if verdict.outage == "strict"
            else ValidationSeverity.WARNING,
            outage_message(verdict.outage, phase.lower()),
            path=path,
            details=details,
            validation_category=validation_category,
            check_type="linkml_term_validator",
        )
        return
    if verdict.blocks:
        # An unexplained block has no findings by definition, so carry the
        # validator's own output with it. Otherwise the message says only that
        # the exit status was unaccounted for, and the lines explaining it reach
        # `details`, which ValidationReport.summary() never renders.
        reasons = (
            [verdict.unexplained, _summarize_validator_output(output)]
            if verdict.unexplained
            else []
        )
        reasons += [f.describe() for f in verdict.blocking]
        report.add_issue(
            ValidationSeverity.ERROR,
            f"{phase} failed: {joined(reasons)}",
            path=path,
            details=details,
            validation_category=validation_category,
            check_type="linkml_term_validator",
        )
    if verdict.advisory:
        report.add_issue(
            ValidationSeverity.WARNING,
            f"{phase} reported advisory findings: "
            f"{joined([f.describe() for f in verdict.advisory])}",
            path=path,
            details=details,
            validation_category=validation_category,
            check_type="linkml_term_validator",
        )


def _run_validation_command(
    report: ValidationReport,
    phase: str,
    command: list[str],
    validation_category: str,
    check_type: str,
    cwd: Path,
    show_timing: bool = False,
    env: Optional[dict[str, str]] = None,
) -> None:
    start = time.perf_counter()
    try:
        completed = subprocess.run(
            command,
            cwd=cwd,
            capture_output=True,
            text=True,
            check=False,
            env=env,
        )
    except FileNotFoundError:
        report.add_issue(
            ValidationSeverity.ERROR,
            f"{phase} command not found: {command[0]}",
            path=str(report.file_path) if report.file_path else None,
            validation_category=validation_category,
            check_type=check_type,
        )
        return

    output = "\n".join(
        part for part in [completed.stdout, completed.stderr] if part
    ).strip()
    command_text = " ".join(shlex.quote(part) for part in command)
    details = {
        "command": command_text,
        "return_code": completed.returncode,
        "output": output,
    }

    if check_type == "linkml_term_validator":
        _report_term_validation(
            report, phase, output, completed.returncode, details, validation_category
        )
        if show_timing:
            typer.echo(f"  {phase}: {time.perf_counter() - start:.2f}s")
        return

    warnings = _warning_lines(output)

    has_error_output = _has_error_output(output)

    if completed.returncode != 0 and (has_error_output or not warnings):
        report.add_issue(
            ValidationSeverity.ERROR,
            f"{phase} failed: {_summarize_validator_output(output)}",
            path=str(report.file_path) if report.file_path else None,
            details=details,
            validation_category=validation_category,
            check_type=check_type,
        )
    elif has_error_output:
        report.add_issue(
            ValidationSeverity.WARNING,
            f"{phase} reported error-like output despite exit code 0: {_summarize_validator_output(output)}",
            path=str(report.file_path) if report.file_path else None,
            details=details,
            validation_category=validation_category,
            check_type=check_type,
        )
    else:
        if warnings:
            report.add_issue(
                ValidationSeverity.WARNING,
                f"{phase} reported warnings: {_summarize_validator_output(chr(10).join(warnings))}",
                path=str(report.file_path) if report.file_path else None,
                details=details,
                validation_category=validation_category,
                check_type=check_type,
            )

    if show_timing:
        typer.echo(f"  {phase}: {time.perf_counter() - start:.2f}s")


def _merge_report(target: ValidationReport, source: ValidationReport) -> None:
    target.issues.extend(source.issues)
    if source.has_errors:
        target.is_valid = False


def _validate_gene_review_cli(
    yaml_file: Path,
    schema_path: Path,
    check_best_practices: bool,
    check_goa: bool,
    check_references: bool,
    check_schema: bool,
    check_terms: bool,
    show_timing: bool = False,
    check_ontology: bool = False,
) -> ValidationReport:
    yaml_file = yaml_file.resolve()
    schema_path = schema_path.resolve()
    report = ValidationReport(file_path=yaml_file, is_valid=True)

    if not yaml_file.exists():
        report.add_issue(
            ValidationSeverity.ERROR,
            f"File not found: {yaml_file}",
            path=None,
            validation_category="FileValidator",
            check_type="file_exists",
        )
        return report

    project_root = get_project_root()

    if check_schema:
        _run_validation_command(
            report,
            "Schema validation",
            [
                *_tool_command("linkml-validate"),
                "--schema",
                str(schema_path),
                "--target-class",
                "GeneReview",
                str(yaml_file),
            ],
            "SchemaValidator",
            "linkml_validate",
            cwd=project_root,
            show_timing=show_timing,
        )

    if check_terms:
        # scripts/term_validate.sh only turns an ontology-service outage into exit
        # 97 (skip) or 96 (strict); every finding is then judged once, by the
        # shared policy in _report_term_validation. (The strict wrapper,
        # run_term_validator.sh, backs `just validate-terms` and is not used here:
        # running it and then re-judging its output would be two severity layers.)
        term_wrapper = project_root / "scripts" / "term_validate.sh"
        oak_config = project_root / "conf" / "oak_config.yaml"
        term_command = (
            [str(term_wrapper)]
            if term_wrapper.exists()
            else _tool_command("linkml-term-validator")
        )
        command = [
            *term_command,
            "validate-data",
            str(yaml_file),
            "-s",
            str(schema_path),
            "-t",
            "GeneReview",
            "--labels",
        ]
        if oak_config.exists():
            command.extend(["-c", str(oak_config)])
        _run_validation_command(
            report,
            "Term validation",
            command,
            "TermValidator",
            "linkml_term_validator",
            cwd=project_root,
            show_timing=show_timing,
            # One file per call: a retry on an outage is paid per file and cannot
            # short-circuit across files, so default to none (the helper's header
            # prescribes 0 for per-file loops); an explicit value still wins.
            env={
                **os.environ,
                "TERM_VALIDATE_RETRIES": os.environ.get("TERM_VALIDATE_RETRIES", "0"),
            },
        )

    if check_references:
        reference_wrapper = project_root / "scripts" / "run_reference_validator.sh"
        reference_config = project_root / "conf" / "reference_validator_config.yaml"
        reference_command = (
            [str(reference_wrapper)]
            if reference_wrapper.exists()
            else _tool_command("linkml-reference-validator")
        )
        command = [
            *reference_command,
            "validate",
            "data",
            str(yaml_file),
            "--schema",
            str(schema_path),
            "--target-class",
            "GeneReview",
        ]
        if reference_config.exists():
            command.extend(["--config", str(reference_config)])
        _run_validation_command(
            report,
            "Reference validation",
            command,
            "ReferenceValidator",
            "linkml_reference_validator",
            cwd=project_root,
            show_timing=show_timing,
        )

    if check_best_practices:
        try:
            best_practices_report = validate_gene_review(
                yaml_file,
                schema_path,
                check_best_practices=True,
                check_goa=check_goa,
                check_supporting_text=check_references,
                check_ontology=check_ontology,
            )
            _merge_report(report, best_practices_report)
        except Exception as e:
            report.add_issue(
                ValidationSeverity.ERROR,
                f"Best practices validation failed: {e}",
                path=str(yaml_file),
                validation_category="BestPracticeValidator",
                check_type="custom_rules",
            )

    return report


def _validate_rule_review_cli(
    yaml_file: Path,
    schema_path: Path,
    online: bool = False,
) -> ValidationReport:
    """Validate one rule review: LinkML schema, then receipt checks.

    ``online`` adds the receipt checks that query UniProt and QuickGO.
    """
    yaml_file = yaml_file.resolve()
    schema_path = schema_path.resolve()
    report = ValidationReport(file_path=yaml_file, is_valid=True)

    if not yaml_file.exists():
        report.add_issue(
            ValidationSeverity.ERROR,
            f"File not found: {yaml_file}",
            path=None,
            validation_category="FileValidator",
            check_type="file_exists",
        )
        return report

    project_root = get_project_root()
    _run_validation_command(
        report,
        "Schema validation",
        [
            *_tool_command("linkml-validate"),
            "--schema",
            str(schema_path),
            "--target-class",
            "RuleReview",
            str(yaml_file),
        ],
        "SchemaValidator",
        "linkml_validate",
        cwd=project_root,
    )

    from ai_gene_review.validation.rule_review_receipts import validate_rule_review_receipts

    validate_rule_review_receipts(yaml_file, report, online=online)

    return report


def _prepare_gene_review_worker(check_ontology: bool) -> None:
    """In a worker process, open the GO database afresh instead of sharing the parent's handle."""
    from ai_gene_review.validation.action_consistency import go_ancestors

    if check_ontology and multiprocessing.parent_process() is not None:
        go_ancestors.cache_clear()
        go_ancestors().load()


def _validate_multiple_files_cli(
    yaml_files: list[Path],
    schema_path: Path,
    check_best_practices: bool,
    check_goa: bool,
    check_references: bool,
    check_schema: bool,
    check_terms: bool,
    show_progress: bool = False,
    show_timing: bool = False,
    check_ontology: bool = False,
) -> BatchValidationReport:
    """Validate every file, split over processes when there are many, in input order."""
    from rich.progress import track

    from ai_gene_review.validation.parallel import ordered_map

    validate_one = partial(
        _validate_gene_review_cli,
        schema_path=schema_path,
        check_best_practices=check_best_practices,
        check_goa=check_goa,
        check_references=check_references,
        check_schema=check_schema,
        check_terms=check_terms,
        show_timing=show_timing,
        check_ontology=check_ontology,
    )
    reports = ordered_map(
        validate_one, yaml_files, _prepare_gene_review_worker, (check_ontology and check_best_practices,)
    )
    return BatchValidationReport(
        reports=list(
            track(
                reports,
                description="Validating files...",
                total=len(yaml_files),
                disable=not show_progress or len(yaml_files) < 2,
            )
        )
    )


@app.command("cafa-evaluate")
def cafa_evaluate(
    prediction_file: Annotated[
        Path,
        typer.Argument(
            help=(
                "Prediction TSV with columns: gene_id, go_id, label, aspect, "
                "score, rank. score is ignored; rank must be a precomputed "
                "integer bin. .gz is supported."
            )
        ),
    ],
    training_annotations: Annotated[
        Path,
        typer.Option(
            "--training",
            "-t",
            help="Pre-cutoff experimental annotations TSV.",
        ),
    ],
    new_annotations: Annotated[
        Path,
        typer.Option(
            "--new",
            "-n",
            help="Post-cutoff experimental annotations TSV used as the proxy test set.",
        ),
    ],
    curated_genes: Annotated[
        Path,
        typer.Option(
            "--genes",
            "-g",
            help="Curatable gene list with PAN-GO-style long IDs.",
        ),
    ],
    go_parents: Annotated[
        Optional[Path],
        typer.Option(
            "--parents",
            "-p",
            help="Optional GO all-parents lookup used to expand the training exclusion set.",
        ),
    ] = None,
    output: Annotated[
        Optional[Path],
        typer.Option("--output", "-o", help="Write metrics TSV to this path."),
    ] = None,
    max_rank: Annotated[
        int,
        typer.Option(
            "--max-rank",
            help=(
                "Evaluate threshold pools 1..MAX_RANK from precomputed "
                "PAN-GO decile ranks."
            ),
        ),
    ] = 10,
    no_header: Annotated[
        bool,
        typer.Option("--no-header", help="Omit the TSV header row."),
    ] = False,
):
    """Evaluate GO predictions with the PAN-GO CAFA-style metric.

    This reimplements the Human Functionome supplementary evaluation on prepared
    files: training annotations are excluded, post-cutoff experimental
    annotations are used as the proxy test set, and precision/recall are
    macro-averaged per protein. Prediction scores are ignored; rank must be a
    precomputed integer decile.
    """

    if max_rank < 1:
        typer.echo("Error: --max-rank must be at least 1", err=True)
        raise typer.Exit(code=1)

    for path in [prediction_file, training_annotations, new_annotations, curated_genes]:
        if not path.exists():
            typer.echo(f"Error: file not found: {path}", err=True)
            raise typer.Exit(code=1)
    if go_parents is not None and not go_parents.exists():
        typer.echo(f"Error: file not found: {go_parents}", err=True)
        raise typer.Exit(code=1)

    try:
        rows = evaluate_cafa_predictions(
            prediction_file,
            training_annotations,
            new_annotations,
            curated_genes,
            go_parents,
            thresholds=tuple(range(1, max_rank + 1)),
            threshold_fraction_denominator=10,
        )
        tsv = format_cafa_rows_tsv(rows, include_header=not no_header)
        if output:
            output.write_text(tsv)
            typer.echo(f"CAFA metrics written to: {output}")
        else:
            typer.echo(tsv, nl=False)
    except CafaInputError as e:
        typer.echo(f"Error: {e}", err=True)
        raise typer.Exit(code=1)


@app.command()
def validate(
    yaml_files: Annotated[list[Path], typer.Argument(help="YAML file(s) to validate")],
    schema: Annotated[
        Optional[Path],
        typer.Option(
            "--schema",
            "-s",
            help="Path to LinkML schema (uses default if not provided)",
        ),
    ] = None,
    verbose: Annotated[
        bool,
        typer.Option(
            "--verbose", "-v", help="Show detailed messages including warnings"
        ),
    ] = False,
    strict: Annotated[
        bool, typer.Option("--strict", help="Treat warnings as errors")
    ] = False,
    no_best_practices: Annotated[
        bool, typer.Option("--no-best-practices", help="Skip best practices checks")
    ] = False,
    no_schema: Annotated[
        bool, typer.Option("--no-schema", help="Skip LinkML schema validation")
    ] = False,
    terms: Annotated[
        bool,
        typer.Option(
            "--terms",
            help="Run ontology term/label validation with linkml-term-validator",
        ),
    ] = False,
    ontology_checks: Annotated[
        bool,
        typer.Option(
            "--ontology-checks",
            help=(
                "Run best-practice checks that need the GO hierarchy (e.g. ancestor/"
                "descendant action-consistency rules). Implied by --terms."
            ),
        ),
    ] = False,
    no_goa: Annotated[
        bool, typer.Option("--no-goa", help="Skip GOA validation")
    ] = False,
    no_references: Annotated[
        bool,
        typer.Option(
            "--no-references",
            "--no-supporting-text",
            help="Skip reference title and supporting_text validation",
        ),
    ] = False,
    tsv_output: Annotated[
        Optional[Path],
        typer.Option(
            "--tsv-output",
            help="Output validation results to TSV file with categorized issues",
        ),
    ] = None,
    show_timing: Annotated[
        bool, typer.Option("--show-timing", help="Show timing information for validation steps")
    ] = False,
):
    """Validate gene review YAML files.

    By default this runs strict LinkML schema validation, reference validation
    for publication titles and supporting_text snippets, and custom
    best-practices checks. Use --terms to also run ontology term/label
    validation.

    Examples:
        ai-gene-review validate genes/human/CFAP300/CFAP300-ai-review.yaml
        ai-gene-review validate genes/human/*/*.yaml
        ai-gene-review validate test.yaml --schema custom_schema.yaml --verbose
        ai-gene-review validate test.yaml --terms
        ai-gene-review validate test.yaml --strict  # Fail on warnings too
    """
    # Handle glob patterns
    all_files = []
    for pattern in yaml_files:
        if "*" in str(pattern):
            # It's a glob pattern
            from glob import glob

            matched = glob(str(pattern), recursive=True)
            all_files.extend(
                [Path(f) for f in matched if f.endswith(".yaml") or f.endswith(".yml")]
            )
        else:
            all_files.append(pattern)

    if not all_files:
        typer.echo("No files found to validate", err=True)
        raise typer.Exit(code=1)

    check_best_practices = not no_best_practices
    check_goa = not no_goa
    check_references = not no_references
    check_schema = not no_schema
    check_ontology = terms or ontology_checks
    if check_ontology and check_best_practices:
        # Fail fast, before any file: per-file errors would hide a missing ontology
        # behind thousands of identical failures.
        from ai_gene_review.validation.action_consistency import go_ancestors

        go_ancestors().load()
    schema_path = Path(schema).resolve() if schema else get_schema_path()

    # Validate single file or multiple files
    if len(all_files) == 1:
        yaml_file = all_files[0]
        typer.echo(f"Validating {yaml_file}...")

        report = _validate_gene_review_cli(
            yaml_file,
            schema_path,
            check_best_practices,
            check_goa,
            check_references,
            check_schema,
            terms,
            show_timing=show_timing,
            check_ontology=check_ontology,
        )

        # Determine status symbol and color
        if report.is_valid and not (strict and report.has_warnings):
            status = "✓ Valid"
            if report.has_warnings:
                status += f" (with {report.warning_count} warnings)"
            typer.echo(status)
        else:
            typer.echo(
                "✗ Invalid" if report.has_errors else "⚠ Warnings found", err=True
            )

        # Show issues based on verbosity
        if report.issues:
            if verbose:
                # Show all issues
                for issue in report.issues:
                    _print_issue(issue)
            else:
                # Show only errors and first few warnings
                errors_shown = 0
                warnings_shown = 0

                for issue in report.issues:
                    if issue.severity == ValidationSeverity.ERROR:
                        _print_issue(issue)
                        errors_shown += 1
                    elif (
                        issue.severity == ValidationSeverity.WARNING
                        and warnings_shown < 3
                    ):
                        _print_issue(issue)
                        warnings_shown += 1

                remaining_warnings = report.warning_count - warnings_shown
                if remaining_warnings > 0:
                    typer.echo(
                        f"  ... and {remaining_warnings} more warnings (use --verbose to see all)",
                        err=True,
                    )

        # Write TSV output if requested
        if tsv_output:
            try:
                from ai_gene_review.validation.validation_report import BatchValidationReport
                # Create a batch report with single file for TSV output
                batch_report = BatchValidationReport(reports=[report])
                batch_report.write_tsv(str(tsv_output))
                typer.echo(f"TSV output written to: {tsv_output}")
            except Exception as e:
                typer.echo(f"Error writing TSV output: {e}", err=True)

        # Exit code based on validation result and strict mode
        if not report.is_valid or (strict and report.has_warnings):
            raise typer.Exit(code=1)

    else:
        # Multiple files
        typer.echo(f"Validating {len(all_files)} files...")

        batch_report = _validate_multiple_files_cli(
            all_files,
            schema_path,
            check_best_practices,
            check_goa,
            check_references,
            check_schema,
            terms,
            show_progress=True,  # Enable progress bar for multiple files
            show_timing=show_timing,
            check_ontology=check_ontology,
        )

        # Show summary
        typer.echo(batch_report.summary())

        # Write TSV output if requested
        if tsv_output:
            try:
                batch_report.write_tsv(str(tsv_output))
                typer.echo(f"TSV output written to: {tsv_output}")
            except Exception as e:
                typer.echo(f"Error writing TSV output: {e}", err=True)

        # Show details for invalid files if verbose
        if verbose and batch_report.invalid_files > 0:
            typer.echo("\nDetailed issues:")
            for report in batch_report.get_invalid_reports():
                if report.file_path:
                    typer.echo(f"\n{report.file_path}:")
                    for issue in report.issues:
                        _print_issue(issue, indent="  ")

        # Exit with error if any files are invalid (or have warnings in strict mode)
        if batch_report.invalid_files > 0:
            raise typer.Exit(code=1)
        elif strict and batch_report.files_with_warnings > 0:
            typer.echo("Failing due to warnings (--strict mode)", err=True)
            raise typer.Exit(code=1)


@app.command()
def compliance(
    yaml_files: Annotated[list[Path], typer.Argument(help="YAML file(s) to analyze")],
    schema: Annotated[
        Optional[Path],
        typer.Option(
            "--schema",
            "-s",
            help="Path to LinkML schema (uses default if not provided)",
        ),
    ] = None,
    tsv_output: Annotated[
        Optional[Path],
        typer.Option(
            "--tsv-output",
            help="Output compliance results to TSV file (default: stdout)",
        ),
    ] = None,
    config: Annotated[
        Optional[Path],
        typer.Option(
            "--config", "-c", help="QC policy YAML (defaults to packaged gene policy)"
        ),
    ] = None,
    schema_only: Annotated[
        bool,
        typer.Option(help="Use raw schema recommendations without contextual rules"),
    ] = False,
    summary_output: Annotated[
        Optional[Path],
        typer.Option(help="Write per-file weighted scores and threshold counts as TSV"),
    ] = None,
    json_output: Annotated[
        Optional[Path],
        typer.Option(
            help="Write complete reports, including applicable denominators, as JSON"
        ),
    ] = None,
    dashboard_dir: Annotated[
        Optional[Path],
        typer.Option(
            help="Generate an HTML dashboard from the same contextual reports"
        ),
    ] = None,
    fail_on_threshold: Annotated[
        bool, typer.Option(help="Exit nonzero when configured thresholds are missed")
    ] = False,
):
    """Analyze configurable evidence-aware compliance (advisory by default)."""
    import json
    from ai_gene_review.compliance import (
        GeneComplianceAnalyzer,
        GeneQCConfig,
        default_config_path,
    )

    if config is not None and schema_only:
        raise typer.BadParameter("--config and --schema-only are mutually exclusive")
    all_files: list[Path] = []
    for pattern in yaml_files:
        if "*" in str(pattern):
            from glob import glob

            matched = glob(str(pattern), recursive=True)
            all_files.extend(
                [Path(f) for f in matched if f.endswith(".yaml") or f.endswith(".yml")]
            )
        else:
            all_files.append(pattern)

    if not all_files:
        typer.echo("No files found to analyze", err=True)
        raise typer.Exit(code=1)

    schema_path = schema or get_schema_path()
    policy_path = config or default_config_path()
    policy = GeneQCConfig() if schema_only else GeneQCConfig.from_yaml(policy_path)
    analyzer = GeneComplianceAnalyzer(schema_path, policy)

    rows: list[tuple[str, str, str, str]] = []
    reports = []
    for yaml_file in all_files:
        report = analyzer.analyze_file(yaml_file)
        report.config_path = None if schema_only else str(policy_path)
        reports.append(report)
        for path_score in report.path_scores:
            for slot_score in path_score.slot_scores:
                if slot_score.populated == 0:
                    if path_score.path == "(root)":
                        slot_path = slot_score.slot_name
                    else:
                        slot_path = f"{path_score.path}.{slot_score.slot_name}"
                    rows.append(
                        (
                            str(yaml_file),
                            slot_path,
                            slot_score.slot_name,
                            path_score.parent_class,
                        )
                    )

    output_lines = ["file_path\tpath\tslot_name\tparent_class"]
    output_lines.extend("\t".join(row) for row in rows)

    if tsv_output:
        tsv_output.parent.mkdir(parents=True, exist_ok=True)
        tsv_output.write_text("\n".join(output_lines) + "\n")
    else:
        typer.echo("\n".join(output_lines))

    if summary_output:
        summary_output.parent.mkdir(parents=True, exist_ok=True)
        lines = [
            "file_path\tglobal_compliance\tweighted_compliance\ttotal_checks\ttotal_populated\tthreshold_violations"
        ]
        lines.extend(
            f"{r.file_path}\t{r.global_compliance:.2f}\t{r.weighted_compliance:.2f}\t{r.total_checks}\t{r.total_populated}\t{len(r.threshold_violations)}"
            for r in reports
        )
        summary_output.write_text("\n".join(lines) + "\n")
    if json_output:
        json_output.parent.mkdir(parents=True, exist_ok=True)
        json_output.write_text(
            json.dumps([r.model_dump(mode="json") for r in reports], indent=2) + "\n"
        )
    if dashboard_dir:
        from linkml_data_qc.html_dashboard import generate_html_dashboard_multi

        generate_html_dashboard_multi(reports, dashboard_dir)
    if fail_on_threshold and any(r.threshold_violations for r in reports):
        raise typer.Exit(code=1)


def _print_issue(issue, indent="  "):
    """Helper to print a validation issue with appropriate formatting."""
    symbol = {
        ValidationSeverity.ERROR: "✗",
        ValidationSeverity.WARNING: "⚠",
        ValidationSeverity.INFO: "ℹ",
    }.get(issue.severity, "•")

    err = issue.severity in [ValidationSeverity.ERROR, ValidationSeverity.WARNING]
    typer.echo(f"{indent}{symbol} {issue}", err=err)


@app.command()
def fetch_pmid(
    pmids: Annotated[
        list[str], typer.Argument(help="PMID(s) to fetch (e.g., PMID:12345 or 12345)")
    ],
    output_dir: Annotated[
        Optional[Path],
        typer.Option(
            "--output-dir", "-o", help="Output directory for cached publications"
        ),
    ] = None,
    force: Annotated[
        bool, typer.Option("--force", "-f", help="Force re-download even if cached")
    ] = False,
    delay: Annotated[
        float, typer.Option("--delay", "-d", help="Delay between requests in seconds")
    ] = 0.5,
):
    """Fetch and cache PubMed/PMC publications.

    Examples:
        ai-gene-review fetch-pmid PMID:29727692
        ai-gene-review fetch-pmid 29727692 29727693
        ai-gene-review fetch-pmid PMID:12345 --output-dir ./publications
    """
    output_dir = output_dir or Path("publications")

    typer.echo(f"Fetching {len(pmids)} publication(s)...")
    success_count = cache_publications(pmids, output_dir, force, delay)

    if success_count == len(pmids):
        typer.echo(f"✓ Successfully cached all {success_count} publications")
    else:
        typer.echo(f"⚠ Cached {success_count}/{len(pmids)} publications", err=True)
        if success_count < len(pmids):
            raise typer.Exit(code=1)


@app.command()
def fetch_pmids_from_file(
    input_file: Annotated[
        Path, typer.Argument(help="File containing PMIDs (one per line)")
    ],
    output_dir: Annotated[
        Optional[Path], typer.Option("--output-dir", "-o", help="Output directory")
    ] = None,
    force: Annotated[
        bool, typer.Option("--force", "-f", help="Force re-download even if cached")
    ] = False,
    delay: Annotated[
        float, typer.Option("--delay", "-d", help="Delay between requests")
    ] = 0.5,
):
    """Fetch publications from a file of PMIDs.

    File format:
    PMID:12345
    29727692
    # Comments are ignored
    """
    if not input_file.exists():
        typer.echo(f"Error: Input file {input_file} not found", err=True)
        raise typer.Exit(code=1)

    output_dir = output_dir or Path("publications")

    # Read PMIDs from file
    pmids = []
    with open(input_file) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                pmids.append(line)

    if not pmids:
        typer.echo("No PMIDs found in file", err=True)
        raise typer.Exit(code=1)

    typer.echo(f"Found {len(pmids)} PMIDs to fetch")

    success_count = cache_publications(pmids, output_dir, force, delay)

    if success_count == len(pmids):
        typer.echo(f"✓ Successfully cached all {success_count} publications")
    else:
        typer.echo(f"⚠ Cached {success_count}/{len(pmids)} publications", err=True)
        raise typer.Exit(code=1)


@app.command()
def validate_goa(
    yaml_file: Annotated[
        Path, typer.Argument(help="Gene review YAML file to validate")
    ],
    goa_file: Annotated[
        Optional[Path],
        typer.Option(
            "--goa", "-g", help="GOA TSV file (auto-detected if not provided)"
        ),
    ] = None,
    strict: Annotated[
        bool, typer.Option("--strict", help="Fail on evidence type mismatches")
    ] = False,
    verbose: Annotated[
        bool, typer.Option("--verbose", "-v", help="Show detailed validation results")
    ] = False,
    show_all: Annotated[
        bool, typer.Option("--show-all", help="Show all mismatches, not just first few")
    ] = False,
):
    """Validate that existing_annotations match the GOA source file.

    This command checks that the annotations in the YAML file match what's
    in the GOA (Gene Ontology Annotation) source file.

    Examples:
        ai-gene-review validate-goa genes/human/CFAP300/CFAP300-ai-review.yaml
        ai-gene-review validate-goa genes/human/RBFOX3/RBFOX3-ai-review.yaml --verbose
        ai-gene-review validate-goa test.yaml --goa custom-goa.tsv --strict
    """
    yaml_file = Path(yaml_file)

    if not yaml_file.exists():
        typer.echo(f"Error: YAML file not found: {yaml_file}", err=True)
        raise typer.Exit(code=1)

    # Initialize validator
    validator = GOAValidator()
    validator.strict_mode = strict

    # Validate against GOA
    typer.echo(f"Validating {yaml_file.name} against GOA file...")
    result = validator.validate_against_goa(yaml_file, goa_file)

    # Show summary
    summary = validator.get_summary(result)

    if result.is_valid:
        typer.echo(summary)
    else:
        typer.echo(summary, err=True)

    # Show detailed results if verbose or show_all
    if (verbose or show_all) and not result.is_valid:
        typer.echo("\nDetailed validation results:")

        if result.missing_in_yaml:
            typer.echo(
                f"\n{len(result.missing_in_yaml)} annotations in GOA but not in YAML:"
            )
            limit = None if show_all else 10  # Show all or just first 10
            for i, ann in enumerate(
                result.missing_in_yaml[:limit] if limit else result.missing_in_yaml
            ):
                typer.echo(
                    f"  {i + 1}. {ann.go_id} ({ann.go_term}) - {ann.evidence_code} - {ann.reference}"
                )
            if limit and len(result.missing_in_yaml) > limit:
                typer.echo(
                    f"  ... and {len(result.missing_in_yaml) - limit} more (use --show-all to see all)"
                )

        if result.missing_in_goa:
            typer.echo(
                f"\n{len(result.missing_in_goa)} annotations in YAML but not in GOA:"
            )
            limit = None if show_all else 10  # Show all or just first 10
            for i, yaml_ann in enumerate(
                result.missing_in_goa[:limit] if limit else result.missing_in_goa
            ):
                go_id = yaml_ann.get("term", {}).get("id", "unknown")
                label = yaml_ann.get("term", {}).get("label", "unknown")
                evidence = yaml_ann.get("evidence_type", "unknown")
                ref = yaml_ann.get("original_reference_id", "unknown")
                typer.echo(f"  {i + 1}. {go_id} ({label}) - {evidence} - {ref}")
            if limit and len(result.missing_in_goa) > limit:
                typer.echo(
                    f"  ... and {len(result.missing_in_goa) - limit} more (use --show-all to see all)"
                )

        if result.mismatched_labels:
            typer.echo(f"\n{len(result.mismatched_labels)} label mismatches:")
            for go_id, yaml_label, goa_label in result.mismatched_labels:
                typer.echo(f"  - {go_id}:")
                typer.echo(f"    YAML: '{yaml_label}'")
                typer.echo(f"    GOA:  '{goa_label}'")

        if result.mismatched_evidence:
            typer.echo(f"\n{len(result.mismatched_evidence)} evidence type mismatches:")
            for go_id, yaml_ev, goa_ev in result.mismatched_evidence:
                typer.echo(f"  - {go_id}:")
                typer.echo(f"    YAML: '{yaml_ev}'")
                typer.echo(f"    GOA:  '{goa_ev}'")

    # Exit with error if validation failed
    if not result.is_valid:
        raise typer.Exit(code=1)


@app.command()
def seed_goa(
    yaml_file: Annotated[Path, typer.Argument(help="Gene review YAML file to update")],
    goa_file: Annotated[
        Optional[Path],
        typer.Option(
            "--goa", "-g", help="GOA TSV file (auto-detected if not provided)"
        ),
    ] = None,
    output: Annotated[
        Optional[Path],
        typer.Option(
            "--output", "-o", help="Output file (overwrites input if not specified)"
        ),
    ] = None,
    dry_run: Annotated[
        bool,
        typer.Option(
            "--dry-run", help="Show what would be added without modifying files"
        ),
    ] = False,
    fetch_titles: Annotated[
        bool,
        typer.Option(
            "--fetch-titles/--no-fetch-titles",
            help="Fetch actual titles from PubMed (default: True)",
        ),
    ] = True,
):
    """Seed missing GOA annotations into a gene review YAML file.

    This command adds any annotations from the GOA file that are missing
    from the YAML file. It does NOT overwrite existing annotations.
    The review sections are left empty for AI to fill in later.

    Examples:
        ai-gene-review seed-goa genes/human/JAK1/JAK1-ai-review.yaml
        ai-gene-review seed-goa test.yaml --goa custom-goa.tsv --output updated.yaml
        ai-gene-review seed-goa test.yaml --dry-run  # Preview changes
    """
    yaml_file = Path(yaml_file)

    if not yaml_file.exists() and not dry_run:
        typer.echo(f"Warning: YAML file not found: {yaml_file}", err=True)
        typer.echo("A new file will be created with seeded annotations.")

    # Initialize validator
    validator = GOAValidator()

    # Validation permits historical source collapse. Always ask the seeder what
    # needs expansion/backfill instead of treating validation success as a no-op.
    typer.echo(f"Checking {yaml_file.name} for missing annotations and source metadata...")

    # Perform the seeding
    try:
        if dry_run:
            with TemporaryDirectory(prefix="aigr-seed-preview-") as preview_dir:
                added, _, refs, qualifiers, sources = validator.seed_missing_annotations(
                    yaml_file, goa_file, Path(preview_dir) / "preview.yaml",
                    fetch_titles=False,
                )
            typer.echo(
                f"Would add {added} annotations and {refs} references; "
                f"backfill {qualifiers} qualifiers and {sources} supporting-entity lists."
            )
            typer.echo("--dry-run specified, no changes will be made")
            return

        (
            added_count,
            output_path,
            refs_added,
            qualifiers_backfilled,
            supporting_entities_backfilled,
        ) = (
            validator.seed_missing_annotations(
                yaml_file, goa_file, output, fetch_titles=fetch_titles
            )
        )

        if (
            added_count > 0
            or refs_added > 0
            or qualifiers_backfilled > 0
            or supporting_entities_backfilled > 0
        ):
            parts = []
            if added_count > 0:
                parts.append(f"{added_count} annotations")
            if refs_added > 0:
                parts.append(f"{refs_added} references")
            if qualifiers_backfilled > 0:
                parts.append(f"qualifiers on {qualifiers_backfilled} annotations")
            if supporting_entities_backfilled > 0:
                parts.append(
                    "supporting entities on "
                    f"{supporting_entities_backfilled} annotations"
                )
            typer.echo(f"\n✓ Successfully added {' and '.join(parts)} to {output_path}")
            typer.echo("\nNote: Review sections left empty for AI to complete")
        else:
            typer.echo("\n✓ No annotations added (all GOA annotations already present)")

    except (ValueError, FileNotFoundError) as e:
        typer.echo(f"Error: {e}", err=True)
        raise typer.Exit(code=1)


@app.command()
def backfill_isoforms(
    yaml_file: Annotated[Path, typer.Argument(help="Gene review YAML file to update")],
    goa_file: Annotated[
        Optional[Path],
        typer.Option(
            "--goa", "-g", help="GOA TSV file (auto-detected if not provided)"
        ),
    ] = None,
    dry_run: Annotated[
        bool,
        typer.Option(
            "--dry-run", help="Show what would be updated without modifying files"
        ),
    ] = False,
):
    """Backfill isoform field on existing annotations from GOA data.

    This migration command adds the 'isoform' field to existing annotations
    that match isoform-specific annotations in the GOA file. It does NOT
    modify annotations that already have an isoform field.

    Use this to update existing gene reviews after the isoform tracking
    feature was added.

    Examples:
        ai-gene-review backfill-isoforms genes/human/WT1/WT1-ai-review.yaml
        ai-gene-review backfill-isoforms test.yaml --goa custom-goa.tsv
        ai-gene-review backfill-isoforms test.yaml --dry-run  # Preview changes
    """
    yaml_file = Path(yaml_file)

    if not yaml_file.exists():
        typer.echo(f"Error: YAML file not found: {yaml_file}", err=True)
        raise typer.Exit(code=1)

    # Initialize validator
    validator = GOAValidator()

    if dry_run:
        # Just show what would be updated
        try:
            goa_path = goa_file
            if goa_path is None:
                yaml_stem = yaml_file.stem
                if yaml_stem.endswith("-ai-review"):
                    gene_name = yaml_stem[:-10]
                    goa_path = yaml_file.parent / f"{gene_name}-goa.tsv"

            goa_annotations = validator.parse_goa_file(goa_path)
            isoform_anns = [a for a in goa_annotations if a.isoform]

            if not isoform_anns:
                typer.echo("No isoform-specific annotations found in GOA file")
                return

            typer.echo(f"Found {len(isoform_anns)} isoform-specific annotations in GOA:")
            for ann in isoform_anns:
                typer.echo(f"  {ann.go_id} ({ann.evidence_code}, {ann.reference}) -> {ann.isoform}")

            typer.echo("\nUse without --dry-run to apply these updates")
        except (ValueError, FileNotFoundError) as e:
            typer.echo(f"Error: {e}", err=True)
            raise typer.Exit(code=1)
        return

    try:
        updated_count, output_path = validator.backfill_isoforms(yaml_file, goa_file)

        if updated_count > 0:
            typer.echo(f"✓ Updated {updated_count} annotations with isoform info in {output_path}")
        else:
            typer.echo("✓ No annotations needed isoform updates")

    except (ValueError, FileNotFoundError) as e:
        typer.echo(f"Error: {e}", err=True)
        raise typer.Exit(code=1)


@app.command()
def backfill_record_sections(
    paths: Annotated[
        Optional[list[Path]],
        typer.Argument(help="Review YAML files or directories (default: genes/)"),
    ] = None,
    fix: Annotated[
        bool,
        typer.Option("--fix", help="Also rewrite existing values that disagree with the cited file"),
    ] = False,
    dry_run: Annotated[
        bool,
        typer.Option("--dry-run", help="Report what would change without writing files"),
    ] = False,
):
    """Fill record_section on quotes from cached UniProt flat files.

    Each supporting_text quoting a file:...-uniprot.txt record gets the
    section(s) of the record it comes from (e.g. CC:CAUTION, CC:FUNCTION,
    FT:BINDING, DR:Pfam). Only the new lines are written; the rest of each
    file is left as it was. Existing values are kept unless --fix is given.

    Examples:
        ai-gene-review backfill-record-sections genes/human/TP53/TP53-ai-review.yaml
        ai-gene-review backfill-record-sections genes/human --dry-run
        ai-gene-review backfill-record-sections --fix
    """
    from ai_gene_review.tools.backfill_record_sections import backfill_file, review_files

    files = review_files(paths or [Path("genes")])
    counts = ("added", "fixed", "mismatched", "unlocated", "unsearchable", "ambiguous", "unplaceable")
    totals = dict.fromkeys(("files",) + counts, 0)
    failed: list[Path] = []
    for f in files:
        try:
            r = backfill_file(f, fix=fix, dry_run=dry_run)
        except ValueError as e:  # the edit would change more than record_section: skip this file
            typer.echo(f"{f}: skipped, {e}", err=True)
            failed.append(f)
            continue
        totals["files"] += int(r.changed)
        for key in counts:
            totals[key] += getattr(r, key)
        if r.changed or r.mismatched:
            typer.echo(f"{f}: added {r.added}, fixed {r.fixed}, mismatched {r.mismatched}")
    verb = "would update" if dry_run else "updated"
    typer.echo(
        f"{verb} {totals['files']} of {len(files)} files: added {totals['added']}, "
        f"fixed {totals['fixed']}; left {totals['mismatched']} mismatched, "
        f"{totals['unlocated']} not located in the cited file, "
        f"{totals['unsearchable']} with nothing searchable, "
        f"{totals['ambiguous']} in more than one section, {totals['unplaceable']} unplaceable"
    )
    if failed:
        typer.echo(f"{len(failed)} file(s) skipped because the edit was unsafe", err=True)
        raise typer.Exit(code=1)


@app.command()
def backfill_qualifiers(
    yaml_file: Annotated[Path, typer.Argument(help="Gene review YAML file to update")],
    goa_file: Annotated[
        Optional[Path],
        typer.Option(
            "--goa", "-g", help="GOA TSV file (auto-detected if not provided)"
        ),
    ] = None,
    dry_run: Annotated[
        bool,
        typer.Option(
            "--dry-run", help="Show what would be updated without modifying files"
        ),
    ] = False,
):
    """Backfill GOA qualifier values on existing annotations from GOA data.

    Does NOT modify annotations that already have a qualifier field.

    Examples:
        ai-gene-review backfill-qualifiers genes/yeast/SET1/SET1-ai-review.yaml
        ai-gene-review backfill-qualifiers test.yaml --goa custom-goa.tsv
        ai-gene-review backfill-qualifiers test.yaml --dry-run
    """
    yaml_file = Path(yaml_file)

    if not yaml_file.exists():
        typer.echo(f"Error: YAML file not found: {yaml_file}", err=True)
        raise typer.Exit(code=1)

    validator = GOAValidator()

    if dry_run:
        try:
            goa_path = goa_file
            if goa_path is None:
                yaml_stem = yaml_file.stem
                if yaml_stem.endswith("-ai-review"):
                    gene_name = yaml_stem[:-10]
                    goa_path = yaml_file.parent / f"{gene_name}-goa.tsv"
                else:
                    typer.echo("Error: Could not derive GOA file path", err=True)
                    raise typer.Exit(code=1)

            goa_annotations = validator.parse_goa_file(goa_path)
            qualified = [
                (a, qualifier)
                for a in goa_annotations
                if (qualifier := validator._parse_qualifier(a.qualifier))
            ]
            if not qualified:
                typer.echo("No recognized qualifiers found in GOA file")
                return

            typer.echo(f"Found {len(qualified)} GOA annotations with recognized qualifiers:")
            for ann, qualifier in qualified:
                typer.echo(
                    f"  {qualifier} {ann.go_id} {ann.go_term} "
                    f"({ann.evidence_code}, {ann.reference})"
                )

            typer.echo("\nUse without --dry-run to apply these updates")
        except (ValueError, FileNotFoundError) as e:
            typer.echo(f"Error: {e}", err=True)
            raise typer.Exit(code=1)
        return

    try:
        updated_count, output_path = validator.backfill_qualifiers(yaml_file, goa_file)

        if updated_count > 0:
            typer.echo(f"Updated {updated_count} annotations with qualifier info in {output_path}")
        else:
            typer.echo("No annotations needed qualifier updates")

    except (ValueError, FileNotFoundError) as e:
        typer.echo(f"Error: {e}", err=True)
        raise typer.Exit(code=1)


@app.command()
def fetch_gene_pmids(
    organism: Annotated[str, typer.Argument(help="Organism name")],
    gene: Annotated[str, typer.Argument(help="Gene symbol")],
    output_dir: Annotated[
        Optional[Path], typer.Option("--output-dir", "-o", help="Output directory")
    ] = None,
    force: Annotated[
        bool, typer.Option("--force", "-f", help="Force re-download even if cached")
    ] = False,
    delay: Annotated[
        float, typer.Option("--delay", "-d", help="Delay between requests")
    ] = 0.5,
):
    """Fetch all PMIDs referenced in a gene's review file.

    Example:
        ai-gene-review fetch-gene-pmids human CFAP300
    """
    output_dir = output_dir or Path("publications")

    # Construct path to gene review file
    review_file = Path("genes") / organism / gene / f"{gene}-ai-review.yaml"

    if not review_file.exists():
        typer.echo(f"Error: Review file not found: {review_file}", err=True)
        typer.echo(
            f"Hint: Run 'ai-gene-review fetch-gene {organism} {gene}' first", err=True
        )
        raise typer.Exit(code=1)

    # Extract PMIDs from the review file
    pmids = extract_pmids_from_yaml(review_file)

    if not pmids:
        typer.echo(f"No PMIDs found in {review_file}")
        return

    typer.echo(f"Found {len(pmids)} PMIDs in {gene} review file")
    for pmid in pmids:
        typer.echo(f"  - PMID:{pmid}")

    success_count = cache_publications(pmids, output_dir, force, delay)

    if success_count == len(pmids):
        typer.echo(f"✓ Successfully cached all {success_count} publications for {gene}")
    else:
        typer.echo(f"⚠ Cached {success_count}/{len(pmids)} publications", err=True)


@app.command()
def mark_invalid_pmids(
    yaml_file: Annotated[Path, typer.Argument(help="Gene review YAML file to update")],
    pmids: Annotated[
        List[str],
        typer.Argument(help="PMIDs to mark as invalid (e.g., PMID:12345 or 12345)"),
    ],
    output: Annotated[
        Optional[Path],
        typer.Option(
            "--output", "-o", help="Output file (overwrites input if not specified)"
        ),
    ] = None,
):
    """Mark PMIDs as invalid when they can't be retrieved from PubMed.

    This command adds is_invalid: true to references that can't be retrieved,
    preventing future validation warnings.

    Examples:
        ai-gene-review mark-invalid-pmids genes/human/JAK1/JAK1-ai-review.yaml PMID:34521819
        ai-gene-review mark-invalid-pmids test.yaml 34521819 12345 --output updated.yaml
    """
    from ai_gene_review.utils.pmid_utils import mark_invalid_pmids

    yaml_file = Path(yaml_file)

    if not yaml_file.exists():
        typer.echo(f"Error: File not found: {yaml_file}", err=True)
        raise typer.Exit(code=1)

    typer.echo(f"Marking {len(pmids)} PMID(s) as invalid in {yaml_file.name}...")

    try:
        count = mark_invalid_pmids(yaml_file, pmids, output)

        if count > 0:
            output_path = output or yaml_file
            typer.echo(f"✓ Marked {count} reference(s) as invalid in {output_path}")
            typer.echo("\nThese PMIDs will be skipped during future validations.")
        else:
            typer.echo(
                "No references were updated (PMIDs not found or already marked invalid)"
            )
    except Exception as e:
        typer.echo(f"Error: {e}", err=True)
        raise typer.Exit(code=1)


@app.command()
def refresh_publications(
    count: Annotated[
        Optional[int],
        typer.Option(
            "--count", "-c", help="Number of publications to process (default: all)"
        ),
    ] = None,
    delay: Annotated[
        float, typer.Option("--delay", "-d", help="Delay between requests in seconds")
    ] = 1.0,
    publications_dir: Annotated[
        Path, typer.Option("--dir", help="Publications directory")
    ] = Path("publications"),
    show_summary: Annotated[
        bool,
        typer.Option("--summary", help="Show summary of publications cache status"),
    ] = False,
    show_candidates: Annotated[
        int,
        typer.Option(
            "--show-candidates",
            help="Show sample of publications needing refresh (specify number)",
        ),
    ] = 0,
    force_all: Annotated[
        bool,
        typer.Option("--force-all", help="Force refresh ALL publications, not just those missing full text"),
    ] = False,
):
    """Refresh publications cache for PMC articles with missing full text.

    Identifies PMC articles that lack full text content and attempts to re-fetch
    them using enhanced retrieval methods (HTML and PDF fallbacks). This addresses
    cases where:

    - Articles became available since initial fetch
    - Enhanced system can retrieve content that XML-only approach missed
    - PMC access policies have relaxed over time
    - Better parsing of existing content formats is available

    Expected success rates:
    - Overall: ~90% for articles with PMC IDs
    - Recent articles (2010+): ~95% success
    - Older articles (pre-2010): ~80% success

    Examples:
        ai-gene-review refresh-publications --count 50 --delay 1.0
        ai-gene-review refresh-publications --summary
        ai-gene-review refresh-publications --show-candidates 10
    """
    # Show summary if requested
    if show_summary:
        summary = get_refresh_summary(publications_dir)
        typer.echo("Publications Cache Refresh Status:")
        typer.echo(f"  Total PMC articles: {summary['total_pmc_articles']}")
        typer.echo(f"  Need refresh: {summary['need_refresh']}")
        typer.echo(f"  Estimated success: ~{summary['estimated_success']} articles")
        typer.echo(f"  Expected success rate: {summary['success_rate_estimate']:.0%}")
        return

    # Show candidates if requested
    if show_candidates > 0:
        candidates = find_pmc_candidates(publications_dir)
        typer.echo("Sample of publications needing full text refresh:")
        for i, candidate in enumerate(candidates[:show_candidates]):
            typer.echo(f"  {candidate['file']} ({candidate['pmcid']})")
        if len(candidates) > show_candidates:
            typer.echo(f"  ... and {len(candidates) - show_candidates} more")
        return

    # Find candidates for refresh
    typer.echo("Scanning publications folder...")
    
    if force_all:
        # Get ALL publications for forced refresh
        import re
        
        candidates = []
        for file_path in sorted(publications_dir.glob("PMID_*.md")):
            match = re.match(r"PMID_(\d+)\.md", file_path.name)
            if match:
                pmid = match.group(1)
                candidates.append({
                    'pmid': pmid,
                    'file': file_path.name,
                    'pmcid': None,  # Will be determined during refresh
                    'full_text_available': False,  # Force refresh regardless
                    'has_full_text_section': False
                })
        
        if not candidates:
            typer.echo("No publication files found.")
            return
            
        typer.echo(f"Found {len(candidates)} publications to force refresh.")
    else:
        # Normal mode: only get candidates missing full text
        candidates = find_pmc_candidates(publications_dir)
        
        if not candidates:
            typer.echo("No candidates found for refresh.")
            return
        
        typer.echo(
            f"Found {len(candidates)} publications with PMC IDs but missing full text."
        )

    # Determine how many to process
    if count is None:
        total_to_process = len(candidates)
        typer.echo("Processing ALL publications...")
    else:
        total_to_process = min(count, len(candidates))
        typer.echo(f"Processing batch of {total_to_process} publications...")

    # Perform refresh
    stats = refetch_publications(
        candidates, max_requests=count, delay=delay, publications_dir=publications_dir
    )

    # Print summary
    typer.echo("=" * 60)
    typer.echo("REFRESH SUMMARY")
    typer.echo("=" * 60)
    typer.echo(f"Processed: {stats['processed']}")
    typer.echo(f"Success (full text retrieved): {stats['success']}")
    typer.echo(f"Failed (still no full text): {stats['failed']}")

    if stats["processed"] > 0:
        success_rate = stats["success"] / stats["processed"] * 100
        typer.echo(f"Success rate: {success_rate:.1f}%")

    typer.echo("\nRefresh complete!")


@app.command()
def warm_publications(
    limit: Annotated[
        Optional[int],
        typer.Option("--limit", "-l", help="Maximum records to attempt this run"),
    ] = None,
    delay: Annotated[
        float, typer.Option("--delay", "-d", help="Delay between records in seconds")
    ] = 0.3,
    publications_dir: Annotated[
        Path, typer.Option("--dir", help="Publications directory")
    ] = Path("publications"),
    dry_run: Annotated[
        bool,
        typer.Option("--dry-run", help="List candidates without network or file changes"),
    ] = False,
    providers: Annotated[
        Optional[str],
        typer.Option(
            "--providers",
            help="Comma-separated full-text provider chain override "
            "(default: pmc,epmc_preprint,unpaywall,openalex)",
        ),
    ] = None,
    retry_attempted: Annotated[
        bool,
        typer.Option(
            "--retry-attempted",
            help="Also re-attempt records already tagged full_text_attempted "
            "(use after the provider chain or acceptance guards improve)",
        ),
    ] = False,
):
    """Warm the publications cache via the linkml-reference-validator full-text chain.

    Attempts full text for cached publications that lack it, using LRV's
    provider chain (PMC, Europe PMC preprints, Unpaywall, OpenAlex). Unlike
    refresh-publications, this also covers DOI-only records without a PMC ID,
    and follows the monarch-initiative/dismech warm-reference-cache tagging
    convention: every cleanly concluded attempt is durably recorded as
    ``full_text_attempted: true``, so bounded --limit sweeps drain the backlog
    incrementally and never re-query the same record.

    Only open-access full text is merged into the shared cache; non-public
    locations are ignored.

    Examples:
        ai-gene-review warm-publications --dry-run --limit 20
        ai-gene-review warm-publications --limit 200
        ai-gene-review warm-publications --limit 50 --providers unpaywall,openalex
    """
    from ai_gene_review.etl.publication_warm import warm_publications as run_warm

    provider_list = (
        [p.strip() for p in providers.split(",") if p.strip()] if providers else None
    )
    stats = run_warm(
        publications_dir=publications_dir,
        limit=limit,
        delay=delay,
        providers=provider_list,
        dry_run=dry_run,
        retry_attempted=retry_attempted,
    )
    if dry_run:
        would_attempt = (
            stats["candidates"] if limit is None else min(limit, stats["candidates"])
        )
        typer.echo(
            f"Dry run: would attempt {would_attempt} of {stats['candidates']} "
            "candidates in the backlog"
        )
        return
    typer.echo("=" * 60)
    typer.echo("WARM SWEEP SUMMARY")
    typer.echo("=" * 60)
    typer.echo(f"Candidates in backlog: {stats['candidates']}")
    typer.echo(f"Processed this run: {stats['processed']}")
    typer.echo(f"Full text retrieved: {stats['full_text']}")
    typer.echo(f"Durably attempted (no text found): {stats['attempted']}")
    typer.echo(f"Transient errors (will retry next run): {stats['transient_error']}")


@app.command()
def convert_doi_publications(
    publications_dir: Annotated[
        Path, typer.Option("--dir", help="Publications directory")
    ] = Path("publications"),
    dry_run: Annotated[
        bool, typer.Option("--dry-run", help="Show what would be converted without making changes")
    ] = False,
    delay: Annotated[
        float, typer.Option("--delay", "-d", help="Delay between DOI lookups in seconds")
    ] = 0.5,
):
    """Convert DOI-keyed publication files to PMID-keyed format.

    Finds all DOI_*.md files in the publications directory, resolves each DOI
    to a PMID via NCBI Entrez, and creates standard PMID-keyed files. The
    original DOI files are removed after successful conversion.

    Examples:
        ai-gene-review convert-doi-publications
        ai-gene-review convert-doi-publications --dry-run
        ai-gene-review convert-doi-publications --dir ./publications --delay 1.0
    """
    import time
    import yaml

    doi_files = sorted(publications_dir.glob("DOI_*.md"))

    if not doi_files:
        typer.echo("No DOI-keyed publication files found.")
        return

    typer.echo(f"Found {len(doi_files)} DOI-keyed publication files.")

    if dry_run:
        for f in doi_files:
            typer.echo(f"  Would convert: {f.name}")
        return

    converted = 0
    failed = 0
    skipped = 0

    for i, doi_file in enumerate(doi_files):
        if i > 0:
            time.sleep(delay)

        typer.echo(f"[{i + 1}/{len(doi_files)}] {doi_file.name}...")
        result = convert_doi_publication(doi_file, publications_dir)

        if result:
            converted += 1
        elif not doi_file.exists():
            # File was removed by conversion
            converted += 1
        else:
            # Check if it was skipped (PMID file exists) vs failed (no PMID found)
            content = doi_file.read_text()
            parts = content.split("---", 2)
            if len(parts) >= 3:
                fm = yaml.safe_load(parts[1])
                doi = fm.get("doi", "")
                resolved = doi_to_pmid(doi)
                if resolved and (publications_dir / f"PMID_{resolved}.md").exists():
                    skipped += 1
                else:
                    failed += 1
            else:
                failed += 1

    typer.echo(f"\nConversion complete: {converted} converted, {skipped} skipped (PMID exists), {failed} failed")


@app.command()
def refresh_publications_active(
    genes_dir: Annotated[
        Path, typer.Option("--genes-dir", help="Genes directory")
    ] = Path("genes"),
    publications_dir: Annotated[
        Path, typer.Option("--dir", help="Publications directory")
    ] = Path("publications"),
    force: Annotated[
        bool, typer.Option("--force", "-f", help="Force re-download even if cached")
    ] = False,
    delay: Annotated[
        float, typer.Option("--delay", "-d", help="Delay between requests")
    ] = 0.5,
    dry_run: Annotated[
        bool, typer.Option("--dry-run", help="Show what would be refreshed without fetching")
    ] = False,
):
    """Refresh publication stubs for genes under active review.

    Finds gene reviews with status IN_PROGRESS or DRAFT, collects all
    referenced PMIDs, and refreshes any that are missing or lack full text.

    Examples:
        ai-gene-review refresh-publications-active
        ai-gene-review refresh-publications-active --dry-run
        ai-gene-review refresh-publications-active --force --delay 1.0
    """
    typer.echo("Scanning for active gene reviews (IN_PROGRESS, DRAFT)...")

    result = find_active_review_pmids(genes_dir)

    if not result["reviews"]:
        typer.echo("No active reviews found.")
        return

    typer.echo(f"Found {len(result['reviews'])} active reviews with {len(result['pmids'])} unique PMIDs")

    for r in result["reviews"]:
        typer.echo(f"  {r['organism']}/{r['gene']} ({r['status']}) - {r['pmid_count']} PMIDs")

    if dry_run:
        missing = []
        stubs = []
        cached = []
        for pmid in result["pmids"]:
            pub_file = publications_dir / f"PMID_{pmid}.md"
            if not pub_file.exists():
                missing.append(pmid)
            elif force:
                stubs.append(pmid)
            else:
                # Use the shared predicate rather than substring-matching the whole file.
                # The old test classed any record without an explicit
                # `full_text_available: true` as a stub, which is 905 records -- 242 of them
                # carrying full text under a `content_type` key -- and it matched the string
                # anywhere in the file, including inside quoted full text.
                from ai_gene_review.validation.supporting_text import (
                    cached_full_text_available,
                )

                if cached_full_text_available(f"PMID:{pmid}", publications_dir):
                    cached.append(pmid)
                else:
                    stubs.append(pmid)

        typer.echo(f"\n  Missing (need fetch): {len(missing)}")
        typer.echo(f"  Stubs (need refresh): {len(stubs)}")
        typer.echo(f"  Cached (have full text): {len(cached)}")
        return

    success_count = cache_publications(result["pmids"], publications_dir, force, delay)
    typer.echo(f"\nRefreshed {success_count}/{len(result['pmids'])} publications for active reviews")


@app.command()
def expand_organism(
    organisms: Annotated[
        List[str], typer.Argument(help="Organism codes, names, or taxon IDs to expand")
    ],
):
    """Expand organism codes or names to full scientific names.

    Supports:
    - UniProt organism codes (e.g., PSEPK, ECOLI)
    - Common names (e.g., human, mouse, yeast)
    - NCBI taxon IDs (e.g., 9606, 10090)
    - Scientific names (preserved as-is)

    Examples:
        ai-gene-review expand-organism PSEPK
        ai-gene-review expand-organism human mouse ECOLI
        ai-gene-review expand-organism 9606 160488
    """
    for organism in organisms:
        expanded = expand_organism_name(organism)
        if expanded == organism:
            typer.echo(f"{organism} → {expanded} (unchanged)")
        else:
            typer.echo(f"{organism} → {expanded}")


@app.command()
def visualize(
    yaml_file: Annotated[
        Path, typer.Argument(help="Gene review YAML file to visualize")
    ],
    output: Annotated[
        Optional[Path],
        typer.Option(
            "--output", "-o", help="Output file (default: <gene>-review-visual.svg)"
        ),
    ] = None,
    format: Annotated[
        str,
        typer.Option(
            "--format", "-f", help="Output format (svg or png, requires Cairo for png)"
        ),
    ] = "svg",
    slim: Annotated[
        str,
        typer.Option(
            "--slim", "-s", help="GO slim subset to use (default: goslim_generic)"
        ),
    ] = "goslim_generic",
    show_stats: Annotated[
        bool,
        typer.Option("--stats", help="Show summary statistics"),
    ] = False,
):
    """Visualize gene review annotations and their actions.
    
    Creates a clean SVG visualization showing:
    - GO terms organized hierarchically by GO slim categories
    - Review actions (Accept, Modify, Remove, etc.) with visual indicators
    - Proposed replacement terms for modifications
    
    Examples:
        ai-gene-review visualize genes/human/CFAP300/CFAP300-ai-review.yaml
        ai-gene-review visualize genes/yeast/LPL1/LPL1-ai-review.yaml -o lpl1-visual.svg
        ai-gene-review visualize test.yaml --format png --stats
    """
    yaml_file = Path(yaml_file)
    
    if not yaml_file.exists():
        typer.echo(f"Error: File not found: {yaml_file}", err=True)
        raise typer.Exit(code=1)
    
    # Determine output path
    if output is None:
        # Default: same directory as input, with -review-visual suffix
        stem = yaml_file.stem.replace("-ai-review", "")
        output = yaml_file.parent / f"{stem}-review-visual.{format}"
    else:
        output = Path(output)
        # Add extension if not present
        if not output.suffix:
            output = output.with_suffix(f".{format}")
    
    typer.echo(f"Visualizing {yaml_file.name}...")
    
    try:
        # Create visualizer
        from ai_gene_review.draw.layout_engine import LayoutConfig
        config = LayoutConfig()
        visualizer = ReviewVisualizer(layout_config=config, slim_subset=slim)
        
        # Load and visualize the file
        visualizer.visualize_file(yaml_file)
        
        # Show statistics if requested
        if show_stats:
            import yaml as pyyaml
            from ai_gene_review.export.annotation_export import _dict_to_obj
            with open(yaml_file) as f:
                data = pyyaml.safe_load(f)
            gene_review = _dict_to_obj(data)
            stats = visualizer.get_summary_stats(gene_review)
            
            typer.echo("\nSummary Statistics:")
            typer.echo(f"  Total annotations: {stats['total_annotations']}")
            typer.echo("  Actions:")
            for action, count in stats['actions'].items():
                if count > 0:
                    pct = stats['action_percentages'][action]
                    typer.echo(f"    {action}: {count} ({pct:.1f}%)")
        
        # Save the visualization
        visualizer.save(output, format)
        typer.echo(f"✓ Visualization saved to: {output}")
        
    except ImportError as e:
        if "Cairo" in str(e):
            typer.echo(
                "Error: Cairo is required for PNG export. Install with:", err=True
            )
            typer.echo("  pip install pycairo", err=True)
            typer.echo("Or use --format svg instead", err=True)
        else:
            typer.echo(f"Error: {e}", err=True)
        raise typer.Exit(code=1)
    except Exception as e:
        typer.echo(f"Error creating visualization: {e}", err=True)
        raise typer.Exit(code=1)


@app.command()
def update_status(
    files: Annotated[
        Optional[List[Path]],
        typer.Argument(help="Gene review YAML file(s) to check/update (if omitted, scans all genes)"),
    ] = None,
    dry_run: Annotated[
        bool,
        typer.Option("--dry-run", "-n", help="Don't actually update files, just report what would be done"),
    ] = False,
    verbose: Annotated[
        bool,
        typer.Option("--verbose", "-v", help="Show detailed information for each file"),
    ] = False,
    report_only: Annotated[
        bool,
        typer.Option("--report-only", "-r", help="Only show files with status issues (mismatch or missing)"),
    ] = False,
):
    """Check and update the status field in gene review files.

    This command computes the expected status based on annotation states and validation warnings:
    - INITIALIZED: All annotations have action PENDING
    - IN_PROGRESS: At least one annotation is PENDING and at least one is not PENDING
    - DRAFT: No PENDING annotations, but may have validation warnings
    - COMPLETE: No PENDING annotations and no validation warnings

    Examples:
        # Update status for a specific file
        ai-gene-review update-status genes/human/CFAP300/CFAP300-ai-review.yaml

        # Check all gene review files (dry run)
        ai-gene-review update-status --dry-run

        # Update all files with verbose output
        ai-gene-review update-status --verbose

        # Only show files with issues
        ai-gene-review update-status --report-only
    """
    from ai_gene_review.status_manager import check_and_update_status

    # Determine which files to process
    if files:
        yaml_files = [Path(f) for f in files]
    else:
        # Scan all gene review files
        genes_dir = Path("genes")
        if not genes_dir.exists():
            typer.echo("Error: 'genes' directory not found", err=True)
            raise typer.Exit(code=1)

        yaml_files = list(genes_dir.glob("*/*/*.yaml"))
        # Filter to ai-review files only
        yaml_files = [f for f in yaml_files if f.stem.endswith("-ai-review")]

        if not yaml_files:
            typer.echo("No gene review files found in genes directory", err=True)
            raise typer.Exit(code=1)

    # Process files
    results = []
    for yaml_file in yaml_files:
        if not yaml_file.exists():
            typer.echo(f"Warning: File not found: {yaml_file}", err=True)
            continue

        result = check_and_update_status(yaml_file, dry_run=dry_run, verbose=verbose)
        results.append(result)

    # Summary reporting
    total = len(results)
    missing = sum(1 for r in results if r["needs_update"])
    mismatched = sum(1 for r in results if r["status_mismatch"])
    updated = sum(1 for r in results if r["updated"])
    has_warnings = sum(1 for r in results if r["has_warnings"])

    if report_only:
        # Only show files with issues
        issues = [r for r in results if r["needs_update"] or r["status_mismatch"]]

        if not issues:
            typer.echo("✓ All files have correct status")
        else:
            typer.echo(f"\nFiles with status issues: {len(issues)}/{total}")
            for result in issues:
                file_path = Path(result["file"])
                if result["needs_update"]:
                    typer.echo(f"  ⚠ {file_path}: status not set (should be {result['expected_status']})")
                elif result["status_mismatch"]:
                    typer.echo(
                        f"  ⚠ {file_path}: status mismatch "
                        f"(current={result['current_status']}, expected={result['expected_status']})"
                    )
    else:
        # Full summary
        typer.echo(f"\nProcessed {total} file(s)")
        typer.echo(f"  Status missing: {missing}")
        typer.echo(f"  Status mismatch: {mismatched}")
        if not dry_run:
            typer.echo(f"  Updated: {updated}")
        typer.echo(f"  Files with validation warnings: {has_warnings}")

        if dry_run and (missing > 0 or mismatched > 0):
            typer.echo("\nRun without --dry-run to apply updates")

    # Exit with error if there are mismatches
    if mismatched > 0:
        raise typer.Exit(code=1)


@app.command()
def arba_sync(
    query: Annotated[
        str,
        typer.Option("--query", "-q", help="Search query (default: all rules)"),
    ] = "*",
    batch_size: Annotated[
        int,
        typer.Option("--batch-size", "-b", help="Number of rules per API request"),
    ] = 500,
    force: Annotated[
        bool,
        typer.Option("--force", "-f", help="Force re-download even if cached"),
    ] = False,
    cache_dir: Annotated[
        Path,
        typer.Option("--cache-dir", "-d", help="Cache directory for ARBA rules"),
    ] = Path("rules/arba"),
    limit: Annotated[
        Optional[int],
        typer.Option("--limit", "-l", help="Maximum number of rules to fetch (for testing)"),
    ] = None,
    go_only: Annotated[
        bool,
        typer.Option("--go-only/--all", help="Only sync rules with GO annotations (default: GO only)"),
    ] = True,
):
    """Sync ARBA (Association-Rule-Based Annotator) rules from UniProt.

    Downloads and caches ARBA rules locally for offline access and analysis.
    By default, only syncs rules that have GO term annotations.

    Examples:
        # Sync ARBA rules with GO annotations (default)
        ai-gene-review arba-sync

        # Sync ALL ARBA rules (about 80,000 rules)
        ai-gene-review arba-sync --all

        # Sync rules for a specific EC number
        ai-gene-review arba-sync --query "ec:2.3.2.5"

        # Force re-download all rules
        ai-gene-review arba-sync --force

        # Test with a small batch
        ai-gene-review arba-sync --limit 100
    """
    from ai_gene_review.etl.arba import ARBAClient

    client = ARBAClient(cache_dir=cache_dir)

    # Get total count
    total = client.get_total_count()
    typer.echo(f"Total ARBA rules available: {total}")

    if go_only:
        typer.echo("Filtering for rules with GO annotations only")

    if limit:
        typer.echo(f"Limiting to {limit} matched rules (for testing)")

    # Progress callback
    def progress(fetched: int, total_available: int, matched: int) -> None:
        pct = (fetched / total_available) * 100 if total_available > 0 else 0
        typer.echo(f"  Scanned: {fetched}/{total_available} ({pct:.1f}%) | Matched: {matched}", nl=False)
        typer.echo("\r", nl=False)

    typer.echo(f"Syncing ARBA rules to {cache_dir}...")

    # Iterate and sync
    count = 0
    for rule in client.iter_all_rules(
        query=query,
        batch_size=batch_size,
        cache=True,
        go_only=go_only,
        progress_callback=progress
    ):
        count += 1
        if limit and count >= limit:
            break

    typer.echo(f"\n✓ Synced {count} ARBA rules to {cache_dir}")


@app.command()
def arba_stats(
    cache_dir: Annotated[
        Path,
        typer.Option("--cache-dir", "-d", help="Cache directory for ARBA rules"),
    ] = Path("rules/arba"),
):
    """Show statistics about the local ARBA cache.

    Examples:
        ai-gene-review arba-stats
        ai-gene-review arba-stats --cache-dir ./my-arba-cache
    """
    from ai_gene_review.etl.arba import ARBAClient

    client = ARBAClient(cache_dir=cache_dir)

    # Check if cache exists
    if not cache_dir.exists():
        typer.echo(f"No ARBA cache found at {cache_dir}")
        typer.echo("Run 'ai-gene-review arba-sync' to download rules")
        return

    stats = client.get_cache_stats()

    typer.echo(f"ARBA Cache Statistics ({cache_dir}):")
    typer.echo(f"  Cached rules: {stats['cached_rules']}")
    typer.echo(f"  Cache size: {stats['cache_size_mb']} MB")

    # Show metadata if available
    meta_file = cache_dir / "_metadata.json"
    if meta_file.exists():
        import json
        metadata = json.loads(meta_file.read_text())
        typer.echo(f"  Last sync: {metadata.get('last_sync', 'unknown')}")


@app.command()
def arba_lookup(
    rule_id: Annotated[
        str,
        typer.Argument(help="ARBA rule ID (e.g., ARBA00000001)"),
    ],
    cache_dir: Annotated[
        Path,
        typer.Option("--cache-dir", "-d", help="Cache directory for ARBA rules"),
    ] = Path("rules/arba"),
    json_output: Annotated[
        bool,
        typer.Option("--json", "-j", help="Output as JSON"),
    ] = False,
):
    """Look up a specific ARBA rule by ID.

    Examples:
        ai-gene-review arba-lookup ARBA00000001
        ai-gene-review arba-lookup ARBA00000001 --json
    """
    from ai_gene_review.etl.arba import ARBAClient
    import json

    client = ARBAClient(cache_dir=cache_dir)

    # Fetch the rule
    rule = client.fetch_rule(rule_id)

    if not rule:
        typer.echo(f"Rule {rule_id} not found", err=True)
        raise typer.Exit(code=1)

    if json_output:
        typer.echo(json.dumps(rule.to_json(), indent=2))
    else:
        typer.echo(f"Rule: {rule.uni_rule_id}")
        typer.echo(f"Version: {rule.version}")
        typer.echo(f"Created: {rule.created_date}")
        typer.echo(f"Modified: {rule.modified_date}")
        typer.echo("Statistics:")
        typer.echo(f"  Reviewed proteins: {rule.statistics.reviewed_count}")
        typer.echo(f"  Unreviewed proteins: {rule.statistics.unreviewed_count}")

        # Show conditions
        typer.echo(f"\nConditions ({len(rule.condition_sets)} sets):")
        for i, cs in enumerate(rule.condition_sets, 1):
            typer.echo(f"  Set {i}:")
            for cond in cs.conditions:
                neg = "NOT " if cond.is_negative else ""
                values = ", ".join(cv.value for cv in cond.values)
                typer.echo(f"    {neg}{cond.condition_type}: {values}")

        # Show annotations
        typer.echo(f"\nAnnotations ({len(rule.annotations)}):")
        for ann in rule.annotations:
            if ann.keyword:
                typer.echo(f"  Keyword: {ann.keyword.name} ({ann.keyword.kw_id})")
            elif ann.db_reference:
                typer.echo(f"  {ann.db_reference.database}: {ann.db_reference.ref_id}")
            elif ann.reaction:
                typer.echo(f"  Catalytic activity: {ann.reaction.name}")
                if ann.reaction.ec_number:
                    typer.echo(f"    EC: {ann.reaction.ec_number}")
            elif ann.subcellular_location:
                typer.echo(f"  Subcellular location: {ann.subcellular_location.location}")
            elif ann.pathway:
                typer.echo(f"  Pathway: {ann.pathway}")
            elif ann.text:
                typer.echo(f"  {ann.comment_type}: {ann.text}")


def _echo_rule_match(match: "RuleMatch") -> None:
    """Print one rule's verdict and, when it fails, its closest condition sets."""
    if match.matched:
        sets = ", ".join(str(i) for i in match.matching_sets)
        typer.echo(f"  {match.rule_id} (modified {match.rule_modified}): matches via set {sets}")
        return
    typer.echo(
        f"  {match.rule_id} (modified {match.rule_modified}): no set matches; "
        f"closest failure {match.closest_failure}"
    )
    for cs in match.closest_sets[:3]:
        typer.echo(f"    set {cs.index}:")
        for c in cs.conditions:
            mark = "ok  " if c.holds else "FAIL"
            neg = "NOT " if c.condition.is_negative else ""
            values = ", ".join(cv.value for cv in c.condition.values)
            typer.echo(f"      {mark} {neg}{c.condition.condition_type}: {values}")
    if len(match.closest_sets) > 3:
        typer.echo(f"    ... {len(match.closest_sets) - 3} more sets of this kind")


@app.command()
def arba_check(
    accession: Annotated[str, typer.Argument(help="UniProtKB accession (e.g., Q88KS6)")],
    rule_ids: Annotated[List[str], typer.Argument(help="One or more ARBA rule IDs")],
    cache_dir: Annotated[
        Path,
        typer.Option("--cache-dir", "-d", help="Scratch cache for fetched rules"),
    ] = Path(".cache/arba"),
):
    """Check whether ARBA rules fire on a protein, using current UniProt data.

    Rules are always fetched fresh, since ARBA serves only the current version.

    Examples:
        ai-gene-review arba-check Q88KS6 ARBA00086692
        ai-gene-review arba-check Q88KS6 ARBA00086692 ARBA00028620
    """
    from ai_gene_review.etl.arba import ARBAClient
    from ai_gene_review.etl.arba_match import UniProtFeatureClient, evaluate_rule

    protein = UniProtFeatureClient().proteins([accession]).get(accession)
    if protein is None:
        typer.echo(f"{accession} not found in UniProtKB", err=True)
        raise typer.Exit(code=1)
    typer.echo(f"{accession} (taxon {protein.taxon_id}, UniProt {protein.uniprot_release})")
    client = ARBAClient(cache_dir=cache_dir)
    for rule_id in rule_ids:
        rule = client.fetch_rule(rule_id, use_cache=False)
        if rule is None:
            typer.echo(f"  {rule_id}: not found in ARBA")
            continue
        _echo_rule_match(evaluate_rule(rule, protein.features))


@app.command()
def arba_check_goa(
    goa_file: Annotated[Path, typer.Argument(help="GOA TSV, e.g. genes/PSEPK/PP_2213/PP_2213-goa.tsv")],
    cache_dir: Annotated[
        Path,
        typer.Option("--cache-dir", "-d", help="Scratch cache for fetched rules"),
    ] = Path(".cache/arba"),
    verbose: Annotated[
        bool,
        typer.Option("--verbose", "-v", help="Show condition detail for matching rows too"),
    ] = False,
):
    """Check each ARBA row (GO_REF:0000117) of a GOA file against the rule it cites.

    A row whose rule no longer matches is reported as RULE_EDITED_SINCE_LOAD
    when the rule's modifiedDate is later than the row's GOA date, since ARBA
    serves only the current rule version; only MISMATCH rows are candidates
    for a misapplied rule.

    Examples:
        ai-gene-review arba-check-goa genes/PSEPK/PP_2213/PP_2213-goa.tsv
    """
    from collections import Counter

    from ai_gene_review.etl.arba import ARBAClient
    from ai_gene_review.etl.arba_match import UniProtFeatureClient, check_goa_file

    checks = check_goa_file(goa_file, ARBAClient(cache_dir=cache_dir), UniProtFeatureClient())
    if not checks:
        typer.echo(f"No ARBA rows in {goa_file}")
        return
    for check in checks:
        typer.echo(f"{check.status}  {check.accession}  {check.go_id} {check.go_name}  (loaded {check.load_date})")
        if verbose or check.status != "MATCH":
            for match in check.matches:
                _echo_rule_match(match)
    counts = Counter(c.status for c in checks)
    typer.echo("\n" + ", ".join(f"{k}: {v}" for k, v in sorted(counts.items())))


@app.command()
def arba_search(
    query: Annotated[
        str,
        typer.Argument(help="Search query (e.g., 'ec:2.3.2.5', 'keyword:transport')"),
    ],
    limit: Annotated[
        int,
        typer.Option("--limit", "-l", help="Maximum number of results"),
    ] = 25,
    cache_dir: Annotated[
        Path,
        typer.Option("--cache-dir", "-d", help="Cache directory for ARBA rules"),
    ] = Path("rules/arba"),
):
    """Search ARBA rules using the UniProt API.

    Examples:
        ai-gene-review arba-search "ec:2.3.2.5"
        ai-gene-review arba-search "keyword:transport" --limit 50
        ai-gene-review arba-search "cc_subcellular_location:membrane"
    """
    from ai_gene_review.etl.arba import ARBAClient

    client = ARBAClient(cache_dir=cache_dir)

    typer.echo(f"Searching ARBA rules for: {query}")

    rules, next_cursor = client.search(query=query, size=limit)

    if not rules:
        typer.echo("No rules found matching query")
        return

    typer.echo(f"\nFound {len(rules)} rules:")
    for rule in rules:
        # Get first annotation summary
        ann_summary = ""
        if rule.annotations:
            ann = rule.annotations[0]
            if ann.keyword:
                ann_summary = f"Keyword: {ann.keyword.name}"
            elif ann.reaction:
                ec = f" (EC {ann.reaction.ec_number})" if ann.reaction.ec_number else ""
                ann_summary = f"Catalytic activity{ec}"
            elif ann.subcellular_location:
                ann_summary = f"Location: {ann.subcellular_location.location}"

        typer.echo(f"  {rule.uni_rule_id}: {ann_summary} [{rule.statistics.total_count} proteins]")

    if next_cursor:
        typer.echo("\n(More results available, increase --limit to see more)")


# ============== UniRule Commands ==============


@app.command()
def unirule_sync(
    query: Annotated[
        str,
        typer.Option("--query", "-q", help="Search query (default: all rules)"),
    ] = "*",
    batch_size: Annotated[
        int,
        typer.Option("--batch-size", "-b", help="Number of rules per API request"),
    ] = 500,
    cache_dir: Annotated[
        Path,
        typer.Option("--cache-dir", "-d", help="Cache directory for UniRule rules"),
    ] = Path("rules/unirule"),
    limit: Annotated[
        Optional[int],
        typer.Option("--limit", "-l", help="Maximum number of rules to fetch (for testing)"),
    ] = None,
    go_only: Annotated[
        bool,
        typer.Option("--go-only/--all", help="Only sync rules with GO annotations (default: GO only)"),
    ] = True,
):
    """Sync UniRule (expert-curated annotation rules) from UniProt.

    Downloads and caches UniRules locally for offline access and analysis.
    By default, only syncs rules that have GO term annotations.

    Examples:
        # Sync UniRules with GO annotations (default)
        ai-gene-review unirule-sync

        # Sync ALL UniRules (about 9,500 rules)
        ai-gene-review unirule-sync --all

        # Test with a small batch
        ai-gene-review unirule-sync --limit 10
    """
    from ai_gene_review.etl.unirule import UniRuleClient

    client = UniRuleClient(cache_dir=cache_dir)

    total = client.get_total_count()
    typer.echo(f"Total UniRules available: {total}")

    if go_only:
        typer.echo("Filtering for rules with GO annotations only")

    if limit:
        typer.echo(f"Limiting to {limit} matched rules (for testing)")

    def progress(fetched: int, total_available: int, matched: int) -> None:
        pct = (fetched / total_available) * 100 if total_available > 0 else 0
        typer.echo(f"  Scanned: {fetched}/{total_available} ({pct:.1f}%) | Matched: {matched}", nl=False)
        typer.echo("\r", nl=False)

    typer.echo(f"Syncing UniRules to {cache_dir}...")

    count = 0
    for rule in client.iter_all_rules(
        query=query,
        batch_size=batch_size,
        cache=True,
        go_only=go_only,
        progress_callback=progress
    ):
        count += 1
        if limit and count >= limit:
            break

    typer.echo(f"\n✓ Synced {count} UniRules to {cache_dir}")


@app.command()
def unirule_stats(
    cache_dir: Annotated[
        Path,
        typer.Option("--cache-dir", "-d", help="Cache directory for UniRule rules"),
    ] = Path("rules/unirule"),
):
    """Show statistics about the local UniRule cache."""
    from ai_gene_review.etl.unirule import UniRuleClient

    client = UniRuleClient(cache_dir=cache_dir)

    if not cache_dir.exists():
        typer.echo(f"No UniRule cache found at {cache_dir}")
        typer.echo("Run 'ai-gene-review unirule-sync' to download rules")
        return

    stats = client.get_cache_stats()

    typer.echo(f"UniRule Cache Statistics ({cache_dir}):")
    typer.echo(f"  Cached rules: {stats['cached_rules']}")
    typer.echo(f"  Cache size: {stats['cache_size_mb']} MB")

    meta_file = cache_dir / "_metadata.json"
    if meta_file.exists():
        import json
        metadata = json.loads(meta_file.read_text())
        typer.echo(f"  Last sync: {metadata.get('last_sync', 'unknown')}")


@app.command()
def unirule_lookup(
    rule_id: Annotated[
        str,
        typer.Argument(help="UniRule ID (e.g., UR000000070)"),
    ],
    cache_dir: Annotated[
        Path,
        typer.Option("--cache-dir", "-d", help="Cache directory for UniRule rules"),
    ] = Path("rules/unirule"),
    json_output: Annotated[
        bool,
        typer.Option("--json", "-j", help="Output as JSON"),
    ] = False,
):
    """Look up a specific UniRule by ID."""
    from ai_gene_review.etl.unirule import UniRuleClient
    import json

    client = UniRuleClient(cache_dir=cache_dir)
    rule = client.fetch_rule(rule_id)

    if not rule:
        typer.echo(f"Rule {rule_id} not found", err=True)
        raise typer.Exit(code=1)

    if json_output:
        typer.echo(json.dumps(rule.to_json(), indent=2))
    else:
        typer.echo(f"Rule: {rule.uni_rule_id}")
        typer.echo(f"Version: {rule.info.version}")
        if rule.info.old_rule_num:
            typer.echo(f"Old Rule: {rule.info.old_rule_num}")
        if rule.info.data_class:
            typer.echo(f"Data Class: {rule.info.data_class}")
        typer.echo(f"Created: {rule.created_date}")
        typer.echo(f"Modified: {rule.modified_date}")
        typer.echo("Statistics:")
        typer.echo(f"  Reviewed proteins: {rule.statistics.reviewed_count}")
        typer.echo(f"  Unreviewed proteins: {rule.statistics.unreviewed_count}")

        typer.echo(f"\nConditions ({len(rule.condition_sets)} sets):")
        for i, cs in enumerate(rule.condition_sets, 1):
            typer.echo(f"  Set {i}:")
            for cond in cs.conditions:
                neg = "NOT " if cond.is_negative else ""
                values = ", ".join(cv.value for cv in cond.values)
                typer.echo(f"    {neg}{cond.condition_type}: {values}")

        typer.echo(f"\nAnnotations ({len(rule.annotations)}):")
        for ann in rule.annotations:
            if ann.keyword:
                typer.echo(f"  Keyword: {ann.keyword.name} ({ann.keyword.kw_id})")
            elif ann.db_reference:
                typer.echo(f"  {ann.db_reference.database}: {ann.db_reference.ref_id}")
            elif ann.reaction:
                typer.echo(f"  Catalytic activity: {ann.reaction.name}")
                if ann.reaction.ec_number:
                    typer.echo(f"    EC: {ann.reaction.ec_number}")
            elif ann.subcellular_location:
                typer.echo(f"  Subcellular location: {ann.subcellular_location.location}")
            elif ann.pathway:
                typer.echo(f"  Pathway: {ann.pathway}")
            elif ann.text:
                typer.echo(f"  {ann.comment_type}: {ann.text}")


@app.command()
def rules_enrich(
    cache_dir: Annotated[
        Path,
        typer.Option("--cache-dir", "-d", help="Cache directory for rules"),
    ] = Path("rules"),
    rule_type: Annotated[
        str,
        typer.Option("--type", "-t", help="Rule type to enrich: arba, unirule, or all"),
    ] = "all",
    limit: Annotated[
        Optional[int],
        typer.Option("--limit", "-l", help="Maximum number of rules to enrich (for testing)"),
    ] = None,
    force: Annotated[
        bool,
        typer.Option("--force", "-f", help="Force re-enrich even if .enriched.json exists"),
    ] = False,
):
    """Enrich cached rules with labels for GO terms, InterPro, FunFam, and taxa.

    This command processes cached rules and adds human-readable labels for:
    - GO terms (from QuickGO API)
    - InterPro entries (from InterPro API)
    - CATH FunFam families (from CATH API)
    - Taxa (normalized to NCBITaxon CURIEs)

    Enriched rules are saved to separate .enriched.json files, preserving originals:
    - ARBA00001.json          (original from API)
    - ARBA00001.enriched.json (with labels added)

    Examples:
        # Enrich all cached rules
        ai-gene-review rules-enrich

        # Enrich only ARBA rules
        ai-gene-review rules-enrich --type arba

        # Enrich only UniRules
        ai-gene-review rules-enrich --type unirule

        # Test with a few rules
        ai-gene-review rules-enrich --limit 10

        # Force re-enrich existing
        ai-gene-review rules-enrich --force
    """
    import json
    from ai_gene_review.etl.rule_enrichment import LabelEnricher, enrich_rule_json

    enricher = LabelEnricher(cache_dir=cache_dir)

    # Determine which directories to process
    dirs_to_process = []
    if rule_type in ("arba", "all"):
        arba_dir = cache_dir / "arba"
        if arba_dir.exists():
            # Match original files, exclude .enriched.json
            dirs_to_process.append(("ARBA", arba_dir, "ARBA*/ARBA*.json", ".enriched.json"))
    if rule_type in ("unirule", "all"):
        unirule_dir = cache_dir / "unirule"
        if unirule_dir.exists():
            dirs_to_process.append(("UniRule", unirule_dir, "UR*/UR*.json", ".enriched.json"))

    if not dirs_to_process:
        typer.echo(f"No rules found in {cache_dir}")
        raise typer.Exit(1)

    total_enriched = 0
    total_skipped = 0

    for name, rule_dir, pattern, enriched_suffix in dirs_to_process:
        typer.echo(f"\nProcessing {name} rules in {rule_dir}...")
        # Get original files (exclude .enriched.json)
        rule_files = sorted(
            f for f in rule_dir.glob(pattern)
            if not f.name.endswith(enriched_suffix)
        )
        count = len(rule_files)

        if limit:
            rule_files = rule_files[:limit]
            typer.echo(f"  Limiting to {limit} rules (of {count} total)")

        for i, rule_file in enumerate(rule_files, 1):
            # Determine output file path
            enriched_file = rule_file.with_suffix(".enriched.json")

            # Skip if already enriched (unless --force)
            if enriched_file.exists() and not force:
                total_skipped += 1
                continue

            # Load rule JSON
            rule_json = json.loads(rule_file.read_text())

            # Enrich
            enriched = enrich_rule_json(rule_json, enricher)

            # Save to separate file
            enriched_file.write_text(json.dumps(enriched, indent=2))

            if i % 100 == 0 or i == len(rule_files):
                typer.echo(f"  Enriched {i}/{len(rule_files)} rules", nl=False)
                typer.echo("\r", nl=False)

            total_enriched += 1

        typer.echo(f"\n  Completed {name}: {total_enriched} enriched, {total_skipped} skipped")

    typer.echo(f"\nTotal: {total_enriched} rules enriched, {total_skipped} skipped (already exist)")

    # Show cache stats
    typer.echo(f"\nLabel cache saved to {cache_dir / '_labels.json'}")


@app.command()
def rules_export(
    cache_dir: Annotated[
        Path,
        typer.Option("--cache-dir", "-d", help="Cache directory for rules"),
    ] = Path("rules"),
    output: Annotated[
        Path,
        typer.Option("--output", "-o", help="Output CSV file path"),
    ] = Path("rules/rules-export.csv"),
    rule_type: Annotated[
        str,
        typer.Option("--type", "-t", help="Rule type to export: arba, unirule, or all"),
    ] = "all",
    enriched: Annotated[
        bool,
        typer.Option("--enriched/--raw", help="Use enriched files with labels (default: enriched)"),
    ] = True,
):
    """Export rules to CSV with one row per condition set.

    Creates a flat CSV with pivoted condition columns (term1_*, term2_*, term3_*)
    and denormalized GO annotations. Each row represents a single conjunctive
    clause (AND of conditions) from the DNF rule structure.

    Requires running `rules-enrich` first if using --enriched (default).

    Examples:
        # Export all rules to default location
        ai-gene-review rules-export

        # Export only ARBA rules
        ai-gene-review rules-export --type arba

        # Export to custom path
        ai-gene-review rules-export -o my-export.csv

        # Export raw (un-enriched) files
        ai-gene-review rules-export --raw
    """
    from ai_gene_review.etl.rule_export import export_rules_to_csv, create_go_summary

    if enriched:
        typer.echo("Using enriched files (run `just rules-enrich` first if labels are missing)")
    else:
        typer.echo("Using raw files (labels will be empty)")

    def progress(rules: int, rows: int) -> None:
        typer.echo(f"  Processed {rules} rules, {rows} rows written", nl=False)
        typer.echo("\r", nl=False)

    typer.echo(f"Exporting {rule_type} rules from {cache_dir} to {output}...")

    rows = export_rules_to_csv(
        cache_dir=cache_dir,
        output_path=output,
        rule_type=rule_type,
        use_enriched=enriched,
        progress_callback=progress
    )

    typer.echo(f"\n✓ Exported {rows} rows to {output}")

    # Create GO summary
    typer.echo("Creating GO summary...")
    summary_path = create_go_summary(output)
    typer.echo(f"✓ GO summary written to {summary_path}")


@app.command("init-rule-review")
def init_rule_review_cli(
    rule_id: Annotated[
        str,
        typer.Argument(help="ARBA or UniRule identifier"),
    ],
    cache_dir: Annotated[
        Path,
        typer.Option(
            "--cache-dir",
            "-d",
            help="Family-specific rules cache directory",
        ),
    ] = Path("rules/arba"),
) -> None:
    """Create a rule-review YAML stub without overwriting an existing review."""
    from ai_gene_review.etl.rule_review_init import init_rule_review

    init_rule_review(rule_id, cache_dir=cache_dir)


@app.command()
def rules_validate(
    files: Annotated[
        Optional[list[Path]],
        typer.Argument(help="Rule review YAML file(s) to validate (or use --all)"),
    ] = None,
    cache_dir: Annotated[
        Path,
        typer.Option("--cache-dir", "-d", help="Cache directory for rules"),
    ] = Path("rules"),
    all_reviews: Annotated[
        bool,
        typer.Option("--all", "-a", help="Validate all *-review.yaml files in cache directory"),
    ] = False,
    verbose: Annotated[
        bool,
        typer.Option("--verbose", "-v", help="Show detailed messages including warnings"),
    ] = False,
    online: Annotated[
        bool,
        typer.Option(
            "--online",
            help="Also check receipts against UniProt and QuickGO (alleged false positives, stale rules)",
        ),
    ] = False,
):
    """Validate rule review YAML files: schema, then receipt checks.

    Validates RuleReview files for schema compliance, then checks that the
    verdict carries receipts (see docs/rule_review_receipts.md): recorded
    condition sets, identifier labels that match the official names, sources
    that exist, and a named wrongly annotated protein behind a DEPRECATE.

    Examples:
        # Validate a specific review
        ai-gene-review rules-validate rules/arba/ARBA00026249/ARBA00026249-review.yaml

        # Validate all reviews in the rules directory
        ai-gene-review rules-validate --all

        # Validate with verbose output
        ai-gene-review rules-validate --all -v
    """
    # Collect files to validate
    all_files: list[Path] = []

    if all_reviews:
        # Find all *-review.yaml files in cache_dir
        for review_file in cache_dir.rglob("*-review.yaml"):
            all_files.append(review_file)
        if not all_files:
            typer.echo(f"No review files found in {cache_dir}", err=True)
            raise typer.Exit(code=1)
        typer.echo(f"Found {len(all_files)} review file(s) to validate")
    elif files:
        all_files = list(files)
    else:
        typer.echo("Please specify file(s) or use --all to validate all reviews", err=True)
        raise typer.Exit(code=1)

    # Track results
    valid_count = 0
    invalid_count = 0
    schema_path = get_schema_path()

    for yaml_file in all_files:
        report = _validate_rule_review_cli(yaml_file, schema_path, online=online)

        if report.is_valid:
            valid_count += 1
            if verbose:
                typer.echo(f"✓ {yaml_file}")
                for issue in report.issues:
                    _print_issue(issue)
        else:
            invalid_count += 1
            typer.echo(f"✗ {yaml_file}", err=True)
            for issue in report.issues:
                typer.echo(f"  {issue}", err=True)

    # Summary
    typer.echo()
    if invalid_count == 0:
        typer.echo(f"✓ All {valid_count} review(s) valid")
    else:
        typer.echo(f"✗ {invalid_count} invalid, {valid_count} valid", err=True)
        raise typer.Exit(code=1)


@app.command()
def rules_sync(
    files: Annotated[
        Optional[list[Path]],
        typer.Argument(help="Rule review YAML file(s) to sync (or use --all)"),
    ] = None,
    cache_dir: Annotated[
        Path,
        typer.Option("--cache-dir", "-d", help="Cache directory for rules"),
    ] = Path("rules"),
    all_reviews: Annotated[
        bool,
        typer.Option("--all", "-a", help="Sync all *-review.yaml files in cache directory"),
    ] = False,
    rule_type: Annotated[
        str,
        typer.Option("--rule-type", "-t", help="Rule type to sync (arba, unirule, or all)"),
    ] = "all",
    dry_run: Annotated[
        bool,
        typer.Option("--dry-run", help="Show what would be updated without writing files"),
    ] = False,
):
    """Sync rule review YAML files with analysis data.

    Updates review YAML files with:
    - pairwise_overlap sections for each condition set
    - entries section with entry-centric view of entities and relationships

    Also removes deprecated global_pairwise_overlap fields if present.

    Examples:
        # Sync a specific review
        ai-gene-review rules-sync rules/arba/ARBA00026249/ARBA00026249-review.yaml

        # Sync all ARBA reviews
        ai-gene-review rules-sync --all --rule-type arba

        # Dry run to preview changes
        ai-gene-review rules-sync --all --dry-run
    """
    from ai_gene_review.etl.rule_review_sync import sync_review_with_analysis, sync_all_reviews

    if all_reviews:
        # Sync all reviews
        typer.echo(f"Syncing all {rule_type} reviews in {cache_dir}...")
        stats = sync_all_reviews(
            cache_dir,
            rule_type=rule_type,
            dry_run=dry_run
        )

        typer.echo()
        typer.echo(f"Reviews processed: {stats['reviews_processed']}")
        typer.echo(f"Reviews updated: {stats['reviews_updated']}")
        typer.echo(f"Reviews skipped: {stats['reviews_skipped']}")
        typer.echo(f"Condition sets updated: {stats['total_condition_sets_updated']}")
        typer.echo(f"Entries generated: {stats['total_entries_generated']}")

        if dry_run:
            typer.echo("\n(dry run - no files written)")
    elif files:
        # Sync specific files
        for yaml_file in files:
            typer.echo(f"Syncing {yaml_file}...")
            stats = sync_review_with_analysis(
                yaml_file,
                dry_run=dry_run
            )

            if stats['status'] == 'updated':
                if stats.get('condition_sets_populated', 0) > 0:
                    typer.echo(f"  ✓ Populated {stats['condition_sets_populated']} condition set(s) from enriched.json")
                typer.echo(f"  ✓ Updated {stats['condition_sets_updated']} condition set(s)")
                typer.echo(f"  ✓ Generated {stats.get('entries_generated', 0)} entries")
            elif stats['status'] == 'skipped':
                typer.echo(f"  ⊘ Skipped: {stats['reason']}")

            if dry_run:
                typer.echo("  (dry run - no files written)")
    else:
        typer.echo("Please specify file(s) or use --all to sync all reviews", err=True)
        raise typer.Exit(code=1)


@app.command()
def render_projects(
    files: Annotated[
        Optional[List[Path]],
        typer.Argument(help="Project markdown file(s) to render"),
    ] = None,
    output_dir: Annotated[
        Path,
        typer.Option("--output-dir", "-o", help="Output directory for HTML files"),
    ] = Path("pages/projects"),
    genes_dir: Annotated[
        Path,
        typer.Option("--genes-dir", "-g", help="Genes directory for symbol index"),
    ] = Path("genes"),
    source_ref: Annotated[
        str,
        typer.Option(
            "--source-ref",
            help="Git branch or commit for family catalog source links",
            envvar="AI_GENE_REVIEW_SOURCE_REF",
        ),
    ] = "main",
    all_projects: Annotated[
        bool,
        typer.Option("--all", "-a", help="Render all project files in projects/"),
    ] = False,
    verbose: Annotated[
        bool,
        typer.Option("--verbose", "-v", help="Show detailed output including all warnings"),
    ] = False,
):
    """Render project markdown files to HTML with auto-linked gene symbols.

    Converts project markdown files (from projects/) to HTML, automatically
    linking gene symbols to their corresponding gene review pages.

    Gene symbols are detected using word boundaries and linked to:
    genes/{species}/{gene}/{gene}-ai-review.html

    For ambiguous symbols (same gene in multiple species), add a 'species'
    field to the markdown frontmatter to resolve:

        ---
        species: [human, mouse]
        ---

    Examples:
        # Render all projects
        ai-gene-review render-projects --all

        # Render a specific project
        ai-gene-review render-projects projects/FERROPTOSIS.md

        # Rendering projects/FOO.md also renders markdown under projects/FOO/
        # converts linked notebooks, and copies referenced local assets into
        # the mirrored output tree.

        # Render to custom output directory
        ai-gene-review render-projects --all -o docs/projects
    """
    from ai_gene_review.render_projects import (
        render_all_projects,
        render_project_bundle,
    )

    if all_projects:
        typer.echo("Rendering all project markdown files...")
        output_paths, warnings = render_all_projects(
            projects_dir=Path("projects"),
            output_dir=output_dir,
            genes_dir=genes_dir,
            source_ref=source_ref,
        )

        if verbose and warnings:
            typer.echo("\nAll warnings:")
            for warning in warnings:
                typer.echo(f"  - {warning}")

        typer.echo(f"\n✓ Rendered {len(output_paths)} projects to {output_dir}")

    elif files:
        total_warnings = []
        for md_file in files:
            if not md_file.exists():
                typer.echo(f"Error: File not found: {md_file}", err=True)
                continue

            try:
                output_paths, warnings = render_project_bundle(
                    md_file,
                    output_dir=output_dir,
                    genes_dir=genes_dir,
                    source_ref=source_ref,
                    projects_dir=Path("projects"),
                )
                total_warnings.extend(warnings)
                rendered_pages = [
                    path for path in output_paths if path.suffix.lower() == ".html"
                ]
                copied_assets = [
                    path for path in output_paths if path.suffix.lower() != ".html"
                ]

                if warnings:
                    typer.echo(
                        f"✓ {md_file.name} -> {len(rendered_pages)} page(s), "
                        f"{len(copied_assets)} asset(s) ({len(warnings)} warnings)"
                    )
                    if verbose:
                        for w in warnings:
                            typer.echo(f"    - {w}")
                else:
                    typer.echo(
                        f"✓ {md_file.name} -> {len(rendered_pages)} page(s), "
                        f"{len(copied_assets)} asset(s)"
                    )

            except Exception as e:
                typer.echo(f"✗ {md_file.name}: {e}", err=True)

        if total_warnings and not verbose:
            typer.echo(f"\n{len(total_warnings)} warnings total (use --verbose to see all)")

    else:
        typer.echo("Please specify file(s) or use --all to render all projects", err=True)
        raise typer.Exit(code=1)


@app.command()
def render_hubs(
    root: Annotated[
        Path, typer.Option("--root", help="Repository root to read reviews from")
    ] = Path("."),
    pages_dir: Annotated[
        Path, typer.Option("--pages-dir", help="Site pages directory to write into")
    ] = Path("pages"),
):
    """Render the feedback-to-resources and annotation-rules landing pages.

    Writes pages/feedback/ (ontology changes, proposed new terms, source defects,
    mapping and rule reviews, with TSV downloads) and pages/rules/index.html.

    Examples:
        ai-gene-review render-hubs
    """
    from ai_gene_review.render_hubs import render_feedback, render_rules

    feedback = render_feedback(root=root, output_dir=pages_dir / "feedback")
    rules = render_rules(root=root, output_dir=pages_dir / "rules")
    typer.echo(f"Rendered {len(feedback)} feedback page(s) and {rules}")


@app.command()
def render_gocams(
    gocams_dir: Annotated[
        Path,
        typer.Option("--gocams-dir", help="Directory of cached GO-CAM models and reviews"),
    ] = Path("gocams"),
    output_dir: Annotated[
        Path,
        typer.Option("--output-dir", "-o", help="Output directory for GO-CAM review pages"),
    ] = Path("pages/gocams"),
    genes_dir: Annotated[
        Path,
        typer.Option("--genes-dir", help="Directory of gene reviews, for links"),
    ] = Path("genes"),
    modules_dir: Annotated[
        Path,
        typer.Option("--modules-dir", help="Directory of module YAML, for links"),
    ] = Path("modules"),
):
    """Render every GO-CAM review (gocams/<id>/<id>-review.yaml) plus an index page.

    Examples:
        ai-gene-review render-gocams
    """
    from ai_gene_review.render_gocams import render_all_gocams

    written = render_all_gocams(
        gocams_dir=gocams_dir,
        output_dir=output_dir,
        genes_dir=genes_dir,
        modules_dir=modules_dir,
    )
    typer.echo(f"Rendered {len(written) - 1} GO-CAM review page(s) and an index to {output_dir}")


@app.command()
def render_modules(
    files: Annotated[
        Optional[List[Path]],
        typer.Argument(help="Module YAML file(s) to render"),
    ] = None,
    output_dir: Annotated[
        Path,
        typer.Option("--output-dir", "-o", help="Output directory for module HTML files"),
    ] = Path("pages/modules"),
    modules_dir: Annotated[
        Path,
        typer.Option("--modules-dir", "-m", help="Directory containing module YAML files"),
    ] = Path("modules"),
    all_modules: Annotated[
        bool,
        typer.Option("--all", "-a", help="Render all module YAML files in modules/"),
    ] = False,
    verbose: Annotated[
        bool,
        typer.Option("--verbose", "-v", help="Show detailed output including warnings"),
    ] = False,
):
    """Render module YAML files to HTML pages with an inline tree browser.

    Examples:
        # Render all modules and an index page
        ai-gene-review render-modules --all

        # Render a specific module
        ai-gene-review render-modules modules/gluconeogenesis.yaml
    """
    from ai_gene_review.render_modules import render_all_modules, render_module

    if all_modules:
        typer.echo("Rendering all module YAML files...")
        output_paths, warnings = render_all_modules(
            modules_dir=modules_dir,
            output_dir=output_dir,
        )

        if verbose and warnings:
            typer.echo("\nAll warnings:")
            for warning in warnings:
                typer.echo(f"  - {warning}")

        typer.echo(f"\nRendered {len(output_paths)} module page(s) to {output_dir}")
    elif files:
        total_warnings = []
        had_errors = False
        for requested_file in files:
            module_file = requested_file
            if not module_file.exists() and module_file.parent == Path("."):
                filename = (
                    module_file.name
                    if module_file.suffix == ".yaml"
                    else f"{module_file.name}.yaml"
                )
                candidate = modules_dir / filename
                if candidate.exists():
                    module_file = candidate

            if not module_file.exists():
                typer.echo(f"Error: File not found: {requested_file}", err=True)
                had_errors = True
                continue

            try:
                output_path, warnings = render_module(
                    module_file,
                    output_dir=output_dir,
                    modules_dir=modules_dir,
                )
                total_warnings.extend(warnings)
                if warnings:
                    typer.echo(f"Rendered {module_file} -> {output_path} ({len(warnings)} warnings)")
                    if verbose:
                        for warning in warnings:
                            typer.echo(f"    - {warning}")
                else:
                    typer.echo(f"Rendered {module_file} -> {output_path}")
            except Exception as error:
                typer.echo(f"Error rendering {module_file}: {error}", err=True)
                had_errors = True

        if total_warnings and not verbose:
            typer.echo(f"\n{len(total_warnings)} warnings total (use --verbose to see all)")
        if had_errors:
            raise typer.Exit(code=1)
    else:
        typer.echo("Please specify file(s) or use --all to render all modules", err=True)
        raise typer.Exit(code=1)


@app.command()
def render_module_notation(
    files: Annotated[
        Optional[List[Path]],
        typer.Argument(help="Module YAML file(s) to project into compact notation"),
    ] = None,
    output_dir: Annotated[
        Optional[Path],
        typer.Option(
            "--output-dir",
            "-o",
            help="Write <stem>-notation.txt per module here; if omitted, print to stdout",
        ),
    ] = None,
    modules_dir: Annotated[
        Path,
        typer.Option("--modules-dir", "-m", help="Directory containing module YAML files"),
    ] = Path("modules"),
    all_modules: Annotated[
        bool,
        typer.Option("--all", "-a", help="Project all module YAML files in modules/"),
    ] = False,
):
    """Project module YAML into a compact, human-readable symbol notation.

    This is a read-only view of the canonical YAML: a legend mapping short symbols
    to grounded entities (GO/ChEBI), a reactions block, and a regulation block in
    which the arrow encodes sign (-o activation, -| inhibition) and the bracketed
    tag encodes the SBO-grounded mechanism (competitive vs allosteric).

    Examples:
        # Print one module's notation to stdout
        ai-gene-review render-module-notation modules/methionine_cycle.yaml

        # Write notation files for every module
        ai-gene-review render-module-notation --all -o pages/modules
    """
    from ai_gene_review.module_notation import render_module_notation_file
    from ai_gene_review.render_modules import iter_module_files

    if all_modules:
        targets = iter_module_files(modules_dir)
    elif files:
        targets = list(files)
    else:
        typer.echo("Please specify file(s) or use --all", err=True)
        raise typer.Exit(code=1)

    for module_file in targets:
        if not module_file.exists():
            typer.echo(f"Error: File not found: {module_file}", err=True)
            continue
        notation = render_module_notation_file(module_file)
        if output_dir is None:
            typer.echo(notation)
        else:
            output_dir.mkdir(parents=True, exist_ok=True)
            out_path = output_dir / f"{module_file.stem}-notation.txt"
            out_path.write_text(notation)
            typer.echo(f"Wrote {module_file} -> {out_path}")


@app.command()
def module_to_bnet(
    files: Annotated[
        Optional[List[Path]],
        typer.Argument(help="Module YAML file(s) to translate into a Boolean network"),
    ] = None,
    output_dir: Annotated[
        Optional[Path],
        typer.Option(
            "--output-dir",
            "-o",
            help="Write <stem>.bnet per module here; if omitted, print to stdout",
        ),
    ] = None,
    modules_dir: Annotated[
        Path,
        typer.Option("--modules-dir", "-m", help="Directory containing module YAML files"),
    ] = Path("modules"),
    all_modules: Annotated[
        bool,
        typer.Option("--all", "-a", help="Translate all module YAML files in modules/"),
    ] = False,
    input_mode: Annotated[
        str,
        typer.Option(
            "--input-mode",
            help="How to write inputs: 'identity' (x, x; BoolNet convention) or 'free' (omitted)",
        ),
    ] = "identity",
    logic: Annotated[
        Optional[Path],
        typer.Option(
            "--logic",
            help="YAML mapping variable -> bnet expression overriding the default rule",
        ),
    ] = None,
):
    """Translate module YAML into a Boolean network (BoolNet .bnet format).

    Every connection endpoint becomes a variable; container nodes are flattened
    to their entry/exit tiers; the default update rule is the CaSQ convention
    (OR of activators AND NOT the inhibitors). Elements with no incoming edge are
    inputs. See projects/BOOLEAN_MODELS.md.

    Examples:
        ai-gene-review module-to-bnet modules/erk_cascade.yaml
        ai-gene-review module-to-bnet --all -o projects/BOOLEAN_MODELS/out
    """
    import yaml as _yaml

    from ai_gene_review.module_boolean import module_file_to_boolean

    if all_modules:
        targets = sorted(modules_dir.glob("*.yaml"))
    elif files:
        targets = list(files)
    else:
        typer.echo("Please specify file(s) or use --all", err=True)
        raise typer.Exit(code=1)

    overrides = _yaml.safe_load(logic.read_text()) if logic else None
    for module_file in targets:
        if not module_file.exists():
            typer.echo(f"Error: File not found: {module_file}", err=True)
            continue
        model = module_file_to_boolean(module_file, overrides)
        if not model.variables:
            typer.echo(f"# {module_file}: no connections; nothing to translate", err=True)
            continue
        text = model.to_bnet(input_mode=input_mode)
        if output_dir is None:
            typer.echo(f"# {module_file} ({len(model.variables)} variables, inputs: {', '.join(model.inputs)})")
            typer.echo(text)
        else:
            output_dir.mkdir(parents=True, exist_ok=True)
            out_path = output_dir / f"{module_file.stem}.bnet"
            out_path.write_text(text + "\n")
            typer.echo(f"Wrote {module_file} -> {out_path}")


@app.command()
def compare_module_regulation(
    module_file: Annotated[
        Path, typer.Argument(help="Curated module YAML (e.g. modules/methionine_cycle.yaml)")
    ],
    maud_toml: Annotated[
        Path, typer.Argument(help="Maud model TOML to ingest as a regulatory source")
    ],
    mapping: Annotated[
        Optional[Path],
        typer.Option("--mapping", "-m", help="Reviewed id-mapping (source ids -> module symbols)"),
    ] = None,
    emit_candidates: Annotated[
        bool,
        typer.Option(
            "--emit-candidates",
            help="Also print source edges as candidate module connections (YAML)",
        ),
    ] = False,
):
    """Diff a curated module's regulation against a Maud model's regulatory tables.

    Reduces both sides to canonical (effector, enzyme, sign, mechanism) edges and
    reports agreements, missing/extra edges, and sign/mechanism conflicts. The Maud
    source is treated as evidence (mediated by the reviewed --mapping), not merged.

    Example:
        ai-gene-review compare-module-regulation \\
            modules/methionine_cycle.yaml \\
            models/methionine/methionine_cycle.regulation.toml \\
            -m models/methionine/maud_methionine_mapping.yaml
    """
    import yaml as _yaml

    from ai_gene_review.maud_ingest import candidate_connections, maud_edges_from_files
    from ai_gene_review.regulation_compare import (
        diff_edges,
        format_edge_diff,
        module_regulatory_edges,
    )

    if not module_file.exists():
        typer.echo(f"Error: module file not found: {module_file}", err=True)
        raise typer.Exit(code=1)
    if not maud_toml.exists():
        typer.echo(f"Error: TOML file not found: {maud_toml}", err=True)
        raise typer.Exit(code=1)

    curated = module_regulatory_edges(_yaml.safe_load(module_file.read_text()))
    source = maud_edges_from_files(maud_toml, mapping)
    diff = diff_edges(curated, source)
    typer.echo(format_edge_diff(diff, module_file.name, maud_toml.name))

    if emit_candidates:
        candidates = candidate_connections(source, source_id=f"file:{maud_toml}")
        typer.echo("# candidate connections (review before adding to a module):")
        typer.echo(_yaml.safe_dump(candidates, sort_keys=False))


@app.command()
def compare_module_sbml(
    module_file: Annotated[
        Path, typer.Argument(help="Curated module YAML (e.g. modules/erk_cascade.yaml)")
    ],
    sbml_file: Annotated[
        Path, typer.Argument(help="SBML kinetic model to read signed edges from")
    ],
    mapping: Annotated[
        Path,
        typer.Option(
            "--mapping",
            "-m",
            help="Reviewed mapping with modules, external and activity_levels sections",
        ),
    ],
    module_key: Annotated[
        Optional[str],
        typer.Option(
            "--module-key",
            help="Key under modules: in the mapping (default: module file stem)",
        ),
    ] = None,
    seed: Annotated[
        int, typer.Option("--seed", help="Seed for the derivative-sign sampling")
    ] = 0,
    samples: Annotated[
        int,
        typer.Option(
            "--samples", min=1, help="Sample points per effector for the sign check"
        ),
    ] = 64,
):
    """Diff a curated module's signed causal graph against an SBML kinetic model.

    Signed edges are read from the model's rate laws (sign of the partial
    derivative of each rate with respect to each effector, times the reaction's
    effect on its target's activity) and compared with the module's signed edges
    through the reviewed mapping. The model is evidence, not truth; nothing is
    written to the module. Re-run with another --seed or more --samples to check
    whether an undetermined (?) model sign is robust.

    Example:
        ai-gene-review compare-module-sbml \\
            modules/erk_cascade.yaml \\
            models/kinetic/biomd0000000010/model.xml \\
            -m models/kinetic/biomd0000000010/mapping_to_modules.yaml
    """
    from ai_gene_review.sbml_signed import compare_module_to_sbml, format_comparison

    for path in (module_file, sbml_file, mapping):
        if not path.exists():
            typer.echo(f"Error: file not found: {path}", err=True)
            raise typer.Exit(code=1)
    comparison = compare_module_to_sbml(
        module_file,
        sbml_file,
        mapping,
        module_key=module_key,
        seed=seed,
        samples=samples,
    )
    typer.echo(format_comparison(comparison))


@app.command()
def fetch_descriptions(
    organism: Annotated[
        str, typer.Argument(help="Organism name (e.g., human, yeast)")
    ],
    gene: Annotated[
        str, typer.Argument(help="Gene symbol (e.g., CAT2, TP53)")
    ],
    output_dir: Annotated[
        Optional[Path],
        typer.Option("--output-dir", "-o", help="Output directory (default: current directory)"),
    ] = None,
):
    """Fetch gene descriptions from external sources (Alliance_Imported, Alliance_Automated, UniProt, RefSeq).

    Creates a sidecar file: genes/<organism>/<gene>/<gene>-descriptions.yaml

    Examples:
        ai-gene-review fetch-descriptions yeast CAT2
        ai-gene-review fetch-descriptions human TP53
    """
    from ai_gene_review.etl.descriptions import fetch_and_save_gene_descriptions

    typer.echo(f"Fetching descriptions for {gene} ({organism})...")
    try:
        path = fetch_and_save_gene_descriptions(organism, gene, base_path=output_dir)
        typer.echo(f"Saved to {path}")
    except Exception as e:
        typer.echo(f"Error: {e}", err=True)
        raise typer.Exit(code=1)


@app.command()
def fetch_descriptions_bulk(
    organism: Annotated[
        str, typer.Argument(help="Organism name (e.g., yeast, human)")
    ],
    output_dir: Annotated[
        Optional[Path],
        typer.Option("--output-dir", "-o", help="Output directory (default: current directory)"),
    ] = None,
    delay: Annotated[
        float,
        typer.Option("--delay", "-d", help="Delay between API calls in seconds"),
    ] = 0.5,
    genes: Annotated[
        Optional[List[str]],
        typer.Option("--gene", "-g", help="Specific gene(s) to fetch (default: all)"),
    ] = None,
):
    """Fetch gene descriptions for all genes in an organism directory.

    Creates per-gene sidecar files at genes/<organism>/<gene>/<gene>-descriptions.yaml

    Examples:
        ai-gene-review fetch-descriptions-bulk yeast
        ai-gene-review fetch-descriptions-bulk yeast -g CAT2 -g SSA1
    """
    from ai_gene_review.etl.descriptions import fetch_organism_descriptions

    typer.echo(f"Fetching descriptions for all {organism} genes...")
    try:
        count = fetch_organism_descriptions(
            organism, base_path=output_dir, delay=delay, gene_symbols=genes,
        )
        typer.echo(f"Fetched descriptions for {count} genes")
    except Exception as e:
        typer.echo(f"Error: {e}", err=True)
        raise typer.Exit(code=1)


@app.command()
def mod_description_deep_research(
    organism: Annotated[
        str, typer.Argument(help="Organism name (e.g., worm, fly, yeast, mouse)")
    ],
    genes: Annotated[
        Optional[List[str]],
        typer.Argument(help="Gene folder name(s) (default: every gene of the organism)"),
    ] = None,
    force: Annotated[
        bool,
        typer.Option("--force", help="Write even when the Alliance record names a different gene"),
    ] = False,
    delay: Annotated[
        float,
        typer.Option("--delay", "-d", help="Delay between API calls in seconds"),
    ] = 0.3,
):
    """Write each gene's curated MOD description as GENE-deep-research-<mod>.md.

    The file is a verbatim copy of the MOD's hand-written gene description
    (Alliance MOD_provided_gene_description); judge it in the review's
    references[].reference_review.

    Examples:
        ai-gene-review mod-description-deep-research worm fshr-1
        ai-gene-review mod-description-deep-research worm
    """
    from ai_gene_review.etl.mod_description_deep_research import emit_organism

    results = emit_organism(organism, genes=genes, force=force, delay=delay)
    for status, names in sorted(results.items()):
        typer.echo(f"{status}: {len(names)}")
        if status in ("blocked", "error"):
            typer.echo("  " + ", ".join(names))
    if results.get("blocked") or results.get("error"):
        raise typer.Exit(code=1)


@app.command()
def descriptions_status(
    organism: Annotated[
        str, typer.Argument(help="Organism name (e.g., yeast, human)")
    ],
    output_dir: Annotated[
        Optional[Path],
        typer.Option("--output-dir", "-o", help="Output directory (default: current directory)"),
    ] = None,
    update: Annotated[
        bool,
        typer.Option("--update", help="Write computed status back into each YAML file"),
    ] = False,
    show_all: Annotated[
        bool,
        typer.Option("--all", help="Show all genes, not just summary"),
    ] = False,
):
    """Report review status of gene description files.

    Shows how many description files are STUB, IN_PROGRESS, REVIEWED, or COMPLETE.

    Examples:
        ai-gene-review descriptions-status yeast
        ai-gene-review descriptions-status yeast --update
        ai-gene-review descriptions-status yeast --all
    """
    from ai_gene_review.etl.descriptions import compute_organism_description_status

    report = compute_organism_description_status(organism, base_path=output_dir, update=update)

    typer.echo(f"\nDescription review status for {organism} ({report.total} genes):")
    for status in ["STUB", "IN_PROGRESS", "REVIEWED", "COMPLETE"]:
        count = report.by_status.get(status, 0)
        if count > 0:
            typer.echo(f"  {status}: {count}")

    if show_all:
        typer.echo("")
        for gene in report.genes:
            typer.echo(f"  {gene['gene_symbol']}: {gene['status']}")

    if update:
        typer.echo("\nStatus fields updated in YAML files.")


@app.command()
def analyze_evidence_sources(
    organism: Annotated[
        str, typer.Option("--organism", "-o", help="Organism subdirectory under genes/")
    ] = "human",
    genes_dir: Annotated[
        Path, typer.Option("--genes-dir", help="Root genes directory")
    ] = Path("genes"),
    cache_path: Annotated[
        Path,
        typer.Option(
            "--type-cache", help="TSV cache of PMID -> PubMed publication types"
        ),
    ] = Path("publications/publication_types.tsv"),
    output_dir: Annotated[
        Path, typer.Option("--output-dir", help="Directory for the report and TSVs")
    ] = Path("reports/evidence_sources"),
    refresh: Annotated[
        bool, typer.Option("--refresh", help="Re-fetch all publication types from PubMed")
    ] = False,
    no_network: Annotated[
        bool,
        typer.Option(
            "--no-network", help="Do not query PubMed; classify only from the cache"
        ),
    ] = False,
):
    """Analyze which evidence sources support GO annotation review decisions.

    Cross-tabulates reference publication_type (review vs primary vs deep
    research, inferred from PubMed PT metadata) against the manuscript section
    of each supporting-text snippet and the curator's review action, to test
    hypotheses about whether reviews / abstracts / deep research suffice.

    Examples:
        ai-gene-review analyze-evidence-sources --organism human
        ai-gene-review analyze-evidence-sources -o human --no-network
    """
    from ai_gene_review.tools.analyze_evidence_sources import (
        analyze_evidence_sources as _run,
    )

    report_path = _run(
        organism=organism,
        genes_dir=genes_dir,
        cache_path=cache_path,
        output_dir=output_dir,
        refresh=refresh,
        network=not no_network,
    )
    typer.echo(f"Report written to {report_path}")


@app.command()
def fetch_panther_paint(
    family: Annotated[
        Optional[str],
        typer.Argument(help="PANTHER family id (e.g., PTHR10177). Omit with --all."),
    ] = None,
    all_families: Annotated[
        bool,
        typer.Option(
            "--all",
            help="Process every cached family under interpro/panther/ in a single "
            "leaf-GAF pass (skips families with no node annotations).",
        ),
    ] = False,
    output_dir: Annotated[
        Optional[Path],
        typer.Option(
            "--output-dir",
            "-o",
            help="Repo root (default: current directory). Slice is written to "
            "interpro/panther/<FAMILY>/.",
        ),
    ] = None,
    cache_dir: Annotated[
        Optional[Path],
        typer.Option(
            "--cache-dir",
            help="Where to cache the downloaded PAINT GAFs (default: <repo>/.cache/panther/paint-<release>-<snapshot>).",
        ),
    ] = None,
    extra_uniprot: Annotated[
        Optional[List[str]],
        typer.Option(
            "--extra-uniprot",
            help="Extra member UniProt id(s) to include when resolving nodes "
            "(repeatable). Single-family mode only.",
        ),
    ] = None,
    force_download: Annotated[
        bool,
        typer.Option("--force-download", help="Re-download source GAFs even if cached."),
    ] = False,
):
    """Fetch PANTHER PAINT (PTN node-level) annotations for a family (or --all).

    Resolves the family's PTN tree nodes (from its cached ``<FAM>-entries.csv``
    member list joined against the leaf IBA GAF), then slices the node-level
    ``IBD.gaf`` (IBD/IRD/IKR annotations) for those nodes. Writes:

        interpro/panther/<FAMILY>/<FAMILY>-paint.tsv   (one row per node annotation)

    Run ``fetch-gene`` for a member first (or otherwise populate the family's
    ``<FAMILY>-entries.csv``) so the member list is available.

    Examples:
        ai-gene-review fetch-panther-paint PTHR10177
        ai-gene-review fetch-panther-paint PTHR35730 --extra-uniprot Q67XT3
        ai-gene-review fetch-panther-paint --all
    """
    from ai_gene_review.etl.panther_families import paint_cache_dir
    from ai_gene_review.etl.panther_paint import (
        fetch_family_paint,
        fetch_all_family_paint,
    )

    repo_root = output_dir or Path.cwd()
    cache = cache_dir or paint_cache_dir(repo_root / ".cache" / "panther")
    panther_root = repo_root / "interpro" / "panther"

    if all_families:
        if family:
            typer.echo("❌ Pass either a FAMILY or --all, not both.")
            raise typer.Exit(code=1)
        typer.echo(
            "Resolving PTN nodes for ALL cached families (single leaf-GAF pass; "
            "this downloads/caches PAINT GAFs)..."
        )
        counts, removed = fetch_all_family_paint(
            panther_root, cache_dir=cache, force_download=force_download
        )
        total = sum(counts.values())
        typer.echo(
            f"✓ Wrote PAINT slices for {len(counts)} family/families "
            f"({total} node-level annotations total)."
        )
        if removed:
            typer.echo(
                f"  Removed {len(removed)} stale slice(s): {', '.join(removed)}"
            )
        return

    if not family:
        typer.echo("❌ Provide a FAMILY id or use --all.")
        raise typer.Exit(code=1)

    family_dir = panther_root / family
    entries_csv = family_dir / f"{family}-entries.csv"
    if not entries_csv.exists():
        typer.echo(
            f"❌ {entries_csv} not found. Fetch the family first "
            f"(e.g. via fetch-gene for a member of {family})."
        )
        raise typer.Exit(code=1)

    typer.echo(f"Resolving PTN nodes for {family} (this downloads/caches PAINT GAFs)...")
    tsv_path, nodes = fetch_family_paint(
        family,
        entries_csv=entries_csv,
        out_dir=family_dir,
        cache_dir=cache,
        extra_uniprot=extra_uniprot,
        force_download=force_download,
    )
    if tsv_path is None:
        typer.echo(f"✓ {family}: {len(nodes)} node(s), no node-level annotations")
        typer.echo("  No PAINT slice retained; any stale slice was removed.")
        return
    n_annotations = sum(1 for _ in tsv_path.read_text().splitlines()) - 1
    typer.echo(
        f"✓ {family}: {len(nodes)} node(s), {n_annotations} node-level annotation(s)"
    )
    typer.echo(f"  {tsv_path}")


@app.command()
def fetch_gocam(
    model_id: Annotated[
        str,
        typer.Argument(
            help="GO-CAM model id (bare, gomodel: CURIE, or model URL)"
        ),
    ],
    cache_dir: Annotated[
        Path,
        typer.Option("--cache-dir", help="Top-level GO-CAM cache directory"),
    ] = Path("gocams"),
    force: Annotated[
        bool,
        typer.Option("--force", "-f", help="Re-fetch even if already cached"),
    ] = False,
):
    """Fetch and cache a single GO-CAM model as gocams/<id>/<id>-src.yaml.

    The model is downloaded as low-level Minerva JSON and translated into the
    activity-centric gocam-py YAML representation.

    Examples:
        ai-gene-review fetch-gocam gomodel:568b0f9600000284
        ai-gene-review fetch-gocam 568b0f9600000284 --force
    """
    from ai_gene_review.etl.gocam import cache_gocam_model, normalize_gocam_id

    mid = normalize_gocam_id(model_id)
    out = cache_gocam_model(mid, cache_dir=cache_dir, force=force)
    typer.echo(f"✓ Cached GO-CAM {mid}: {out}")


@app.command()
def cache_gocams(
    cache_dir: Annotated[
        Path,
        typer.Option("--cache-dir", help="Top-level GO-CAM cache directory"),
    ] = Path("gocams"),
    force: Annotated[
        bool,
        typer.Option("--force", "-f", help="Re-fetch models already cached"),
    ] = False,
    limit: Annotated[
        Optional[int],
        typer.Option("--limit", help="Only fetch the first N models (for testing)"),
    ] = None,
    no_index: Annotated[
        bool,
        typer.Option("--no-index", help="Skip rebuilding gocams/index.tsv afterwards"),
    ] = False,
):
    """Cache all ~2k production GO-CAM models, then rebuild the gene index.

    Each model is written to gocams/<id>/<id>-src.yaml. After caching, a
    gocams/index.tsv mapping gene products to GO-CAM activities is rebuilt
    (unless --no-index is given).

    Examples:
        ai-gene-review cache-gocams
        ai-gene-review cache-gocams --limit 50
    """
    from ai_gene_review.etl.gocam import (
        build_gene_index,
        cache_all_production_models,
    )

    def progress(done: int, total: int, ok: int, failed: int) -> None:
        if done % 50 == 0 or done == total:
            typer.echo(f"  {done}/{total} (ok={ok}, failed={failed})")

    summary = cache_all_production_models(
        cache_dir=cache_dir, force=force, limit=limit, progress=progress
    )
    typer.echo(
        f"✓ Cached {summary['ok']}/{summary['total']} GO-CAM models"
        f" ({summary['failed']} failed)"
    )
    for mid, err in summary["failures"][:20]:
        typer.echo(f"  ✗ {mid}: {err}")

    if not no_index:
        index = build_gene_index(cache_dir=cache_dir)
        n_rows = len(index.read_text().strip().splitlines()) - 1
        typer.echo(f"✓ Wrote {index} ({n_rows} activity rows)")


@app.command()
def seed_gocam_review(
    model_id: Annotated[
        str,
        typer.Argument(help="GO-CAM model id (must already be cached)"),
    ],
    cache_dir: Annotated[
        Path,
        typer.Option("--cache-dir", help="Top-level GO-CAM cache directory"),
    ] = Path("gocams"),
    force: Annotated[
        bool,
        typer.Option("--force", "-f", help="Overwrite an existing review stub"),
    ] = False,
):
    """Seed a GoCamReview stub at gocams/<id>/<id>-review.yaml.

    One activity_reviews entry is created per cached annoton, pre-filled with the
    gene product / MF / BP / CC and PENDING assessments to be completed by a
    reviewer. Validate with:
    `uv run linkml-validate -s src/ai_gene_review/schema/gene_review.yaml -C GoCamReview <file>`
    """
    from ai_gene_review.etl.gocam import seed_gocam_review as _seed

    out = _seed(model_id, cache_dir=cache_dir, force=force)
    typer.echo(f"✓ Seeded GO-CAM review stub: {out}")


@app.command()
def gocam_index(
    cache_dir: Annotated[
        Path,
        typer.Option("--cache-dir", help="Top-level GO-CAM cache directory"),
    ] = Path("gocams"),
):
    """Rebuild gocams/index.tsv from the cached GO-CAM models.

    Produces one row per activity (annoton): gene product, model, taxon,
    molecular function, biological process, and cellular component.
    """
    from ai_gene_review.etl.gocam import build_gene_index

    index = build_gene_index(cache_dir=cache_dir)
    n_rows = len(index.read_text().strip().splitlines()) - 1
    typer.echo(f"✓ Wrote {index} ({n_rows} activity rows)")


@app.command()
def gocam_compartments(
    model_ids: Annotated[
        Optional[List[str]],
        typer.Argument(help="GO-CAM model ids (default: every cached model)"),
    ] = None,
    cache_dir: Annotated[
        Path,
        typer.Option("--cache-dir", help="Top-level GO-CAM cache directory"),
    ] = Path("gocams"),
    ontology: Annotated[
        str,
        typer.Option("--ontology", help="oaklib handle for GO (e.g. sqlite:obo:go, simpleobo:go-basic.obo)"),
    ] = "sqlite:obo:go",
    output: Annotated[
        Optional[Path],
        typer.Option("--output", "-o", help="Write the YAML report here instead of stdout"),
    ] = None,
    all_rows: Annotated[
        bool,
        typer.Option("--all-rows", help="Report every location and edge, not only problems"),
    ] = False,
    modules_dir: Annotated[
        Optional[Path],
        typer.Option(
            "--modules-dir",
            help="Modules whose gocam_associations pins can explain non-adjacent edges ('' to skip)",
        ),
    ] = Path("modules"),
    genes_dir: Annotated[
        Optional[Path],
        typer.Option(
            "--genes-dir",
            help="Gene folders giving known protein locations for regulation edges ('' to skip)",
        ),
    ] = Path("genes"),
):
    """Check GO-CAM activity locations against a disjoint compartment model.

    Flags `occurs_in` terms that no is_a/part_of path places in a distinct
    compartment (e.g. chromatin), and causal edges between activities in
    compartments that share no boundary (e.g. cytosol -> extracellular region).
    A non-adjacent edge is EXPLAINED when a module pinned to both activities has
    a path through a transport step, and RELOCATING when it regulates a protein
    known (from its gene folder) to sit next to the regulator.
    The compartment set and adjacency live in
    src/ai_gene_review/data/gocam_compartments.yaml; see
    projects/GOCAM_COMPARTMENTS.md.

    Examples:
        ai-gene-review gocam-compartments 59cc772c00000000 600ced8500002343
        ai-gene-review gocam-compartments -o reports/gocam-compartments.yaml
    """
    import yaml as _yaml

    from ai_gene_review.etl.gocam import normalize_gocam_id
    from ai_gene_review.gocam_compartments import (
        CompartmentModel,
        ProteinLocationIndex,
        check_cached_models,
        iter_cached_models,
        oak_ancestor_fn,
        summarize,
    )
    from ai_gene_review.gocam_module_bridges import ModuleBridgeIndex

    if model_ids:
        paths = []
        for mid in model_ids:
            bare = normalize_gocam_id(mid)
            p = cache_dir / bare / f"{bare}-src.yaml"
            if not p.exists():
                raise typer.BadParameter(f"model not cached: {p} (run fetch-gocam first)")
            paths.append(p)
    else:
        paths = list(iter_cached_models(cache_dir))
    ancestors = oak_ancestor_fn(ontology)
    cm = CompartmentModel.load()
    explainer = (
        ModuleBridgeIndex.from_dir(modules_dir).explain
        if modules_dir and str(modules_dir) not in ("", ".")
        else None
    )
    protein_locations = (
        ProteinLocationIndex(genes_dir, cm, ancestors)
        if genes_dir and str(genes_dir) not in ("", ".")
        else None
    )
    reports = check_cached_models(paths, ancestors, cm, explainer, protein_locations)
    doc = {
        "summary": summarize(reports),
        "models": [
            r.to_dict(all_rows=all_rows)
            for r in reports
            if all_rows or r.unresolved or r.nonadjacent or r.relocating or r.explained
        ],
    }
    text = _yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=120)
    if output:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(text)
        s = doc["summary"]
        typer.echo(
            f"✓ Wrote {output}: {s['n_models']} models, "
            f"{s['n_models_with_unresolved']} with unresolved locations, "
            f"{s['n_models_with_nonadjacent']} with unexplained non-adjacent causal edges, "
            f"{s['n_models_with_relocating']} with relocating, "
            f"{s['n_models_with_explained']} with module-explained"
        )
    else:
        typer.echo(text)


@app.command()
def rank_gocams(
    gocams_dir: Annotated[
        Path,
        typer.Option(
            "--gocams-dir",
            help="Directory of cached GO-CAM models and reviews",
            exists=True,
            file_okay=False,
        ),
    ] = Path("gocams"),
    min_activities: Annotated[
        int,
        typer.Option("--min-activities", min=1, help="Skip models with fewer assessed activities"),
    ] = 1,
    limit: Annotated[
        Optional[int],
        typer.Option("--limit", "-n", min=1, help="Only report the N worst models"),
    ] = None,
    output: Annotated[
        Optional[Path],
        typer.Option("--output", "-o", help="Write the TSV to this file instead of stdout"),
    ] = None,
):
    """Rank reviewed GO-CAM models from worst to best, as TSV.

    The score is the mean over a model's activities of OK = 1, UNCERTAIN = 0.5
    and WRONG = 0. Ties go to the model with more WRONG activities, then more
    conflicts with gene reviews, then more QC flags. Models without a review
    are not ranked.

    Examples:
        ai-gene-review rank-gocams --min-activities 3 --limit 20
        ai-gene-review rank-gocams -o reports/gocam-ranking.tsv
    """
    from ai_gene_review.gocam_rank import rank_gocams as _rank
    from ai_gene_review.gocam_rank import write_ranking_tsv

    rows = _rank(gocams_dir, min_activities=min_activities)[:limit]
    if output:
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("w", encoding="utf-8", newline="") as handle:
            write_ranking_tsv(rows, handle)
        typer.echo(f"✓ Wrote {len(rows)} ranked models to {output}")
    else:
        write_ranking_tsv(rows, sys.stdout)


@app.command()
def gocam_lint(
    model_ids: Annotated[
        Optional[List[str]],
        typer.Argument(help="GO-CAM model ids to lint (default: every cached model)"),
    ] = None,
    cache_dir: Annotated[
        Path,
        typer.Option("--cache-dir", help="Top-level GO-CAM cache directory"),
    ] = Path("gocams"),
    rule_ids: Annotated[
        Optional[List[str]],
        typer.Option("--rule", "-r", help="Only run these rules (repeatable)"),
    ] = None,
    no_ontology: Annotated[
        bool,
        typer.Option("--no-ontology", help="Skip rules that need GO (no download)"),
    ] = False,
    min_severity: Annotated[
        str,
        typer.Option("--min-severity", help="ERROR, WARNING or INFO"),
    ] = "INFO",
    output: Annotated[
        Optional[Path],
        typer.Option("--output", "-o", help="Write findings as TSV to this file"),
    ] = None,
    list_rules: Annotated[
        bool,
        typer.Option("--list-rules", help="List the available rules and exit"),
    ] = False,
):
    """Report structural anomalies in cached GO-CAM models.

    Rules cover impossible compartment crossings on direct causal edges,
    same-gene chains, duplicate activities, opposite-sign fan-out, transcription
    factors with direct edges, ligands as receptor inputs, generic or binding
    MFs, orphans, disconnected components and near-duplicate models. See
    docs/gocam_lint.md. Ontology rules use the oaklib GO SQLite build
    (downloaded on first use).

    Examples:
        ai-gene-review gocam-lint 59cc772c00000000
        ai-gene-review gocam-lint --min-severity WARNING -o reports/gocam-lint.tsv
    """
    from ai_gene_review.etl.gocam import normalize_gocam_id, src_path
    from ai_gene_review.gocam_lint import (
        CORPUS_RULES,
        RULES,
        SEVERITY_ORDER,
        OakOracle,
        check_rule_ids,
        lint_paths,
        write_findings_tsv,
    )

    if list_rules:
        for r in RULES.values():
            tag = " [GO]" if r.needs_ontology else ""
            typer.echo(f"{r.id}{tag}: {r.description}")
        for rid, desc in CORPUS_RULES.items():
            typer.echo(f"{rid} [corpus]: {desc}")
        return
    severity = min_severity.upper()
    if severity not in SEVERITY_ORDER:
        raise typer.BadParameter(
            f"--min-severity must be one of {', '.join(SEVERITY_ORDER)}, not {min_severity!r}"
        )
    if rule_ids:
        try:
            check_rule_ids(rule_ids)
        except ValueError as exc:
            raise typer.BadParameter(f"{exc}; see --list-rules") from exc
    if model_ids:
        paths = [src_path(normalize_gocam_id(m), cache_dir) for m in model_ids]
        missing = [p for p in paths if not p.exists()]
        if missing:
            raise typer.BadParameter(f"not cached: {', '.join(map(str, missing))}")
    else:
        paths = sorted(cache_dir.glob("*/*-src.yaml"))
    oracle = None if no_ontology else OakOracle()
    findings = lint_paths(paths, oracle, rule_ids, corpus=len(paths) > 1)
    cutoff = SEVERITY_ORDER[severity]
    findings = [f for f in findings if SEVERITY_ORDER[f.severity] <= cutoff]
    findings.sort(key=lambda f: (f.model_id, SEVERITY_ORDER[f.severity], f.rule))
    if output:
        write_findings_tsv(findings, output)
        typer.echo(f"✓ Wrote {len(findings)} findings for {len(paths)} models to {output}")
    else:
        for f in findings:
            typer.echo(f"{f.model_id}\t{f.severity}\t{f.rule}\t{f.message}")
    counts: dict[tuple[str, str], int] = {}
    for f in findings:
        counts[(f.severity, f.rule)] = counts.get((f.severity, f.rule), 0) + 1
    for (sev, rid), n in sorted(counts.items(), key=lambda kv: (SEVERITY_ORDER[kv[0][0]], -kv[1])):
        typer.echo(f"{sev:8} {rid:28} {n}", err=True)


@app.command()
def subtraction_report(
    paths: Annotated[
        Optional[List[Path]],
        typer.Argument(help="Gene review YAML files or directories (default: genes/)"),
    ] = None,
    reference: Annotated[
        Optional[List[str]],
        typer.Option(
            "--ref",
            "-r",
            help="Reference id(s) to subtract, e.g. GO_REF:0000033 (repeatable)",
        ),
    ] = None,
    evidence: Annotated[
        Optional[List[str]],
        typer.Option(
            "--evidence",
            "-e",
            help="Evidence code(s) to subtract, e.g. IBA (repeatable)",
        ),
    ] = None,
    mode: Annotated[
        str,
        typer.Option(
            help="When both --ref and --evidence are given: 'any' (match either) or 'all' (match both)"
        ),
    ] = "any",
    keep_only: Annotated[
        bool,
        typer.Option(
            "--keep-only",
            help="Invert: subtract everything EXCEPT the filter (e.g. --keep-only -e IBA "
            "removes all non-IBA annotations, showing what is lost if IBA were the only "
            "evidence -- i.e. where IBA is too conservative)",
        ),
    ] = False,
    exclude_branch: Annotated[
        Optional[List[str]],
        typer.Option(
            "--exclude-branch",
            help="Drop terms under this branch from the report, e.g. GO:0005488 to "
            "suppress low-information 'binding' molecular functions (repeatable)",
        ),
    ] = None,
    output: Annotated[
        Optional[Path],
        typer.Option(
            "--output",
            "-o",
            help="Output path. For markdown a file; for tsv a prefix "
            "(writes <prefix>-lost-annotations.tsv and <prefix>-core-functions.tsv)",
        ),
    ] = None,
    output_format: Annotated[
        str,
        typer.Option("--format", "-f", help="Output format: markdown or tsv"),
    ] = "markdown",
    adapter: Annotated[
        str,
        typer.Option(help="OAK adapter for GO closure"),
    ] = "sqlite:obo:go",
    no_closure: Annotated[
        bool,
        typer.Option(
            "--no-closure",
            help="Disable ontology closure (exact-term matching only)",
        ),
    ] = False,
    max_detail_genes: Annotated[
        Optional[int],
        typer.Option(help="Limit per-gene detail in the markdown report"),
    ] = None,
):
    """Report what is lost if a REF/evidence-code is removed from reviews.

    For the chosen reference id(s) and/or evidence code(s) (e.g. IBA /
    GO_REF:0000033), simulates removing the matching annotations and reports:

    \b
    1. Endorsed (ACCEPT/KEEP_AS_NON_CORE) annotations that disappear, flagged
       UNIQUE (no survivor covers the term) or REDUNDANT (a surviving annotation
       still asserts the term or a more specific descendant).
    2. Each core_functions GO term as RETAINED (still grounded by a survivor),
       LOST (only the subtracted evidence grounded it), or UNSUPPORTED.

    Closure (is_a + part_of) is applied so a specific surviving annotation can
    ground a more general core-function term.

    Use --keep-only to invert the scenario: subtract everything EXCEPT the
    filter. ``--keep-only -e IBA`` removes all non-IBA annotations, so LOST
    core_functions are the biology that IBA alone would miss (IBA too
    conservative).

    Examples:

    \b
        ai-gene-review subtraction-report -e IBA
        ai-gene-review subtraction-report -r GO_REF:0000033 -o reports/iba --format tsv
        ai-gene-review subtraction-report genes/human -e IBA -e ISS
        ai-gene-review subtraction-report genes/human --keep-only -e IBA
    """
    from ai_gene_review.analysis.subtraction_report import (
        SubtractionFilter,
        SubtractionReporter,
        iter_review_files,
        make_go_ancestor_fn,
        render_markdown,
        summarize,
        write_tsv_reports,
    )

    if not reference and not evidence:
        typer.echo(
            "Error: provide at least one --ref or --evidence to subtract.", err=True
        )
        raise typer.Exit(code=1)

    filt = SubtractionFilter.create(
        reference_ids=reference or [],
        evidence_codes=evidence or [],
        mode=mode,
        complement=keep_only,
    )

    search_paths = paths if paths else [Path("genes")]
    files = iter_review_files(search_paths)
    if not files:
        typer.echo("Error: no *-ai-review.yaml files found.", err=True)
        raise typer.Exit(code=1)
    typer.echo(
        f"Analyzing {len(files)} review files (filter: {filt.describe()})...", err=True
    )

    exclude_branches = frozenset(exclude_branch or [])
    if no_closure:
        if exclude_branches:
            typer.echo(
                "Error: --exclude-branch requires ontology closure (drop --no-closure).",
                err=True,
            )
            raise typer.Exit(code=1)
        reporter = SubtractionReporter()
    else:
        reporter = SubtractionReporter(
            ancestors=make_go_ancestor_fn(adapter),
            exclude_branches=exclude_branches,
        )

    results = reporter.analyze_files(files, filt)

    if output_format == "tsv":
        prefix = output if output else Path("reports/subtraction")
        lost_path, cf_path = write_tsv_reports(results, prefix)
        typer.echo(f"✓ Wrote {lost_path}")
        typer.echo(f"✓ Wrote {cf_path}")
    elif output_format == "markdown":
        md = render_markdown(results, filt, max_detail_genes=max_detail_genes)
        if output:
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(md)
            typer.echo(f"✓ Wrote {output}")
        else:
            typer.echo(md)
    else:
        typer.echo(f"Error: unknown format {output_format!r}", err=True)
        raise typer.Exit(code=1)

    summary = summarize(results, filt)
    sc = summary["core_function_status_counts"]
    typer.echo(
        f"Summary: {summary['n_subtracted_annotations']} annotations subtracted; "
        f"{summary['n_lost_endorsed']} endorsed lost "
        f"({summary['n_lost_endorsed_unique']} unique); "
        f"core_functions terms RETAINED {sc['RETAINED']} / LOST {sc['LOST']} / "
        f"UNSUPPORTED {sc['UNSUPPORTED']}",
        err=True,
    )


@app.command()
def scan_module(
    module_path: Annotated[
        Path, typer.Argument(help="ModuleReview YAML (e.g. modules/septal_junction.yaml)")
    ],
    taxa: Annotated[
        Optional[str],
        typer.Option("--taxa", help="Comma-separated NCBI taxon ids to scan"),
    ] = None,
    targets: Annotated[
        Optional[Path],
        typer.Option("--targets", help="JSON file of target genomes colocated with the "
                     "module: list of {taxon, label, class} objects"),
    ] = None,
    homology: Annotated[
        bool, typer.Option("--homology", help="Also run phmmer homology (needs pyhmmer)")
    ] = False,
    rbh: Annotated[
        bool, typer.Option("--rbh", help="Reciprocal-best-hit ortholog assignment "
                           "(disambiguates paralogs; needs --source-taxon and pyhmmer)")
    ] = False,
    source_taxon: Annotated[
        Optional[str],
        typer.Option("--source-taxon", help="Taxon id of the module's exemplar organism "
                     "(required for --rbh; e.g. 103690 for Nostoc PCC 7120)"),
    ] = None,
    out_dir: Annotated[
        Optional[Path],
        typer.Option("--out", "-o", help="Directory for result TSVs (default: alongside module)"),
    ] = None,
):
    """Scan target genomes for members of a module, using the module's own family
    terms and representative-member exemplars (generic gap-filling / member detection).

    Examples:
        ai-gene-review scan-module modules/septal_junction.yaml --taxa 63737,1111708
        ai-gene-review scan-module modules/septal_junction.yaml \\
            --targets modules/septal_junction/scan_targets.json --homology
    """
    import json as _json
    from ai_gene_review.module_scan import scan_module as _scan, organism_name as _org

    labels: dict[str, str] = {}
    tax_list: list[str] = []
    if targets:
        spec = _json.loads(Path(targets).read_text())
        for t in spec:
            tid = str(t["taxon"])
            tax_list.append(tid)
            labels[tid] = f"{t.get('class', '')}:{t.get('label', tid)}".strip(":")
    if taxa:
        tax_list += [t.strip() for t in taxa.split(",") if t.strip()]
    tax_list = list(dict.fromkeys(tax_list))
    if not tax_list:
        typer.echo("Provide --taxa and/or --targets", err=True)
        raise typer.Exit(code=1)

    # Guard rail: show the organism each taxon actually resolves to, so a wrong-taxon id
    # (e.g. a fungus taxon pasted for a cyanobacterium) is obvious before trusting results.
    typer.echo("Resolved target organisms:")
    for tid in tax_list:
        typer.echo(f"  {tid}\t{_org(tid) or '(unknown taxon!)'}")

    tables = _scan(Path(module_path), tax_list, homology=homology,
                   rbh=rbh, source_taxon=source_taxon)

    def _lab(tid: str) -> str:
        return labels.get(tid, tid)

    typer.echo(f"Components grounded in {module_path}:")
    for c in tables["components"]:
        typer.echo(f"  - {c['component']}: family={c['family_terms']} exemplars={c['exemplars']}")

    typer.echo("\nMethod A - InterPro family membership (n members per taxon):")
    fam = tables["family_membership"]
    comps = list(dict.fromkeys(r["component"] for r in fam))
    typer.echo("component\tinterpro\t" + "\t".join(_lab(t) for t in tax_list))
    for comp in comps:
        rs = [r for r in fam if r["component"] == comp]
        ipr = rs[0]["interpro"]
        cells = [str(next((r["n_members"] for r in rs if r["taxon"] == t), "")) for t in tax_list]
        typer.echo(f"{comp}\t{ipr}\t" + "\t".join(cells))

    if homology:
        gated = source_taxon is not None
        legend = "O = reciprocal ortholog, h = homolog only (not reciprocal)" if gated else "Y = E<=1e-5"
        typer.echo(f"\nMethod B - phmmer homology ({legend}):")
        hom = tables["homology"]
        typer.echo("component\t" + "\t".join(_lab(t) for t in tax_list))
        for comp in comps:
            cells = []
            for t in tax_list:
                r = next((x for x in hom if x["component"] == comp and x["taxon"] == t), None)
                if not r or r["best_hit"] == "-":
                    cells.append("none")
                elif gated and t != source_taxon:
                    mark = "O" if r.get("ortholog") else ("h" if r["detected"] else "n")
                    cells.append(f"{mark}({r['best_hit']},{r['evalue']},{r['pct_id']}%)")
                else:
                    cells.append(f"{'Y' if r['detected'] else 'n'}({r['best_hit']},{r['evalue']},{r['pct_id']}%)")
            typer.echo(comp + "\t" + "\t".join(cells))

    if rbh:
        typer.echo("\nReciprocal best hits (reciprocal = true 1:1 ortholog):")
        typer.echo("exemplar\ttaxon\tfwd_hit\tfwd_E\trev_hit\treciprocal")
        for r in tables.get("rbh", []):
            typer.echo(f"{r['exemplar']}\t{r['taxon']}\t{r['fwd_hit']}\t{r['fwd_evalue']}"
                       f"\t{r['rev_hit']}\t{r['reciprocal']}")

    out = out_dir or Path(module_path).with_suffix("")
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    for name, rows in tables.items():
        if not rows:
            continue
        cols = list(rows[0].keys())
        p = out / f"scan_{name}.tsv"
        p.write_text("\t".join(cols) + "\n" + "\n".join(
            "\t".join(str(r[c]) for c in cols) for r in rows) + "\n")
        typer.echo(f"wrote {p}", err=True)


@app.command()
def build_panther_obo(
    output_dir: Annotated[
        Optional[Path],
        typer.Option("--output-dir", help="Repository root (default: cwd)."),
    ] = None,
    cache_dir: Annotated[
        Optional[Path],
        typer.Option(
            help="Where to cache the download (default: <repo>/.cache/panther)."
        ),
    ] = None,
    force_download: Annotated[
        bool, typer.Option("--force-download", help="Re-download even if cached.")
    ] = False,
):
    """Build interpro/panther/panther.obo from PANTHER HMM classifications.

    PANTHER family/subfamily ids have no ontology to validate against, and
    InterPro indexes only families (204 for every :SF accession). This converts
    PANTHER's own classification file into an OBO that OAK reads via the
    ``simpleobo:`` adapter, giving existence and label checking for both module
    and gene-review validation.

    Example:
        ai-gene-review build-panther-obo
    """
    from ai_gene_review.etl.panther_families import (
        fetch_hmm_classifications,
        parse_hmm_classifications,
        write_panther_obo,
    )

    repo_root = output_dir or Path.cwd()
    cache = cache_dir or (repo_root / ".cache" / "panther")
    source = fetch_hmm_classifications(cache, force_download=force_download)
    entries = parse_hmm_classifications(source.read_text().splitlines())
    out_path = write_panther_obo(
        entries, repo_root / "interpro" / "panther" / "panther.obo"
    )
    families = sum(1 for e in entries if not e.is_subfamily)
    typer.echo(
        f"✓ Wrote {out_path} ({families} families, "
        f"{len(entries) - families} subfamilies)."
    )


@app.command()
def refresh_panther_members(
    output_dir: Annotated[
        Optional[Path],
        typer.Option("--output-dir", help="Repository root (default: cwd)."),
    ] = None,
    cache_dir: Annotated[
        Optional[Path],
        typer.Option(help="Where to cache downloads (default: <repo>/.cache/panther)."),
    ] = None,
    organism: Annotated[
        Optional[List[str]],
        typer.Option(
            "--organism",
            help="PANTHER organism slug to include (repeatable). Defaults to the "
            "set covering species curated in this repository.",
        ),
    ] = None,
    no_uniprot_fallback: Annotated[
        bool,
        typer.Option(
            "--no-uniprot-fallback",
            help="Skip the UniProt lookup, both for accessions PANTHER's "
            "per-organism files do not cover and for recording where UniProt "
            "disagrees with them (offline / faster, but lower coverage).",
        ),
    ] = False,
    rebuild: Annotated[
        bool,
        typer.Option(
            "--rebuild",
            help="Regenerate every row from scratch, re-resolving accessions "
            "already indexed and dropping ones no longer cited. By default the "
            "refresh only adds rows for newly cited accessions, so it does not "
            "rewrite rows other open PRs depend on.",
        ),
    ] = False,
):
    """Build or extend the PANTHER member index (.cache/panther/panther-members-<release>.tsv).

    Builds a pruned UniProt-accession -> PANTHER-family index covering every
    accession cited in modules/: all ``representative_members`` whether or not
    their descriptor carries a family id (an ungrounded descriptor is precisely
    the one whose members need resolving), plus accessions appearing only in
    prose. Accessions that resolve nowhere are recorded in the file. This is what
    catches a mis-grounded family (as opposed to a merely mislabelled one): the
    declared family must actually contain the protein the descriptor names.

    Example:
        ai-gene-review refresh-panther-members --organism human --organism e_coli
    """
    from ai_gene_review.etl.panther_families import (
        DEFAULT_ORGANISMS,
        build_member_index,
        fetch_panther_from_uniprot,
        fetch_sequence_classification,
        apply_member_overrides,
        incremental_member_index,
        load_member_index,
        load_member_index_alternates,
        load_member_index_gaps,
        member_index_path,
        panther_assignments_conflict,
        load_member_overrides,
        settle_member_alternates,
        write_member_index,
    )
    import yaml

    from ai_gene_review.validation.module_validator import (
        iter_all_representative_accessions,
    )
    from ai_gene_review.validation.prose_panther_scan import collect_claims

    repo_root = output_dir or Path.cwd()
    from ai_gene_review.etl.panther_families import (
        fetch_hmm_classifications,
        hmm_url,
        panther_cache_dir,
        switch_release,
    )

    cache = cache_dir or panther_cache_dir(repo_root)
    organisms = list(organism) if organism else list(DEFAULT_ORGANISMS)

    # During a PANTHER switch, validators read the previous release's names and
    # memberships from this cache without downloading anything; warm it here. Only the
    # default organisms: they are what the validators read, whatever --organism says.
    previous = switch_release()  # raises on a misconfigured switch
    if previous is not None:
        fetch_hmm_classifications(cache, url=hmm_url(previous))
        for slug in DEFAULT_ORGANISMS:
            fetch_sequence_classification(slug, cache, release=previous)
        typer.echo(f"cached PANTHER {previous} classifications for the switch allowance")

    # Every representative member, grounded or not -- an ungrounded descriptor's
    # members are the ones whose real family most needs resolving -- plus the
    # accessions cited only in prose, which the prose scan checks.
    accessions: set[str] = set()
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)  # ~10x faster when present
    for path in sorted((repo_root / "modules").rglob("*.yaml")):
        doc = yaml.load(path.read_text(), Loader=loader)
        accessions.update(iter_all_representative_accessions(doc))
    prose = {c.accession for c in collect_claims(repo_root / "modules")}
    accessions.update(prose)
    typer.echo(
        f"{len(accessions)} accessions cited in modules/ "
        f"({len(prose)} of them appearing in prose)"
    )

    # Family reviews name proteins under a declared subfamily -- representative
    # members and the positive/negative controls that make a residue site
    # falsifiable. Those are exactly the assertions the member index exists to
    # check, so they must be indexed too or the check reports UNRESOLVED forever.
    family_accessions: set[str] = set()
    for path in sorted((repo_root / "interpro" / "panther").glob("PTHR*/PTHR*-review.yaml")):
        doc = yaml.load(path.read_text(), Loader=loader) or {}
        for sub in doc.get("subfamilies") or []:
            for member in sub.get("representative_members") or []:
                if isinstance(member, dict) and member.get("id"):
                    family_accessions.add(member["id"].split(":")[-1])
        for site in doc.get("residue_sites") or []:
            for key in ("positive_controls", "negative_controls"):
                for ctl in site.get(key) or []:
                    if isinstance(ctl, dict) and ctl.get("id"):
                        family_accessions.add(ctl["id"].split(":")[-1])
            anchor = site.get("anchor")
            if isinstance(anchor, dict) and anchor.get("id"):
                family_accessions.add(anchor["id"].split(":")[-1])
    if family_accessions:
        typer.echo(
            f"{len(family_accessions)} accessions cited in family reviews "
            f"({len(family_accessions - accessions)} not already covered)"
        )
    accessions.update(family_accessions)

    members_path = member_index_path(repo_root)
    existing = {} if rebuild else load_member_index(members_path)
    # Accessions already confirmed absent from both sources are not re-queried
    # on every run (that re-parse of ~300 MB of classifications is what made an
    # otherwise no-op refresh take a minute); --rebuild re-checks them.
    known_absent = set() if rebuild else load_member_index_gaps(members_path).absent
    alternates = {} if rebuild else load_member_index_alternates(members_path)
    counts = {"files": 0, "uniprot": 0, "classifications": 0}

    def resolve(needed: set[str]) -> dict[str, str]:
        typer.echo(f"resolving {len(needed)} accession(s) not yet indexed...")
        paths = []
        for slug in organisms:
            classification = fetch_sequence_classification(slug, cache)
            if classification is None:
                typer.echo(f"  ⚠ no PANTHER classification for organism '{slug}'")
                continue
            paths.append(classification)
        counts["classifications"] = len(paths)
        found = build_member_index(needed, paths)
        counts["files"] = len(found)
        if not no_uniprot_fallback:
            # Ask UniProt about every newly needed accession, not only the ones the
            # files miss: for some proteins the two sources disagree, and neither
            # is privileged, so the UniProt value is recorded as an alternate that
            # membership checks also accept (reporting the disagreement).
            #
            # One gap, left open deliberately: a cited chain or isoform id
            # (P57764-PRO_0000437526, Q14114-4) can never appear in the
            # classification files, which key on bare accessions, so it always
            # takes UniProt's value with nothing to conflict against. Where the
            # two sources disagree about the parent entry, the index can hold the
            # file value for the entry beside the UniProt value for its chain with
            # no alternate recorded. Closing it means asking the files about each
            # cited id's parent and fanning the answer back out, which changes
            # which source wins for those ids -- a data change to the index, and
            # to what validate-families accepts for them, so it belongs in its own
            # change rather than riding along with the resolver fix.
            typer.echo(f"checking {len(needed)} accession(s) against UniProt...")
            from_uniprot = fetch_panther_from_uniprot(needed)
            for accession, family_sf in from_uniprot.items():
                if accession not in found:
                    found[accession] = family_sf
                    counts["uniprot"] += 1
                elif panther_assignments_conflict(found[accession], family_sf):
                    alternates[accession] = family_sf
        return found

    index = incremental_member_index(existing, accessions, resolve, known_absent)
    overrides_path = repo_root / "interpro" / "panther" / "panther-members-overrides.tsv"
    overrides = load_member_overrides(overrides_path)
    if overrides:
        index = apply_member_overrides(index, overrides, accessions)
        applied = len(set(overrides) & accessions)
        typer.echo(
            f"applied {applied} of {len(overrides)} curated override(s) from "
            f"{overrides_path.relative_to(repo_root)}"
        )
        if applied < len(overrides):
            typer.echo(
                "  ⚠ overrides for accessions no longer cited: "
                + ", ".join(sorted(set(overrides) - accessions))
            )
        # A curated override settles the disagreement, in either direction.
        alternates = settle_member_alternates(alternates, index, overrides)

    unresolved = accessions - set(index)
    out_path = write_member_index(
        index,
        members_path,
        unresolved,
        consulted_uniprot=not no_uniprot_fallback,
        alternates={a: f for a, f in alternates.items() if a in index},
    )
    mode = "rebuilt" if rebuild else f"kept {len(existing)} existing row(s)"
    typer.echo(
        f"✓ Wrote {out_path} ({mode}): {len(set(index) & accessions)}/"
        f"{len(accessions)} cited accessions resolved; added "
        f"{counts['files']} from {counts['classifications']} organism "
        f"classification(s) and {counts['uniprot']} from UniProt; "
        f"{len(unresolved)} unresolved, recorded in the file; "
        f"{len([a for a in alternates if a in index])} where PANTHER's files and "
        "UniProt disagree (both accepted, reported as warnings)."
    )


@app.command()
def check_panther_release():
    """Report whether PANTHER has moved past the pinned release or PAINT snapshot.

    Compares PANTHER_RELEASE and PAINT_SNAPSHOT (etl/panther_families.py) with
    PANTHER's FTP site and API. Exits 1 when the pinned PAINT snapshot or tree
    release is no longer what PANTHER serves; a newer library release that PAINT
    and the API do not serve yet is only reported. Needs the network.

    Example:
        ai-gene-review check-panther-release
    """
    from ai_gene_review.etl.panther_families import (
        PAINT_SNAPSHOT,
        PANTHER_RELEASE,
        panther_release_drift,
    )

    stale, notices = panther_release_drift()
    typer.echo(f"pinned: PANTHER {PANTHER_RELEASE}, PAINT snapshot {PAINT_SNAPSHOT}")
    for notice in notices:
        typer.echo(f"ℹ️  {notice}")
    for problem in stale:
        typer.echo(f"⚠️  {problem}")
    if stale:
        typer.echo("See docs/panther_node_anchoring_plan.md (Phase 2) before bumping.")
        raise typer.Exit(code=1)
    typer.echo("✓ PAINT and the tree API still serve the pinned release and snapshot.")


@app.command()
def panther_release_diff(
    target_release: Annotated[
        str, typer.Argument(help="PANTHER release to compare with, e.g. 20.0.")
    ],
    output_dir: Annotated[
        Optional[Path],
        typer.Option("--output-dir", help="Repository root (default: cwd)."),
    ] = None,
    output: Annotated[
        Optional[Path],
        typer.Option(
            "--output",
            help="Report path (default: <repo>/reports/panther-release-diff-<current>-to-<target>.yaml).",
        ),
    ] = None,
    organism: Annotated[
        Optional[List[str]],
        typer.Option(
            "--organism",
            help="PANTHER organism slug to classify members with (repeatable). Defaults "
            "to the set covering species curated in this repository.",
        ),
    ] = None,
):
    """Dry-run report of what bumping PANTHER_RELEASE to TARGET_RELEASE would change.

    Lists cited PANTHER family and subfamily ids that are gone or renamed in the
    target release, and, for every module family descriptor and family-review
    subfamily that names representative members, the id those members fall into
    in the target release, and the quotes of interpro/panther/panther.obo that the
    rebuilt artifact would break. Edits nothing; proposals are for curators to
    check. Downloads both releases' classification files into <repo>/.cache/panther
    and renders the target release's OBO there.

    Example:
        ai-gene-review panther-release-diff 20.0
    """
    import yaml

    from ai_gene_review.etl.panther_families import (
        DEFAULT_ORGANISMS,
        PANTHER_RELEASE,
        build_member_index,
        fetch_hmm_classifications,
        fetch_sequence_classification,
        hmm_url,
        parse_hmm_classifications,
        write_panther_obo,
    )
    from ai_gene_review.etl.panther_release_diff import (
        DEFAULT_SCAN_GLOBS,
        broken_obo_quotes,
        build_report,
        cited_ids,
        collect_anchors,
    )
    from ai_gene_review.validation.quote_check import default_files

    if target_release == PANTHER_RELEASE:
        raise typer.BadParameter(
            f"{target_release} is the pinned release; give the release to compare with"
        )
    repo_root = output_dir or Path.cwd()
    cache = repo_root / ".cache" / "panther"
    anchors = collect_anchors(repo_root)
    accessions = {accession for anchor in anchors for accession in anchor.members}
    organisms = list(organism or DEFAULT_ORGANISMS)

    parsed: dict = {}

    def entries(release: str) -> list:
        if release not in parsed:
            path = fetch_hmm_classifications(cache, url=hmm_url(release))
            parsed[release] = parse_hmm_classifications(path.read_text(errors="replace").splitlines())
        return parsed[release]

    def names(release: str) -> dict:
        return {entry.accession: entry.name for entry in entries(release)}

    def member_index(release: str) -> dict:
        paths = []
        for slug in organisms:
            path = fetch_sequence_classification(slug, cache, release=release)
            if path is None:
                typer.echo(f"⚠️  no PANTHER {release} classification for organism '{slug}'")
            else:
                paths.append(path)
        return build_member_index(accessions, paths)

    files = sorted({path for pattern in DEFAULT_SCAN_GLOBS for path in repo_root.glob(pattern)})
    report = build_report(
        PANTHER_RELEASE,
        target_release,
        cited_ids(files, repo_root),
        names(PANTHER_RELEASE),
        names(target_release),
        anchors,
        member_index(PANTHER_RELEASE),
        member_index(target_release),
        broken_obo_quotes(
            # validate-quotes' files, plus gene reviews, whose quotes `just validate` checks.
            sorted(set(default_files(repo_root)) | set(repo_root.glob("genes/*/*/*-ai-review.yaml"))),
            repo_root,
            repo_root / "interpro" / "panther" / "panther.obo",
            write_panther_obo(
                entries(target_release), cache / f"panther-{target_release}.obo", release=target_release
            ),
        ),
    )
    out = output or (
        repo_root / "reports" / f"panther-release-diff-{PANTHER_RELEASE}-to-{target_release}.yaml"
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(yaml.safe_dump(report, sort_keys=False, allow_unicode=True, width=120))
    typer.echo(yaml.safe_dump({"summary": report["summary"]}, sort_keys=False).rstrip())
    typer.echo(f"✓ Wrote {out}")


@app.command()
def panther_iba_eval(
    old: Annotated[str, typer.Argument(help="Earlier PAINT snapshot, RELEASE/DATE, e.g. 19.0/2025-10-01.")],
    new: Annotated[str, typer.Argument(help="Later PAINT snapshot, RELEASE/DATE, e.g. 19.0/2026-08-28.")],
    output_dir: Annotated[
        Optional[Path],
        typer.Option("--output-dir", help="Repository root (default: cwd)."),
    ] = None,
    ontology: Annotated[
        bool,
        typer.Option(
            "--ontology/--no-ontology",
            help="Consult the GO sqlite snapshot to tell obsolete terms from terms PAINT "
            "dropped everywhere (--no-ontology: corpus GOA labels only).",
        ),
    ] = True,
):
    """Score reviewed IBA rows against what PAINT did to them between two snapshots.

    Reads both snapshots' leaf GAFs (downloaded into <repo>/.cache/panther), classifies
    every positive IBA row in the gene reviews as kept, moved, removed, negated or
    term-retired, and reports drop rates per review action with the relative risk
    against ACCEPT, for all rows and for rows independent of our PAINT feedback and
    reviewed before the new snapshot. Writes
    <repo>/reports/panther-iba-eval-<old>-to-<new>.yaml and .md (git-ignored).

    Example:
        ai-gene-review panther-iba-eval 19.0/2025-10-01 19.0/2026-08-28
    """
    import yaml

    from ai_gene_review.analysis.panther_iba_eval import (
        LEAF_GAF,
        Snapshot,
        evaluate,
        go_obsolete_check,
        load_feedback,
        load_leaf_state,
        load_reviewed_rows,
        review_first_dates,
        summary_table,
    )
    from ai_gene_review.etl.panther_paint import download_cached

    repo_root = output_dir or Path.cwd()
    snapshots = [Snapshot.parse(old), Snapshot.parse(new)]
    if (snapshots[0].date, float(snapshots[0].release)) >= (
        snapshots[1].date,
        float(snapshots[1].release),
    ):
        raise typer.BadParameter(f"OLD ({old}) must be an earlier snapshot than NEW ({new})")
    cache = repo_root / ".cache" / "panther"
    rows = load_reviewed_rows(repo_root)
    accessions = {row.accession for row in rows}
    states = []
    for snap in snapshots:
        typer.echo(f"reading PAINT {snap.release}/{snap.date} leaf GAF")
        path = download_cached(snap.url(LEAF_GAF), snap.cache_dir(cache))
        states.append(load_leaf_state(path, accessions))
    report = evaluate(
        rows,
        states[0],
        states[1],
        load_feedback(repo_root),
        review_first_dates(repo_root),
        snapshots[1].date,
        go_obsolete_check(repo_root, use_ontology=ontology),
    )
    report = {"old": old, "new": new, **report}
    stem = f"panther-iba-eval-{snapshots[0].label}-to-{snapshots[1].label}"
    reports = repo_root / "reports"
    reports.mkdir(parents=True, exist_ok=True)
    (reports / f"{stem}.yaml").write_text(
        yaml.safe_dump(report, sort_keys=False, allow_unicode=True, width=120)
    )
    table = summary_table(report)
    (reports / f"{stem}.md").write_text(f"# PAINT {old} to {new}: reviewed IBA rows\n\n{table}\n")
    typer.echo(table)
    typer.echo(f"✓ Wrote {reports / stem}.yaml and .md")


@app.command()
def verify_panther_paint(
    output_dir: Annotated[
        Optional[Path],
        typer.Option("--output-dir", help="Repository root (default: cwd)."),
    ] = None,
    cache_dir: Annotated[
        Optional[Path],
        typer.Option(
            help="Where to cache the download (default: <repo>/.cache/panther/paint-<release>-<snapshot>)."
        ),
    ] = None,
):
    """Verify committed PAINT slices against PANTHER's upstream IBD.gaf.

    PTN claims are validated against ``interpro/panther/*/*-paint.tsv`` slices
    that curation PRs commit alongside the claim, so the check is self-certifying
    unless something independently confirms those slices are genuine. This
    re-derives them from upstream and checks BOTH directions: no committed row
    may be absent upstream (fabrication), and no slice may omit a row upstream
    records for a node it already carries (pruning). The second matters most --
    the loss check can only fire when the slice contains the IRD/IKR row, so a
    slice with its loss rows removed would defeat it while every remaining row
    still verified as genuine.

    Example:
        ai-gene-review verify-panther-paint
    """
    from ai_gene_review.etl.panther_families import (
        fetch_ibd_gaf,
        find_pruned_paint_rows,
        load_committed_paint_rows,
        paint_cache_dir,
        parse_ibd_row_keys,
    )

    repo_root = output_dir or Path.cwd()
    cache = cache_dir or paint_cache_dir(repo_root / ".cache" / "panther")
    upstream = parse_ibd_row_keys(fetch_ibd_gaf(cache).read_text().splitlines())
    committed = load_committed_paint_rows(repo_root / "interpro" / "panther")

    unbacked = sorted(
        (source, key)
        for key, sources in committed.items()
        if key not in upstream
        for source in sources
    )
    typer.echo(
        f"upstream IBD.gaf: {len(upstream)} node annotations; "
        f"committed slices: {len(committed)} rows"
    )
    pruned = find_pruned_paint_rows(committed, upstream)
    failed = False

    if unbacked:
        for source, key in unbacked[:50]:
            typer.echo(f"❌ {source}: {key} is not present upstream")
        typer.echo(
            f"❌ {len(unbacked)} committed PAINT row(s) have no upstream backing."
        )
        failed = True

    if pruned:
        for node, rows in sorted(pruned.items())[:50]:
            lost = sorted(r for r in rows if r[3] or r[2] in ("IRD", "IKR"))
            typer.echo(
                f"❌ {node}: slice omits {len(rows)} upstream row(s)"
                + (f", including {len(lost)} loss row(s): {lost[:3]}" if lost else "")
            )
        typer.echo(
            f"❌ {len(pruned)} node(s) have upstream rows missing from their "
            "committed slice; re-fetch with `just fetch-panther-paint <FAMILY>`."
        )
        failed = True

    if failed:
        raise typer.Exit(code=1)
    nodes_checked = len({key[0] for key in committed})
    typer.echo(
        f"✓ All {len(committed)} committed rows are backed by upstream IBD.gaf, "
        f"and each of the {nodes_checked} nodes present in a slice carries every "
        "upstream row for that node."
    )


@app.command()
def fix_panther_labels(
    files: Annotated[
        Optional[List[Path]],
        typer.Argument(help="Module YAML files (default: all of modules/)."),
    ] = None,
    output_dir: Annotated[
        Optional[Path],
        typer.Option("--output-dir", help="Repository root (default: cwd)."),
    ] = None,
    apply: Annotated[
        bool, typer.Option("--apply", help="Write changes (default: dry run).")
    ] = False,
    allow_divergent: Annotated[
        bool,
        typer.Option(
            "--allow-divergent",
            help="Also rewrite labels that describe a different protein than the "
            "id's official name. Held back by default because that pattern "
            "usually means the ID is wrong; only pass this after checking. "
            "During a PANTHER switch it does not apply to ids renamed since the "
            "previous release: those are remapped, never relabelled.",
        ),
    ] = False,
):
    """Rewrite PANTHER family/subfamily labels to their official PANTHER names.

    `term.label` on a PANTHER id must be PANTHER's own name so it can be
    verified; the curator's readable description belongs in `preferred_term`.
    Descriptors whose declared family does not contain their representative
    member are deliberately SKIPPED -- relabelling those would hide a wrong
    family id behind an authoritative-looking name. Fix the id first. So are
    descriptors none of whose representative members has been looked up yet:
    their id can be neither confirmed nor disputed until the index is refreshed.
    A label on an id that no member can ever confirm (PANTHER has no family for
    its members, or it names none) is rewritten, since no refresh would change
    that, and listed for a check by hand.

    The guards read cached data (the member index and, during a PANTHER switch,
    the previous release's names). When that data is missing a guard cannot
    act, so --apply refuses to run; a dry run reports the same and continues.
    `just fix-panther-labels` builds the caches first with
    `just ensure-panther-members`; when calling this command directly, run that
    recipe yourself.

    Example:
        ai-gene-review fix-panther-labels --apply
    """
    import yaml

    from ai_gene_review.etl.panther_families import (
        load_member_index_alternates,
        load_member_index_gaps,
        load_obo_names,
        MEMBERS_INDEXED,
        MEMBERS_NO_FAMILY,
        MEMBERS_NONE,
        MEMBERS_NOT_LOOKED_UP,
        DeferralReason,
        member_corroboration,
        member_index_path,
        panther_cache_dir,
        previous_release_labels,
        rewrite_panther_labels,
        switch_release,
    )
    from ai_gene_review.validation.module_validator import (
        iter_family_member_uses,
        load_member_index,
        load_paint_index,
        validate_family_members,
    )

    repo_root = output_dir or Path.cwd()
    names = load_obo_names(repo_root / "interpro" / "panther" / "panther.obo")
    # During a PANTHER switch, a label still carrying the previous release's name is
    # held back for remapping rather than relabelled (see rewrite_panther_labels).
    previous = previous_release_labels(repo_root / "interpro" / "panther")
    member_index = load_member_index(member_index_path(repo_root))
    member_alternates = load_member_index_alternates(member_index_path(repo_root))
    member_gaps = load_member_index_gaps(member_index_path(repo_root))

    # Without their cached data the guards are silently off: never relabel unguarded.
    # An empty index refuses outright; a partial one skips, per descriptor, the ids
    # none of whose members has been looked up (see member_corroboration below).
    # `just fix-panther-labels` runs ensure-panther-members first, which only warns
    # when the build fails; calling this command directly runs nothing first.
    refresh_log = panther_cache_dir(repo_root) / "refresh.log"
    build_hint = (
        "`just ensure-panther-members` builds the member index and the switch caches. "
        "`just fix-panther-labels` runs it first: if it ran and failed, see "
        f"{refresh_log}; if you called `ai-gene-review fix-panther-labels` directly, "
        "run it yourself."
    )
    unguarded: list[str] = []
    switch = switch_release()
    if switch is not None and previous is None:
        unguarded.append(
            f"PANTHER {switch} names are not cached, so labels on ids renamed in the "
            "switch cannot be held back"
        )
    if not member_index:
        unguarded.append(
            "the PANTHER member index is empty, so descriptors whose representative "
            "members contradict their family id cannot be skipped"
        )
    for reason in unguarded:
        typer.echo(f"⚠  {reason}.", err=True)
    if unguarded:
        typer.echo(build_hint, err=True)
        if apply:
            typer.echo("Refusing --apply until they are built.", err=True)
            raise typer.Exit(1)
    # Same PAINT-corroboration rule the validator applies, so a grounding the
    # validator merely warns about is not treated here as disputed.
    paint_index = load_paint_index(repo_root / "interpro" / "panther")
    targets = list(files) if files else sorted((repo_root / "modules").rglob("*.yaml"))

    total = 0
    held_back: list[tuple[Path, str, str, str, bool]] = []
    renamed: list[tuple[Path, str, str, str]] = []
    not_looked_up: list[tuple[Path, str, str, str, str]] = []
    uncorroborated_changes: list[tuple[Path, str, str, str, str]] = []

    def also_deferred(reason: DeferralReason) -> str:
        """Why a withheld label would also have been deferred had its id been confirmed."""
        if reason == "divergent":
            return "the label also describes a different protein than the id's name"
        if reason == "renamed_in_switch":
            return "the id was also renamed in the PANTHER switch"
        assert_never(reason)

    for path in targets:
        text = path.read_text()
        doc = yaml.safe_load(text)
        skip: set[str] = set()
        unconfirmed: set[str] = set()
        corroborated: set[str] = set()
        no_family: set[str] = set()
        for use in iter_family_member_uses(doc):
            errors, _ = validate_family_members(
                [use], member_index, paint_index, alternates=member_alternates
            )
            corroboration = member_corroboration(
                use.representative_accessions, member_index, member_gaps
            )
            if errors:
                skip.update(use.declared_family_curies)
            elif corroboration == MEMBERS_NOT_LOOKED_UP:
                unconfirmed.update(use.declared_family_curies)
            elif corroboration == MEMBERS_INDEXED:
                corroborated.update(use.declared_family_curies)
            elif corroboration == MEMBERS_NO_FAMILY:
                no_family.update(use.declared_family_curies)
            elif corroboration == MEMBERS_NONE:
                pass  # never yielded: iter_family_member_uses requires members
            else:
                assert_never(corroboration)
        previous_names = None if previous is None else previous.labels
        new_text, changes, deferred = rewrite_panther_labels(
            text,
            names,
            skip | unconfirmed,
            allow_divergent=allow_divergent,
            previous_names=previous_names,
        )
        if unconfirmed - skip:
            # Report every label the skip withheld, including those the rewrite would
            # also have deferred: a skipped id is never deferred, so it would otherwise
            # be listed nowhere.
            _, would_change, would_defer = rewrite_panther_labels(
                text, names, skip, allow_divergent=allow_divergent, previous_names=previous_names
            )
            withheld = unconfirmed - skip
            not_looked_up.extend(
                (path, curie, old, new, "") for curie, old, new in would_change if curie in withheld
            )
            not_looked_up.extend(
                (path, item.curie, item.old, item.new, also_deferred(item.reason))
                for item in would_defer
                if item.curie in withheld
            )
        # Relabelled although no member corroborates the id: PANTHER has no family for
        # any of its members, or it names no UniProtKB member at all. No refresh will
        # change either, so the label is rewritten; it is listed because the risk the
        # skip guards against (a wrong id behind an official name) is the same.
        for curie, old, new in changes:
            if curie in corroborated:
                continue
            why = (
                "PANTHER has no family for any representative member"
                if curie in no_family
                else "no UniProtKB representative member names the id"
            )
            uncorroborated_changes.append((path, curie, old, new, why))
        for item in deferred:
            if item.reason == "renamed_in_switch":
                renamed.append((path, item.curie, item.old, item.new))
            elif item.reason == "divergent":
                held_back.append((path, item.curie, item.old, item.new, item.curie in corroborated))
            else:
                assert_never(item.reason)
        if not changes:
            continue
        total += len(changes)
        typer.echo(f"{path}:")
        for curie, old, new in changes:
            typer.echo(f"  {curie}: {old!r} -> {new!r}")
        if skip:
            typer.echo(f"  (skipped {len(skip)} id(s) with disputed grounding)")
        if apply:
            path.write_text(new_text)

    if renamed and previous is not None:
        typer.echo(
            f"\n⚠  {len(renamed)} label(s) NOT rewritten: they are on ids whose name "
            f"changed since PANTHER {previous.release}, so the id may now "
            "name something else. Remap them from `just panther-release-diff`; "
            "--allow-divergent does not apply to these."
        )
        for path, curie, old, new in renamed:
            typer.echo(f"  {path.name}: {curie}  {old!r} -> now {new!r}")

    if not_looked_up:
        typer.echo(
            f"\n⚠  {len(not_looked_up)} label(s) NOT rewritten: no representative "
            "member of the id has been looked up in the member index yet, so the id "
            f"can be neither confirmed nor disputed. {build_hint} --allow-divergent "
            "does not override this skip."
        )
        for path, curie, old, new, note in not_looked_up:
            typer.echo(f"  {path.name}: {curie}  {old!r} -> {new!r}")
            if note:
                typer.echo(f"      ({note}; check the id once its members are looked up)")

    if uncorroborated_changes:
        verb = "rewritten" if apply else "to be rewritten"
        typer.echo(
            f"\nℹ  {len(uncorroborated_changes)} label(s) {verb} without member "
            "corroboration: no representative member can confirm the id itself, and no "
            "refresh will change that. Check these ids by hand."
        )
        for path, curie, old, new, why in uncorroborated_changes:
            typer.echo(f"  {path.name}: {curie}  {old!r} -> {new!r}")
            typer.echo(f"      ({why})")

    if held_back:
        typer.echo(
            f"\n⚠  {len(held_back)} label(s) NOT rewritten: the current label "
            "describes a different protein than the id's official name, which "
            "usually means the ID is wrong, not the label. A guessed id that "
            "happens to resolve is still a hallucination; rewriting its label "
            "would hide that. Check each id, then re-run with --allow-divergent "
            "for any that are genuinely just mislabelled."
        )
        for path, curie, old, new, is_corroborated in held_back:
            verdict = (
                "id confirmed by its representative member"
                if is_corroborated
                else "NO representative member confirms this id"
            )
            typer.echo(f"  {path.name}: {curie}  [{verdict}]")
            typer.echo(f"      label says : {old!r}")
            typer.echo(f"      PANTHER    : {new!r}")

    typer.echo(
        f"{'Applied' if apply else 'Would apply'} {total} label correction(s)"
        + ("" if apply else "; re-run with --apply")
    )


@app.command()
def panther_report_stats(
    output_dir: Annotated[
        Optional[Path],
        typer.Option("--output-dir", help="Repository root (default: cwd)."),
    ] = None,
):
    """Print every row of the PANTHER review report's scope table.

    That table has gone stale four times in this branch's history, each time
    because its rows had no committed derivation and had to be hand-edited
    after a merge. Prescribing "run validate-modules and scan-prose-panther"
    covered three of eight rows, so the next merger would see no discrepancy
    and leave the rest stale. This derives all of them.

    Example:
        just panther-report-stats
    """
    import collections
    import re

    import yaml

    from ai_gene_review.etl.panther_families import (
        load_member_index,
        load_member_index_gaps,
        load_subfamily_counts,
    )
    from ai_gene_review.validation.module_validator import (
        HETEROGENEOUS_FAMILY_SUBFAMILIES,
        count_ungrounded_families,
        iter_ancestral_node_uses,
        iter_family_member_uses,
        load_paint_index,
        SubfamilyPrecision,
        subfamily_precision_case,
    )
    from ai_gene_review.validation.prose_panther_scan import collect_claims

    repo_root = output_dir or Path.cwd()
    family_re = re.compile(r"^PANTHER:(PTHR\d+)(?::(SF\d+))?$")

    files = sorted((repo_root / "modules").rglob("*.yaml"))
    family_level = subfamily_level = ungrounded = nodes = 0
    ungrounded_modules: set[str] = set()
    distinct_nodes: set[str] = set()
    thin_annotations = total_annotations = 0
    family_uses: list = []
    divergent_reported: set[tuple[str, str, str]] = set()
    annotation_depth: dict[tuple[str, str, str], bool] = {}
    paint_index = load_paint_index(repo_root / "interpro" / "panther")

    def _seed_tokens(row) -> set:
        """Seeds as written, one token per protein.

        Not unioned with row.uniprot_seed_accessions: that property strips the
        "UniProtKB:" prefix, so the union counts every UniProt seed twice and
        makes thin nodes look well-supported.
        """
        return {s.strip() for s in row.seeds.split("|") if s.strip()}

    for path in files:
        document = yaml.safe_load(path.read_text())
        count = count_ungrounded_families(document)
        if count:
            ungrounded += count
            ungrounded_modules.add(path.name)
        for node_use in iter_ancestral_node_uses(document):
            nodes += 1
            distinct_nodes.add(node_use.ptn_curie)
            rows = [
                r
                for r in paint_index.get(node_use.ptn_curie, [])
                if r.evidence == "IBD" and not r.negated
            ]
            if not rows:
                continue
            # Counted per ANNOTATION, which is the unit the figure is about:
            # each row's with/from is the seed set backing that one term, and
            # "weak support for propagating a specific function" is a claim
            # about a term, not about a node. Aggregating to the node first
            # forces a quantifier choice that changes the answer a lot (every
            # annotation thin vs some annotation thin differ by ~1.6x on the
            # node count) and either way credits or blames a term with evidence
            # that does not back it.
            #
            # An annotation is (aspect, term), NOT a row. The same PAINT
            # annotation is committed once per family slice whose tree contains
            # the node -- PTN000010968's GO:0008168 sits in three -- and
            # load_paint_index appends across slices. Counting rows would let
            # "how many slices we happened to commit" masquerade as citation
            # frequency, inflating the denominator by 120 and, because the
            # duplicates are overwhelmingly thick, deflating the thin fraction.
            depth: dict[tuple[str, str], int] = {}
            for row in rows:
                key = (row.aspect, row.go_id)
                seeds = len(_seed_tokens(row))
                if (
                    depth.get(key, seeds) != seeds
                    and (node_use.ptn_curie, *key) not in divergent_reported
                ):
                    divergent_reported.add((node_use.ptn_curie, *key))
                    # Byte-identical across slices today, so this is unreachable
                    # now; without it a future release shipping divergent copies
                    # would make the figure depend on glob order, silently.
                    typer.echo(
                        f"note: {node_use.ptn_curie} {row.go_id} carries "
                        f"differing seed counts across family slices "
                        f"({depth[key]} vs {seeds}); using the larger",
                        err=True,
                    )
                depth[key] = max(depth.get(key, 0), seeds)
            for (aspect, go_id), seeds in depth.items():
                total_annotations += 1
                thin = seeds <= 3
                annotation_depth[(node_use.ptn_curie, aspect, go_id)] = thin
                if thin:
                    thin_annotations += 1
        for use in iter_family_member_uses(document):
            match = family_re.match(sorted(use.declared_family_curies)[0])
            if not match:
                continue
            declared_at_subfamily = bool(match.group(2))
            if declared_at_subfamily:
                subfamily_level += 1
            else:
                family_level += 1
            family_uses.append((use, declared_at_subfamily))

    from ai_gene_review.etl.panther_families import member_index_path

    members = member_index_path(repo_root)
    index = load_member_index(members)
    subfamily_counts = load_subfamily_counts(
        repo_root / "interpro" / "panther" / "panther.obo"
    )

    # Section 1's precision figures, from the validator's own predicate rather
    # than a second implementation of it. Counting these independently is how
    # the report came to publish 206 where the sweep warned 199.
    single_subfamily = heterogeneous = precision_checkable = 0
    precision_status: collections.Counter = collections.Counter()
    proteins_by_family: dict[str, set] = {}
    for use, _declared_at_subfamily in family_uses:
        # Attribute each member to the family the committed index says it is in,
        # not to every family its descriptor declares. A descriptor may span
        # families deliberately -- peroxisome-lifecycle declares PTHR12652 and
        # PTHR20990 because PANTHER splits those paralogs, and says so in its own
        # prose -- and unioning made each family look ambiguous on the other's
        # proteins. That counted the descriptors most explicit about the split as
        # evidence that ids cannot distinguish between them.
        declared_bases = {
            base_match.group(1)
            for curie in use.declared_family_curies
            if (base_match := family_re.match(curie)) and not base_match.group(2)
        }
        for accession in use.representative_accessions:
            family_sf = index.get(accession)
            if family_sf is None:
                continue
            base = family_sf.split(":", 1)[0]
            if base in declared_bases:
                # The index settles which declared family this member belongs to.
                credit = {base}
            else:
                # The index places it outside every declared family. That is the
                # UniProt/PAINT disagreement the sweep warns about separately
                # (P08887 in PTHR23036 against a PAINT node in PTHR23037), not a
                # multi-family split, and the module's grounding is the only
                # claim available -- so it still counts toward what the declared
                # id is being asked to cover. Dropping it would understate.
                credit = declared_bases
            for family in credit:
                proteins_by_family.setdefault(family, set()).add(accession)
        # Ask the predicate which of its outcomes this was rather than
        # reconstructing a partial version of it here. Family-level-plus-a-
        # resolvable-member is NOT the same as checkable: it also admits
        # grounding-inconsistent descriptors (a correctness finding the sweep
        # reports separately) and members with no subfamily recorded, so its
        # complement was not the members-spread population it claimed to be.
        case = subfamily_precision_case(use, index, subfamily_counts)
        precision_status[case.status.value] += 1
        if case.status.is_checkable:
            precision_checkable += 1
        if case.status is not SubfamilyPrecision.SINGLE_SUBFAMILY:
            continue
        single_subfamily += 1
        if case.subfamily_count >= HETEROGENEOUS_FAMILY_SUBFAMILIES:
            heterogeneous += 1
    ambiguous = {b: p for b, p in proteins_by_family.items() if len(p) > 1}
    gaps = load_member_index_gaps(members)
    collected = len(index) + len(gaps.absent) + len(gaps.unchecked)
    claims = collect_claims(repo_root / "modules")
    checked = sum(1 for c in claims if c.accession in index)

    typer.echo("| | count |")
    typer.echo("|---|---|")
    typer.echo(f"| module files | {len(files)} |")
    typer.echo(
        "| family/subfamily descriptors with an id and a representative member | "
        f"{family_level + subfamily_level:,} |"
    )
    typer.echo(f"| declared at family level | {family_level} |")
    typer.echo(f"| declared at subfamily level | {subfamily_level} |")
    typer.echo(
        f"| family descriptors asserting no id | {ungrounded} "
        f"(across {len(ungrounded_modules)} modules) |"
    )
    # Named "citations" because iter_ancestral_node_uses yields once per
    # ancestral_nodes[] entry: PTN001230349 alone is cited 29 times. A ratio
    # whose numerator counts distinct nodes and whose denominator counts
    # citations would silently mix populations.
    typer.echo(
        f"| PAINT node citations | {nodes} (of {len(distinct_nodes)} distinct nodes) |"
    )
    # Two aggregations of the same per-annotation measure. The distinct count
    # describes the evidence base; the citation-weighted one describes how much
    # of the propagation in use rests on it. Reporting one silently would pick
    # a headline (52% vs 37%) without saying which question it answers.
    distinct_thin = sum(1 for thin in annotation_depth.values() if thin)
    typer.echo(
        f"| PAINT annotations resting on <=3 seeds | {distinct_thin} / "
        f"{len(annotation_depth)} distinct (node, term) "
        f"= {thin_annotations} / {total_annotations} citation-weighted |"
    )
    typer.echo(
        f"| family-level groundings with all members in one subfamily | "
        f"{single_subfamily} / {precision_checkable} checkable "
        f"(of {family_level} declared) |"
    )
    typer.echo(
        f"| ...in families split into {HETEROGENEOUS_FAMILY_SUBFAMILIES}+ subfamilies "
        f"(the advisory) | {heterogeneous} |"
    )
    # Emitting the whole partition keeps the report from quoting a breakdown
    # that nothing computes -- the exact failure this command exists to stop.
    # Family-level statuses only: declared-at-subfamily descriptors are excluded
    # before the denominator is formed, so listing them beside the others mixes
    # populations. They also happen to number 101, exactly the same as the rest
    # of the 907, so the row would read as arithmetically consistent while its
    # leading term came from a different set.
    rest = {
        status: count
        for status, count in precision_status.items()
        if status
        not in (
            SubfamilyPrecision.SINGLE_SUBFAMILY.value,
            SubfamilyPrecision.DECLARED_AT_SUBFAMILY.value,
        )
    }
    typer.echo(
        f"| ...why the other {sum(rest.values())} family-level ones are not | "
        + ", ".join(
            f"{count} {status.replace('_', ' ')}"
            # Secondary key on the status name: without it, equal counts fall
            # back to Counter insertion order, so the row would depend on the
            # order descriptors happen to appear in the tree.
            for status, count in sorted(rest.items(), key=lambda kv: (-kv[1], kv[0]))
        )
        + " |"
    )
    typer.echo(
        f"| family ids covering more than one distinct protein | {len(ambiguous)} "
        f"(over {len(set().union(*ambiguous.values())) if ambiguous else 0} proteins) |"
    )
    typer.echo(f"| prose PANTHER claims checked | {checked} / {len(claims)} |")
    typer.echo(
        "| cited accessions resolved to a PANTHER family | "
        f"{len(index):,} / {collected:,} |"
    )


@app.command("export-annotation-review-sheet")
def export_annotation_review_sheet(
    paths: Annotated[
        Optional[List[str]],
        typer.Argument(
            help="Review YAMLs, gene folders, organism folders or globs "
            "(paths may also be relative to genes/, e.g. human/CCM2)."
        ),
    ] = None,
    output: Annotated[
        Path,
        typer.Option(
            "--output",
            "-o",
            help="Output path prefix (no suffix); writes PREFIX.tsv/.csv/.xlsx.",
        ),
    ] = Path("reports/annotation-review-sheet"),
    project: Annotated[
        Optional[Path],
        typer.Option(help="Project page whose frontmatter genes/species select reviews."),
    ] = None,
    list_file: Annotated[
        Optional[Path],
        typer.Option(help="File with one review path, glob or organism/GENE per line."),
    ] = None,
    action: Annotated[
        Optional[List[str]],
        typer.Option(
            help="Review actions to include (repeatable). Default: REMOVE, MODIFY, "
            "MARK_AS_OVER_ANNOTATED. NEW rows go to a separate PREFIX-new file."
        ),
    ] = None,
    assigned_by: Annotated[
        Optional[List[str]],
        typer.Option(help="Only rows whose GOA assigned_by is one of these groups."),
    ] = None,
    term: Annotated[
        Optional[List[str]],
        typer.Option(help="Only annotations to these GO terms (repeatable)."),
    ] = None,
    descendants: Annotated[
        bool,
        typer.Option(help="With --term, also include is_a/part_of descendants (uses oaklib GO)."),
    ] = False,
    exclude_term: Annotated[
        Optional[List[str]],
        typer.Option(help="Drop annotations to these exact GO terms (repeatable)."),
    ] = None,
    include_protein_binding: Annotated[
        bool,
        typer.Option(
            help="Keep bare GO:0005515 protein binding rows (left out by default: "
            "their REMOVEs follow a blanket policy and are most of the rows). "
            "A --term filter replaces this default."
        ),
    ] = False,
    evidence: Annotated[
        Optional[List[str]],
        typer.Option(help="Only these GO evidence codes (repeatable)."),
    ] = None,
    exclude_evidence: Annotated[
        Optional[List[str]],
        typer.Option(help="Drop these GO evidence codes, e.g. IEA (repeatable)."),
    ] = None,
    taxon: Annotated[
        Optional[List[str]],
        typer.Option(help="Only reviews for these taxa, as NCBITaxon:nnnn (repeatable)."),
    ] = None,
    fmt: Annotated[
        Optional[List[str]],
        typer.Option(
            "--format",
            help="Output formats: tsv, csv, xlsx (default all). The xlsx keeps the "
            "template's column-B dropdown, frozen header, filter and colours.",
        ),
    ] = None,
    split_by_group: Annotated[
        bool,
        typer.Option(help="Also write one PREFIX-<assigned_by> file per group."),
    ] = False,
    genes_dir: Annotated[Path, typer.Option(help="Root of the gene review folders.")] = Path(
        "genes"
    ),
):
    """Export review actions as rows of GO's annotation-review ticket sheet.

    The first 17 columns follow the go-annotation "Review annotations to GOID"
    template; aigr_* columns carry the rationale. See docs/annotation_review_sheet.md.
    """
    from ai_gene_review.export.annotation_review_sheet import (
        DEFAULT_ACTIONS,
        FORMATS,
        PROTEIN_BINDING,
        collect_rows,
        descendant_filter,
        resolve_reviews,
        write_sheets,
    )

    if not paths and not project and not list_file:
        raise typer.BadParameter("give review paths, --project or --list-file")
    formats = fmt or list(FORMATS)
    unknown = [f for f in formats if f not in FORMATS]
    if unknown:
        raise typer.BadParameter(f"--format must be one of {list(FORMATS)}: {unknown}")
    try:
        reviews, missing = resolve_reviews(paths or [], project, list_file, genes_dir)
    except FileNotFoundError as err:  # a mistyped gene or path is a usage error
        raise typer.BadParameter(str(err)) from err
    if missing:
        typer.echo(f"project genes with no review yet (skipped): {', '.join(missing)}")
    outside = [p for p in reviews if not p.resolve().is_relative_to(genes_dir.resolve())]
    if outside:
        raise typer.BadParameter(
            f"reviews outside --genes-dir {genes_dir}: {', '.join(map(str, outside))}"
        )
    included = None
    if term:
        included = descendant_filter(term) if descendants else set(term).__contains__
    excluded = set(exclude_term or [])
    if not include_protein_binding and not term:
        excluded.add(PROTEIN_BINDING)

    def term_filter(term_id: str) -> bool:
        return term_id not in excluded and (included is None or included(term_id))
    rows = collect_rows(
        reviews,
        genes_dir,
        actions=action or DEFAULT_ACTIONS,
        term_filter=term_filter,
        evidence=evidence,
        exclude_evidence=exclude_evidence,
        assigned_by=assigned_by,
        taxa=taxon,
    )
    written = write_sheets(rows, output, formats, split_by_group)
    typer.echo(
        f"{len(reviews)} reviews -> {len(rows.existing)} existing-annotation rows, "
        f"{len(rows.new)} NEW rows"
    )
    for path in written:
        typer.echo(f"  wrote {path}")


@app.command("check-annotation-review-template")
def check_annotation_review_template(
    template_xlsx: Annotated[
        Path,
        typer.Argument(help="An .xlsx export of GO's annotation-review template sheet."),
    ],
):
    """Check that GO's annotation-review template still matches the exporter.

    Compares the header order, dropdowns, header fills and frozen row of a
    template export with the constants export-annotation-review-sheet writes;
    exits 1 on any difference. `just check-annotation-review-template` exports
    the live template with gog first.
    """
    from ai_gene_review.export.annotation_review_workbook import template_drift

    problems = template_drift(template_xlsx)
    for problem in problems:
        typer.echo(problem)
    if problems:
        raise typer.Exit(1)
    typer.echo("template matches the exporter")


@app.command("export-defense-prediction-review")
def export_defense_prediction_review(
    accession: Annotated[
        str, typer.Argument(help="UniProt accession of the gene product (e.g. Q46896).")
    ],
    gene_symbol: Annotated[str, typer.Argument(help="Gene symbol (e.g. ygbT).")],
    taxon_id: Annotated[
        str, typer.Option("--taxon-id", help="NCBITaxon CURIE, e.g. NCBITaxon:83333.")
    ],
    taxon_label: Annotated[
        str,
        typer.Option(
            "--taxon-label",
            help="Verbatim NCBITaxon label for --taxon-id (it is term-validated).",
        ),
    ],
    family: Annotated[
        List[str],
        typer.Option(
            "--family",
            help="Defense-family call, as ID, label or alias (repeatable). Append "
            "'=CONFIDENCE' to record the predictor's score, e.g. 'CRISPR-Cas=0.94'.",
        ),
    ],
    output: Annotated[
        Optional[Path],
        typer.Option("--output", "-o", help="Write the YAML here instead of stdout."),
    ] = None,
    locus_tag: Annotated[
        Optional[str], typer.Option(help="Locus tag for the gene, e.g. b2755.")
    ] = None,
    source_method: Annotated[
        str,
        typer.Option(help="Predictor name recorded as source_method on each row."),
    ] = DEFENSE_DEFAULT_SOURCE_METHOD,
    source_version: Annotated[
        Optional[str], typer.Option(help="Predictor version or date.")
    ] = None,
    source_reference_id: Annotated[
        Optional[str], typer.Option(help="Citation for the predictor, e.g. PMID:12345.")
    ] = None,
    source_document: Annotated[
        Optional[List[str]],
        typer.Option(help="Further provenance path, e.g. the raw predictor output."),
    ] = None,
    registry: Annotated[
        Optional[Path],
        typer.Option(help="Defense-family registry YAML; defaults to the packaged one."),
    ] = None,
):
    """Export defense-family calls as a reviewable PredictionReview document.

    Resolves each --family through the defense-family registry, emits every
    automatic GO mapping as an unadjudicated UNC (CS=1) prediction row, and
    names review-only and unmapped families in the document description rather
    than dropping them. Nothing here judges a suggestion: a curator still has to
    assess each row against gene-level evidence. An unregistered family is an
    error, not a silent omission.
    """
    import yaml

    from ai_gene_review.defense_go import (
        DefenseFamilyPrediction,
        DefensePredictionTarget,
        build_prediction_review,
        load_registry,
        write_prediction_review,
    )

    calls: list[DefenseFamilyPrediction] = []
    for raw_family in family:
        name, separator, raw_confidence = raw_family.rpartition("=")
        if separator and not name:
            typer.echo(f"Error: no family name in --family {raw_family!r}", err=True)
            raise typer.Exit(code=1)
        if separator:
            try:
                confidence = float(raw_confidence)
            except ValueError:
                typer.echo(
                    f"Error: confidence {raw_confidence!r} in --family {raw_family!r} "
                    "is not a number",
                    err=True,
                )
                raise typer.Exit(code=1)
        else:
            name, confidence = raw_family, None
        calls.append(
            DefenseFamilyPrediction(
                family=name, confidence=confidence, source=source_method
            )
        )

    document = build_prediction_review(
        DefensePredictionTarget(
            id=accession,
            gene_symbol=gene_symbol,
            taxon_id=taxon_id,
            taxon_label=taxon_label,
            locus_tag=locus_tag,
        ),
        calls,
        registry=load_registry(registry) if registry is not None else None,
        default_source_method=source_method,
        source_version=source_version,
        source_reference_id=source_reference_id,
        source_documents=source_document or [],
    )

    if output is None:
        typer.echo(yaml.safe_dump(document, sort_keys=False, allow_unicode=True, width=100))
        return
    write_prediction_review(output, document)
    typer.echo(f"Wrote {output} ({len(document['predictions'])} prediction rows)")


def main():
    """Main entry point for the CLI."""
    app()


if __name__ == "__main__":
    main()
