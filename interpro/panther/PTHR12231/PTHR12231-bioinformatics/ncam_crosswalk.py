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
   between entries of the same gene is visible here. The raw ``xref_panther``
   string is kept verbatim alongside the parsed values, so an entry
   cross-referenced to two families can be told apart from two entries in one
   family each.
2. ``ncam_name_sweep_counts.tsv`` -- for every gene name swept, how many
   UniProtKB entries the name returned at all, how many were already reached by
   the identifier-keyed query, and how many were not. A name that resolves to
   nothing and a name whose every hit was already keyed both leave
   ``ncam_unkeyed_entries.tsv`` empty; only this table tells them apart.
3. ``ncam_go_annotations.tsv`` -- every GOA row for every one of those entries,
   *including* the entries that carry a locus' gene name but no ZFIN
   cross-reference, with the PANTHER source node parsed out of WITH/FROM for IBA
   rows, so that propagated rows can be traced back to a PAINT node.
4. ``ncam_paint_node_reconciliation.tsv`` -- every IBD row in this repository's
   pinned ``PTHR12231-paint.tsv`` snapshot, joined against the IBA rows actually
   retrieved from GOA. A node row with seeds but no retrieved IBA is either
   propagation lag or a gene sitting outside the node; this table is what
   separates "the transfer has not happened" from "GOA has not caught up".
5. ``ncam_identity_matrix.tsv`` -- pairwise local percent identity between the
   longest entry of each locus and the spotted gar and human comparators. This
   is a similarity measurement, not a reconciled tree: it says which comparator
   a sequence is closest to, not where a duplication node sits. Loci added only
   to record a PANTHER classification (role ``classification_comparator``) are
   left out of this matrix.

Run:
    uv run python ncam_crosswalk.py

Networked (UniProtKB REST, QuickGO, PANTHER), plus one local read of the pinned
PAINT snapshot. Output is sorted, so reruns are stable except where the
underlying releases change. Paged requests fail loudly rather than truncating.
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
PAINT = HERE.parent / "PTHR12231-paint.tsv"

TAXON_DANRE = "7955"

# Request ceilings. Both services silently truncate at their limit, so every
# fetch checks the returned size against these and raises instead.
UNIPROT_PAGE = 500
QUICKGO_LIMIT = 500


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
# handle; the spotted gar and human entries are addressed by accession. The
# mouse and rat NCAM1 entries are here only so that the PANTHER calls the
# cross-reference audit leans on are in the output rather than in the prose;
# they take no part in the identity matrix.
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
    Locus(
        "mouse_Ncam1", "accession:P13595", "Mus musculus", "classification_comparator", "10090"
    ),
    Locus(
        "rat_Ncam1", "accession:P13596", "Rattus norvegicus", "classification_comparator", "10116"
    ),
)

# Roles excluded from the sequence-identity matrix: present for their PANTHER
# call and their GOA rows only.
CLASSIFICATION_ONLY = "classification_comparator"

