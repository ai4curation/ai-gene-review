# PP_3229

The KT2440 protein has a predicted 1–25 signal peptide and a soluble type-2 periplasmic binding fold. The predicted mature chain starts at Glu26. It lacks a conventional lipidated N-terminal cysteine and has no annotated transmembrane segment. PP_3229 lies directly downstream of PP_3228, another exported SsuA-like receptor. The cognate membrane permease has not been identified. [Locus](https://www.kegg.jp/entry/ppu:PP_3229)

KEGG assigns PP_3229 to K15553, the SsuA sulfonate transport system substrate-binding protein group. [KEGG assignments](https://rest.kegg.jp/link/ko/ppu:PP_3229) · [K15553](https://www.kegg.jp/entry/K15553)

PP_3229 and experimentally studied E. coli SsuA share CATH FunFam 3.40.190.10:FF:000050. PANTHER assigns the KT2440 sequence to PTHR30024:SF42 and E. coli SsuA to SF42. Both sequences also match the TIGR01728 SsuA model. The 1.75 Å E. coli SsuA structure shows the substrate-free binding cleft. [Beale et al., PDB 2X26](https://www.rcsb.org/structure/2X26) The E. coli Ssu and Tau systems differ in the substrates that support growth of transporter mutants, leaving the native ligand spectrum open. [Eichhorn et al.](https://pubmed.ncbi.nlm.nih.gov/10781534/)

O’Connell’s Table S4 lists this receptor at -3.07884 log2 fold change for sulfate versus ethanesulfonate. This abundance difference is consistent with a sulfur starvation response and leaves the ligand unmeasured. The proteomics experiment measured abundance and did not determine the molecular ligand. [O’Connell, Tables S4 and S6](https://backend.orbit.dtu.dk/ws/files/406857921/PhD_Thesis_-_Garret_William_O_Connell.pdf#page=146)

The [bacterial alkanesulfonate uptake module](../../../modules/bacterial_alkanesulfonate_uptake_desulfonation.yaml) models the KT2440 receptor PP_0237 (Q88R96). The model provides a comparison for PP_3229, whose partner remains unassigned.

The IPR010067 mappings ascribe membrane localization and ATPase-coupled transporter activity to a substrate-binding signature. The exported mature protein binds solute in the periplasm. ATP hydrolysis and membrane translocation require other components of an assembled importer. [InterPro2GO](https://current.geneontology.org/ontology/external2go/interpro2go)
