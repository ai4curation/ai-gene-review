"""Typer sub-app for AlphaFold structural evidence (registered as ``alphafold``).

Each command takes either a gene folder (``human PTEN``) or a bare UniProt
accession (``P60484``); see :mod:`ai_gene_review.alphafold.targets` for why both.
"""

from __future__ import annotations

from pathlib import Path

import requests
import typer
import yaml
from typing_extensions import Annotated

from ai_gene_review.alphafold.afdb import (
    AlphafoldUnavailable,
    cached_uniprot_path,
    default_cache_dir,
    fetch_model,
    fetch_prediction,
    fetch_uniprot_record,
    model_path,
)
from ai_gene_review.alphafold.review import (
    report_for_accession,
    report_for_gene,
    report_to_dict,
)
from ai_gene_review.alphafold.targets import ReviewTarget, resolve_target

alphafold_app = typer.Typer(
    help="AlphaFold Database models as computational evidence in a review."
)

TARGET_HELP = "Organism folder (with GENE), or a bare UniProt accession."
GENE_HELP = "Gene folder, e.g. PTEN. Omit when TARGET is an accession."


def _target(target: str, gene: str | None, genes_root: Path) -> ReviewTarget:
    """Resolve the positional arguments, reporting a bad pair as a usage error."""
    try:
        return resolve_target(target, gene, genes_root)
    except (ValueError, FileNotFoundError) as error:
        raise typer.BadParameter(str(error))


@alphafold_app.command("fetch")
def fetch_cmd(
    target: Annotated[str, typer.Argument(help=TARGET_HELP)],
    gene: Annotated[str | None, typer.Argument(help=GENE_HELP)] = None,
    refresh: Annotated[
        bool, typer.Option(help="Re-download even if the model is already cached.")
    ] = False,
    cache_dir: Annotated[
        Path, typer.Option(help="AFDB cache directory.")
    ] = default_cache_dir(),
    genes_root: Annotated[Path, typer.Option(help="Genes directory.")] = Path("genes"),
) -> None:
    """Download the AFDB prediction record and PDB model into the cache.

    For a bare accession the UniProt flat file is cached too, since there is no
    gene folder holding one and `report` needs it to place the features.
    """
    resolved = _target(target, gene, genes_root)
    accession = resolved.accession
    try:
        if resolved.folder is None:
            fetch_uniprot_record(accession, cache_dir=cache_dir, refresh=refresh)
        entry = fetch_prediction(accession, cache_dir=cache_dir, refresh=refresh)
        path = fetch_model(accession, cache_dir=cache_dir, refresh=refresh, entry=entry)
    except AlphafoldUnavailable as error:
        typer.secho(f"AFDB: {error}", fg=typer.colors.YELLOW)
        raise typer.Exit(code=1)
    except requests.RequestException as error:
        # A 5xx or a dropped connection, after uniprot_http has exhausted its
        # retries. Worth a one-liner rather than a traceback: the accession form
        # is meant to be looped over a rule's members.
        typer.secho(f"{accession}: request failed: {error}", fg=typer.colors.YELLOW)
        raise typer.Exit(code=1)
    version = entry.model_version or "unknown"
    typer.echo(f"{resolved.label}: AFDB model v{version} cached at {path}")


@alphafold_app.command("report")
def report_cmd(
    target: Annotated[str, typer.Argument(help=TARGET_HELP)],
    gene: Annotated[str | None, typer.Argument(help=GENE_HELP)] = None,
    output: Annotated[
        Path | None,
        typer.Option(help="Write the YAML report here instead of to stdout."),
    ] = None,
    cache_dir: Annotated[
        Path, typer.Option(help="AFDB cache directory.")
    ] = default_cache_dir(),
    genes_root: Annotated[Path, typer.Option(help="Genes directory.")] = Path("genes"),
) -> None:
    """Report how confidently the AFDB model places the protein's curated features.

    Reads only the cache, so `fetch` must have run for this protein first. The
    report is an input to a review, never an annotation action on its own.
    """
    resolved = _target(target, gene, genes_root)
    try:
        folder = resolved.folder
        if folder is None:
            report = report_for_accession(resolved.accession, cache_dir=cache_dir)
        else:
            report = report_for_gene(
                *folder, genes_root=genes_root, cache_dir=cache_dir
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
    target: Annotated[str, typer.Argument(help=TARGET_HELP)],
    gene: Annotated[str | None, typer.Argument(help=GENE_HELP)] = None,
    cache_dir: Annotated[
        Path, typer.Option(help="AFDB cache directory.")
    ] = default_cache_dir(),
    genes_root: Annotated[Path, typer.Option(help="Genes directory.")] = Path("genes"),
) -> None:
    """Say whether this protein's AFDB model is already cached, without fetching.

    For a bare accession the cached UniProt record is reported too: the model
    alone is not enough to run `report` on a protein outside `genes/`.
    """
    resolved = _target(target, gene, genes_root)
    path = model_path(resolved.accession, cache_dir)
    state = "cached" if path.is_file() else "not cached"
    typer.echo(f"{resolved.label}: model {state} ({path})")
    if resolved.folder is None:
        record = cached_uniprot_path(resolved.accession, cache_dir)
        record_state = "cached" if record.is_file() else "not cached"
        typer.echo(f"{resolved.label}: UniProt record {record_state} ({record})")
