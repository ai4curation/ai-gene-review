"""Crosswalk the zebrafish NCAM loci to UniProt, ZFIN, PANTHER and GOA.

Background: the PTHR12231 family report flags a zebrafish nomenclature conflict.
``ncam1b`` carries the historical alias ``ncam3`` while a separate current locus
is named ``ncam3``, so experimental evidence published under the legacy names
zNCAM, zPCAM and zOCAM can be attached to the wrong gene.

This script answers three mechanical questions and writes its answers as tables.
It asserts nothing that is not in its own output.

1. ``ncam_members.tsv`` -- every UniProtKB entry for each locus, with its gene
   name synonyms (which is where the legacy names live), its ZFIN identifier and
   its PANTHER family/subfamily assignment. Per-locus PANTHER disagreement
   between entries of the same gene is visible here.
2. ``ncam_go_annotations.tsv`` -- every GOA row for every one of those entries,
   with the PANTHER source node parsed out of WITH/FROM for IBA rows, so that
   propagated rows can be traced back to a PAINT node.
3. ``ncam_identity_matrix.tsv`` -- pairwise local percent identity between the
   longest entry of each locus and the spotted gar and human comparators. This
   is a similarity measurement, not a reconciled tree: it says which comparator
   a sequence is closest to, not where a duplication node sits.

Run:
    uv run python ncam_crosswalk.py

Networked (UniProtKB REST, QuickGO). Output is sorted, so reruns are stable
except where the underlying releases change.
"""

from __future__ import annotations

import csv
import io
import sys
import time
from dataclasses import dataclass
from pathlib import Path

import requests
from Bio.Align import PairwiseAligner, substitution_matrices

UNIPROT = "https://rest.uniprot.org/uniprotkb"
QUICKGO = "https://www.ebi.ac.uk/QuickGO/services/annotation/downloadSearch"
HERE = Path(__file__).parent

TAXON_DANRE = "7955"


@dataclass(frozen=True)
class Locus:
    """One gene to be crosswalked."""

    label: str
    query: str
    species: str
    role: str
    taxon: str = ""
    # Gene-name sweep used to find entries of the same locus that carry no ZFIN
    # cross-reference and so are invisible to a ZFIN-keyed query.
    name_sweep: tuple[str, ...] = ()


# The five zebrafish loci named in the issue, plus the comparators needed to
# tell what the two "ncam3" genes actually are. ZFIN identifiers are the stable
# handle; the spotted gar and human entries are addressed by accession.
LOCI: tuple[Locus, ...] = (
    Locus(
        "danre_ncam1a",
        "xref:zfin-ZDB-GENE-990415-31",
        "Danio rerio",
        "target",
        TAXON_DANRE,
        ("ncam1a", "zNCAM"),
    ),
    Locus(
        "danre_ncam1b",
        "xref:zfin-ZDB-GENE-010822-2",
        "Danio rerio",
        "target",
        TAXON_DANRE,
        ("ncam1b", "zPCAM"),
    ),
    Locus(
        "danre_ncam2a",
        "xref:zfin-ZDB-GENE-060929-856",
        "Danio rerio",
        "target",
        TAXON_DANRE,
        ("ncam2a",),
    ),
    Locus(
        "danre_ncam2b",
        "xref:zfin-ZDB-GENE-010822-1",
        "Danio rerio",
        "target",
        TAXON_DANRE,
        ("ncam2b", "zOCAM"),
    ),
    Locus(
        "danre_ncam3",
        "xref:zfin-ZDB-GENE-131127-340",
        "Danio rerio",
        "target",
        TAXON_DANRE,
        ("ncam3",),
    ),
    Locus("lepoc_ncam1", "accession:W5MB75", "Lepisosteus oculatus", "comparator", "7918"),
    Locus("lepoc_ncam2", "accession:W5MZ70", "Lepisosteus oculatus", "comparator", "7918"),
    Locus("lepoc_ncam3", "accession:W5M7D3", "Lepisosteus oculatus", "comparator", "7918"),
    Locus("human_NCAM1", "accession:P13591", "Homo sapiens", "comparator", "9606"),
    Locus("human_NCAM2", "accession:O15394", "Homo sapiens", "comparator", "9606"),
)

MEMBER_FIELDS = (
    "accession",
    "id",
    "gene_primary",
    "gene_names",
    "protein_name",
    "length",
    "reviewed",
    "xref_zfin",
    "xref_panther",
    "xref_refseq",
)


