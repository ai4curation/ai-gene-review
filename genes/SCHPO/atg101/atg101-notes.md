# Schizosaccharomyces pombe atg101 (`UniProtKB:O13978`, `PANTHER:PTHR13292:SF0`) — Curation Notes

## 1. Identity, Architecture, and Verified Coordinates (`survey_pthr13292.py`)
- **Gene / Accession**: `atg101` (`PomBase:SPAC25H1.03`, synonym `mug66`), `UniProtKB:O13978` (`SV=1`, 184 aa, `0 VAR_SEQ` isoforms; X-ray crystal structure `PDB:4YK8` at 3.00 Å in complex with `Atg13`, `PMID:26030876`).
- **Programmatically Verified Functional Sites on `O13978` (`survey_pthr13292.py`)**:
  - αA/polar HORMA interface core: `Phe29` and `His30` (`27-ILFHRQF-33`, `FT HELIX 16..29`); `F29R` (`FT MUTAGEN 29`) impairs interaction with `Atg13` (`PMID:26030876`).
  - Contiguous non-metazoan **WF finger**: `Trp94`–`Phe95` (`93-SWFG-96` in `90-PKKSWFGKGNT-100`, `FT TURN 94..96` in `PDB:4YK8`).
  - αC helix (`FT HELIX 119..137`, `119-YQESSLSLEAAVEQIVQAV-137`): `Val130`, `Glu131`, `Val134` (`128-AAVEQIVQA-136`).
  - **Coordinate verification vs provider deep-research reports**: Positions 110–112 in `O13978` are `Thr110`, `Thr111`, `Ile112` inside strand β4 (`FT STRAND 103..113`, `108-LHTTILEE-115`), NOT a WF finger! Both `atg101-deep-research-falcon.md` and `atg101-deep-research-perplexity.md` conflated human `Q9BSB4` numbering (`W110A, P111A, F112A`) with *S. pombe* `O13978` (`Trp94`/`Phe95`).

## 2. Upgrade from `DRAFT` to `COMPLETE` & GOA Row Accounting
- `atg101-goa.tsv` contains **22** data rows across 14 distinct GO terms; all 22 rows are present 1:1 in `existing_annotations` with exact `supporting_entities` seeded from `atg101-goa.tsv`.
- **Key refinements applied in upgrading from `DRAFT` to `COMPLETE`**:
  1. `GO:0019901` (`protein kinase binding`, `IBA`, `PTN000329035`): updated from `MARK_AS_OVER_ANNOTATED` to **`REMOVE`** (matching `PTHR13292-review.yaml` `member_exceptions`), quoting `atg101-phylo.yaml` `summary` + `PMID:28976798` + `PMID:32909946` (`Atg1` autophosphorylation in `atg101Δ` equals wild type; `Atg11` activates `Atg1`, whereas `Atg101` binds `Atg13` HORMA).
  2. `GO:0005737` (`cytoplasm`, `IEA`, `located_in`): updated from `ACCEPT` to **`TOO_GENERAL`** per `cytoplasm_policy` (entailed by accepted `GO:0000407` `is_active_in` and `GO:0005829` `KEEP_AS_NON_CORE` `is_active_in`).
  3. `GO:0005829` (`cytosol`, `HDA` `PMID:16823372`, `is_active_in`) and `GO:0005634` (`nucleus`, `HDA` `PMID:16823372`, `is_active_in`): both `KEEP_AS_NON_CORE` (proteome-wide overexpressed YFP-ORFeome localization prior to starvation-induced PAS recruitment, whereas core autophagy initiation occurs at `GO:0000407` `phagophore assembly site`, `PMID:23950735`).
  4. `GO:0006914` (`autophagy`, `IEA` `GO_REF:0000002` & `GO_REF:0000120`): updated from `ACCEPT` to **`KEEP_AS_NON_CORE`** per the 2026-11-14 maintainer ruling (automated domain/keyword evidence stops at general `autophagy`, alongside accepted `GO:0000045` and `GO:0016236`).
  5. `GO:0042594` (`response to starvation`, `NAS` `PMID:34499173`): `KEEP_AS_NON_CORE` (broader physiological context upstream of core `GO:0000045` autophagosome assembly).
  6. `GO:0034045` (`phagophore assembly site membrane`, `IEA` `GO_REF:0000044`): retained `MODIFY` -> `GO:0000407` (`phagophore assembly site`), removing the retired bare issue-number token from `reason` and quoting `PMID:23950735` + `PMID:32025038`.
  7. `GO:0005515` (`IPI` `PMID:26030876` & `PMID:28976798`, `with=UniProtKB:O36019` `Atg13`): `MODIFY` -> `GO:0030674` (`protein-macromolecule adaptor activity`) and `GO:0019904` (`protein domain specific binding`), matching `core_functions[0].molecular_function = GO:0030674`.
  8. Removed the erroneous `W110A, P111A, F112A` quote from `GO:0000045` `supported_by` and audited both `atg101-deep-research-falcon.md` (which falsely claims `PMID:23950735` lacked direct *S. pombe* PAS localization and attributes mammalian `W110A/P111A/F112A` to *S. pombe*) and `atg101-deep-research-perplexity.md` (which blends mammalian `W110/P111/F112`, C-terminal PtdIns3K tail, and preprint fold-metamorphosis claims into *S. pombe*) via `reference_review` + `source_defects`.
