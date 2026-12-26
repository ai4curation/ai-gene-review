# PP_3832 / RsmE curation notes

## 2026-12-18 — identity and biological scope

Q88G93 is the 65-residue CsrA-family regulator at PP_3832, named **rsmE** in the KT2440 primary literature and **csrA** in UniProt. The directory uses the stable locus to avoid conflating it with the unrelated RsmE ribosomal methyltransferase PP_4985. KsgA/PP_0401 is a separate methyltransferase; the CsrA-family RsmA paralog is PP_4472.

[PMID:28677348](https://pmc.ncbi.nlm.nih.gov/articles/PMC6849547/) full text, Table 1, identifies the rsmE single mutant as "Null PP_3832 derivative of KT2440". The 2016 study [PMID:27422830](https://doi.org/10.1128/AEM.01724-16) is the antecedent mutant study; its existing abstract-only cache is preserved. The identity assignment here is independently established by the fully cached 2017 strain table.

Purified RsmE binds cfcR/PP_4959 RNA containing motif B (Figures 3–4, fluorescence EMSA, specific competitor). This motif overlaps the translation start codon; calling the assayed region purely 5-prime UTR would be inaccurate. Translation reporters and mutant combinations support repression. Single deletions have small effects, RsmA dominates the motif-B effect, and residual RsmE-dependent repression after motif-B mutation is interpreted as indirect. Accordingly the sidecar represents a supported direct RNA-binding repressive edge, without asserting that all RsmE-dependent effects use that site.

No DNA target, measured RNA half-life, direct c-di-GMP enzymatic activity or RsmE-specific triple-mutant phenotype is inferred. GO:0000900 is an IC synthesis of RNA binding and translation control, while negative translation initiation is already seeded. The protein itself performs the translational-control step; c-di-GMP signalling and biofilm are downstream context.

## Electronic source scope

The original RNA binding row comes from IPR003751/IPR036107. Their descriptions were inspected at https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR003751/ and https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR036107/ on 2026-12-18. They discuss CsrA/CsrB RNA binding and E. coli-style metabolic regulation, not a measured KT2440 RsmE target set.

IPR003751 describes a CsrA system with effects on glycogen biosynthesis, gluconeogenesis, glycogen catabolism and glycolysis; this family description does not identify a KT2440 RsmE carbohydrate target.

UniRule UR000009905 / HAMAP MF_00167 in the downloaded record supports a conserved RNA regulator and possible positive or negative effects depending on binding site. Positive initiation and mRNA catabolism remain plausible family capacities, but their transfer to this specific paralog exceeds the target evidence reviewed here. They are marked over-annotated, not removed as disproven. The carbohydrate-regulation assessment is corrected below using the 2016 single-mutant evidence. The 5-prime-UTR row is retained as a family-level binding capacity; the cfcR start-spanning site is not presented as a nucleotide-resolution confirmation of that location.

## Acquisition and search limits

Falcon generation was attempted only for this previously missing research: authentication failed (403). The perplexity-lite fallback failed with insufficient quota (401). No provider report was produced and no existing provider output was edited or refreshed. Manual source research is recorded here. GOA publication caching found no PMID rows. FEBA could not reach a local or remote data source and wrote no artifact; this is a data-access limit, not evidence of no phenotype. MOD description acquisition correctly skipped PSEPK. Manual checks included the UniProt record, full primary PMID:28677348 and its antecedent study, InterPro family descriptions, and QuickGO definitions for the reviewed/proposed terms. No IBA rows are present; the TreeGrafter rows are IEA.


## Additional primary target survey

[PMID:33693029](https://pmc.ncbi.nlm.nih.gov/articles/PMC7937890/) (2021) full text was also inspected. It broadens the RNA target set beyond cfcR through affinity purification and sequencing and demonstrates RsmE binding to rsmY by EMSA (Figure 3); rsmZ is among RsmA/RsmE-associated RNAs. The broad RNA-binding GO row therefore has direct ncRNA as well as mRNA support. Metabolic RNA associations and triple-mutant nutrient-growth effects do not establish the sign of each RsmE edge or an RsmE-specific carbohydrate phenotype. They also do not measure transcript decay. Binding-only target candidates are not promoted into signed regulatory sidecar edges.


## Final primary-text check — carbohydrate regulation retained

The publisher full text of [PMID:27422830](https://journals.asm.org/doi/full/10.1128/aem.01724-16), Results “Influence of Rsm proteins on expression of structural elements of P. putida biofilms,” reports:

> For Bcs, increased expression was observed in ΔE and ΔA

Figure 6B tests the single PP_3832/rsmE deletion after 48 h on LB agar. qRT-PCR measures PP_2629 (Bcs) and PP_1795 (Peb). This corrects the initial overlooked evidence: GO:0006109 is ACCEPT. No direct RNA-binding or decay mechanism follows. Self-regulation reporters support negative effects, not positive translational initiation. The existing publication cache remains unchanged.

## 2026-12-21 — PR review follow-up

Bacterial cytoplasm is retained as ACCEPT because it is the functional intracellular compartment; it is not subject to the eukaryotic TOO_GENERAL rule. The compatible cytosol row remains.
The Figure 6B carbohydrate-regulation result is retained as KEEP_AS_NON_CORE: the downstream expression phenotype is supported, but is not the established core molecular mechanism. Its exact excerpt now cites PMID:27422830 directly through supporting_text_fulltext, whose uncached status is explicit. GO:0000900 IC names the two existing GO annotations being combined.
