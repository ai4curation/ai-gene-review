# Qptc manual review notes

Automated deep research failed in this checkout: `deep-research-falcon` reported that the Falcon provider was unavailable, then the `perplexity-lite` fallback also found no available Perplexity provider. I reviewed the current UniProt B7QK46 entry and the two cached GOA primary papers instead.

## Literature triage

- PMID:23770496 is the main full-text functional paper. It cloned the mature *I. scapularis* Qptc coding region, assayed recombinant Qptc with the Gln-beta-NA QC assay, detected QC activity in *I. scapularis* salivary-gland and midgut extracts, and showed that QC RNAi lowered tick-tissue QC activity and impaired feeding/fecundity. The RNAi phenotypes are plausibly caused by defective neuropeptide maturation, but they are downstream consequences of losing the catalytic activity rather than direct evidence to annotate blood feeding, oviposition or embryogenesis terms.
- PMID:24598748 is abstract-only in the local cache. Its abstract is sufficient for the current GOA rows: the authors solved high-resolution apo-, Zn-bound and inhibitor-bound Is-QC structures, measured QC activity toward synthetic and physiological substrates, found about half-stoichiometric Zn in purified Is-QC, and found that apo-Is-QC retained a nearly identical active site with higher substrate-binding affinity.
- The accessible evidence supports `GO:0016603` as the core molecular function. UniProt had annotated B7QK46 to `GO:0017186` from PMID:23770496, the fetched GOA row now carries the live `GO:0043687` replacement, and a 2026 geneontology/go-annotation issue recorded that the obsolete QPCT-specific BP term and the InterPro2GO mapping should be retired. QuickGO checked on 2026-12-08 reports `GO:0017186`, the suggested intermediate `GO:0018199` peptidyl-glutamine modification term, and its parent `GO:0018193` peptidyl-amino acid modification as obsolete because they represent molecular functions. I therefore kept the live broad `GO:0043687` BP row as non-core and left the exact N-terminal glutamine cyclization in MF on `GO:0016603`.
- Zinc binding is experimentally real but non-core. The tick enzyme binds Zn in solved structures, but the apo enzyme is active, the abstract says bound Zn interferes with substrate binding during catalysis, and UniProt still cautions that the metal-cofactor requirement is unresolved.

## PAINT and propagation

B7QK46 already has IBA rows for both `GO:0016603` glutaminyl-peptide cyclotransferase activity and `GO:0008270` zinc ion binding. There is therefore no no-IBA PAINT request for this review.

`just phylo IXOSC Qptc` could not run in the fresh worktree because the PANTHER 19 SQLite tree/alignment cache was not present locally. This review does not overrule either IBA row, so it does not need tree evidence to justify a PAINT disagreement.
