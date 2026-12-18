# Human ADI1

## Catalytic reaction and pathway

Hirano et al. showed that expressing human MTCBP-1 restored growth of yeast lacking YMR009w under conditions requiring recovery of methionine from methylthioadenosine. Deshpande et al. then assayed metal-defined human ADI1. The Fe(II) form catalyzed the on-pathway reaction, whereas the nickel form catalyzed a shunt. The latter experiment establishes the chemistry of purified human protein. It leaves endogenous nickel occupancy and the physiological importance of the human shunt open. [PMID:15938715] [PMID:28062648]

The reaction returns the methylthio group of methylthioadenosine to the methionine pool. This supports GO:0071267, L-methionine salvage. The PAINT gain of GO:0033353 describes a different process involving homocysteine. Both human and budding yeast seed that gain, but the human complementation assay in yeast provides one shared observation. The existing methionine salvage module already includes Q9BV57 as the Fe-dependent enzyme. Its production models cover yeast and fission yeast. There is no Q9BV57 activity in the repository GO-CAM index. [PMID:15938715] [Reactome:R-HSA-1237119]

## Compartments and MMP14

Reactome assigns the human salvage event to cytosol. HPA locates ADI1 mainly in the nucleoplasm with additional Golgi staining. Shuttling and colocalization with U1-70K support a secondary nuclear pool. MTCBP-1 also associates with the cytoplasmic tail of MMP14 at the plasma membrane, including invadopodia. These specific observations distinguish the compartments used for partner binding from the curated location of the metabolic step. [PMID:14718544] [PMID:17212658] [PMID:30487181] [Reactome:R-HSA-1237119]

## Coverage and provenance

The release 19.0 family and Swiss-Prot records identify one reviewed human member, Q9BV57 in PTHR23418:SF0. The 27 QuickGO records include two IPI rows for GO:0005515, PMID:14718544, with UniProtKB:P50281. IntAct assigned one on 2026-07-25 and UniProt assigned the other on 2006-02-06. Both are retained and carry a separate decision. The contact is supported, while bare protein binding does not specify its function. The separate APPL1 interaction has a different partner and reference. [PMID:14718544] [PMID:32296183]

Manual research covered the primary studies above, the localization observation in PMID:11602742, UniRule UR000336851, HPA ENSG00000182551, the Reactome event compartment and all three PAINT assertions. The accompanying source extracts preserve the database fields used in the review. The automated deep-research provider was unavailable.

LCV reports one duplicate key for the two independently assigned MMP14 entries. Its row key excludes the assigning resource and date. The matching checklist entry covers both decisions, and comparison against the raw annotation multiset verifies 27 of 27 rows including WITH/FROM.

Uekita et al. found that enforced MTCBP-1 expression inhibited MMP14-dependent migration and invasion in tumor cells. Qiang et al. traced a mechanism at invadopodia and measured degradation of matrix and invasive behavior. These studies support a conditional MMP14 regulatory role. Both independently assigned MMP14 rows refine protein binding to GO:0002020. QuickGO lists the same term for TIMP2 binding the metalloproteinase P08254 (PMID:9573338); the TIMP2–MMP14 rows themselves use generic binding. ADI1’s assignment rests on its own directly measured tail contact. How broadly endogenous ADI1 restrains migration outside this context remains open. [PMID:14718544] [PMID:30487181]

The GO record for obsolete GO:0019509 designates GO:0033353 as its replacement. In release 19.0, the disputed seed annotations and the fission yeast O94286 recipient are all in SF0. Fly, tick, budding yeast and human reviews propose the live salvage term GO:0071267; the fission yeast review instead retains GO:0033353. Its two rows and core function warrant reassessment by the pombe curators before deciding on a root-wide PAINT change.

Rice OsARD1-GFP localized to both cytoplasm and nucleus in tobacco cells (Figure 2E–H, PMID:31552078). The human shuttling study and the yeast Adi1-GFP result also support the eukaryotic nucleus gain. Huh et al. scored YMR009W as cytoplasmic and nuclear (PMID:14562095). SGD cites this same observation. The differing assays do not establish identical nuclear functions.
