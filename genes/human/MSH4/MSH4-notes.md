## 2026-12-01 MSH4 review

- Deep research was not run for this family because the only configured provider in this lane was the non-shareable `claude_code` provider. I reviewed the cached UniProt/GOA records, the existing `interpro/panther/PTHR11361/PTHR11361-review.yaml` family review, and the cached MSH4/MSH5 primary and review PMIDs.
- MSH4 is the meiotic partner of MSH5 in MutSgamma. Its core role is reciprocal meiotic recombination and crossover formation, not canonical post-replicative mismatch repair.
- The MSH4 PANTHER node `PANTHER:PTN000145706` is sound for `GO:0007131` reciprocal meiotic recombination. The family review explicitly marks MSH4/MSH5 as diverged from the MSH2/MSH3/MSH6 mismatch-recognition subfamilies, so InterPro2GO projections of `GO:0006298` mismatch repair, `GO:0030983` mismatched DNA binding, and `GO:0140664` ATP-dependent DNA damage sensor activity are over-propagated to this branch.
- PMID:9299235 is abstract-only but is enough to support the original TAS DNA-binding and reciprocal-meiotic-recombination rows. The 2024 PMID:38348856 minireview supports MutSgamma's in-vitro preference for Holliday-junction-like recombination intermediates but was not treated as a primary source for a new molecular function.
- Generic `GO:0005515` protein-binding rows were removed under the project policy.
