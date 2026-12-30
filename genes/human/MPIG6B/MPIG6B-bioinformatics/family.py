"""Compare G6b-B topology and inhibitory tail sequences in the PANTHER release and current locus records."""
import csv
import hashlib
from pathlib import Path

import requests

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

HERE = Path(__file__).resolve().parent
FAMILY = "PTHR37347"
HUMAN = "UniProtKB:O95866"
UNIPROT = "https://rest.uniprot.org/uniprotkb"


def ensembl_genes(entry):
    return {prop["value"].split(".")[0] for ref in entry["uniProtKBCrossReferences"]
            if ref["database"] == "Ensembl" for prop in ref.get("properties", []) if prop["key"] == "GeneId"}


def matching_locus_entries(accession, gene_id):
    response = requests.get(f"{UNIPROT}/{accession}.json", timeout=45)
    response.raise_for_status()
    taxon = response.json()["organism"]["taxonId"]
    query = f"organism_id:{taxon} AND xref:interpro-IPR028070"
    response = requests.get(f"{UNIPROT}/search", params=dict(query=query, size=500), timeout=45)
    response.raise_for_status()
    if response.links.get("next"):
        raise ValueError(f"Additional results require pagination for {query}")
    for entry in response.json()["results"]:
        if gene_id.split(".")[0] in ensembl_genes(entry):
            yield entry


def main():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    alignment = release.alignment(FAMILY)
    seqs = release.sequences(FAMILY)
    human = tree.find_leaf(HUMAN)
    embed = embed_row(alignment[human], seqs[tree.nodes[human].long_id])
    membrane = [column_of_position(embed, pos) for pos in range(143, 164)]
    phosphosites = [column_of_position(embed, pos) for pos in (211, 237)]
    core_columns = [[column_of_position(embed, pos) for pos in range(start, start+4)] for start in (211, 237)]
    if any(None in cols for cols in [membrane, phosphosites, *core_columns]) or any(alignment[human][i] != "Y" for i in phosphosites):
        raise ValueError("Could not map the human UniProt features into the PANTHER release alignment")
    rows = []
    retained = 0
    for leaf in tree.leaves_below(tree.root):
        member = tree.leaf(leaf)
        aligned = alignment[leaf]
        tm = "".join(aligned[i] for i in membrane)
        yy = "".join(aligned[i] for i in phosphosites)
        cores = "/".join("".join(aligned[i] for i in group) for group in core_columns)
        rows.append(["release", member.accession, member.organism, member.gene_id, tree.subfamily_of[leaf],
                     f"human 143-163 aligned segment {tm} | human Y211/Y237 aligned residues {yy} | aligned cores {cores}"])
        if yy == "YY":
            retained += 1
            continue
        for entry in sorted(matching_locus_entries(member.accession, member.gene_id), key=lambda e: e["primaryAccession"]):
            sequence = entry["sequence"]["value"]
            # Test for the exact four-residue cores from human isoform B in their native order.
            first = sequence.find("YADL")
            second = sequence.find("YAVV", first + 4) if first >= 0 else -1
            if first < 0 or second < 0:
                continue
            sha = hashlib.sha256(sequence.encode()).hexdigest()
            sv = entry["entryAudit"]["sequenceVersion"]
            rows.append(["current-locus", entry["primaryAccession"], member.organism, member.gene_id,
                         member.accession, f"sequence version {sv} | YADL at {first+1} | YAVV at {second+1} | SHA256 {sha}"])
    leaves = tree.leaves_below(tree.root)
    rows.append(["root", tree.ptn_of[tree.root], tree.nodes[tree.root].taxon, "", FAMILY,
                 f"{len(leaves)} release leaves | {len(set(tree.subfamily_of[l] for l in leaves))} subfamily | "
                 f"{retained} retain both aligned tyrosines"])
    with (HERE / "family.tsv").open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["source", "id", "taxon", "release_gene", "group_or_release_accession", "observation"])
        writer.writerows(rows)


if __name__ == "__main__":
    main()
