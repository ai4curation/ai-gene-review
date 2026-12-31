"""Fetch AlphaFold Database entries by UniProt accession, with an on-disk cache.

Models are large and immutable for a given AFDB version, so they are cached under
the git-ignored ``.cache/alphafold/`` rather than committed beside the gene. Every
read path works offline once the cache is warm, which is what lets the feature
checks run in tests and in a sandbox without network.

For a protein with no folder under ``genes/`` -- a rule member, say -- the cache
also holds the UniProt flat file the features are read from, so that form of the
report is offline once warm in the same way. The two records are independent:
the gene form reads the folder's ``GENE-uniprot.txt`` and the accession form
reads this cached copy, and neither falls back to the other (nothing here maps
an accession to a folder). They can therefore drift -- ``just fetch-gene``
refreshes the folder's copy, ``--refresh`` only this one -- so for a protein
that has a folder, name it as a gene folder to read the record the review was
written against.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from ai_gene_review.alphafold.features import parse_pdb_confidence, parse_pdb_geometry
from ai_gene_review.alphafold.models import (
    AlphafoldEntry,
    ModelGeometry,
    StructureConfidence,
)

PREDICTION_API = "https://alphafold.ebi.ac.uk/api/prediction/{accession}"
UNIPROT_TXT = "https://rest.uniprot.org/uniprotkb/{accession}.txt"
DEFAULT_TIMEOUT = 60


class AlphafoldUnavailable(RuntimeError):
    """AFDB has no model for the accession, or the cache has not been warmed."""


def default_cache_dir() -> Path:
    """Where fetched AFDB artifacts live (git-ignored)."""
    return Path(".cache") / "alphafold"


def entry_dir(accession: str, cache_dir: Path | None = None) -> Path:
    """Cache directory for one accession.

    >>> entry_dir("P60484", Path("/tmp/afdb")).as_posix()
    '/tmp/afdb/P60484'
    """
    return (cache_dir or default_cache_dir()) / accession


def prediction_path(accession: str, cache_dir: Path | None = None) -> Path:
    """Cached prediction-API payload for one accession."""
    return entry_dir(accession, cache_dir) / "prediction.json"


def model_path(accession: str, cache_dir: Path | None = None) -> Path:
    """Cached PDB model for one accession."""
    return entry_dir(accession, cache_dir) / f"AF-{accession}-model.pdb"


def cached_uniprot_path(accession: str, cache_dir: Path | None = None) -> Path:
    """Cached UniProt flat file for an accession with no folder under ``genes/``.

    >>> cached_uniprot_path("P60484", Path("/tmp/afdb")).as_posix()
    '/tmp/afdb/P60484/P60484-uniprot.txt'
    """
    return entry_dir(accession, cache_dir) / f"{accession}-uniprot.txt"


def entry_from_payload(payload: Any, accession: str) -> AlphafoldEntry:
    """Read the prediction-API payload into the fields a review uses.

    The API answers with a list of per-fragment records and only the first is read.
    For an entry AFDB does not fragment that is the whole canonical sequence; for a
    protein over 2,700 residues it is fragment F1, covering residues 1-1400 only.

    >>> entry_from_payload(
    ...     [{"entryId": "AF-P1-F1", "latestVersion": 4, "pdbUrl": "u", "uniprotSequence": "MK"}],
    ...     "P1",
    ... )
    AlphafoldEntry(accession='P1', entry_id='AF-P1-F1', model_version='4', model_url='u', cif_url=None, organism_scientific_name=None, uniprot_sequence='MK', model_created_date=None)
    """
    records = payload if isinstance(payload, list) else [payload]
    if not records:
        raise AlphafoldUnavailable(f"AFDB returned no prediction for {accession}")
    record = records[0]
    version = record.get("latestVersion")
    return AlphafoldEntry(
        accession=accession,
        entry_id=record.get("entryId"),
        model_version=None if version is None else str(version),
        model_url=record.get("pdbUrl"),
        cif_url=record.get("cifUrl"),
        organism_scientific_name=record.get("organismScientificName"),
        uniprot_sequence=record.get("uniprotSequence"),
        model_created_date=record.get("modelCreatedDate"),
    )


def _get(url: str) -> str:
    """Single GET, isolated so tests and offline runs can replace it."""
    import requests

    response = requests.get(url, timeout=DEFAULT_TIMEOUT)
    if response.status_code == 404:
        raise AlphafoldUnavailable(f"AFDB has no entry at {url}")
    response.raise_for_status()
    return response.text


def fetch_prediction(
    accession: str, *, cache_dir: Path | None = None, refresh: bool = False
) -> AlphafoldEntry:
    """The AFDB prediction record for an accession, fetching it if not cached."""
    path = prediction_path(accession, cache_dir)
    if refresh or not path.is_file():
        text = _get(PREDICTION_API.format(accession=accession))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return entry_from_payload(json.loads(path.read_text(encoding="utf-8")), accession)


def load_prediction(accession: str, cache_dir: Path | None = None) -> AlphafoldEntry:
    """The cached AFDB prediction record; never reaches the network."""
    path = prediction_path(accession, cache_dir)
    if not path.is_file():
        raise AlphafoldUnavailable(
            f"no cached AFDB prediction for {accession} at {path}; "
            f"run `just afdb-fetch {accession}` first"
        )
    return entry_from_payload(json.loads(path.read_text(encoding="utf-8")), accession)


def fetch_model(
    accession: str,
    *,
    cache_dir: Path | None = None,
    refresh: bool = False,
    entry: AlphafoldEntry | None = None,
) -> Path:
    """Download the PDB model for an accession into the cache and return its path.

    Pass ``entry`` when the prediction record has already been fetched, so a
    ``refresh`` run does not download it a second time for its ``pdbUrl``.
    """
    path = model_path(accession, cache_dir)
    if not refresh and path.is_file():
        return path
    if entry is None:
        entry = fetch_prediction(accession, cache_dir=cache_dir, refresh=refresh)
    if not entry.model_url:
        raise AlphafoldUnavailable(f"AFDB prediction for {accession} carries no pdbUrl")
    text = _get(entry.model_url)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def fetch_uniprot_record(
    accession: str, *, cache_dir: Path | None = None, refresh: bool = False
) -> Path:
    """Cache the UniProt flat file for an accession and return its path.

    Goes through :mod:`ai_gene_review.uniprot_http`, so a loop over the members
    of a rule is paced and retried like every other UniProt caller here.
    """
    path = cached_uniprot_path(accession, cache_dir)
    if not refresh and path.is_file():
        return path
    from ai_gene_review import uniprot_http

    url = UNIPROT_TXT.format(accession=accession)
    response = uniprot_http.requests_get(url, timeout=DEFAULT_TIMEOUT)
    if response.status_code == 404:
        raise AlphafoldUnavailable(f"UniProtKB has no entry for {accession}")
    response.raise_for_status()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(response.text, encoding="utf-8")
    return path


def load_uniprot_path(accession: str, cache_dir: Path | None = None) -> Path:
    """The cached UniProt flat file for an accession; never reaches the network."""
    path = cached_uniprot_path(accession, cache_dir)
    if not path.is_file():
        raise AlphafoldUnavailable(
            f"no cached UniProt record for {accession} at {path}; "
            f"run `just afdb-fetch {accession}` first"
        )
    return path


def _model_text(accession: str, cache_dir: Path | None) -> tuple[Path, str]:
    """The cached model file and its text; never reaches the network."""
    path = model_path(accession, cache_dir)
    if not path.is_file():
        raise AlphafoldUnavailable(
            f"no cached AFDB model for {accession} at {path}; fetch it first"
        )
    return path, path.read_text(encoding="utf-8")


def load_geometry(accession: str, cache_dir: Path | None = None) -> ModelGeometry:
    """Cα and cysteine Sγ coordinates from the cached model; never reaches the network."""
    _, text = _model_text(accession, cache_dir)
    return parse_pdb_geometry(text, accession)


def load_confidence(
    accession: str, cache_dir: Path | None = None
) -> StructureConfidence:
    """Per-residue pLDDT from the cached model; never reaches the network."""
    path, text = _model_text(accession, cache_dir)
    version: str | None = None
    try:
        version = load_prediction(accession, cache_dir).model_version
    except AlphafoldUnavailable:
        version = None
    return parse_pdb_confidence(
        text,
        accession,
        model_version=version,
        source=path.as_posix(),
    )
