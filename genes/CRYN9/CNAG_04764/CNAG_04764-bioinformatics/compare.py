"""Compare the H99 DHFR, the primary deposition and the JEC21 reference."""

from pathlib import Path

from Bio import SeqIO, SwissProt
from Bio.Align import PairwiseAligner, substitution_matrices


def main() -> None:
    folder = Path(__file__).resolve().parent
    deposit = SeqIO.read(folder / "S58802.embl", "embl")
    cds = next(feature for feature in deposit.features if feature.type == "CDS")
    donor = cds.qualifiers["translation"][0]
    jec21 = SeqIO.read(folder / "JEC21_Q07801.fasta", "fasta")
    with (folder.parent / "CNAG_04764-uniprot.txt").open() as handle:
        target = SwissProt.read(handle)

    print(f"{cds.qualifiers['protein_id'][0]}: {len(donor)} residues")
    print(f"{jec21.id}: {len(jec21)} residues; identical to deposition: {jec21.seq == donor}")
    print(f"{target.accessions[0]}: {len(target.sequence)} residues")
    aligner = PairwiseAligner(
        mode="global",
        substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-10,
        extend_gap_score=-0.5,
    )
    alignment = aligner.align(target.sequence, donor)[0]
    counts = alignment.counts()
    print(f"Identities: {counts.identities} in {counts.identities + counts.mismatches} residue pairs")
    print(f"Substitutions: {counts.mismatches}; gap positions: {counts.gaps}")
    print("Alignment coordinates (zero-based):", alignment.coordinates.tolist())


if __name__ == "__main__":
    main()
