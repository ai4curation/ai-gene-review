## 2026-12-01 MSH5 review

- Deep research was not run for this family because the only configured provider in this lane was the non-shareable `claude_code` provider. I reviewed the cached UniProt/GOA records, the existing `interpro/panther/PTHR11361/PTHR11361-review.yaml` family review, and the cached MSH4/MSH5 primary and review PMIDs.
- MSH5 is the meiotic partner of MSH4 in MutSgamma. The PAINT MSH5 node `PANTHER:PTN000145508` is sound for `GO:0051026` chiasma assembly, and the generic family-wide double-stranded-DNA-binding node is plausible for this MutS-fold branch.
- MSH5 should not inherit canonical mismatch-recognition terms from the MSH2/MSH3/MSH6 branch. InterPro2GO projections of `GO:0006298` mismatch repair, `GO:0030983` mismatched DNA binding, and `GO:0140664` ATP-dependent DNA damage sensor activity were therefore marked as over-propagated rather than treated as evidence for MutSgamma.
- PMID:22401567 supports the existence of an MSH4-MSH5 DNA repair complex in mitotic cell experiments, but this is peripheral relative to the conserved meiotic MutSgamma crossover role.
- Generic `GO:0005515` protein-binding rows were removed under the project policy.

## 2026-12-01 AI review follow-up

- Shareable deep research was unavailable in this checkout; the follow-up therefore used the cached GOA/UniProt records and newly cached primary papers under `publications/`.
- Human hMSH4-hMSH5 primary biochemistry in `PMID:15304223` and `PMID:17977839` shows direct Holliday junction binding and Holliday-junction-provoked ADP-to-ATP exchange by the heterodimer, so the core meiotic MutSgamma molecular function is four-way junction DNA binding rather than generic duplex-DNA binding.
- `PMID:10029069` establishes hMSH5 as the specific hMSH4 partner, and the hMSH4-hMSH5 activity papers therefore support the MSH5 core function as heterodimeric four-way junction DNA binding.
