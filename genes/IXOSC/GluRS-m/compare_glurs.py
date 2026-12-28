"""From the repository root, run uv run python genes/IXOSC/GluRS-m/compare_glurs.py."""

from pathlib import Path

from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    record = Path(__file__).with_name("GluRS-m-uniprot.txt")
    tick = str(SeqIO.read(record, "swiss").seq)
    start = tick[:30]
    print(f"Residues 1–30 of A0ACM8F1A0 contain {start.count('R')} Arg, {start.count('K')} Lys, "
          f"{start.count('D')} Asp and {start.count('E')} Glu.")
    release = PantherRelease()
    family = "PTHR43311"
    sequences = release.sequences(family)
    tree = release.tree(family)
    leaf = tree.an_of["PTN000804375"]
    print(f"The grafted reference leaf is {tree.nodes[leaf].long_id}.")
    print("Lineage: " + " > ".join(tree.ptn_of[node] for node in tree.lineage(leaf)))
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"))
    for accession, sites in [("B7PZU6", ()), ("Q5JPH6", (409,)), ("P04805", (98, 100, 125, 127))]:
        source = next(seq for name, seq in sequences.items() if name.endswith("UniProtKB=" + accession))
        for opening, extension in [(-10, -0.5), (-12, -1)]:
            aligner.open_gap_score = opening
            aligner.extend_gap_score = extension
            alignment = aligner.align(source, tick)[0]
            counts = alignment.counts()
            label = f"{accession} vs A0ACM8F1A0 (gap open {opening}, extend {extension})"
            print(f"{label}: {counts.identities} identities in {counts.identities + counts.mismatches} paired positions.")
            if sites:
                pairs = []
                for pos in sites:
                    column = list(alignment.indices[0]).index(pos - 1)
                    index = int(alignment.indices[1, column])
                    target = f"{tick[index]}{index + 1}" if index >= 0 else "gap"
                    pairs.append(f"{source[pos - 1]}{pos} to {target}")
                print(f"{label}: " + ", ".join(pairs) + ".")


if __name__ == "__main__":
    main()
