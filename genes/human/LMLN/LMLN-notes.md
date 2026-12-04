# LMLN curation notes

## 2026-12-04

- Reviewed LMLN together with CIROP as the two reviewed human proteins in PTHR10942,
  and cross-checked the existing Leishmania major gp63 review as a parasite
  surface-protease comparator for PTHR10942:SF0.
- `just deep-research-falcon human CIROP --fallback perplexity-lite` failed before
  writing a provider file, so these notes and the cached PMID records were used as the
  manual research receipt.
- Human LMLN has direct UniProt EXP rows for cytoplasm and lipid droplet localization;
  the HPA subcellular page adds cytosol immunocytochemistry support, so the broad
  cytoplasm rows are treated as true but too general.
- The 2004 human macrophage leading-edge and invadopodia-like-structure observations
  were considered for both the InterPro cell adhesion row and a possible migration
  term; they localize LMLN near migration machinery but do not show direct adhesion
  or direct participation of the human protein in migration.
- PANTHER's root cytoplasm IBA is acceptable for LMLN, which is one of the PAINT seeds,
  but it should not propagate to the extracellular CIROP subfamily.
