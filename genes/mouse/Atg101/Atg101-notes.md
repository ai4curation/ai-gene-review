# Mouse Atg101 (`UniProtKB:Q9D8Z6`, `PANTHER:PTHR13292:SF0`) — Curation Notes

## 1. Identity, Architecture, and Verified Coordinates (`survey_pthr13292.py`)
- **Gene / Accession**: `Atg101` (`MGI:1915368`, alias `9430023L20Rik`), `UniProtKB:Q9D8Z6` (`SV=1`, 218 aa, `0 VAR_SEQ` isoforms; 96.8% sequence identity / 211 of 218 aa identical to human `ATG101` `Q9BSB4`).
- **Programmatically Verified Functional Sites on `Q9D8Z6` (`survey_pthr13292.py`)**:
  - Polar HORMA interface core: `His31` (`28-VLLHRST-34`) and `Asp54` (`52-IQDVDC-57`).
  - Metazoan Pro-interrupted **WF finger**: `Trp110`–`Pro111`–`Phe112` (`107-KSRWPFSDE-115`), shown by mutational rescue in mouse cells to be required for recruiting downstream effectors to the autophagosome-formation site (`PMID:26030876`).
  - αC hydrophobic HORMA-dimerization patch (`FT REGION 152..156`): `Ile152`, `Ile153`, `Val156` (`150-EKIINIVEV-158`).
  - C-terminal PtdIns3K-bridging segment: `197-TEALGTSVTTTMRRLIKDTLAL-218` (`Thr202`, `Val204`, `Thr206`).

## 2. GOA Row Accounting
- `Atg101-goa.tsv` contains **27** data rows across 11 distinct GO terms; all 27 rows map 1:1 to the 27 entries in `existing_annotations`.

## 3. Forensic Source Defects Identified
1. **ComplexPortal subunit-expansion misattributions (`CPX-380`)**:
   - `GO:0000045` (`IDA`, `PMID:19225151`): `PMID:19225151` never mentions `Atg101`/`9430023L20Rik`. Because `GO:0000045` is a true core function (`PMID:19597335`, `PMID:26030876`), the row is `ACCEPT` with `source_defects` (`WRONG_REFERENCE`, `resource: COMPLEX_PORTAL`, `REPOINT` -> `PMID:19597335`).
   - `GO:0000407` (`IDA`, `PMID:18936157`): `PMID:18936157` (Chan et al. 2009) characterized `ULK1/2` C-terminal domains and `Atg13` before `Atg101` discovery (`"suggesting that in mammalian cells, the CTD may interact with additional autophagy proteins"`). Because `GO:0000407` is a true core site (`PMID:19597335`), the row is `ACCEPT` with `source_defects` (`WRONG_REFERENCE`, `resource: COMPLEX_PORTAL`, `REPOINT` -> `PMID:19597335`).
   - `GO:0010508` (`positive regulation of autophagy`, `IDA`, `PMID:19225151`): `MARK_AS_OVER_ANNOTATED` + `source_defects` (`COMPLEX_PORTAL`) — `Atg101` is an integral subunit of the core initiation machinery (`GO:0000045`) rather than an upstream regulator, and `PMID:19225151` never tested `Atg101`.
   - `GO:1903059` (`regulation of protein lipidation`, `IDA` `PMID:19225151` + `ISO` `GO_REF:0000119`): `REMOVE` + `source_defects` (`COMPLEX_PORTAL` and `GO_CENTRAL`).
   - `GO:0008285` (`negative regulation of cell population proliferation`, `IDA` `PMID:21795849`, `IEA` `GO_REF:0000107`, `ISO` `GO_REF:0000119`): `REMOVE` + `source_defects` (`COMPLEX_PORTAL`, `ENSEMBL`, `GO_CENTRAL`) — `PMID:21795849` demonstrated an autophagy-independent (`Atg5`-independent) direct `ULK1` phosphorylation of `Raptor` without testing `Atg101`.
2. **Orthology-propagated `GO:0042802` (`identical protein binding`, `IEA` + `ISO` from human `Q9BSB4`)**:
   - `REMOVE` — human `ATG101` (`Q9BSB4`) is strictly monomeric in solution (`PMID:26236954`) and in `Atg13`-depleted cells (`PMID:19597335`).
3. **PAINT `GO:0019901` (`protein kinase binding`, `IBA`, `PTN000329035`)**:
   - `REMOVE` — mammalian `Atg101` associates with `ULK1/2` indirectly via `Atg13` (`PMID:19597335`, `PMID:19287211`).
4. **UniProt (`Q9D8Z6`) text defect**:
   - `Atg101-uniprot.txt` `CC SUBCELLULAR LOCATION` propagates the spelling typo `"localized to puncate structures"` from `Q9BSB4`.
