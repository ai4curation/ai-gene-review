# TFEC manual review notes

Seed family: PTHR45776. TFEC is the sparsest human MiT/TFE paralog in GOA, with most experimental evidence from its cloning and reporter characterization.

## Core biology

- Yasumoto and Shibahara cloned a human TFEC isoform, TFECL, from THP-1 cells. Their abstract describes TFEC as a bHLH/LZ protein related to MITF and TFE3, and reports transient coexpression assays in which TFECL activated or inhibited reporters carrying tyrosinase or heme oxygenase-1 promoter E-box motifs depending on cell type [PMID:9256061 "Molecular cloning of cDNA encoding a human TFEC isoform, a newly identified transcriptional regulator"].
- Chung et al. independently recovered human TFEC from an element-F yeast one-hybrid screen and reported by EMSA and cotransfection that TFEC-l and TFEC-s bind the element-F E-box and activate the corresponding reporter with different potencies; the cached abstract does not establish a named TFEC-TFE3 or TFEC-MITF heterodimer [PMID:11467950 "TFEC can function as a transcriptional activator of the nonmuscle myosin II heavy chain-A gene in transfected cells"].
- TFEC therefore keeps both activator and repressor Pol-II transcription factor rows as genuine MiT/TFE activities, but the evidence base is narrow and abstract-only in the local cache.
- No direct lysosome/autophagy program is currently asserted for human TFEC in GOA. The PAINT root calls for sequence-specific Pol-II DNA binding and transcription regulation are consistent with the shared MiT/TFE bHLH-LZ domain.

## Row-level policy notes

- TFEC `GO:0005515 protein binding` rows from the human interactome map are removed as bare, uninformative binary interactions.
- The `GO:0001228` TAS row from PMID:9256061 is kept because the paper reports reporter activation by the cloned human TFEC isoform, and the `GO:0000122` row is kept as a secondary activity because the same abstract reports inhibition in other cell types.
- PAINT's root placement of TFEC with MITF, TFE3, and TFEB supports the inherited MiT/TFE RNA-polymerase-II transcription-factor activity, but that propagation argument belongs in notes rather than the top-level biological description.
