# /// script
# requires-python = ">=3.10"
# dependencies = ["biopython==1.85"]
# ///
"""Compare KT2440 ABC components to the two BIRD-1 receptors and their neighbors."""
from pathlib import Path
import argparse
from urllib.request import urlopen

from Bio.Align import PairwiseAligner, substitution_matrices

TARGETS = ("ppu:PP_1726", "ppu:PP_1724", "ppu:PP_1723")
DONORS = ("ppb:PPUBIRD1_3891", "ppb:PPUBIRD1_3893", "ppb:PPUBIRD1_3894", "ppb:PPUBIRD1_4925")


def sequences(records):
    for entry in records.split("///"):
        if "AASEQ" in entry:
            locus = entry.strip().split()[1]
            residues = entry.split("AASEQ", 1)[1].split("\n", 1)[1].split("NTSEQ", 1)[0]
            yield locus, "".join(residues.split())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kegg", nargs="+", type=Path, help="Saved KEGG flat-file responses")
    args = parser.parse_args()
    if args.kegg:
        records = "\n".join(path.read_text() for path in args.kegg)
    else:
        with urlopen("https://rest.kegg.jp/get/" + "+".join(TARGETS + DONORS), timeout=40) as response:
            records = response.read().decode()
    seq = dict(sequences(records))
    align = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"))
    align.open_gap_score = -10
    align.extend_gap_score = -0.5
    pairs = list(zip(TARGETS, DONORS[:3])) + [(TARGETS[0], DONORS[3])]
    print("KT2440\tBIRD-1\tIdentical\tPaired\tTarget length\tDonor length")
    for target, donor in pairs:
        t, d = target.split(":")[1], donor.split(":")[1]
        match = align.align(seq[t], seq[d])[0].counts()
        print(t, d, match.identities, match.identities + match.mismatches, len(seq[t]), len(seq[d]), sep="\t")


if __name__ == "__main__":
    main()
