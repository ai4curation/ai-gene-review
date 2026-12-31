"""Run from the repository root with uv run python genes/IXOSC/Tbp/compare_tbp_family.py."""
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    family = "PTHR10126"
    tree = release.tree(family)
    sequences = release.sequences(family)
    aligner = Align.PairwiseAligner(mode="local")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -11
    aligner.extend_gap_score = -1
    donors = {"B7PSA7", "B7PGV0", "P20226", "P62380", "P20227", "Q07DP5", "Q27896"}
    print(f"PANTHER {release.manifest()['release']} {family}; local BLOSUM62, gap open -11, extend -1.")
    print("Coordinates are one-based and inclusive. Identities count only residue pairs.")
    for gene in ("Tbp", "Trf2"):
        record = SeqIO.read(Path("genes/IXOSC") / gene / f"{gene}-uniprot.txt", "swiss")
        for name, seq in sorted(sequences.items()):
            accession = name.rsplit("=", 1)[1]
            if accession not in donors:
                continue
            alignment = aligner.align(str(record.seq), seq)[0]
            paired = [(i, j) for i, j in alignment.indices.T if i >= 0 and j >= 0]
            identical = sum(record.seq[i] == seq[j] for i, j in paired)
            first, last = paired[0], paired[-1]
            an = next(an for fam, an in release.locate_accession(accession) if fam == family)
            print(f"{gene} {record.id} vs {name} ({tree.ptn_of[an]}): "
                  f"{identical}/{len(paired)} identical; target {first[0]+1}-{last[0]+1}, "
                  f"reference {first[1]+1}-{last[1]+1}; score {alignment.score:g}.")
    for tick in ("B7PGV0", "B7PSA7"):
        a = next(an for fam, an in release.locate_accession(tick) if fam == family)
        for fly in ("P20227", "Q07DP5", "Q27896"):
            b = next(an for fam, an in release.locate_accession(fly) if fam == family)
            common = tree.mrca(a, b)
            print(f"{tick} and {fly}: {tree.ptn_of[common]}, {tree.nodes[common].event}.")


if __name__ == "__main__":
    main()
