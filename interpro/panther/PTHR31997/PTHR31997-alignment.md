# PTHR31997 paralog and seed comparisons

The reference is human FAM149B1 (Q96BN6, AN21, SF0). Counts use the PANTHER 19.0 family alignment. The denominator includes columns containing a residue in both rows. These counts describe the alignment and do not measure protein length or functional equivalence.

| Compared accession | Alignment row | Subfamily | Common ancestor with Q96BN6 | Identical | Both occupied |
| --- | --- | --- | --- | ---: | ---: |
| A5PLN7 | AN60 | PTHR31997:SF2 | PTN000781684 | 137 | 564 |
| A0A2I3SIN7 | AN17 | PTHR31997:SF3 | PTN002842397 | 452 | 507 |
| G3QIC7 | AN18 | PTHR31997:SF3 | PTN002842397 | 377 | 427 |
| A0A3B3IHF2 | AN47 | PTHR31997:SF0 | PTN002842395 | 214 | 566 |
| A1L253 | AN48 | PTHR31997:SF0 | PTN002842395 | 228 | 562 |
| W5MPK0 | AN49 | PTHR31997:SF0 | PTN002842395 | 235 | 557 |

Reproduce from the repository root after fetching the PANTHER 19.0 release.

```python
from ai_gene_review.etl.panther_release import PantherRelease, pairwise_alignment_stats

release = PantherRelease()
family = "PTHR31997"
tree = release.tree(family)
rows = release.alignment(family)
seed = tree.an_of["PTN002528684"]
for accession in ("A5PLN7", "A0A2I3SIN7", "G3QIC7", "A0A3B3IHF2", "A1L253", "W5MPK0"):
    node = next(n for f, n in release.locate_accession(accession) if f == family)
    stats = pairwise_alignment_stats(rows[seed], rows[node])
    ancestor = tree.ptn_of[tree.mrca(seed, node)]
    print(accession, node, tree.subfamily_of[node], ancestor, stats.identical, stats.aligned)
```
