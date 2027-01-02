# PotF-III ligand recognition and genomic context

In global alignments PotF-III shares 189 of 376 columns with identical residues with E. coli PotF, 116 of 388 with E. coli PotD and 102 of 400 with V. cholerae NspS. Four of the six E. coli PotF putrescine-recognition residues are identical in PotF-III. Asp247 aligns to Gly246, and Asp278 aligns to Glu277. Both tryptophans implicated in E. coli PotF binding align to tryptophan in KT2440. At the position equivalent to Asp247, glycine lacks a carboxylate. These differences limit transfer of ligand specificity and affinity. [E. coli structural and mutational study](https://pubmed.ncbi.nlm.nih.gov/9651355/)

Run `python compare_receptors.py` with Biopython 1.85. The script aligns the tracked Q88G80 sequence to each version-checked UniProt precursor using global BLOSUM62 alignment with gap opening and extension scores of −10 and −0.5. Alignment lengths include gaps. Site numbers refer to the full precursors.

```text
P31133: 189/376 identical
  W37 -> W37
  S85 -> S85
  E185 -> E185
  W244 -> W243
  D247 -> G246
  D278 -> E277
P0AFK9: 116/388 identical
Q9KU25: 102/400 identical
```

The immediate neighbors of PP_3845 encode a putative D-aminopeptidase (PP_3844) and an amidase (PP_3846). The three loci lie on the reverse strand. These neighboring genes leave the receptor’s partner unidentified. [KT2440 locus records](https://rest.kegg.jp/get/ppu:PP_3844+ppu:PP_3845+ppu:PP_3846)

The KT2440 iJN1463 putrescine uptake rule includes PotF-I (PP_0873), PotF-II (PP_3147) and PotF-IV (PP_5341) among its alternatives. It omits PotF-III (PP_3845). The iJN1463 reaction pairs each of PP_0873, PP_3147 and PP_5341 with the distal PP_5177–PP_5179 transporter components. Other alternatives in the same rule place receptors next to these components. Both arrangements are compatible with uptake in this model. PP_3845’s omission leaves its physiological role open. [BiGG iJN1463 PTRCabcpp reaction](https://biggdata.ucsd.edu/api/v2/models/iJN1463/reactions/PTRCabcpp)

```text
(PP_0411 and PP_0413 and PP_0414 and PP_0412) or (PP_5180 and PP_5179 and PP_5178 and PP_5177) or (PP_5181 and PP_5179 and PP_5178 and PP_5177) or (PP_3147 and PP_5179 and PP_5178 and PP_5177) or (PP_5341 and PP_5179 and PP_5178 and PP_5177) or (PP_0873 and PP_5179 and PP_5178 and PP_5177)
```

The deposited ribosome-profiling matrix records 771, 1134 and 368 footprints for PP_3845 across the three glucose-grown KT2440 cultures. RS-counts.csv reproduces the header and the complete locus row. The measurement establishes expression in the native strain. [Profiling study](https://pubmed.ncbi.nlm.nih.gov/40413180/) · [Deposited matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv)
