## 2026-12-01 MSH6 review

- Deep research was not run for this family because the only configured provider in this lane was the non-shareable `claude_code` provider. I reviewed the cached UniProt/GOA records, the existing `interpro/panther/PTHR11361/PTHR11361-review.yaml` family review, the cached Reactome MutSalpha records, and the primary PMID evidence cached under `publications/`.
- Human MSH6 is the mismatch-contacting partner of MSH2 in MutSalpha. PMID:8942985 shows complex formation with MSH2 and mismatch binding, while PMID:16403449 and PMID:33510387 place MutSalpha upstream of ATP-dependent MutLalpha recruitment and repair initiation.
- The MSH6 PANTHER node `PANTHER:PTN000145560` is sound for mismatch repair, MutSalpha complex membership, and ATP-dependent DNA damage sensor activity; MSH6's own direct rows for G/T mispair binding, MutSalpha complex membership, nucleotide binding, and MMR agree with that family placement.
- PMID:23622243 establishes the PWWP-domain/H3K36me3 chromatin-targeting mechanism for human MutSalpha and supports MSH6 chromatin and chromosome rows as well as the specific `GO:0140003` histone H3K36me3 reader activity.
- Generic `GO:0005515` protein-binding rows were removed under the project policy.

## 2026-12-01 AI review follow-up

- Shareable deep research was unavailable in this checkout; the follow-up therefore used the cached GOA/UniProt records and newly cached primary papers under `publications/`.
- Reactome ContentService lookups on 2026-12-01 returned `nucleoplasm (0005654)` as the compartment for each checked MSH2, MSH3 and MSH6 mismatch-repair event.
- The HPA MSH2 and MSH6 entries listed `Nucleoplasm` as a supported subcellular location in the 2026-12-01 spot check.
- `PMID:15238605` supports the transferred MSH6 antibody-diversification rows and separates them from MSH3: Msh6-deficient, but not Msh3-deficient, B cells had defective IgG switching.
