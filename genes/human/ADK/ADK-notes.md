# ADK review notes

## 2026-11-29

- Seed: human ADK, UniProtKB:P55263, the only human reviewed member of PTHR45769:SF3.
- `just paint-losses human ADK` reported no IRD or IKR on the ADK lineage.
- Deep research was attempted with `just deep-research-falcon human ADK --fallback perplexity-lite`; Falcon failed because the `templates/gene_research_go_focused.md` template was unavailable to the `deep-research-client` invocation, and the Perplexity fallback had no configured provider credentials. This file records manual synthesis instead of creating a provider-named deep-research file.
- Two production human GO-CAMs contain ADK activities for the 2025 modified-adenosine toxic-metabolite-repair work:
  - `gocams/68b0f0d000003631/68b0f0d000003631-src.yaml` models ADK phosphorylation of N(6)-methyladenosine upstream of MAPDA/ADAL deamination.
  - `gocams/68b0f0d000003705/68b0f0d000003705-src.yaml` reuses the same ADK activity and links the N(6)-methyl-AMP product to PRKAA1 inhibition.
- The ADK family does not need a module in this PR: the multi-enzyme toxic-metabolite-repair unit is ADK plus MAPDA/ADAL, whose family is outside this A-F lane, and the two production GO-CAMs already cover the concrete human process.

## 2026-12-19: RNA-binding evidence correction

Changed the RNA-binding HDA annotation (GO:0003723, PMID:22658674) from MARK_AS_OVER_ANNOTATED to KEEP_AS_NON_CORE. The original [Castello et al. primary paper](https://www.huber.embl.de/pub/pdf/Castello-Fischer-Cell2012.pdf), Table 1 on printed page 1404 (PDF page 12), explicitly places ADK in the mRNA-interactome class, separate from the candidate-RBP class. Its UV-crosslinking, stringent oligo(dT) purification and comparison with noncrosslinked controls support RNA contact. A mapped binding site or an RNA-regulatory phenotype is not required by the RNA-binding term.

This preserves a supported experimental observation while leaving ADK's RNA-dependent physiological role unresolved. The table names ADK but provides no accession or isoform assignment. The numerical supplementary Table S1 was not recovered, so no ADK-specific replicate count, false-discovery rate, peptide mapping or follow-up validation is claimed. The authors' cohort-level methods do not supply those gene-specific details. Both kinase core functions and all other annotation decisions remain unchanged.

The native PMID:22658674 cache remains abstract-only and was not edited. The short abstract quotation is cache-verifiable; the separate table excerpt is online-only. The primary PDF was inspected in memory without retaining the file (1,456,785 bytes; SHA-256 3956881ccefc307f057b9b269ad8a9e16c188c1950b57d2fe4c1bcc92b9b6c18). A [second institutional copy](https://rnajc.ucsf.edu/sites/rnajc.ucsf.edu/files/CastelloArticlePlusSupplementalJune2012.pdf) provided extended methods but not the numerical supplementary tables. This is a focused evidence correction to the existing review, not a new review or a new campaign completion credit.

## 2026-12-19: inherited salvage-process term refinement

The final validation review also revisited the IBA GO:0006144 row. Changed its disposition from MARK_AS_OVER_ANNOTATED to MODIFY with the existing GO:0044209 AMP salvage as the replacement. The native ADK phylogeny places human ADK inside the experimentally seeded Opisthokont clade, with no intervening duplication or PAINT loss. The human self-seed is legitimate evidence, alongside the yeast ortholog; this is not a phylogenetic propagation failure. The existing human enzyme evidence establishes adenosine-to-AMP phosphorylation, supporting the positive AMP-salvage replacement already recommended for the direct-assay rows.

The distinction is chemical scope: [GO:0006144](https://www.ebi.ac.uk/QuickGO/term/GO:0006144) describes purine nucleobases, while ADK phosphorylates the nucleoside adenosine. This refinement is justified by that reaction and the retained UniProt pathway, independently of the validator's action-consistency advisory. It preserves the native IBA identity and does not add a duplicate annotation or infer a new ancestral PAINT assertion. Any family-wide IBD change requires its own assessment.

This extends the preceding RNA-only scope by one annotation decision and adds the existing native phylogeny to the references. The final change preserves the other 31 annotation decisions, all 33 native annotation identities, all four products, both kinase cores, older history records and every machine-fetched source byte.

## 2026-12-23: evidence framing and family-review reconciliation

The cached Finding for PMID:22658674 now describes only the cohort-level abstract result, using the full existing 860-protein quotation. The abstract does not name ADK. The ADK-specific Table 1 classification remains in reference_review and the explicitly online-only annotation support. The primary [Huber/EMBL PDF](https://www.huber.embl.de/pub/pdf/Castello-Fischer-Cell2012.pdf), printed page 1404 / PDF page 12, was checked again: ADK is in the mRNA-interactome class, separately from the candidate-RBP group. A CHECK_FIGURES_TABLES request makes this table-dependent evidence visible for independent checking and a durable excerpt while preserving the abstract-only cache. No gene-specific supplementary statistics or follow-up experiment is inferred.

The preceding statement that a family-wide IBD change needs its own assessment omitted an assessment that already exists. The [PTHR45769 family review](../../../interpro/panther/PTHR45769/PTHR45769-review.yaml) already requests REMOVE_IBD specifically for PTN000062161 / GO:0006144, while retaining the kinase GO:0004001 assertion. This is compatible with retaining human ADK's independently supported AMP-salvage role through MODIFY: the mis-scoped upstream annotation is removed without rejecting the enzyme's inherited activity. No new ancestral term placement is proposed.

ROLE_CONFLATION was deliberately omitted because the schema defines it as confusing a substrate, regulator, effector or specificity subunit with the machinery that performs the process. ADK is the catalytic agent here; the problem is the chemical distinction between nucleobase and nucleoside, already recorded as TERM_SCOPING_PROBLEM. All 33 native identities, four alternative products, two kinase cores and annotation verdicts remain unchanged. Prior histories are preserved. Historical reasoning effort is not reconstructed from a current global configuration; the new record also uses unknown because the exact session setting is not exposed by this runtime.
