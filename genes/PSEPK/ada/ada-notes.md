# Ada evidence review

## 2026-12-13 — DNA-damage TF batch

Primary source: [PMID:24098441](https://doi.org/10.1371/journal.pone.0076198), Mielecki et al., published 2 October 2013. A missing publication cache was fetched through the project helper; existing UniProt, GOA and Falcon research were preserved. Full text was read for Figure 4, Methods and the interpretation limits.

The experiments used PaW85, described as isogenic to KT2440, and its ada-deficient derivative. KT2440 locus mapping identifies Ada as PP_0706 and AlkA as PP_0705; this does not turn derivative-strain experiments into literal KT2440 assays. The alkA promoter reporter requires Ada for alkylation-induced activation. Promoter perturbation supports cis-regulatory involvement, not measured Ada occupancy. The adjacent alkA-ada transcriptional unit remains proposed. The authors caution that multicopy reporter results need single-copy confirmation.

Deleting the B box abolishes induction. Deleting A-box ATT instead increases/delays the MMS response; ATT-to-GCC substitution retains partial induction. The previous review's finding that deleting either individual box abolishes induction was incorrect. No experimental gcdH edge follows from its predicted motif. alkB was uninduced under tested exposures; do not generalize that into an unconditional absence of regulation. MMS/MNNG are exposures, not demonstrated reversible ligands.

Conserved repair chemistry and residue assignments are UniProt/PIRSR or domain-based inferences. Ada catalyses methyl transfer to its own cysteine, so the existing methylation annotation is valid. The N-terminal methylphosphotriester-repair domain must not be treated as redundant with the C-terminal base-lesion methyltransferase. Zinc binding is a supporting cofactor property, not the core repair reaction. The promoter study does not independently demonstrate the proposed methylation-sensing switch or Cys319 chemistry.

All 13 downloaded GOA rows are retained. Broad catalytic, transferase, DNA-binding and metal-binding rows are TOO_GENERAL, not false claims. Existing transcription-factor/regulation rows retain their own domain evidence granularity. The duplicate NEW alkylation-repair proposal is withdrawn because the DNA-repair refinement already records it. DNA dealkylation is an explicit curator inference; positive regulation is an IMP proposal grounded in the PaW85 experiment. No additional activator MF is proposed from promoter dependence alone.

## 2026-12-13 — PR #8464 review follow-up

Withdrawn the authored NEW GO:0035510 and its core-function entry: in this protein it repeats the repair event already represented by GO:0006307. This is a gene-level redundancy decision, not an ontology-ancestry assertion. Current QuickGO `is_a,part_of` ancestry has GO:0035510 under DNA modification and GO:0006307 under DNA repair, with neither term an ancestor of the other. The latter's "DNA dealkylation involved in DNA repair" synonym is related, not exact. Queries: [GO:0006307 ancestors](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0006307/ancestors?relations=is_a,part_of) and [GO:0035510 ancestors](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0035510/ancestors?relations=is_a,part_of), checked 2026-12-13.

The N-terminal row now refines to [GO:0008172 S-methyltransferase activity](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0008172), whose definition does not constrain the donor to SAM. The row's original IPR004026 and keyword provenance are recorded in supporting_entities. A proposed substrate-specific MF names methylphosphotriester repair, corresponding to [provisional EC 2.1.1.n11](https://enzyme.expasy.org/EC/2.1.1.n11). No exact GO MF was found in current term searches or among GO:0008172 children. GO:0106363 is SAM-dependent and GO:0003886 is cytosine methylation; neither describes this reaction.

Methylation remains ACCEPT and is now explicitly represented in the repair core: methyl transfer to cysteine is the repair chemistry itself, not incidental secondary activity. The description is biological rather than an assay audit. Structured questions and experiments capture promoter occupancy, methylation sensing, single-copy dosage and substrate specificity. The existing TF MF plus supported positive-regulation process are retained without an extra overlapping activator MF proposal.

## 2026-12-13 proposed-term representation follow-up

Aligned the methyltransferase MODIFY replacement with the exact proposed molecular function using NTR, as required by the current repository convention. GO:0008172 remains the proposed parent. The supported reaction and inferential evidence are unchanged; no new biological claim is introduced.
