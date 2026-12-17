# Curation Notes: mouse Ash2l (`UniProtKB:Q91X20`)

## Identity & Nomenclature
- **UniProtKB**: `Q91X20` (`ASH2L_MOUSE`, `SV=1`, 623 aa).
- **MGI**: `MGI:1344416`, symbol `Ash2l` (no `GN` synonyms or ORF names in `Ash2l-uniprot.txt`).
- **PANTHER**: `PANTHER:PTHR10598` / `PANTHER:PTHR10598:SF0`; retains the full N-terminal PHD + winged-helix module (`K188/K220/K224`), C-terminal `B30.2/SPRY` basic pocket (`Y402/R432/Q443/R456`), and C-terminal `DPY30`-binding SDI helix.
- **MOD Description**: Skipped per `AGENTS.md` (`projects/MOD_DESCRIPTIONS.md` — MGI gene descriptions summarize mutant alleles rather than curated functional prose).

## Summary of Annotation Decisions
- **ACCEPT**: `GO:0048188` (`Set1C/COMPASS complex`), `GO:0044665` (`MLL1/2 complex`), `GO:0044666` (`MLL3/4 complex`), `GO:0071339` (`MLL1 complex`), `GO:0005634` (`nucleus`), `GO:0005654` (`nucleoplasm`), `GO:0000791` (`euchromatin`), `GO:0045815` (`transcription initiation-coupled chromatin remodeling`), `GO:0045944` (`positive regulation of transcription by RNA polymerase II`).
- **MODIFY**: `GO:0035097` (`histone methyltransferase complex`, `ISO PMID:17500065`) refined to `GO:0044666` (`MLL3/4 complex`), matching the complex purified in `PMID:17500065` and the human `ASH2L` review.
- **TOO_GENERAL**: Four generic `GO:0035097` (`histone methyltransferase complex`) rows (`ISO GO_REF:0000119`, `TAS PMID:22723415`, `ISS GO_REF:0000024`, `ISO GO_REF:0000008`, subsumed by accepted `GO:0048188`, `GO:0071339`, `GO:0044665`, and `GO:0044666`) and `GO:0010468` (`regulation of gene expression`, `IEA GO_REF:0000117`).
- **KEEP_AS_NON_CORE**: `GO:0008013` (`beta-catenin binding`), `GO:0008284` (`positive regulation of cell population proliferation`), and `GO:0043627` (`response to estrogen`) transferred via `ISO GO_REF:0000119`.
- **MARK_AS_OVER_ANNOTATED**: `GO:0000976` (`transcription cis-regulatory region binding`, `IBA GO_REF:0000033` and `ISO GO_REF:0000119`) and `GO:0005886` (`plasma membrane`, `ISO GO_REF:0000119`).
- **REMOVE**:
  - `GO:0042800` (`histone H3K4 methyltransferase activity`, `contributes_to`, `TAS PMID:22723415`, `assigned_by=BHF-UCL`) with `CONFIRMED` `ARUK_UCL` `source_defects` (`REPOINT` -> `GO:0008047` `enzyme activator activity`) because Ash2l lacks a SET domain and acts as an allosteric activator rather than catalytic subunit.
  - `GO:0006974` (`DNA damage response`, `ISO PMID:17500065`, `assigned_by=MGI`) with `CONFIRMED` `MGI` `source_defects` (`DELETE_ROW`) because `PMID:17500065` immunodepletion proved ASH2L is excluded from PTIP's 53BP1 DNA-damage complex.
  - All 8 bare `GO:0005515` (`protein binding`) rows.
- **NEW**: `GO:0008047` (`enzyme activator activity`, `ISS PMID:26886794`, `supporting_entities: ["UniProtKB:Q9UBL3"]`) and `GO:0003690` (`double-stranded DNA binding`, `ISS PMID:21660059`, `supporting_entities: ["UniProtKB:Q9UBL3"]`).
