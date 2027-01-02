# Tick Dis3 and Rrp6 assignments

From the repository root, with the PANTHER 19 release SQLite cache available, run

```sh
uv run python modules/ixodes_58s_trimming-source-analysis/compare.py > modules/ixodes_58s_trimming-source-analysis/comparisons.tsv
```

The query retrieves every indexed *Ixodes scapularis* record in PTHR23355 and PTHR12124 from UniProtKB 2026_04. Each current sequence is aligned globally to every archived IXOSC sequence in its family using BLOSUM62 with gap opening −10 and extension −0.5. The table gives the unique highest-scoring archived leaf and counts identities among paired residues. Gaps are excluded from the paired count. The reference accession is located separately in the same tree, and each row reports the most recent common ancestor of that reference and the matched tick leaf.

Dis3 matches B7QBQ1 at 892 of 900 paired residues. The common ancestors with yeast Rrp44 and mouse Dis3 are speciation nodes. Both LOC8028552 records instead match B7PE49 and meet the reference proteins across a duplication. Rrp6 matches B7PZE0 at 487 of 518 paired residues. That archived sequence covers only part of the current 852-residue protein. It shares speciation ancestors with yeast Rrp6 and mouse Exosc10. These placements support transferring the enzyme identities. The native tick RNA ends remain unmapped.
