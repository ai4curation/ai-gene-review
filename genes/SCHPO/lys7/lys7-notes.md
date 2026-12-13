# SCHPO lys7 notes

## 2026-12-13 Single-organism IBA distance review (Batch J)

- Promoted `lys7-ai-review.yaml` (`UniProtKB:Q10474`, *Schizosaccharomyces pombe* `lys7` / `SPBC24E9.05c`, `PTHR12215:SF10`) from `DRAFT` to `COMPLETE` and generated `lys7-phylo.yaml` (`PANTHER 19.0`).
- Added `propagation_review` and `lys7-phylo.yaml` tree-context citations across all four GOA `IBA` rows:
  - `GO:0005829` (`cytosol`, `PTN000259224`, single seed human `AASDHPPT`/`UniProtKB:Q9NRN7`, 27% identity across Opisthokonts `PTN000259227`): `ACCEPT` (`NO_FAILURE_CORE`).
  - `GO:0008897` (`holo-[acyl-carrier-protein] synthase activity`, `PTN000259224`, 9 bacterial/eukaryotic seeds, nearest *A. fumigatus* `PptA`/`UniProtKB:Q4X1W0` at Ascomycota `PTN000954836`, 24% identity): `ACCEPT` (`NO_FAILURE_CORE`).
  - `GO:0009085` (`L-lysine biosynthetic process`, `PTN000954835` at Dikarya, 3 seeds including `lys7` itself): `ACCEPT` (`NO_FAILURE_CORE`), supported by `lys7` lysine auxotrophy rescue and apo-Lys1p (`Aar1`) activation (`PMID:12618370`).
  - `GO:0051604` (`protein maturation`, `PTN000259224`, single seed `UniProtKB:Q9NRN7`): refined from `KEEP_AS_NON_CORE` to `MODIFY` -> `GO:0018215` (`protein phosphopantetheinylation`; `TERM_SCOPING_PROBLEM` / `GRANULARITY_MISMATCH`), harmonizing with `ASPFU/pptA` and avoiding `gocheck_obsoletion_candidate` `GO:0018070`, and added `GO:0018215` to `core_functions.directly_involved_in`.
- Migrated `GO:0005737` (`cytoplasm`, `IEA` `GO_REF:0000044`) from `ACCEPT` to `TOO_GENERAL` (`cytoplasm_policy`) given the accepted specific `GO:0005829` (`cytosol`) annotation.
