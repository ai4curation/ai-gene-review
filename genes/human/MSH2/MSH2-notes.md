## 2026-12-01 MSH2 review

- Deep research was not run for this family because the only configured provider in this lane was the non-shareable `claude_code` provider. I reviewed the cached UniProt/GOA records, the existing `interpro/panther/PTHR11361/PTHR11361-review.yaml` family review, the cached Reactome MMR records, and the primary PMID evidence cached under `publications/`.
- Human MSH2 is the shared MutS subunit: it heterodimerizes with MSH6 to form MutSalpha and with MSH3 to form MutSbeta. PMID:8942985 directly shows hMSH2 complex formation with both hMSH3 and hMSH6 and shows that the resulting complexes have overlapping but distinct mismatch-binding preferences.
- The MSH2 PANTHER node `PANTHER:PTN000145640` is sound for mismatch repair, MutSalpha complex membership, ATP-dependent DNA damage sensor activity, and mitotic recombination; the family-wide `GO:0003690` double-stranded DNA binding node `PANTHER:PTN002260779` is also sound for MSH2.
- The vertebrate immunoglobulin-recombination IBA on `PANTHER:PTN002603823` was left unresolved in the family review because the supporting mouse studies were not cached when that review was written. I therefore did not promote this term to core function.
- Generic `GO:0005515` protein-binding rows were removed under the project policy. Several interactions are biologically meaningful, but the bare GO molecular function does not distinguish the MutSalpha/MutSbeta complexes from PCNA, Exo1, HDACs, MCM9, or other regulatory interactors.

## 2026-12-01 AI review follow-up

- Shareable deep research was unavailable in this checkout; the follow-up therefore used the cached GOA/UniProt records and newly cached primary papers under `publications/`.
- Reactome ContentService lookups on 2026-12-01 returned `nucleoplasm (0005654)` as the compartment for each checked MSH2, MSH3 and MSH6 mismatch-repair event.
- The HPA MSH2 and MSH6 entries listed `Nucleoplasm` as a supported subcellular location in the 2026-12-01 spot check.
- The immunoglobulin rows were resolved from full-text mouse primary papers: `PMID:10430621` directly measures reduced Msh2-dependent IgA and IgG switching, and `PMID:15238605` separates the Msh6 class-switching role from Msh3.
