"""Record tick candidate identifiers and compare their proteins with named reference leaves."""

import argparse
import csv
from io import StringIO
from pathlib import Path

import requests
from Bio.Align import PairwiseAligner, substitution_matrices

from ai_gene_review.etl.panther_release import PantherRelease


REFERENCES = {
    "PTHR15002": ("P36146", "Q9Y4W2"),
    "PTHR12755": ("Q07845", "Q5SY16", "Q92989"),
}
TICK = "6945"
QUERY = f"(organism_id:{TICK} AND (xref:panther-PTHR15002 OR xref:panther-PTHR12755))"
FIELDS = (
    "accession,gene_primary,organism_id,length,protein_name,xref_geneid,xref_refseq,"
    "xref_panther,xref_interpro,sequence,sequence_version"
)


def source_records():
    query = " OR ".join([QUERY] + [f"accession:{acc}" for refs in REFERENCES.values() for acc in refs])
    response = requests.get(
        "https://rest.uniprot.org/uniprotkb/search",
        params={"query": query, "fields": FIELDS, "format": "tsv", "size": 500},
        timeout=60,
    )
    response.raise_for_status()
    if response.headers.get("X-UniProt-Release") != "2026_04" or "next" in response.links:
        raise ValueError("Expected the complete UniProt 2026_04 result set")
    return {row["Entry"]: row for row in csv.DictReader(StringIO(response.text), delimiter="\t")}


def write_table(path, header, rows):
    with path.open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def main(output):
    records = source_records()
    release = PantherRelease()
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                              open_gap_score=-10, extend_gap_score=-0.5)
    # Transfer the yeast reference windows into the human coordinate system.
    windows = {"P36146": (129, 134), "Q07845": (246, 253)}
    for yeast, human in (("P36146", "Q9Y4W2"), ("Q07845", "Q5SY16")):
        start, end = windows[yeast]
        human_indices, yeast_indices = aligner.align(
            records[human]["Sequence"], records[yeast]["Sequence"]
        )[0].indices
        mapped = human_indices[(yeast_indices >= start - 1) & (yeast_indices < end)]
        if mapped[0] < 0 or list(mapped) != list(range(mapped[0], mapped[0] + end - start + 1)):
            raise ValueError(f"Noncontiguous human mapping for {yeast} {start}-{end}")
        windows[human] = (int(mapped[0]) + 1, int(mapped[-1]) + 1)

    participants = []
    comparisons = []
    motifs = []
    for family, refs in REFERENCES.items():
        tree = release.tree(family)
        if tree is None:
            raise ValueError(f"Missing PANTHER family {family}")
        for acc, row in sorted(records.items()):
            panther = row["PANTHER"].strip(";").split(";")
            if row["Organism (ID)"] != TICK or family not in panther:
                continue
            node = tree.find_leaf(f"UniProtKB:{acc}")
            domains = ";".join(sorted(row["InterPro"].strip(";").split(";")))
            participants.append((acc, row["Gene Names (primary)"], row["GeneID"].strip(";") or "-",
                                 row["RefSeq"].strip(";") or "-", row["Length"], row["Sequence version"],
                                 row["Protein names"], ";".join(sorted(panther)), domains,
                                 tree.nodes[node].long_id if node else "-"))
            for ref in refs:
                ref_node = tree.find_leaf(f"UniProtKB:{ref}")
                if ref_node is None:
                    raise ValueError(f"Missing reference leaf {ref} in {family}")
                ref_row = records[ref]
                alignment = aligner.align(row["Sequence"], ref_row["Sequence"])[0]
                if ref in windows and row["Gene Names (primary)"] in ("LOC8039750", "LOC8039352"):
                    start, end = windows[ref]
                    tick_indices, ref_indices = alignment.indices
                    window = (ref_indices >= start - 1) & (ref_indices < end)
                    indices = tick_indices[window]
                    residues = "".join(row["Sequence"][i] if i >= 0 else "-" for i in indices)
                    positions = ",".join(str(i + 1) if i >= 0 else "-" for i in indices)
                    motifs.append((acc, ref, start, end, ref_row["Sequence"][start-1:end], positions, residues))
                counts = alignment.counts()
                paired = counts.identities + counts.mismatches
                comparisons.append((acc, ref_row["Gene Names (primary)"], tree.nodes[ref_node].long_id,
                                    ref_row["Sequence version"], counts.identities, paired,
                                    row["Length"], ref_row["Length"], f"{alignment.score:.1f}"))
    write_table(output / "motifs.tsv",
                ("tick_accession", "reference_accession", "start", "end", "reference_residues",
                 "aligned_tick_positions", "aligned_tick_residues"), motifs)
    write_table(output / "participants.tsv",
                ("tick_accession", "gene", "GeneID", "RefSeq", "length", "sequence_version", "protein_name",
                 "PANTHER", "InterPro", "PANTHER19_direct_leaf"), participants)
    write_table(output / "comparisons.tsv",
                ("tick_accession", "reference_gene", "PANTHER19_reference_leaf", "reference_sequence_version",
                 "identities", "paired_residues", "tick_length", "reference_length", "global_score"), comparisons)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parent)
    main(parser.parse_args().output_dir)
