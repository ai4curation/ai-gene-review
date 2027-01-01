# PotF-I sequence and genomic context

PotF-I shares 197 identical residues in 370 global alignment columns with E. coli PotF, 116 in 367 with E. coli PotD and 90 in 395 with V. cholerae NspS. All four named KT2440 PotF paralogs are closer to E. coli PotF by this comparison. The protein names and order in the target genome do not establish one-to-one orthology. Five of the six E. coli PotF putrescine-binding positions identified in PMID:9651355 retain the same amino acid in PotF-I. Trp244 aligns to Phe233. These comparisons support a polyamine-binding pocket. They do not measure ligand preference.

Run `python compare_receptors.py` in a Biopython environment. The program checks UniProt sequence versions and aligns the full precursors with BLOSUM62 and gap opening/extension scores of −10/−0.5. Identity counts use the entire alignment, including gap columns in the denominator. Positions below are one-based precursor coordinates. [Experimental PotF site assignments](https://pubmed.ncbi.nlm.nih.gov/9651355/)

```
KT2440	reference	identical	alignment_columns
Q88PH7	P31133	197	370
Q88PH7	P0AFK9	116	367
Q88PH7	Q9KU25	90	395
Q88I54	P31133	203	370
Q88I54	P0AFK9	121	375
Q88I54	Q9KU25	96	390
Q88G80	P31133	189	376
Q88G80	P0AFK9	116	388
Q88G80	Q9KU25	102	400
Q88C42	P31133	207	372
Q88C42	P0AFK9	124	383
Q88C42	Q9KU25	98	389
PotF/PotF-I contacts: W37/W27, S85/S75, E185/E175, W244/F233, D247/D236, D278/D267
```

The immediate neighbors of PP_0873 are PP_0872 (prfC) and PP_0874. Neither encodes a PotGHI component. PP_0873 occupies complement(1013303..1014382) in the KEGG KT2440 genome. A separately encoded importer remains plausible. [KEGG neighborhood records](https://rest.kegg.jp/get/ppu:PP_0872+ppu:PP_0873+ppu:PP_0874)

BiGG model iJN1463 assigns PP_0873 to the PTRCabcpp putrescine import reaction as one of several alternative binding proteins for the same membrane and ATPase components. The deposited reaction rule is:

```
(PP_0411 and PP_0413 and PP_0414 and PP_0412) or (PP_5180 and PP_5179 and PP_5178 and PP_5177) or (PP_5181 and PP_5179 and PP_5178 and PP_5177) or (PP_3147 and PP_5179 and PP_5178 and PP_5177) or (PP_5341 and PP_5179 and PP_5178 and PP_5177) or (PP_0873 and PP_5179 and PP_5178 and PP_5177)
```

This is a gene–reaction assignment in a metabolic model. No binding-protein/permease pairing experiment is reported in the model record. [BiGG reaction](https://biggdata.ucsd.edu/models/iJN1463/reactions/PTRCabcpp)

The accompanying `RS-counts.csv` retains the published header and PP_0873 row. The three KT2440 footprint counts support translation of PP_RS04615. They do not distinguish binding, uptake or sensing. [KT2440 profiling study](https://pubmed.ncbi.nlm.nih.gov/40413180/) · [Count matrix at the source revision](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv)
