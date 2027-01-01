# Espin and espin-like sequence comparison

PANTHER 19.0, full precursor sequences. The aligned regions cover 709 positions in both human and mouse ESPNL with 82.8% identity. Human ESPN and ESPNL share 363 aligned positions with 54.5% identity. The alignment contains 815 columns. The exact nine-residue sequence shared by the two SF0 proteins is a comparison of primary sequences. Failure to match this string in ESPN does not establish loss of actin binding.

Columns give leaf identity, subfamily, full length, alignment gap count and the one-based inclusive position of the exact match.

HUMAN|HGNC=27937|UniProtKB=Q6ZVH7 | PTHR24153:SF0 | 1005 | 93 | 652-660 VRTLRGNFE

MOUSE|MGI=MGI=2685402|UniProtKB=Q3UYR4 | PTHR24153:SF0 | 1005 | 89 | 650-658 VRTLRGNFE

HUMAN|HGNC=13281|UniProtKB=B1AK53 | PTHR24153:SF14 | 854 | 438 | no exact VRTLRGNFE match

Run from the repository with the PANTHER 19 release cache.

```python
import re
from ai_gene_review.etl.panther_release import PantherRelease
release = PantherRelease()
tree = release.tree('PTHR24153')
seqs = release.sequences(tree.family)
alignment = release.alignment(tree.family)
for node in tree.nodes.values():
    if node.long_id and ('=Q6ZVH7' in node.long_id or '=Q3UYR4' in node.long_id or '=B1AK53' in node.long_id):
        seq = seqs[node.long_id]
        hit = re.search('VRTLRGNFE', seq)
        msa = alignment[node.an]
        print(node.long_id, tree.subfamily_of[node.an], len(seq), msa.count('-'),
              f'{hit.start()+1}-{hit.end()} {hit.group()}' if hit else 'no exact VRTLRGNFE match', sep=' | ')
```
