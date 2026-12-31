# CCDC184

## Human protein and localization

UniProt Q52MB2 assigns the protein to DUF4677 and predicts a coiled coil at residues 39–68. LIFEdb describes localization of expressed GFP fusions. The cytoplasm IDA does not specify a finer compartment. HPA041715 is the only antibody behind both Approved calls. The XML reports cytosol in A-549 and mitochondria in U2OS. The two cell-line calls lack independent corroboration. The LIFEdb links now redirect to general DKFZ pages, and no diffuse fluorescence pattern could be verified for the CCDC184 fusion. Cytoplasm is the most precise retained location. See the [database excerpts](CCDC184-source-observations.md). The human MitoCarta3.0 inventory had no entry under CCDC184, C12orf68 or Q52MB2 when checked on 2026-12-27.

The Q52MB2 entry has no annotated transit peptide, signal peptide or transmembrane segment. CCDC167 (Q9P0B6) is a matched evidence-tier comparator: one Approved antibody, HPA045215, labels cytosol in three lines and actin filaments in U2OS. Neither CCDC167 nor CCDC184 has an HPA GO_REF:0000052 export. The GO reference specifies literature support. The [source records](CCDC184-source-observations.md) include the matched QuickGO query and positive control.

## Interactions and expression

The CCDC184 pairs in IntAct come from human binary interactome screens. The linked records identify the partners and detection assays.

[PMID:25416956] “To ensure reproducibility, only pairs testing positive at least three times out of the four attempts and with confirmed identity were considered interacting pairs, resulting in ~14,000 distinct interacting protein pairs.”

[PMID:32296183] “To increase interactome coverage and generate a reference map of human binary PPIs, we expanded the ORFeome collection to encompass ~90% of the protein-coding genome. We screened this search space a total of nine times with a panel of three Y2H assay versions (Fig. 1a, b).”

The mouse study localized the transcript and found coexpression with adhesion genes. A direct adhesion or migration function remains open.

[PMID:29551912, Figure 1A] “In situ hybridization against Ccdc184 in E14.5 sagittal sections of C57/Bl6 mice shows expression in the ventral part of the basal telencephalon and especially in the preoptic area (POA).”

[PMID:29551912, abstract] “Single-cell mRNA sequencing revealed a positive correlation of Ccdc184 with cell adhesion-associated genes pointing to potential implications of CCDC184 in processes relying on cell-cell adhesion-like migration or morphological differentiation of interneurons that deserves further investigations.”

TRAF5 appears in both screens and TRAF3 in the second. These pairs motivate testing endogenous association. The IntAct records identify the two-hybrid partners and source studies.

[PMID:25416956] `uniprotkb:Q52MB2	uniprotkb:O00463	psi-mi:"MI:1356"(validated two hybrid)	imex:IM-23318|pubmed:25416956	intact:EBI-10559740|imex:IM-23318-36195`

[PMID:32296183] `uniprotkb:O00463	uniprotkb:Q52MB2	psi-mi:"MI:1356"(validated two hybrid)	pubmed:32296183|imex:IM-25472	intact:EBI-24376946|imex:IM-25472-121375`

[PMID:32296183] `uniprotkb:Q13114	uniprotkb:Q52MB2	psi-mi:"MI:1356"(validated two hybrid)	pubmed:32296183|imex:IM-25472	intact:EBI-24369866|imex:IM-25472-120752`
