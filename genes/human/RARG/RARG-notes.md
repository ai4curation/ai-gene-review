# RARG review notes

## Deep research attempts

- 2026-11-30: Online deep-research generation was unavailable in this worktree: Perplexity was not exposed by the local `deep-research-client`, and the only advertised provider, Claude Code, failed because that provider was not logged in.

## Curation notes

- 2026-12-01: RARG was reviewed as the RAR-gamma member of PTHR24085 together with RARB. The review kept RARG's core biology at retinoic-acid nuclear receptor activity because UniProt summarizes RARG as a RAR/RXR heterodimeric RARE-binding receptor [source: file:human/RARG/RARG-uniprot.txt "The RAR/RXR heterodimers bind to the retinoic acid response elements (RARE) composed of tandem 5'-AGGTCA-3' sites known as DR1-DR5."].
- The BHF-UCL ATRA response rows from PMID:17943189 were retained because the abstract shows RARG-selective agonist dependence of the ATRA effect in normal human keratinocytes [source: PMID:17943189 "Using a selective agonist, we demonstrated that the effect of ATRA was predominantly mediated by retinoic acid receptor subtype gamma (RARgamma)."]. The membrane row from the same PMID was removed because that paper localizes and induces AQP3, not RARG.
- The cached literature supports RARG as a marker in chondrogenic hypertrophy [source: PMID:18438858 "changes in various markers of hypertrophy, including type X collagen, fibroblast growth factor receptors 1-3, parathyroid hormone-related protein receptor, retinoic acid receptor gamma"] and as a differentially expressed beta-catenin target in Wilms tumors [source: PMID:18484682 "differential expression of beta-catenin targets (MMP2, RARG, DKK1)"], but neither paper directly demonstrates the corresponding GOA cell-size or canonical-Wnt-process rows. Variant APL fusions involving RARG and the anthracycline-cardiotoxicity association were not present in the cached RARG primary sources for this pass, so they were left as literature gaps rather than converted into GO annotations.