def _get(url: str, **kwargs) -> requests.Response:
    """GET with a couple of retries; fail loudly rather than returning partial data."""
    last: Exception | None = None
    for attempt in range(3):
        try:
            response = requests.get(url, timeout=120, **kwargs)
            response.raise_for_status()
            return response
        except Exception as exc:  # noqa: BLE001 - reported below
            last = exc
            time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"failed after 3 attempts: {url} ({last})")


def fetch_members(locus: Locus) -> list[dict[str, str]]:
    """Every UniProtKB entry for one locus."""
    response = _get(
        f"{UNIPROT}/search",
        params={
            "query": locus.query,
            "fields": ",".join(MEMBER_FIELDS),
            "format": "tsv",
            "size": "500",
        },
    )
    rows = list(csv.DictReader(io.StringIO(response.text), delimiter="\t"))
    return rows


def split_panther(value: str) -> tuple[str, str]:
    """Split a UniProt PANTHER cross-reference into (family, subfamily)."""
    parts = [p for p in value.replace(" ", "").split(";") if p]
    family = next((p for p in parts if ":" not in p), "")
    subfamily = next((p for p in parts if ":" in p), "")
    return family, subfamily


def fetch_panther_assignment(accession: str, taxon: str) -> str:
    """PANTHER's own family/subfamily call for an accession, from the live API.

    Returns ``family:subfamily``, ``UNMAPPED`` when PANTHER's reference proteome
    does not carry the accession, or ``ERROR`` when the service cannot be read.
    The live API serves PANTHER 20 while this repository pins 19.0, so a value
    here is a release-20 reading and has to be re-checked against the pinned
    release before it drives any change request.
    """
    if not taxon:
        return "NOT_QUERIED"
    try:
        response = _get(
            "https://pantherdb.org/services/oai/pantherdb/geneinfo",
            params={"geneInputList": accession, "organism": taxon},
        )
        mapped = response.json().get("search", {}).get("mapped_genes")
        if not mapped:
            return "UNMAPPED"
        gene = mapped["gene"]
        gene = gene[0] if isinstance(gene, list) else gene
        family = gene.get("family_id")
        subfamily = gene.get("sf_id")
        if not family:
            return "NO_FAMILY_RETURNED"
        return subfamily or family
    except Exception:  # noqa: BLE001 - recorded in the table, not raised
        return "ERROR"


def fetch_go(accession: str) -> list[dict[str, str]]:
    """Every GOA row for one accession, via QuickGO."""
    response = _get(
        QUICKGO,
        params={"geneProductId": accession, "downloadLimit": "500"},
        headers={"Accept": "text/tsv"},
    )
    return list(csv.DictReader(io.StringIO(response.text), delimiter="\t"))


def fetch_sequence(accession: str) -> str:
    """The entry's sequence, without the FASTA header."""
    response = _get(f"{UNIPROT}/{accession}.fasta")
    return "".join(response.text.splitlines()[1:])


def pct_identity(aligner: PairwiseAligner, a: str, b: str) -> tuple[float, int]:
    """Local percent identity and aligned column count for two sequences."""
    alignment = aligner.align(a, b)[0]
    top, bottom = alignment[0], alignment[1]
    columns = sum(1 for x, y in zip(top, bottom) if x != "-" and y != "-")
    identical = sum(1 for x, y in zip(top, bottom) if x == y and x != "-")
    if columns == 0:
        return 0.0, 0
    return 100.0 * identical / columns, columns


