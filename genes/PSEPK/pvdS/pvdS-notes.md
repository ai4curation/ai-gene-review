# PvdS/PfrI evidence review and unresolved promoter scope

## 2026-12-13: scope and identity

The existing Q88F55/PP_4244 review and downloaded UniProt/GOA sources were reused. The KT2440 literature uses PfrI for its pyoverdine-associated ECF sigma factor; retain pvdS as the existing gene symbol and add pfrI as an alias. The identity crosswalk is distinct from the experiment: Becker 2018 calls the amplified KT2440 gene pfrI, without reporting a UniProt accession. [Amador et al. 2010, PMID:20553554](https://enviromicro-journals.onlinelibrary.wiley.com/doi/full/10.1111/j.1462-2920.2010.02254.x), Results, fifth transcription-factor group, explicitly states "PfrI (an extracytoplasmic sigma factor similar to PvdS, PP4244)". The experiment uses KT2442, a KT2440 derivative; use this primary passage for nomenclature, not as a KT2440 PfrI perturbation assay. This mapping is not a fresh sequence comparison of the Becker study construct. The retained cache is abstract-only; the publisher full text was inspected independently.

## Primary evidence

[PMID:29511247, Becker et al. 2018](https://doi.org/10.1038/s41598-018-22306-9), Results/Figure 2 and Methods, describes strain KP1 carrying an additional constitutively expressed chromosomal pfrI copy at attTn7. Pyoverdine output persists across the tested iron conditions. This is a gain-of-function experiment supporting positive regulation of siderophore biosynthesis. The nonproducer 3E2 is a pp4220 synthetase mutant, not a pfrI deletion. No named direct PfrI target promoter is established here; no target sidecar or direct uptake/export edge is created.

The 2016 Rsm-family paper's strain table (PMID:27422830; PMC5007770) calls a strain a pvdS mutant and cites Matilla 2007 (PMID:17564617). The latter abstract foregrounds ppsD and fpvA mutants. The source paper was not fully accessible in the consultation, so this remains an unresolved nomenclature/strain lead, not verified PP_4244 knockout evidence or a confirmed citation error. The Becker experiment supplies independent support without relying on this chain.

Figure 2a also describes the iron-dependent Fur repression of pfrI that links iron starvation to pyoverdine production in wild-type KT2440. The experimental row uses the separate gain-of-function result. [Becker et al., Fig. 2](https://doi.org/10.1038/s41598-018-22306-9)

## Annotation decisions

All six original GOA payloads are preserved. The IPR013249 domain supports keeping DNA binding as non-core. Region 4 contacts promoter DNA as part of the RNA polymerase holoenzyme. QuickGO places sigma factor activity under DNA-binding transcription factor activity, with no is_a or part_of path from sigma factor activity to DNA binding. Autonomous sequence-specific binding and individual direct targets in KT2440 remain unverified. The TF row's own sigma signatures support GO:0016987: live QuickGO confirms that sigma factor activity is an is_a child of GO:0003700. Sigma factors are not excluded from the parent TF term. The generic regulation row refines to the already-present regulation-of-initiation term using its own sigma-specific evidence. The authored siderophore-regulation proposal now cites IMP/PMID:29511247 instead of the former curator_inference entry.

NCBIfam TIGR02937 and the retained region-2/region-4 features support generic sigma mechanism. ARBA-only text and protein-name labels are not used as evidence. Direct targets, endogenous promoter recognition and direct ligand sensing remain unassigned.

## Source provenance and availability

The provider stalled before producing a report. The historical manual synthesis now has the filename pvdS-deep-research-manual.md. Its contents are preserved verbatim. Its reference_review now records this limitation and the newer primary evidence; its quotations are not used as independent biological support. No provider refresh was attempted. FEBA retrieval failed because data sources were unavailable; this is not a negative phenotype result.

The new PMID:29511247 cache was fetched through the standard publication helper. Scope and actions were checked by the annotation-reviewer consultant. No existing publication, UniProt, GOA or research artifact was manually edited.
