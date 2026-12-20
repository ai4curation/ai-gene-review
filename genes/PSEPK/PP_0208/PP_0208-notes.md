# PP_0208 in KT2440

PP_0207, PP_0208 and PP_0209 are consecutive forward-strand genes encoding a predicted periplasmic receptor, permease and ABC ATPase, respectively. KEGG assigns K15553, K15554 and K15555 to the three components. [KT2440 gene order](https://rest.kegg.jp/get/ppu:PP_0207+ppu:PP_0208+ppu:PP_0209)

PP_0208 has a type-1 ABC transmembrane domain (residues 63–243) with four predicted helices. The native SsuC (PP_0239, SF38) and TauC (PP_0231, SF25) represent different systems. ARBA00034185 matches bacterial FunFam 1.10.3720.10:FF:000003. UR000414660 assigns the general ABC transporter complex through the type-1 ABC signature. Neither rule resolves which sulfonate enters this permease. [ARBA rule](https://rest.uniprot.org/arba/ARBA00034185) · [UniRule](https://rest.uniprot.org/unirule/UR000414660)

PP_0208 shares CATH FunFam 1.10.3720.10:FF:000003 with E. coli Ssuc. The KT2440 sequence belongs to PTHR30151:SF0 and the comparator to PTHR30151:SF38. The E. coli comparator belongs to the same CATH FunFam, but its PANTHER subfamily differs. Eichhorn et al. tested separate E. coli SsuABC and TauABC systems. Their experiments support uptake of alkanesulfonates and show that the substrate preferences and subunit compatibilities differ. [Eichhorn et al.](https://pubmed.ncbi.nlm.nih.gov/10781534/)

O’Connell reports PP_0207 at log2 fold change −4.93372 for sulfate versus ethanesulfonate (Table S4) and +2.786715 for ethanesulfonate versus cysteine (Table S6). This is a measurement of receptor abundance. The study does not measure uptake or binding, or assign a change in abundance to PP_0208. [O’Connell, primary proteomics tables, PDF pages 146 and 152](https://backend.orbit.dtu.dk/ws/files/406857921/PhD_Thesis_-_Garret_William_O_Connell.pdf#page=146)

The nitrate name in the original genome submission and the nitrate reaction in iJN1463 are substrate assignments from annotation and modeling. Neither is a native nitrate transport assay. In the Borchert KT2440 insertion-fitness matrix, PP_0208 scores +0.012 and −0.083 in the two nitrate nitrogen-source samples (set27IT016 and set27IT017). The sample table lists no taurine or alkanesulfonate condition. These growth data leave chemical specificity open. [Nitrate reaction in iJN1463](https://biggdata.ucsd.edu/models/iJN1463/reactions/NO3abcpp) · [Borchert et al.](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Fitness matrix and sample table, pinned revision](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

The nitrate scores can be reproduced with `python3 PP_0208-bioinformatics/fitness.py PATH_TO_RAW_DATA` using the linked revision.

The [bacterial alkanesulfonate uptake module](../../../modules/bacterial_alkanesulfonate_uptake_desulfonation.yaml) represents the canonical KT2440 SsuA (PP_0237) and SsuC (PP_0239). PP_0207 and PP_0208 are paralogs in a separate locus.

The native sulfur-source proteomics and the two matching bacterial FunFams favor an alkanesulfonate importer. The substrate spectrum of the KT2440 complex remains unmeasured.
