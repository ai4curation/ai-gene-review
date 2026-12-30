"""Compare the bovine 8OTZ chain W segment with its human PANTHER 19.0 homolog."""
from Bio.Align import PairwiseAligner
from ai_gene_review.etl.panther_release import PantherRelease

family = "PTHR31144"
release = PantherRelease()
tree = release.tree(family)
sequences = release.sequences(family)
human, bovine = (tree.find_leaf("UniProtKB:" + acc) for acc in ("A7E2U8", "Q2T9M0"))
ancestor = tree.mrca(human, bovine)
print("human", "bovine", "common_node", "event", "taxon", sep="\t")
print("A7E2U8", "Q2T9M0", tree.ptn_of[ancestor], tree.nodes[ancestor].event,
      tree.nodes[ancestor].taxon, sep="\t")
aligner = PairwiseAligner(mode="global", match_score=2, mismatch_score=-1,
                         open_gap_score=-10, extend_gap_score=-0.5)
cow, person = (sequences[tree.nodes[node].long_id] for node in (bovine, human))
cow_idx, person_idx = aligner.align(cow, person)[0].indices
print("bovine_interval", "bovine_residues", "paired", "identical", sep="\t")
for first, last in ((1, len(cow)), (63, 186)):
    pairs = [(i, j) for i, j in zip(cow_idx, person_idx) if first <= i + 1 <= last and j >= 0]
    print(f"{first}-{last}", last - first + 1, len(pairs),
          sum(cow[i] == person[j] for i, j in pairs), sep="\t")
