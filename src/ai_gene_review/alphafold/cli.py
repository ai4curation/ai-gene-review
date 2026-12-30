"""Typer sub-app for AlphaFold structural evidence (registered as ``alphafold``)."""

from __future__ import annotations

from pathlib import Path

import typer
import yaml
from typing_extensions import Annotated

from ai_gene_review.alphafold.afdb import (
    AlphafoldUnavailable,
    default_cache_dir,
    fetch_model,
    fetch_prediction,
    model_path,
)
from ai_gene_review.alphafold.review import report_for_gene, report_to_dict
from ai_gene_review.sequence_read.core import read_uniprot

alphafold_app = typer.Typer(
    help="AlphaFold Database models as computational evidence in a review."
)


def _accession(organism: str, gene: str, genes_root: Path) -> str:
    """The primary accession in a gene folder's cached UniProt record."""
    uniprot = genes_root / organism / gene / f"{gene}-uniprot.txt"
    if not uniprot.is_file():
        raise typer.BadParameter(
            f"{uniprot} not found; run `just fetch-gene {organism} {gene}` first"
        )
    return read_uniprot(uniprot).accession


@alphafold_app.command("fetch")
def fetch_cmd(
    organism: Annotated[str, typer.Argument(help="Organism folder, e.g. human.")],
    gene: Annotated[str, typer.Argument(help="Gene folder, e.g. PTEN.")],
    refresh: Annotated[
        bool, typer.Option(help="Re-download even if the model is already cached.")
    ] = False,
    cache_dir: Annotated[
        Path, typer.Option(help="AFDB cache directory.")
    ] = default_cache_dir(),
    genes_root: Annotated[Path, typer.Option(help="Genes directory.")] = Path("genes"),
) -> None:
    """Download the gene's AFDB prediction record and PDB model into the cache."""
    accession = _accession(organism, gene, genes_root)
    try:
        entry = fetch_prediction(accession, cache_dir=cache_dir, refresh=refresh)
        path = fetch_model(
            accession, cache_dir=cache_dir, refresh=refresh, entry=entry
        )
    except AlphafoldUnavailable as error:
        typer.secho(f"AFDB: {error}", fg=typer.colors.YELLOW)
        raise typer.Exit(code=1)
    version = entry.model_version or "unknown"
    typer.echo(f"{gene} ({accession}): AFDB model v{version} cached at {path}")


@alphafold_app.command("report")
def report_cmd(
    organism: Annotated[str, typer.Argument(help="Organism folder, e.g. human.")],
    gene: Annotated[str, typer.Argument(help="Gene folder, e.g. PTEN.")],
    output: Annotated[
        Path | None,
        typer.Option(help="Write the YAML report here instead of to stdout."),
    ] = None,
    cache_dir: Annotated[
        Path, typer.Option(help="AFDB cache directory.")
    ] = default_cache_dir(),
    genes_root: Annotated[Path, typer.Option(help="Genes directory.")] = Path("genes"),
) -> None:
    """Report how confidently the gene's AFDB model places its curated features.

    Reads only the cache, so `fetch` must have run for this gene first. The report
    is an input to a review, never an annotation action on its own.
    """
    try:
        report = report_for_gene(
            organism, gene, genes_root=genes_root, cache_dir=cache_dir
        )
    except (AlphafoldUnavailable, FileNotFoundError) as error:
        typer.secho(str(error), fg=typer.colors.YELLOW)
        raise typer.Exit(code=1)
    text = yaml.safe_dump(report_to_dict(report), sort_keys=False, allow_unicode=True)
    if output is None:
        typer.echo(text)
        return
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")
    typer.echo(f"Wrote {output}")


@alphafold_app.command("cache-status")
def cache_status_cmd(
    organism: Annotated[str, typer.Argument(help="Organism folder, e.g. human.")],
    gene: Annotated[str, typer.Argument(help="Gene folder, e.g. PTEN.")],
    cache_dir: Annotated[
        Path, typer.Option(help="AFDB cache directory.")
    ] = default_cache_dir(),
    genes_root: Annotated[Path, typer.Option(help="Genes directory.")] = Path("genes"),
) -> None:
    """Say whether this gene's AFDB model is already cached, without fetching."""
    accession = _accession(organism, gene, genes_root)
    path = model_path(accession, cache_dir)
    state = "cached" if path.is_file() else "not cached"
    typer.echo(f"{gene} ({accession}): {state} ({path})")
