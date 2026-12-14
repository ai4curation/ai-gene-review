"""Compare both KT2440 loci with the five PAO1 Bra proteins, offline."""
from pathlib import Path

from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices

HERE = Path(__file__).resolve().parent
GENES = HERE.parents[2]
SUBUNITS = [
    ("PP_0615", "PP_1137", "Q88NR8", "braG", "P21630"),
    ("PP_0616", "PP_1138", "Q88NR7", "braF", "P21629"),
    ("PP_0617", "PP_1139", "Q88NR6", "braE", "P21628"),
    ("PP_0618", "PP_1140", "Q88NR5", "braD", "P21627"),
    ("PP_0619", "PP_1141", "Q88NR4", "braC", "P21175"),
]


def local_record(species, gene):
    return SeqIO.read(GENES / species / gene / f"{gene}-uniprot.txt", "swiss")


def placement(record):
    if record.dbxrefs:
        return next(x.removeprefix("PANTHER:") for x in record.dbxrefs
                    if x.startswith("PANTHER:") and ":SF" in x)
    return record.description.split()[1]


def comparison(aligner, gene, record, reference):
    counts = aligner.align(record.seq, reference.seq)[0].counts()
    pairs = counts.identities + counts.mismatches
    return (f"{gene} ({record.id}, {placement(record)}): {counts.identities}/{pairs} "
            f"({counts.identities / pairs:.1%})")


def main():
    extra = SeqIO.to_dict(SeqIO.parse(HERE / "comparators.fasta", "fasta"))
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                              open_gap_score=-10, extend_gap_score=-0.5)
    print("| PAO1 protein and subfamily | KT2440 reviewed locus | KT2440 Bra locus |")
    print("|---|---|---|")
    for target, matched, matched_id, donor, accession in SUBUNITS:
        reference = extra[accession] if donor == "braE" else local_record("PSEAE", donor)
        assert reference.id == accession
        first = comparison(aligner, target, local_record("PSEPK", target), reference)
        second = comparison(aligner, matched, extra[matched_id], reference)
        name = "B" + donor[1:]
        print(f"| {name} ({accession}, {placement(reference)}) | {first} | {second} |")


if __name__ == "__main__":
    main()
