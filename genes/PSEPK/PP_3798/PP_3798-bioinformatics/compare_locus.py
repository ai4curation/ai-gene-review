"""Compare PP_3798 and its flanks with the corresponding published FpvH locus."""
import argparse
from pathlib import Path
from urllib.request import urlopen

from Bio.Align import PairwiseAligner, substitution_matrices

PAIRS = (("PP_3797", "PA2403"), ("PP_3798", "PA2404"), ("PP_3799", "PA2405"))
URL = "https://rest.kegg.jp/get/" + "+".join(
    f"{organism}:{locus}"
    for index, organism in enumerate(("ppu", "pae"))
    for locus in (pair[index] for pair in PAIRS)
)


def sequences(text):
    records = {}
    for entry in text.strip().split("///"):
        if not entry.strip():
            continue
        fields = {}
        for line in entry.strip().splitlines():
            field = line[:12].strip()
            if field:
                key = field
                fields[key] = []
            fields[key].append(line[12:].strip())
        declared_length, *parts = fields["AASEQ"]
        sequence = "".join(parts)
        if len(sequence) != int(declared_length):
            raise ValueError(fields["ENTRY"])
        records[fields["ENTRY"][0].split()[0]] = sequence
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kegg-file", type=Path, help="Use a saved KEGG response.")
    args = parser.parse_args()
    if args.kegg_file:
        data = args.kegg_file.read_text()
    else:
        with urlopen(URL, timeout=30) as response:
            data = response.read().decode()
    records = sequences(data)
    aligner = PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    print("KT2440  PAO1    lengths  identical/columns  paired")
    for target, homolog in PAIRS:
        a, b = records[target], records[homolog]
        aligned = aligner.align(a, b)[0]
        counts = aligned.counts()
        paired = counts.identities + counts.mismatches
        print(f"{target} {homolog}  {len(a)}/{len(b)}   "
              f"{counts.identities}/{aligned.length}             {paired}")


if __name__ == "__main__":
    main()
