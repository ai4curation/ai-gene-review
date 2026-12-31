"""Locate published NasS two-hybrid construct endpoints in KT2440 and compare NasS homologs."""
import argparse
import gzip
import re
from pathlib import Path

import pymupdf
from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from Bio.Seq import Seq


def endpoint_length(primer, coding_strand):
    for length in range(len(primer), 9, -1):
        if coding_strand.startswith(primer[-length:]):
            return length
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ['supplement_pdf', 'refseq_genbank_gz', 'target_uniprot', 'paracoccus_uniprot']:
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    with pymupdf.open(args.supplement_pdf) as pdf:
        text = ' '.join(page.get_text() for page in pdf)
    primers = [re.search(r'B2H-NasS-' + suffix + r'\s+([ACGT]{16,})', text)[1]
               for suffix in ['F', 'R']]
    with gzip.open(args.refseq_genbank_gz, 'rt') as handle:
        genome = SeqIO.read(handle, 'genbank')
    protein = SeqIO.read(args.target_uniprot, 'swiss')
    homolog = SeqIO.read(args.paracoccus_uniprot, 'swiss')
    assert (genome.id, protein.id, homolog.id) == ('NC_002947.4', 'Q88L41', 'A1BAH4')
    matched = []
    for feature in genome.features:
        if feature.type != 'CDS':
            continue
        seq = feature.extract(genome.seq)
        left = endpoint_length(primers[0], str(seq[:len(primers[0])]))
        right = endpoint_length(primers[1], str(Seq(seq[-len(primers[1]):]).reverse_complement()))
        if min(left, right) >= 12:
            q = feature.qualifiers
            matched.append(q['locus_tag'][0])
            print('Matched', q['locus_tag'][0], q.get('old_locus_tag'), q['protein_id'][0],
                  'terminal bases', left, right)
            print('Translation equals target', q['translation'][0] == str(protein.seq))
    print('Number of qualifying CDSs', len(matched))
    aligner = Align.PairwiseAligner(mode='global', substitution_matrix=substitution_matrices.load('BLOSUM62'),
                                    open_gap_score=-10, extend_gap_score=-0.5)
    a = aligner.align(protein.seq, homolog.seq)[0]
    counts = a.counts()
    print('Protein lengths', len(protein), len(homolog), 'identities', counts.identities,
          'paired', counts.identities + counts.mismatches, 'columns', a.length)


if __name__ == '__main__':
    main()
