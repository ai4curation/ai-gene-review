"""Command line of the proteome check: ``just proteome-check DIR`` and ``just proteome-compare A B``."""

from __future__ import annotations

import os
from collections import Counter
from pathlib import Path
from typing import Annotated, Any

import typer
import yaml

from ai_gene_review.proteome_check import absence, compare, evaluate, leads
from ai_gene_review.proteome_check.config import ROOT, load_config

app = typer.Typer(help="Evaluate modules against one organism's whole proteome.", no_args_is_help=True)
Directory = Annotated[Path, typer.Argument(help="Folder holding config.yaml; the results are written there")]


def _write(path: Path, document: dict[str, Any]) -> None:
    path.write_text(yaml.dump(document, Dumper=yaml.CSafeDumper, sort_keys=False, width=110, allow_unicode=True))


def _read(path: Path) -> dict[str, Any]:
    return yaml.load(path.read_text(), Loader=yaml.CSafeLoader)


@app.command("evaluate")
def evaluate_command(
    directory: Directory,
    jobs: Annotated[int, typer.Option(help="Processes for compiling modules")] = min(4, os.cpu_count() or 1),
    max_function_genes: Annotated[int, typer.Option(
        help="A function carried by more genes than this does not identify a carrier")] = 100,
    search: Annotated[bool, typer.Option(help="Search by sequence for the absent steps (minutes)")] = True,
) -> None:
    """Write results.yaml, module-table.md, curation-leads.yaml and absence_check.yaml."""
    config = load_config(directory)
    run = evaluate.run(config, jobs, max_function_genes)
    _write(directory / "results.yaml", run.result)
    modules_url = Path(os.path.relpath(config.modules, directory)).as_posix()
    (directory / "module-table.md").write_text(evaluate.table(run.result, modules_url))
    found = leads.document(run, ROOT / "genes" / config.code)
    _write(directory / "curation-leads.yaml", found)
    for organelle, count in run.result["proteome"]["organelle_encoded"].items():
        if not count:
            typer.echo(f"WARNING: the proteome holds no protein encoded by the {organelle}; steps that need one will fail")
    unread = [r["module"] for r in run.result["modules"]
              if r["verdict"] in ("UNSATISFIED", "UNEVALUABLE") and "cause" not in r]
    if unread:
        typer.echo(f"no adjudication for {len(unread)}: {' '.join(unread)}")
    for group in ("modules", "controls"):
        typer.echo(f"{group} {len(run.result[group])} {dict(Counter(r['verdict'] for r in run.result[group]))}")
    typer.echo(f"leads {found['summary']}")
    if search:
        searched = absence.search(run, config)
        _write(directory / "absence_check.yaml", searched)
        typer.echo(f"absent steps {searched['summary']} not searched: {len(searched['not_searched'])}")
        typer.echo(f"failures closed by a reciprocal hit: {len(searched['closed_by_reciprocal_hits'])}")


@app.command("compare")
def compare_command(
    first: Annotated[Path, typer.Argument(help="Folder of the reference organism")],
    second: Annotated[Path, typer.Argument(help="Folder of the other organism; comparison.yaml is written there")],
) -> None:
    """Compare two organisms' results.yaml and absence_check.yaml."""
    found = compare.compare(*(_read(folder / name) for name in ("results.yaml", "absence_check.yaml")
                              for folder in (first, second)))
    _write(second / "comparison.yaml", found)
    typer.echo(str(found["summary"]))


if __name__ == "__main__":
    app()
