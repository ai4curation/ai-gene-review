"""Print the five KT2440–PAO1 full-length comparisons as Markdown."""
from io import StringIO
from pathlib import Path
from urllib.request import urlopen

from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices

GENES = Path(__file__).resolve().parents[3]
PAIRS = [
    ("PP_0615", "braG", "P21630"),
    ("PP_0616", "braF", "P21629"),
    ("PP_0617", "braE", "P21628"),
    ("PP_0618", "braD", "P21627"),
    ("PP_0619", "braC", "P21175"),
]


def placement(record):
    return next(x.removeprefix("PANTHER:") for x in record.dbxrefs
                if x.startswith("PANTHER:") and ":SF" in x)


def main():
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                              open_gap_score=-10, extend_gap_score=-0.5)
    for gene, donor, accession in PAIRS:
        target = SeqIO.read(GENES / "PSEPK" / gene / f"{gene}-uniprot.txt", "swiss")
        if donor == "braE":
            url = "https://rest.uniprot.org/unisave/P21628?format=txt&versions=138"
            with urlopen(url, timeout=30) as response:
                reference = SeqIO.read(StringIO(response.read().decode()), "swiss")
        else:
            reference = SeqIO.read(GENES / "PSEAE" / donor / f"{donor}-uniprot.txt", "swiss")
        assert reference.id == accession
        alignment = aligner.align(target.seq, reference.seq)[0]
        counts = alignment.counts()
        pairs = counts.identities + counts.mismatches
        print(f"{gene} and PAO1 {donor[0].upper() + donor[1:]} ({accession}) share "
              f"{counts.identities}/{pairs} identical aligned residues ({100 * counts.identities / pairs:.1f}%). "
              f"Their PANTHER placements are {placement(target)} and {placement(reference)}.")
        print()


if __name__ == "__main__":
    main()
