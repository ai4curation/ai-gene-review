# PotF-II ligand recognition and transport context

In global precursor alignments, KT2440 PotF-II shares 203 of 370 columns with identical residues with E. coli PotF, 121 of 375 with E. coli PotD and 96 of 390 with V. cholerae NspS. Five of the six experimentally implicated E. coli PotF positions have the same residue in PP_3147. The sixth, Trp244, aligns to Tyr236 in KT2440 PotF-II. All three comparators bind polyamines. Sequence similarity provides stronger support for the PotF-like pocket than for any one native substrate or membrane partner.

Run `python compare_receptors.py` with Biopython 1.85. The script uses the tracked Q88I54 precursor and checks the versions of the three UniProt comparator sequences. It aligns each full precursor with BLOSUM62 and gap opening/extension scores of −10/−0.5. The denominator includes gaps. Positions below use one-based precursor numbering. [E. coli PotF structure and binding-site measurements](https://pubmed.ncbi.nlm.nih.gov/9651355/)

```text
P31133: 203/370 identical
  W37 -> W31
  S85 -> S79
  E185 -> E178
  W244 -> Y236
  D247 -> D239
  D278 -> D270
P0AFK9: 121/375 identical
Q9KU25: 96/390 identical
```

The flanking KT2440 loci encode a putative oxidoreductase (PP_3146) and a putative glutamine synthetase (PP_3148). The three CDS are on the reverse strand. This neighborhood alone identifies neither a membrane importer nor a signaling partner. [KEGG locus records](https://rest.kegg.jp/get/ppu:PP_3146+ppu:PP_3147+ppu:PP_3148)

The KT2440 iJN1463 model assigns PP_3147 as one possible binding protein for PP_5179, PP_5178 and PP_5177 in the PTRCabcpp putrescine uptake reaction. PotF-I (PP_0873) and PotF-IV (PP_5341) appear as alternatives in the same rule. The pairings are model assignments. [BiGG iJN1463 reaction](https://biggdata.ucsd.edu/models/iJN1463/reactions/PTRCabcpp)

```text
(PP_0411 and PP_0413 and PP_0414 and PP_0412) or (PP_5180 and PP_5179 and PP_5178 and PP_5177) or (PP_5181 and PP_5179 and PP_5178 and PP_5177) or (PP_3147 and PP_5179 and PP_5178 and PP_5177) or (PP_5341 and PP_5179 and PP_5178 and PP_5177) or (PP_0873 and PP_5179 and PP_5178 and PP_5177)
```

The accompanying RS-counts.csv contains the header and complete PP_3147 row from the deposited KT2440 ribosome-profiling matrix. All three glucose-grown cultures have footprints at PP_RS16410. This supports native translation. Ligand binding and uptake were not measured by this assay. [KT2440 study](https://pubmed.ncbi.nlm.nih.gov/40413180/) · [Deposited matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv)