def main() -> int:
    members: list[dict[str, str]] = []
    longest: dict[str, tuple[str, int]] = {}
    orphans: list[dict[str, str]] = []

    for locus in LOCI:
        rows = fetch_members(locus)
        if not rows:
            print(f"WARNING: no UniProtKB entries for {locus.label} ({locus.query})")
            continue
        keyed = {row["Entry"] for row in rows}

        # Entries that carry one of the locus' gene names but were not returned
        # by the identifier-keyed query: usually a missing ZFIN cross-reference.
        for name in locus.name_sweep:
            swept = fetch_members(
                Locus(locus.label, f"gene:{name} AND organism_id:{locus.taxon}", locus.species, locus.role)
            )
            for row in swept:
                if row["Entry"] in keyed:
                    continue
                family, subfamily = split_panther(row.get("PANTHER", ""))
                orphans.append(
                    {
                        "locus": locus.label,
                        "matched_gene_name": name,
                        "accession": row["Entry"],
                        "gene_primary": row.get("Gene Names (primary)", ""),
                        "gene_synonyms": row.get("Gene Names", ""),
                        "protein_name": row.get("Protein names", ""),
                        "length": row["Length"],
                        "zfin": row.get("ZFIN", "").rstrip(";"),
                        "panther_subfamily_uniprot_xref": subfamily or family,
                        "reason_missed": "no ZFIN cross-reference"
                        if not row.get("ZFIN")
                        else "ZFIN cross-reference points elsewhere",
                    }
                )

        for row in rows:
            family, subfamily = split_panther(row.get("PANTHER", ""))
            accession = row["Entry"]
            length = int(row["Length"])
            members.append(
                {
                    "locus": locus.label,
                    "species": locus.species,
                    "role": locus.role,
                    "accession": accession,
                    "entry_name": row["Entry Name"],
                    "gene_primary": row.get("Gene Names (primary)", ""),
                    "gene_synonyms": row.get("Gene Names", ""),
                    "protein_name": row.get("Protein names", ""),
                    "length": str(length),
                    "reviewed": row.get("Reviewed", ""),
                    "zfin": row.get("ZFIN", "").rstrip(";"),
                    "refseq": row.get("RefSeq", "").rstrip(";"),
                    "panther_family_uniprot_xref": family,
                    "panther_subfamily_uniprot_xref": subfamily,
                    "panther_subfamily_panther_api": fetch_panther_assignment(
                        accession, locus.taxon
                    ),
                }
            )
            best = longest.get(locus.label)
            if best is None or length > best[1]:
                longest[locus.label] = (accession, length)

    members.sort(key=lambda r: (r["locus"], -int(r["length"]), r["accession"]))
    with (HERE / "ncam_members.tsv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(members[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(members)
    print(f"ncam_members.tsv: {len(members)} entries across {len(longest)} loci")

    orphans.sort(key=lambda r: (r["locus"], r["accession"]))
    with (HERE / "ncam_unkeyed_entries.tsv").open("w", newline="") as handle:
        fields = [
            "locus",
            "matched_gene_name",
            "accession",
            "gene_primary",
            "gene_synonyms",
            "protein_name",
            "length",
            "zfin",
            "panther_subfamily_uniprot_xref",
            "reason_missed",
        ]
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(orphans)
    print(f"ncam_unkeyed_entries.tsv: {len(orphans)} entries missed by the ZFIN-keyed query")

    # GO annotations for every entry of every locus.
    go_rows: list[dict[str, str]] = []
    for member in members:
        for row in fetch_go(member["accession"]):
            with_from = row.get("WITH/FROM", "") or ""
            nodes = [p for p in with_from.split("|") if p.startswith("PANTHER:PTN")]
            go_rows.append(
                {
                    "locus": member["locus"],
                    "accession": member["accession"],
                    "symbol": row.get("SYMBOL", ""),
                    "qualifier": row.get("QUALIFIER", ""),
                    "go_id": row.get("GO TERM", ""),
                    "aspect": row.get("GO ASPECT", ""),
                    "evidence": row.get("GO EVIDENCE CODE", ""),
                    "reference": row.get("REFERENCE", ""),
                    "with_from": with_from,
                    "panther_source_node": ";".join(sorted(nodes)),
                    "assigned_by": row.get("ASSIGNED BY", ""),
                    "date": row.get("DATE", ""),
                }
            )

    go_rows.sort(
        key=lambda r: (r["locus"], r["aspect"], r["go_id"], r["evidence"], r["accession"])
    )
    with (HERE / "ncam_go_annotations.tsv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(go_rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(go_rows)
    print(f"ncam_go_annotations.tsv: {len(go_rows)} GOA rows")

    # Pairwise identity between the longest entry of each locus.
    aligner = PairwiseAligner()
    aligner.mode = "local"
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -11
    aligner.extend_gap_score = -1

    labels = sorted(longest)
    sequences = {label: fetch_sequence(longest[label][0]) for label in labels}

    matrix_rows: list[dict[str, str]] = []
    for i, left in enumerate(labels):
        for right in labels[i + 1 :]:
            identity, columns = pct_identity(
                aligner, sequences[left], sequences[right]
            )
            matrix_rows.append(
                {
                    "query": left,
                    "query_accession": longest[left][0],
                    "query_length": str(len(sequences[left])),
                    "subject": right,
                    "subject_accession": longest[right][0],
                    "subject_length": str(len(sequences[right])),
                    "aligned_columns": str(columns),
                    "pct_identity": f"{identity:.1f}",
                }
            )

    matrix_rows.sort(key=lambda r: (r["query"], -float(r["pct_identity"])))
    with (HERE / "ncam_identity_matrix.tsv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(matrix_rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(matrix_rows)
    print(f"ncam_identity_matrix.tsv: {len(matrix_rows)} pairs")
    return 0


if __name__ == "__main__":
    sys.exit(main())
