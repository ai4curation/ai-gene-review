# Zebrafish atg101 (`UniProtKB:Q3B736`, `PANTHER:PTHR13292:SF0`) — Curation Notes

## 1. Identity, Architecture, and Verified Coordinates (`survey_pthr13292.py`)
- **Gene / Accession**: `atg101` (`ZFIN:ZDB-GENE-051030-36`, `zgc:123177`), `UniProtKB:Q3B736` (`SV=1`, 218 aa, `0 VAR_SEQ` isoforms, `PE=2: Evidence at transcript level`; 83.5% sequence identity / 182 of 218 aa identical to human `ATG101` `Q9BSB4`).
- **Programmatically Verified Functional Sites on `Q3B736` (`survey_pthr13292.py`)**:
  - Polar HORMA interface core: `His31` (`28-ILLHRST-34`) and `Asp54` (`52-TQDVDC-57`).
  - Metazoan Pro-interrupted **WF finger**: `Trp110`–`Pro111`–`Phe112` (`107-KSRWPFSDE-115`).
  - αC hydrophobic HORMA-dimerization patch: `Val152` (conservative aliphatic substitution for `Ile152`), `Ile153`, `Val156` (`150-EKVINIVEV-158`).
  - C-terminal PtdIns3K-bridging segment: `197-TDSLGTSVSTTMRRLIKDTLAL-218` (`Thr202`, `Val204`, `Thr206`).

## 2. GOA Row Accounting & Literature Status
- `atg101-goa.tsv` contains **9** data rows across 6 distinct GO terms; all 9 rows map 1:1 to `existing_annotations`.
- No direct functional characterization of `Danio rerio` `atg101` was identified in PubMed; all valid functional calls rest on 1:1 vertebrate orthology (`PANTHER:PTHR13292:SF0`) and strict conservation of every structural motif established in human `ATG101` (`PMID:26299944`, `PMID:30081750`).
- **Key decisions**:
  - `GO:0000045` (`IBA`), `GO:0000407` (`IBA` `is_active_in`, `IEA` `located_in`, `ISS` `located_in`), `GO:1990316` (`IBA`): `ACCEPT`. Also propose `NEW` `GO:0030674` (`protein-macromolecule adaptor activity`) based on strict conservation of the `His31`/`Asp54` polar core, αC hydrophobic patch (`150-EKVINIVEV-158`), WF finger (`107-KSRWPFSDE-115`), and C-terminal PtdIns3K-bridging tail (`197-TDSLGTSVSTTMRRLIKDTLAL-218`).
  - `GO:0006914` (`IEA`, `IPR012445`): `KEEP_AS_NON_CORE` (InterPro2GO domain signature stops at general `autophagy`, while `GO:0000045` captures the specific core step).
  - `GO:0005737` (`cytoplasm`, `IEA` + `ISS`, `located_in`): `TOO_GENERAL` (entailed by accepted `GO:0000407` `phagophore assembly site` rows carrying `is_active_in` and `located_in`).
  - `GO:0019901` (`protein kinase binding`, `IBA`, `PTN000329035`): `REMOVE` — seeded only by ecdysozoan `DROME/Atg101` and `worm/epg-9`, whereas vertebrate `ATG101` binds `ULK1/2` indirectly via `ATG13` (`PMID:19597335`, `PMID:19287211`).
  - `atg101-uniprot.txt` `CC SUBCELLULAR LOCATION`: propagates the `"puncate"` spelling typo from `Q9BSB4`.