MEMBER_FIELDS = (
    "accession",
    "id",
    "gene_primary",
    "gene_names",
    "protein_name",
    "length",
    "fragment",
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


def fetch_members(query: str) -> list[dict[str, str]]:
    """Every UniProtKB entry matching one query.

    Raises when the result set is larger than a single page: a silently
    truncated sweep would make a count in the report wrong without any sign of
    it in the output.
    """
    response = _get(
        f"{UNIPROT}/search",
        params={
            "query": query,
            "fields": ",".join(MEMBER_FIELDS),
            "format": "tsv",
            "size": str(UNIPROT_PAGE),
        },
    )
    rows = list(csv.DictReader(io.StringIO(response.text), delimiter="\t"))
    total = response.headers.get("x-total-results")
    if total is not None and int(total) > UNIPROT_PAGE:
        raise RuntimeError(
            f"UniProt returned {total} entries for {query!r}, above the "
            f"{UNIPROT_PAGE}-entry page; add paging before trusting any count"
        )
    return rows


def split_panther(value: str) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """Split a UniProt PANTHER cross-reference into (families, subfamilies).

    Every value is kept. An entry cross-referenced to two families is a
    different thing from two entries in one family each, and finding 3(c) of
    ``RESULTS.md`` turns on the difference.
    """
    parts = [p for p in value.replace(" ", "").split(";") if p]
    families = tuple(dict.fromkeys(p for p in parts if ":" not in p))
    subfamilies = tuple(dict.fromkeys(p for p in parts if ":" in p))
    return families, subfamilies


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
    """Every GOA row for one accession, via QuickGO.

    QuickGO truncates at ``downloadLimit`` without saying so, so a result that
    fills the limit exactly is treated as unsafe rather than complete.
    """
    response = _get(
        QUICKGO,
        params={"geneProductId": accession, "downloadLimit": str(QUICKGO_LIMIT)},
        headers={"Accept": "text/tsv"},
    )
    rows = list(csv.DictReader(io.StringIO(response.text), delimiter="\t"))
    if len(rows) >= QUICKGO_LIMIT:
        raise RuntimeError(
            f"QuickGO returned {len(rows)} rows for {accession}, at the "
            f"{QUICKGO_LIMIT}-row download limit; the set may be truncated"
        )
    return rows


def read_paint_rows() -> list[dict[str, str]]:
    """The pinned PAINT snapshot for this family, as committed in the repo.

    This is the assertion set the repository pins, as against the propagated
    IBA rows GOA currently serves; the two are reconciled below.
    """
    if not PAINT.exists():
        print(f"WARNING: {PAINT} is not cached; node reconciliation skipped")
        return []
    with PAINT.open(newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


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
    sweep_counts: list[dict[str, str]] = []

    for locus in LOCI:
        rows = fetch_members(locus.query)
        if not rows:
            print(f"WARNING: no UniProtKB entries for {locus.label} ({locus.query})")
            continue
        keyed = {row["Entry"] for row in rows}

        # Entries that carry one of the locus' gene names but were not returned
        # by the identifier-keyed query: usually a missing ZFIN cross-reference.
        # The raw hit count is recorded whether or not anything is unkeyed, so
        # that "the name matches nothing" is distinguishable in the output from
        # "every match was already keyed".
        for name in locus.name_sweep:
            query = f"gene:{name} AND organism_id:{locus.taxon}"
            swept = fetch_members(query)
            unkeyed = [row for row in swept if row["Entry"] not in keyed]
            sweep_counts.append(
                {
                    "locus": locus.label,
                    "matched_gene_name": name,
                    "query": query,
                    "entries_returned": str(len(swept)),
                    "already_keyed_to_this_locus": str(len(swept) - len(unkeyed)),
                    "not_keyed_to_this_locus": str(len(unkeyed)),
                }
            )
            for row in unkeyed:
                families, subfamilies = split_panther(row.get("PANTHER", ""))
                orphans.append(
                    {
                        "locus": locus.label,
                        "matched_gene_name": name,
                        "accession": row["Entry"],
                        "gene_primary": row.get("Gene Names (primary)", ""),
                        "gene_synonyms": row.get("Gene Names", ""),
                        "protein_name": row.get("Protein names", ""),
                        "length": row["Length"],
                        "fragment": row.get("Fragment", ""),
                        "zfin": row.get("ZFIN", "").rstrip(";"),
                        "panther_subfamily_uniprot_xref": ";".join(subfamilies or families),
                        "panther_xref_raw": row.get("PANTHER", "").rstrip(";"),
                        "reason_missed": "no ZFIN cross-reference"
                        if not row.get("ZFIN")
                        else "ZFIN cross-reference points elsewhere",
                    }
                )

        for row in rows:
            families, subfamilies = split_panther(row.get("PANTHER", ""))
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
                    "fragment": row.get("Fragment", ""),
                    "reviewed": row.get("Reviewed", ""),
                    "zfin": row.get("ZFIN", "").rstrip(";"),
                    "refseq": row.get("RefSeq", "").rstrip(";"),
                    "panther_family_uniprot_xref": ";".join(families),
                    "panther_subfamily_uniprot_xref": ";".join(subfamilies),
                    "panther_xref_raw": row.get("PANTHER", "").rstrip(";"),
                    "panther_subfamily_panther_api": fetch_panther_assignment(
                        accession, locus.taxon
                    ),
                }
            )
            if locus.role == CLASSIFICATION_ONLY:
                continue
            best = longest.get(locus.label)
            if best is None or length > best[1]:
                longest[locus.label] = (accession, length)

    if not members:
        print("ERROR: no UniProtKB entries were returned for any locus")
        return 1

    members.sort(key=lambda r: (r["locus"], -int(r["length"]), r["accession"]))
    with (HERE / "ncam_members.tsv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(members[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(members)
    print(
        f"ncam_members.tsv: {len(members)} entries across "
        f"{len({m['locus'] for m in members})} loci"
    )

    sweep_counts.sort(key=lambda r: (r["locus"], r["matched_gene_name"]))
    with (HERE / "ncam_name_sweep_counts.tsv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(sweep_counts[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(sweep_counts)
    print(f"ncam_name_sweep_counts.tsv: {len(sweep_counts)} gene-name sweeps")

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
            "fragment",
            "zfin",
            "panther_subfamily_uniprot_xref",
            "panther_xref_raw",
            "reason_missed",
        ]
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(orphans)
    print(f"ncam_unkeyed_entries.tsv: {len(orphans)} entries missed by the ZFIN-keyed query")

    # GO annotations for every entry of every locus, plus the entries that carry
    # a locus' gene name but no ZFIN cross-reference: those are invisible to the
    # identifier-keyed query, so leaving them out would make any "this locus has
    # no such row" statement hold only over the keyed subset.
    go_targets: list[tuple[str, str, str]] = []
    seen_accessions: set[str] = set()
    for source, records in (("zfin_or_accession_keyed", members), ("gene_name_sweep", orphans)):
        for record in records:
            accession = record["accession"]
            if accession in seen_accessions:
                continue
            seen_accessions.add(accession)
            go_targets.append((record["locus"], accession, source))

    go_rows: list[dict[str, str]] = []
    for locus_label, accession, entry_source in go_targets:
        for row in fetch_go(accession):
            with_from = row.get("WITH/FROM", "") or ""
            nodes = [p for p in with_from.split("|") if p.startswith("PANTHER:PTN")]
            go_rows.append(
                {
                    "locus": locus_label,
                    "entry_source": entry_source,
                    "accession": accession,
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

    if not go_rows:
        print("ERROR: QuickGO returned no rows for any entry")
        return 1

    go_rows.sort(
        key=lambda r: (r["locus"], r["aspect"], r["go_id"], r["evidence"], r["accession"])
    )
    with (HERE / "ncam_go_annotations.tsv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(go_rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(go_rows)
    print(f"ncam_go_annotations.tsv: {len(go_rows)} GOA rows")

    # Reconcile the pinned PAINT snapshot against what GOA actually serves. An
    # IBD row with no matching IBA is not evidence that nothing was propagated:
    # it is either a gene outside the node, or GOA lagging our snapshot. The
    # dates are what tell the two apart, so both are in the table.
    paint_rows = read_paint_rows()
    reconciliation: list[dict[str, str]] = []
    for row in paint_rows:
        node = row.get("node", "")
        go_id = row.get("go_id", "")
        # GOA writes the node as ``PANTHER:PTN...`` in WITH/FROM; the PAINT
        # snapshot writes the bare PTN.
        matched = [
            r
            for r in go_rows
            if r["go_id"] == go_id
            and node in {p.split(":")[-1] for p in r["panther_source_node"].split(";") if p}
        ]
        seeds = [s for s in row.get("seeds", "").split("|") if s]
        reconciliation.append(
            {
                "node": node,
                "go_id": go_id,
                "aspect": row.get("aspect", ""),
                "paint_evidence": row.get("evidence", ""),
                "paint_negated": row.get("negated", ""),
                "paint_taxon": row.get("taxon", ""),
                "paint_date": row.get("date", ""),
                "seed_count": str(len(seeds)),
                "seeds": row.get("seeds", ""),
                "iba_rows_retrieved": str(len(matched)),
                "iba_loci": ";".join(sorted({r["locus"] for r in matched})),
                "iba_dates": ";".join(sorted({r["date"] for r in matched})),
            }
        )

    reconciliation.sort(key=lambda r: (r["node"], r["go_id"]))
    if reconciliation:
        with (HERE / "ncam_paint_node_reconciliation.tsv").open("w", newline="") as handle:
            writer = csv.DictWriter(
                handle, fieldnames=list(reconciliation[0]), delimiter="\t"
            )
            writer.writeheader()
            writer.writerows(reconciliation)
        unpropagated = sum(1 for r in reconciliation if r["iba_rows_retrieved"] == "0")
        print(
            f"ncam_paint_node_reconciliation.tsv: {len(reconciliation)} pinned PAINT rows, "
            f"{unpropagated} with no retrieved IBA"
        )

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

    if not matrix_rows:
        print("ERROR: no sequence pairs to compare")
        return 1

    matrix_rows.sort(key=lambda r: (r["query"], -float(r["pct_identity"])))
    with (HERE / "ncam_identity_matrix.tsv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(matrix_rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(matrix_rows)
    print(f"ncam_identity_matrix.tsv: {len(matrix_rows)} pairs")
    return 0


if __name__ == "__main__":
    sys.exit(main())
