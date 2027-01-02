"""Compare both PANTHER 19.0 classifications of uS5 relatives with human MRPS5."""

import csv
import sys

from Bio import Align
from Bio.Align import substitution_matrices
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


def main():
    release = PantherRelease()
    family = "PTHR13718"
    tree = release.tree(family)
    human = tree.find_leaf("UniProtKB:P82675")
    ref = release.sequences(family)[tree.nodes[human].long_id]
    msa = release.alignment(family)
    embedding = embed_row(msa[human], ref)
    sites = [260, 264, 313, 336]
    columns = [column_of_position(embedding, position) for position in sites]
    aligner = Align.PairwiseAligner(mode="local")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -11
    aligner.extend_gap_score = -1
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["family", "tree_leaf", "root_branch", "subfamily", "species", "accession",
                     "length", "human_start", "human_end", "aligned_pairs", "identities",
                     *[f"human_{ref[p-1]}{p}_msa_col_{col+1}" if col is not None else
                       f"human_{ref[p-1]}{p}_unaligned" for p, col in zip(sites, columns)]])
    for fid in [family, "PTHR48277"]:
        tree = release.tree(fid)
        sequences = release.sequences(fid)
        for branch in tree.nodes[tree.root].children:
            for n in sorted(tree.leaves_below(branch), key=lambda n: tree.leaf(n).accession):
                leaf = tree.leaf(n)
                seq = sequences[tree.nodes[n].long_id]
                aln = aligner.align(ref, seq)[0]
                pairs = [(a, b) for a, b in aln.indices.T if a >= 0 and b >= 0]
                residues = [msa[n][col] if fid == family and col is not None and embedding[col][1]
                            else "." for col in columns]
                writer.writerow([fid, tree.ptn_of[n], tree.ptn_of[branch], tree.subfamily_of[n],
                                 leaf.organism, leaf.accession, len(seq), pairs[0][0]+1,
                                 pairs[-1][0]+1, len(pairs),
                                 sum(ref[a] == seq[b] for a, b in pairs), *residues])


if __name__ == "__main__":
    main()
