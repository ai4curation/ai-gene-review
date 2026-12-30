# /// script
# requires-python = ">=3.10"
# dependencies = ["biopython==1.85"]
# ///
"""Test whether a change of reading frame accounts for a regional protein mismatch."""

import argparse
from itertools import takewhile

from Bio import SeqIO

from compare import protein_aligner


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("embl")
    parser.add_argument("deposited_protein")
    parser.add_argument("reference_protein")
    parser.add_argument("--split-after", type=int, required=True,
                        help="Number of deposited codons in the first comparison region")
    args = parser.parse_args()

    record = SeqIO.read(args.embl, "embl")
    deposited = SeqIO.read(args.deposited_protein, "fasta")
    reference = SeqIO.read(args.reference_protein, "fasta")
    cds, = [f for f in record.features if f.qualifiers.get("protein_id") == [deposited.id]]
    offset = int(cds.qualifiers["codon_start"][0]) - 1
    table = int(cds.qualifiers.get("transl_table", ["1"])[0])
    dna = cds.extract(record.seq)[offset:]
    split = args.split_after
    if not 0 < split < len(deposited):
        parser.error("the split must be inside the deposited protein")
    if str(dna.translate(table)).removesuffix("*") != str(deposited.seq):
        parser.error("the deposited CDS does not translate to the supplied protein")

    aligner = protein_aligner()
    for index, alignment in enumerate(aligner.align(deposited.seq, reference.seq), start=1):
        prefix = alignment[:, :split]
        if prefix.counts().gaps:
            parser.error("the split assumes a gap-free prefix in both proteins")
        print(f"Global alignment {index}:")
        for start, end in ((0, split), (split, alignment.length)):
            counts = alignment[:, start:end].counts()
            print(f"  columns {start + 1}-{end}: {counts.identities}/{end - start} identical, "
                  f"{counts.mismatches} substitutions, {counts.gaps} gap columns")

    reference_tail = str(reference.seq[split:])
    print(f"Reference residues {split + 1}-{len(reference)}; "
          "offsets are relative to the deposited CDS reading frame.")
    for frame in range(3):
        tail = dna[3 * split + frame:]
        complete_codons = len(tail) // 3
        peptide = str(tail[:complete_codons * 3].translate(table))
        # Compare codons after an internal stop only as a diagnostic of the record.
        codon_calls = peptide.removesuffix("*")
        stops = [str(pos) for pos, aa in enumerate(codon_calls, 1) if aa == "*"]
        matches = takewhile(lambda pair: pair[0] == pair[1], zip(codon_calls, reference_tail))
        prefix_length = sum(1 for _ in matches)
        print(f"Offset +{frame}: {complete_codons} complete codons, "
              f"{len(tail) % 3} trailing bases; internal stops (tail codons): "
              f"{', '.join(stops) or 'none'}; terminal stop: {peptide.endswith('*')}.")
        print(f"  Exact prefix: {prefix_length} aa; "
              f"ends in reference heptapeptide: {codon_calls.endswith(reference_tail[-7:])}.")
        for label, seq in (("all codon calls", codon_calls),
                           ("before first stop", codon_calls.split("*", 1)[0])):
            if not seq:
                print(f"  {label}: empty")
                continue
            counts = sorted({(a.counts().identities, a.length)
                             for a in aligner.align(seq, reference_tail)})
            ratios = ", ".join(f"{identities}/{length}" for identities, length in counts)
            print(f"  {label}: {ratios} identical columns across optimal alignments")


if __name__ == "__main__":
    main()
