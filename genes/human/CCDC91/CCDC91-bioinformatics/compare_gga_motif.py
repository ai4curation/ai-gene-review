"""Compare PANTHER 19.0 p56 models with the human peptide and three RefSeq alternatives."""
import argparse
from io import StringIO
from pathlib import Path

import requests
from Bio import SeqIO
from ai_gene_review.etl.panther_release import PantherRelease, embed_row

REFSEQ = {
    "HORSE": "XP_005611060.2",
    "MONDO": "XP_007502909.1",
    "ANOCA": "XP_003221420.2",
}


def print_refseq_models(fasta_path):
    if fasta_path:
        fasta = fasta_path.read_text()
    else:
        response = requests.get(
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
            params={"db": "protein", "id": ",".join(REFSEQ.values()),
                    "rettype": "fasta", "retmode": "text"},
            timeout=30,
        )
        response.raise_for_status()
        fasta = response.text
    records = SeqIO.to_dict(SeqIO.parse(StringIO(fasta), "fasta"))
    print("| Species | Alternative RefSeq protein | Length | First 16 residues | First FGGF |")
    print("|---|---|---:|---|---:|")
    for species, accession in REFSEQ.items():
        seq = str(records[accession].seq)
        index = seq.find("FGGF")
        print(f"| {species} | {accession} | {len(seq)} | {seq[:16]} | {index + 1 if index >= 0 else 'absent'} |")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refseq-fasta", type=Path, help="Local FASTA containing the versioned RefSeq proteins.")
    args = parser.parse_args()
    db = PantherRelease()
    family = "PTHR35072"
    tree = db.tree(family)
    alignment = db.alignment(family)
    sequences = db.sequences(family)
    leaves = tree.leaves_below(tree.root)
    human = next(n for n in leaves if tree.nodes[n].long_id.endswith("|UniProtKB=Q7Z6B0"))
    peptide = "DDDDFGGFEAAETFD"
    start = alignment[human].index(peptide)
    print("| Leaf | Protein | Aligned peptide | First FGGF in full sequence (1-based) |")
    print("|---|---|---|---:|")
    for node in leaves:
        member = tree.nodes[node].long_id
        fragment = alignment[node][start:start + len(peptide)]
        index = sequences[member].find("FGGF")
        position = str(index + 1) if index >= 0 else "absent"
        print(f"| {member.split('|')[0]} | {member.split('UniProtKB=')[-1]} | {fragment} | {position} |")
    print()
    print("| Leaf | Release protein | Length | First 16 residues | First occupied column | Start of aligned six-residue block in protein | Met1 column |")
    print("|---|---|---:|---|---:|---:|---|")
    for node in leaves:
        member = tree.nodes[node].long_id
        species = member.split("|")[0]
        if species not in {"HUMAN", "MOUSE", *REFSEQ}:
            continue
        sequence = sequences[member]
        row = alignment[node]
        first = next(i for i, residue in enumerate(row) if residue != "-")
        # PANTHER can omit residues even inside an ungapped run. Map six
        # consecutive N-terminal match states only when their sequence is unique.
        block = row[first:first + 6]
        if "-" in block or sequence.count(block) != 1:
            raise ValueError(f"Cannot place the first six residues uniquely in {member}")
        block_start = sequence.index(block) + 1
        embedding = embed_row(row, sequence)
        if embedding is None:
            raise ValueError(f"Release sequence differs from alignment for {member}")
        met_column = next((i + 1 for i, (pos, _) in enumerate(embedding) if pos == 1), "omitted")
        accession = member.split("UniProtKB=")[-1]
        print(f"| {species} | {accession} | {len(sequence)} | {sequence[:16]} | {first + 1} | {block_start} | {met_column} |")
    print()
    print_refseq_models(args.refseq_fasta)


if __name__ == "__main__":
    main()
