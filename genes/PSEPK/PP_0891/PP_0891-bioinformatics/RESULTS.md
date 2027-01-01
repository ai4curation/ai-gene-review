# YceI-family comparisons for PP_0891

The mature PP_0891 sequence shares 43 identities across 153 paired residues with the crystallized Thermus protein P83815. The E. coli YceI sequence is closer to the other KT2440 paralog PP_4981 (104 identities in 170 alignment columns) than to PP_0891 (42 in 212). The UniProtKB reference proteome query `organism_id:160488 AND xref:pfam-PF04264` returned Q88PF9 (PP_0891) and Q88D47 (PP_4981). Both carry PTHR34406:SF1. The HAMAP MF_00780 type 1 assignment is present on E. coli P0A8X2 and PP_4981. PP_0891 instead carries PIRSF029811. These distinctions limit transfer of ligand specificity and localization from E. coli.

`python compare_domains.py` prints the following global BLOSUM62 alignments. The predicted mature chain of Q88PF9 (22–193), annotated mature regions of Q88D47 and P0A8X2, and full-length P83815 were compared with gap opening and extension scores of −10 and −0.5. Paired residues count columns occupied in both proteins.

```
query	reference	identities	paired_residues	alignment_columns
Q88PF9	P0A8X2	42	129	212
Q88PF9	P83815	43	153	197
Q88D47	P0A8X2	104	168	170
Q88D47	P83815	54	161	186
```

`RS-counts.csv` contains the original header and PP_0891 row from the KT2440 ribosome-profiling study (PMID:40413180). PP_RS04700 is the current locus tag. Counts are gene-level ribosome footprints in three biological replicates. They support translation at the locus. They do not identify a bound lipid, cleavage site or compartment. [Published count matrix, pinned revision](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv)
