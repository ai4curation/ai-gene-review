# SMAD2 manual primary-source review — 2026-10-25

Applied review and annotation-reviewer workflow to all 284 seeded rows. Provider authentication/quota failures had already been established, so this is manual primary-source research; no provider-named report was fabricated. Every seeded field outside review is preserved. The protein-binding policy removes bare GO:0005515 rows without denying any reported interaction. Other decisions are made by biological claim, consistently across evidence types.

## DNA binding and signaling
PMID:31582430 full text is decisive: human recombinant full-length SMAD2 and its MH1 domain bind SBE/5GC DNA. The E3 insert changes the conformational equilibrium and affinity; it does not make full-length SMAD2 categorically unable to bind DNA. Historical claims based on aggregated GST preparations or the stronger short Δexon3 isoform are not generalized into removals. The mouse mesendoderm assays in that study remain distinguished from its direct human-protein biochemical assays. Existing isoforms Q15796-1/2 are preserved. PMID:9389648, PMID:9702198 and PMID:15350224 support FAST1/FOXH1 complexes, activin response and R-SMAD/co-SMAD heteromers. SMAD2 is a receptor substrate and transcriptional signal transducer, not a receptor kinase.

## Localization
Human Protein Atlas page inspected 2026-10-25: https://www.proteinatlas.org/ENSG00000175387-SMAD2/subcellular. It states: "Mainly localized to the nucleoplasm and nucleoli." Cytosol is additionally supported. Thus the experimental nucleolus annotation is retained as non-core, without assigning ribosome biogenesis. Cytosolic and nuclear cycling are independently supported by primary receptor and nuclear-export studies.

## Noncanonical and developmental contexts
PMID:19366699 full text establishes BMP9-induced SMAD2 responses in human pulmonary artery endothelial cells, including Smad2-dependent IL8 and E-selectin transcription. This contextual activity is retained despite SMAD2's usual activin/TGF-beta branch assignment. Primary miRNA processing is treated separately from core transcription and does not imply RNase activity. Tau binding (PMID:24964035), cholesterol-modulated signaling (PMID:17878231), trophoblast invasion (PMID:34432647), and anti-osteogenic BMP3b/GDF10 signaling (PMID:22155034) remain peripheral.

Mouse donor annotation records were queried only to trace original experiments, never quoted as evidence. PMID:23531444 independently supports semilunar valve/cushion morphogenesis through Adamts5;Smad2 genetics. PMID:15084457/PMID:12842913 support graded Nodal-dependent mesoderm/fate specification. PMID:14691138 supports SMAD2/4-LEF1 palate signaling. PMID:33548622 and the unmodified Q62432 UniProt record support the context-dependent odontoblast role. By contrast, PMID:14656760 principally maps renal expression and speculates about functions; the exact ureteric-bud developmental transfer is marked over-annotated. The left/right annotation from PMID:17239842 remains unresolved because its cached abstract does not expose the SMAD2-specific manipulation. No experimental annotation was removed because a title foregrounded another gene.

## Evidence limits
Primary texts were cached through the repository pipeline. Where only abstracts could be retrieved, conclusions are restricted to their explicit content and independently curated evidence. Unresolved cases are identified in row reasons. Broad activities are refined, with specific binding terms retained. No new annotations were added solely to fill pathway inventory gaps.

## Final source checks
PMID:18548003 was refreshed through the publication pipeline to full text. Figure 4 and its adjacent results explicitly report TGF-beta-induced binding of tagged SMAD2 to pri-miR-21 in COS7 RNA-ChIP assays; the annotation is not inferred solely from SMAD1/3. The processing pathway is distinguished from SMAD4-dependent transcription. PMID:23649632 explicitly establishes SMAD2-dependent maintenance of the undifferentiated human embryonic and mouse epiblast stem-cell state via Nanog activation and repression of autocrine BMP signaling; the negative differentiation annotation is therefore retained in this specific context.


### PR5541 follow-up, 2026-10-25

Resolve PR5541 review: replace unsupported TOO_GENERAL mesenchyme-development rationale with evidence-specific KEEP_AS_NON_CORE grounded in mouse prevalvular mesenchyme experiments; verify the GO definition and distinguish orthology from direct human evidence. Trim dangling figure-callout text from DNA-binding quotes.

## Mechanobiology pass, 2026-12-13

SMAD2 fits the mechanobiology project as a downstream TGF-beta/activin/nodal R-SMAD, not as a primary detector of matrix stiffness, stretch, shear, compression or membrane tension. The existing EMT rows stay `KEEP_AS_NON_CORE` on mouse palate evidence from PMID:14691138 because they capture a context-dependent transcriptional output of TGF-beta signaling. They do not support adding `detection of mechanical stimulus` or any direct mechanosensory process to SMAD2 itself.

## Fluid shear and SMAD2 specificity, 2026-12-31

Shepherd et al. observed flow-dependent linker phosphorylation and nuclear localization of SMAD2 in human aortic endothelial cells. Their transcriptional comparison used the PI3 kinase inhibitor PI-103. It therefore establishes sensitivity to that perturbation without isolating SMAD2's contribution to the expression response. [PMID:21490324](https://pubmed.ncbi.nlm.nih.gov/21490324/)

Mehta et al. measured SMAD2 phosphorylation in endothelial cells isolated from Shc-control and Shc-knockout mice. In bovine aortic endothelial cells they compared SMAD2 nuclear translocation after scrambled or Shc siRNA. Reduced nuclear accumulation identifies SMAD2 as a downstream readout of Shc-dependent flow signaling. Deng et al. report flow-dependent nuclear localization of Smad2/3 and loss of carotid inward remodeling upon endothelial Alk5 deletion in rodents. In human umbilical vein endothelial cells, their Figure 1 shows that depleting SMAD2/3 together blocked the low-shear response of fibronectin and integrin α5 transcripts. Their linker-mutant experiment used SMAD3 (EPSM) and measured nuclear retention under high shear. These interventions distinguish a requirement for the combined pathway from a requirement for SMAD2 alone. [PMID:34244146](https://pubmed.ncbi.nlm.nih.gov/34244146/) · [PMID:34504019](https://pubmed.ncbi.nlm.nih.gov/34504019/)

Fuh et al. compared SMAD2 and SMAD3 knockdown in MDA-MB-231 human breast cancer cells. Flow increased SNAI2 expression 2.2-fold with control siRNA and 2.8-fold with SMAD2 siRNA. The 1.4-fold change under SMAD3 siRNA was statistically insignificant. This result distinguishes the paralogs for one transcriptional endpoint in breast cancer cells. The endothelial studies above leave the SMAD2-specific transcriptional contribution under shear open. GO:0071498 (cellular response to fluid shear stress) is consequently withheld on this evidence. [PMID:34641959](https://pubmed.ncbi.nlm.nih.gov/34641959/)

The frozen GOA file contains two assignments for the same SMAD2–TRIM33 interaction and two transfers of the mouse positive transcription annotation. The review represents each assigning database's record. The separate IntAct SMAD2–SMAD4 interaction identifies the co-SMAD partner. The eight cytoplasm assignments are covered by the accepted cytosol annotation, including the cytosolic WWTR1–SMAD complex in human embryonic stem cells. [PMID:19135894](https://pubmed.ncbi.nlm.nih.gov/19135894/) · [PMID:23649632](https://pubmed.ncbi.nlm.nih.gov/23649632/) · [Reactome R-HSA-2031355](https://reactome.org/content/detail/R-HSA-2031355)
