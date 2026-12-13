# ARATH CRY2 notes

## 2026-12-13 Single-organism IBA distance review (Batch K)

- Audited all three `PTHR11455` GOA `IBA` rows on *Arabidopsis thaliana* `CRY2` (`UniProtKB:Q96524`, `PTHR11455:SF18`) using the existing `CRY2-phylo.yaml` (`PANTHER 19.0`) and synced `supporting_entities` from `CRY2-goa.tsv`:
  - `GO:0043153` (`entrainment of circadian clock by photoperiod`, `R3` Tier 6 `IBA` at pre-eukaryotic duplication node `PTN002479144` seeded exclusively by metazoan paralogs `FB:FBgn0025680`, `MGI:MGI:1270841`, and `MGI:MGI:1270859` inside `PTN008970088`): reclassified from `KEEP_AS_NON_CORE` to `MARK_AS_OVER_ANNOTATED` (`PROPAGATION_BAD`: `WRONG_ORTHOLOG_OR_PARALOG`, `FUNCTIONAL_DIVERGENCE`), harmonizing `ARATH/CRY2` with `ARATH/CRY1`.
  - `GO:0032922` (`circadian regulation of gene expression`, `R3` Tier 6 `IBA` at `PTN002479144` from the same three metazoan paralog seeds): retained as `KEEP_AS_NON_CORE` (`NO_FAILURE_NON_CORE`) with full `CRY2-phylo.yaml` tree-summary provenance because *Arabidopsis* `CRY2` independently modulates circadian period and rhythmic gene expression downstream of blue-light perception (`PMID:23511208`), matching `ARATH/CRY1`.
  - `GO:0003904` (`deoxyribodipyrimidine photo-lyase activity`, `IBA` at root `PTN000155848`, `REMOVE`): added `residue_claims_not_applicable` documenting architectural remodeling of the DNA-lesion binding cleft and C-terminal CCE signaling tail (`PDB:6K8I`; `PMID:32398826`; `PMID:22139370`), resolving `missing_residue_evidence`.
