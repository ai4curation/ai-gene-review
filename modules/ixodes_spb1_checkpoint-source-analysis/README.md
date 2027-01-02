# Identifying the tick Spb1 and Nog2 candidates

From the repository root, run the command below with the PANTHER 19 release database installed.

```sh
uv run python modules/ixodes_spb1_checkpoint-source-analysis/compare.py
```

The script searches UniProtKB release 2026_04 for all *Ixodes scapularis* products assigned to PTHR10920 or PTHR11089. It includes the two budding-yeast experimental references in the same request. For each tick product it compares the current sequence to every archived tick leaf in its family by global alignment (BLOSUM62, gap opening −10, extension −0.5). It reports the unique highest-scoring leaf and an independent alignment to the archived yeast reference. The common ancestor and event describe those two **archived** leaves. Identities and paired residues count aligned columns with residues on both sides.

LOC8024205 shares 815 identical residues across 817 pairs with archived B7P3V3. Its comparison to yeast Spb1 joins at speciation node PTN000100395. The mitochondrial Mrm2 and tRNA-modifying Trm7 candidates join yeast Spb1 across a duplication. LOC8036763 shares 628 identities across 659 pairs with archived B7Q6V4. Its comparison to yeast Nog2 joins at speciation node PTN000119783. The other tick GTPase, LOC8031049, joins yeast Nog2 across a duplication. These results distinguish the candidate proteins. The comparison does not measure the tick rRNA modification or the GTPase response.
