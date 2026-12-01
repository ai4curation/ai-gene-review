## 2026-12-01 MSH3 review

- Deep research was not run for this family because the only configured provider in this lane was the non-shareable `claude_code` provider. I reviewed the cached UniProt/GOA records, the existing `interpro/panther/PTHR11361/PTHR11361-review.yaml` family review, the cached Reactome MutSbeta records, and the primary PMID evidence cached under `publications/`.
- MSH3 is the MSH2 partner in MutSbeta. PMID:8942985 shows that hMSH2 forms a complex with hMSH3, that MSH3 does not self-associate, and that MSH2-MSH3 recognizes a binding spectrum biased toward insertion/deletion loops rather than the MutSalpha base-base mismatch spectrum.
- The MSH3 PANTHER node `PANTHER:PTN000145759` is sound for mismatch repair, DNA insertion/deletion binding, and mitotic recombination; it does not assert MutSalpha complex membership or base-base-specific MutSalpha activities.
- The human GOA row set contains useful negative IDA/IPI rows showing that purified MSH2-MSH3 does not bind G/T or oxidized-purine mismatches detectably in the cited assays and that MSH3 does not homodimerize. These were retained rather than forced to agree with the positive insertion/deletion-loop rows.
- Generic `GO:0005515` protein-binding rows were removed under the project policy. The MSH2-MSH3 interaction itself is kept through the specific `GO:0032302` MutSbeta complex rows.

## 2026-12-01 AI review follow-up

- Shareable deep research was unavailable in this checkout; the follow-up therefore used the cached GOA/UniProt records and newly cached primary papers under `publications/`.
- Reactome ContentService lookups on 2026-12-01 returned `nucleoplasm (0005654)` as the compartment for each checked MSH2, MSH3 and MSH6 mismatch-repair event.
- `PMID:15238605` directly argues against over-propagating the antibody-diversification node from Msh6 to Msh3: Msh3-deficient B cells had normal switching to IgG3 and IgG1, while Msh6-deficient B cells had reduced switching to both isotypes.
