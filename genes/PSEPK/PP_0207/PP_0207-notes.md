# PP_0207 in KT2440

PP_0207, PP_0208 and PP_0209 are consecutive forward-strand genes encoding a predicted periplasmic receptor, permease and ABC ATPase, respectively. KEGG assigns K15553, K15554 and K15555 to the three components. [KT2440 gene order](https://rest.kegg.jp/get/ppu:PP_0207+ppu:PP_0208+ppu:PP_0209)

The 468-residue precursor has a predicted 1–21 signal peptide and a glutamate at the mature N terminus. The CDD family cd13559 (PBP2_SsuA_like_3) spans receptors with several substrate classes. The separate KT2440 SsuA (PP_0237) has cd13557, and TauA (PP_0233) has cd13560. PP_0207 therefore cannot inherit the substrate range of either named paralog from its fold alone. [CDD family](https://www.ncbi.nlm.nih.gov/Structure/cdd/cd13559)

Liu et al. list PP_0207 among 13 candidate transcripts after the expression screen (Fig. S3) and include its deletion in their growth comparison (Fig. 5A). They use the legacy nitrate name. Neither experiment identifies a ligand. The publication cache contains the abstract. [Liu et al., full text and figure captions](https://doi.org/10.1128/aem.01758-26)

PP_0207 shares CATH FunFam 3.40.190.10:FF:000050 with E. coli Ssua. The KT2440 sequence belongs to PTHR30024:SF45 and the comparator to PTHR30024:SF42. The E. coli comparator belongs to the same CATH FunFam, but its PANTHER subfamily differs. Eichhorn et al. tested separate E. coli SsuABC and TauABC systems. Their experiments support uptake of alkanesulfonates and show that the substrate preferences and subunit compatibilities differ. [Eichhorn et al.](https://pubmed.ncbi.nlm.nih.gov/10781534/)

O’Connell reports PP_0207 at log2 fold change −4.93372 for sulfate versus ethanesulfonate (Table S4) and +2.786715 for ethanesulfonate versus cysteine (Table S6). This is a measurement of receptor abundance. The study does not measure uptake or binding, or assign a change in abundance to PP_0208. [O’Connell, primary proteomics tables, PDF pages 146 and 152](https://backend.orbit.dtu.dk/ws/files/406857921/PhD_Thesis_-_Garret_William_O_Connell.pdf#page=146)

The nitrate name in the original genome submission and the nitrate reaction in iJN1463 are substrate assignments from annotation and modeling. Neither is a native nitrate transport assay. In the Borchert KT2440 insertion-fitness matrix, PP_0207 scores −0.029 and +0.040 in the two nitrate nitrogen-source samples (set27IT016 and set27IT017). The sample table lists no taurine or alkanesulfonate condition. These growth data leave chemical specificity open. [Nitrate reaction in iJN1463](https://biggdata.ucsd.edu/models/iJN1463/reactions/NO3abcpp) · [Borchert et al.](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Fitness matrix and sample table, pinned revision](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

The nitrate scores can be reproduced with `python3 PP_0207-bioinformatics/fitness.py PATH_TO_RAW_DATA` using the linked revision.

The [bacterial alkanesulfonate uptake module](../../../modules/bacterial_alkanesulfonate_uptake_desulfonation.yaml) represents the canonical KT2440 SsuA (PP_0237) and SsuC (PP_0239). PP_0207 and PP_0208 are paralogs in a separate locus.

The native sulfur-source proteomics and the two matching bacterial FunFams favor an alkanesulfonate importer. The substrate spectrum of the KT2440 complex remains unmeasured.
