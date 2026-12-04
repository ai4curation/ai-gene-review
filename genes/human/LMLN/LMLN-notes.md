# LMLN curation notes

## 2026-12-04

- Reviewed LMLN together with CIROP as the two reviewed human proteins in PTHR10942.
- `just deep-research-falcon human CIROP --fallback perplexity-lite` failed before
  writing a provider file, so these notes and the cached PMID records were used as the
  manual research receipt.
- Human LMLN has direct UniProt EXP rows for cytoplasm and lipid droplet localization.
  The HPA cytosol row is plausible but left undecided because no HPA-specific evidence
  cache is available in this branch.
- PANTHER's root cytoplasm IBA is acceptable for LMLN, which is one of the PAINT seeds,
  but it should not propagate to the extracellular CIROP subfamily.
