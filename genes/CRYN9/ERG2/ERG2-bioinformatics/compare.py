"""Reproduce the two Erg2 alignments and H99 hydropathy maximum in RESULTS.md."""

from pathlib import Path

from Bio import SwissProt
from Bio.Align import PairwiseAligner, substitution_matrices
from Bio.SeqUtils.ProtParamData import kd


def read_sequence(genes: Path, organism: str, accession: str) -> str:
    path = genes / organism / "ERG2" / "ERG2-uniprot.txt"
    with path.open() as handle:
        record = SwissProt.read(handle)
    if record.accessions[0] != accession:
        raise ValueError(f"Expected {accession} in {path}, found {record.accessions[0]}")
    return record.sequence


def main() -> None:
    genes = Path(__file__).resolve().parents[3]
    query = read_sequence(genes, "CRYN9", "J9VMS8")
    aligner = PairwiseAligner(
        mode="global",
        substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-10,
        extend_gap_score=-0.5,
    )
    for organism, accession in [("yeast", "P32352"), ("CANAL", "A0A1D8PCB9")]:
        donor = read_sequence(genes, organism, accession)
        alignment = aligner.align(query, donor)[0]
        counts = alignment.counts()
        paired = counts.identities + counts.mismatches
        print(f"J9VMS8 ({len(query)} aa) vs {accession} ({len(donor)} aa): "
              f"{counts.identities} identities in {paired} paired positions.")

    width = 19
    means = [
        sum(kd[residue] for residue in query[start:start + width]) / width
        for start in range(len(query) - width + 1)
    ]
    start = means.index(max(means))
    print(f"J9VMS8 highest mean hydropathy at residues "
          f"{start + 1}–{start + width} ({means[start]:.2f}).")


if __name__ == "__main__":
    main()
