# PotF-IV binding site and uptake evidence

KT2440 PotF-IV shares 207 of 372 global alignment columns with identical residues with E. coli PotF, 124 of 383 with E. coli PotD and 98 of 389 with V. cholerae NspS. Four of the six E. coli PotF putrescine-recognition positions are identical in PotF-IV. Trp244 aligns to Tyr241 and Asp247 aligns to Ser244. The first substitution preserves an aromatic side chain. The second replaces a carboxylate with a hydroxyl group. These differences limit transfer of ligand specificity or affinity. [PotF structural and mutational study](https://pubmed.ncbi.nlm.nih.gov/9651355/)

Run `python compare_receptors.py` with Biopython 1.85. The script aligns the tracked Q88C42 precursor with each version-checked UniProt precursor using BLOSUM62, a gap-opening score of −10 and a gap-extension score of −0.5. Denominators include gaps. The script checks the six published reference residues before reporting target positions.

```text
P31133: 207/372 identical
  W37 -> W35
  S85 -> S83
  E185 -> E183
  W244 -> Y241
  D247 -> S244
  D278 -> D275
P0AFK9: 124/383 identical
Q9KU25: 98/389 identical
```

The KT2440 iJN1463 putrescine uptake reaction lists PP_5341 as an alternative substrate receptor paired with permeases PP_5177 and PP_5178 and ATPase PP_5179. Several receptors share the same distal membrane components in the gene rule. It predicts a possible partnership. The experiment on E. coli PotF establishes a role in uptake for the comparator, while an interaction or uptake assay for KT2440 PotF-IV remains to be identified. [BiGG reaction](https://biggdata.ucsd.edu/api/v2/models/iJN1463/reactions/PTRCabcpp) · [KT2440 component records](https://rest.kegg.jp/get/ppu:PP_5177+ppu:PP_5178+ppu:PP_5179) · [E. coli transport experiment](https://pubmed.ncbi.nlm.nih.gov/8416922/)

```text
(PP_0411 and PP_0413 and PP_0414 and PP_0412) or (PP_5180 and PP_5179 and PP_5178 and PP_5177) or (PP_5181 and PP_5179 and PP_5178 and PP_5177) or (PP_3147 and PP_5179 and PP_5178 and PP_5177) or (PP_5341 and PP_5179 and PP_5178 and PP_5177) or (PP_0873 and PP_5179 and PP_5178 and PP_5177)
```

PP_5340, annotated as an acetylpolyamine aminohydrolase, and PP_5341 share one base at the boundary of their forward-strand coding sequences. PP_5342 is on the opposite strand. Gene order is consistent with a polyamine-related role but cannot establish cotranscription, a preferred ligand or the identity of a membrane partner. [KEGG locus records](https://rest.kegg.jp/get/ppu:PP_5340+ppu:PP_5341+ppu:PP_5342)

The accompanying RS-counts.csv contains the header and full PP_5341 row from the published KT2440 ribosome-profiling matrix. Counts of 856, 945 and 462 in the three glucose-grown cultures support translation of this locus. [KT2440 study](https://pubmed.ncbi.nlm.nih.gov/40413180/) · [Deposited counts](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv)
