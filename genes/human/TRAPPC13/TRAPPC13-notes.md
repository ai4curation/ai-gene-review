# TRAPPC13 notes

Review started from `just fetch-gene human TRAPPC13`. The proteostasis network places TRAPPC13 under `Autophagy-Lysosome Pathway > Autophagophore initiation and elongation > Autophagy component recruitment to autophagophore > TRAPP complex component`.

Falcon deep research was requested with `just deep-research-falcon human TRAPPC13`, but the provider timed out after 600 seconds and no `TRAPPC13-deep-research-falcon.md` file was produced. I am completing the review using the cached primary literature, UniProt record, GOA seed, and Reactome context described below.

TRAPPC13/C5orf44 is a Trs65-related TRAPP subunit. UniProt describes it as "Part of the multisubunit TRAPP (transport protein particle) complex" and lists ComplexPortal TRAPPII entries [file:human/TRAPPC13/TRAPPC13-uniprot.txt]. The TRAPP review maps yeast Trs65 to human TrappC13/C5orf44 and says the mammalian genetic-interaction model includes TRAPP II with core TRAPP plus TrappC9-10 and TRAPP III with core TRAPP plus TrappC8, 11-13 [PMID:27066478 "TRAPP Complexes in Secretion and Autophagy."]. The original review accepted both complexes. The source check below revises the human TRAPPII call.

TRAPPC13 should be modeled as contributing to complex-level RAB GEF/trafficking rather than independently enabling a catalytic molecular function. Reactome states that RAB1 nucleotide exchange is stimulated by "the GEF activity of the multisubunit TRAPPC complexes II and III" [Reactome:R-HSA-8877475 "TRAPPC complexes exchange GTP for GDP on RAB1"]. The TRAPP review says TRAPP acts as a Ypt/Rab GEF and specifically notes that mammalian Golgi TRAPP II acts in vitro as a Rab1, but not Rab11, GEF [PMID:27066478]. Accept ER-to-Golgi vesicle-mediated transport as the supported process for the PN TRAPP component context.

The PN autophagy context should not be converted into a TRAPPC13-specific autophagy process annotation without direct evidence. Reactome links TRAPPCIII/RAB1 to pre-autophagosomal structure biology, but the review cautions that the mammalian TRAPP III-autophagy connection was not clear in 2016 [PMID:27066478 "the connection of the mammalian TRAPP III complex to autophagy is currently not clear"]. For this draft, represent the PN context through TRAPPIII/TRAPP complex membership and RAB1/TRAPP trafficking rather than adding a direct autophagy row.

The vesicle coat assembly and obsolete vesicle tethering rows are over-specific. Reactome supports COPII-associated ER-to-ERGIC traffic and TRAPP complex RAB1 exchange, but TRAPPC13 is not shown to assemble vesicle coats. The TRAPP review says "evidence that any TRAPP complex acts as a membrane tether is currently inconclusive" [PMID:27066478]. Modify both rows to ER-to-Golgi vesicle-mediated transport.

Generic protein binding rows from TRAPP and proteome-scale interactome sources are not informative molecular-function annotations. The PMID:21453443/UniProt interactions with TRAPPC2L, TRAPPC3, and TRAPPC8 support TRAPP complex context, while PMID:33961781 is a proteome-scale AP-MS interaction map. Mark these rows as over-annotated rather than treating generic binding as a core function.

Initial annotation stance (superseded below):
- Core: TRAPPII/TRAPPIII complex context, contributes-to TRAPP complex RAB1 GEF activity, ER-to-Golgi vesicle-mediated transport, cytoplasm and cytosol.
- Modify: vesicle coat assembly and obsolete vesicle tethering to ER-to-Golgi vesicle-mediated transport.
- Mark over-annotated: generic protein binding rows.
- No new direct autophagy annotation unless Falcon or later primary literature provides TRAPPC13-specific support.

## Description cleanup note

The YAML `description` field was revised to keep it as a standalone biological summary. Project-specific curation framing moved here instead.

- Moved out of the YAML description: the prior wording described TRAPPC13's TRAPP/RAB1 trafficking and ER-to-Golgi role as PN-relevant and contrasted it with independent GEF activity, COPII coat assembly, generic protein binding, or direct TRAPPC13-specific autophagy annotation.


## Human complex membership, December 2026

In human cells, TRAPPC8 and TRAPPC11 immunoprecipitations recovered the TRAPPIII subunit group including TRAPPC13. The TRAPPC10 immunoprecipitation recovered the TRAPPII group. The pull-downs appear in Figure 7A–B and 7D. Panel C shows genetic interactions, and panel E shows size-exclusion chromatography. Fly affinity purification independently grouped TRAPPC13 with TRAPPC8, TRAPPC11 and TRAPPC12 (Figure 2A–B), and fly cryo-EM locates TRAPPC12 and TRAPPC13 at the arm junction. [Bassik et al., Fig. 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC3652613/#F7) · [Riedel et al., Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5800803/) · [Galindo et al., Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8204870/)

Choi et al. distinguished yeast Trs65 in TRAPPII from the mammalian association with the Trs85-related subunit. Cuenca et al. recovered human C7orf43/TRAPPC14 with TRAPPC10. The similarly named C5orf44/TRAPPC13 is a different protein. Both human TRAPPII entries list A5PLN9 as a participant and describe their evidence as “inferred by curator” (ECO:0005547). We retain human TRAPPIII, leave the additional TRAPPII assignment undecided, and attribute the RAB1 exchange activity to the assembled complex. [Choi et al.](https://pubmed.ncbi.nlm.nih.gov/21453443/) · [Cuenca et al., Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC6802515/) · [CPX-4749](https://www.ebi.ac.uk/complexportal/complex/CPX-4749) · [CPX-6902](https://www.ebi.ac.uk/complexportal/complex/CPX-6902)

The Reactome event record identifies its catalyst activity (database ID 8877457) as “guanyl-nucleotide exchange factor activity of TRAPPCs [cytosol]”. This is the compartment of the modeled catalyst. Cytosol is retained as a peripheral location. The four IntAct protein-binding rows record individual partners and supply no further molecular-function specificity. [Reactome event record](https://reactome.org/ContentService/data/query/R-HSA-8877475)

Ramírez-Peinado et al. reported a TRAPPC13-dependent change in autophagic flux during Golgi stress in human cells. That phenotype leaves open which trafficking step depends on the subunit. [Ramírez-Peinado et al.](https://doi.org/10.1242/jcs.199521)
