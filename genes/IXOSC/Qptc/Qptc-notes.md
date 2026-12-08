# Qptc manual review notes

Automated deep research failed in this checkout: `deep-research-falcon` reported that the Falcon provider was unavailable, then the `perplexity-lite` fallback also found no available Perplexity provider. I reviewed the current UniProt B7QK46 entry and the two cached GOA primary papers instead.

## Literature triage

- PMID:23770496 is the main full-text functional paper. It cloned the mature *I. scapularis* Qptc coding region, assayed recombinant Qptc with the Gln-beta-NA QC assay, detected QC activity in *I. scapularis* salivary-gland and midgut extracts, and showed that QC RNAi lowered tick-tissue QC activity and impaired feeding/fecundity. The RNAi phenotypes are plausibly caused by defective neuropeptide maturation, but they are downstream consequences of losing the catalytic activity rather than direct evidence to annotate blood feeding, oviposition or embryogenesis terms.
- PMID:24598748 is abstract-only in the local cache. Its abstract is sufficient for the current GOA rows: the authors solved high-resolution apo-, Zn-bound and inhibitor-bound Is-QC structures, measured QC activity toward synthetic and physiological substrates, found about half-stoichiometric Zn in purified Is-QC, and found that apo-Is-QC retained a nearly identical active site with higher substrate-binding affinity.
- The accessible evidence supports `GO:0016603` as the core molecular function. `GO:0043687` is a true but generic parent for the experimentally measured pyroglutamyl-peptide-forming activity, so the BP IDA row should be narrowed to the live `GO:0051604` protein maturation process.
- Zinc binding is experimentally real but non-core. The tick enzyme binds Zn in solved structures, but the apo enzyme is active and the abstract says bound Zn interferes with substrate binding during catalysis.

## PAINT and propagation

B7QK46 already has IBA rows for both `GO:0016603` glutaminyl-peptide cyclotransferase activity and `GO:0008270` zinc ion binding. There is therefore no no-IBA PAINT request for this review.

`just phylo IXOSC Qptc` could not run in the fresh worktree because the PANTHER 19 SQLite tree/alignment cache was not present locally. This review does not overrule either IBA row, so it does not need tree evidence to justify a PAINT disagreement.
