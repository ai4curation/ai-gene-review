# Curation Notes for Human `CHPF` (`UniProtKB:Q8IZ52`, `PTHR12369:SF22`)

## 2027-01-01 — Batch 96 (`PANTHER:PTHR12369`) Family-Guided Review

### 1. Evolutionary Placement & Pseudoenzyme Active-Site Degeneration
- **Family & Subfamily**: Member of `PANTHER:PTHR12369` (*CHONDROITIN SYNTHASE*), subfamily `PTHR12369:SF22` (*CHONDROITIN SULFATE SYNTHASE 2*, historical alias `CSS2`; HGNC official symbol `CHPF`, *Chondroitin polymerizing factor*). Together with vertebrate paralog `CHPF2` (`PTHR12369:SF14`) and invertebrate orthologs *C. elegans* `mig-22` / *Drosophila* `Chpf` (`PTHR12369:SF13`), `CHPF` forms the bilaterian non-catalytic chondroitin polymerizing factor clade (`PTN000961885`).
- **Complete Loss of Both GT31 and GT7 Active Sites (`PTHR12369-bioinformatics/RESULTS.md`)**:
  - Canonical `CHPF` (`Q8IZ52`, 775 aa, SV=2) preserves the four-domain luminal fold of `CHSY1`/`CHSY3` (N-terminal GT31-like domain, bridging coiled-coil helix, cystatin-like domain, C-terminal GT7-like domain), anchored in the Golgi stack membrane via an N-terminal type II transmembrane helix (`aa 16–34`).
  - Every canonical catalytic/Mn2+-coordinating motif in **both** glycosyltransferase homology domains is naturally degenerated relative to human `CHSY1` (`Q86X52`, SV=3):
    - **N-terminal GT31-like domain**: `P199-D200-T201` (vs `CHSY1` `D171-D172-D173` `DxD` motif) and `P275-D276` (vs `CHSY1` `E251-D252` `xED` motif).
    - **C-terminal GT7-like domain**: `G615-P616-D617` (vs `CHSY1` `D631-V632-D633` `DxD` motif), `E703-S704` (vs `CHSY1` `E719-D720` `WGGED` catalytic base), and `Q729` (vs `CHSY1` `H744` direct Mn2+ ligand).

### 2. Primary Biochemical & Structural Resolution of the 2003 Controversy
- **2003 Apparent Contradiction (`PMID:12716890` vs `PMID:12761225`)**:
  - Kitagawa et al. (`PMID:12716890`) cloned `CHPF` and showed that soluble `CHPF` expressed alone in COS-1 cells had *"little GlcAT-II or GalNAcT-II activity"*, whereas co-expression with `CHSY1` reconstituted robust chondroitin polymerization on the alpha-thrombomodulin linkage tetrasaccharide.
  - Conversely, Yada et al. (`PMID:12761225`) expressed soluble `CHPF` ("CSS2") in COS-7 cells and observed apparent GlcAT-II and GalNAcT-II activities because affinity-tagged `CHPF` co-purified endogenous COS-7 `CHSY1`/`CHSY3` heterodimers. FlyBase comparative curation propagated `GO:0047238` and `GO:0050510` (`IDA` `PMID:12761225`) onto human `Q8IZ52`, and MGI/Ensembl (`GO_REF:0000107` from mouse `Q6IQX7`) propagated `GO:0016757` and `GO:0050510`.
- **2025–2026 Cryo-EM & Mutagenesis Proof (`PMID:41298522`, `PMID:42204168`)**:
  - Dutta et al. (`PMID:41298522`, `PDB:9Q8Z`) and Tehrani et al. (`PMID:42204168`, `PDB:9O4G`) solved cryo-EM structures of `CHSY3–CHPF` and `CHSY1–CHPF` and assayed purified active-site mutants:
    1. `Mn2+` and `UDP` sugar-donor densities occupy `CHSY3`/`CHSY1` GT31 and GT7 pockets exclusively; **no ions or nucleotides bind `CHPF`**.
    2. Point mutations in `CHSY1` (`D171N/D173N`, `H304A` in GT31; `D631N/D633N`, `H744A` in GT7) or `CHSY3` (`D261N/D263N`, `H394A`; `D718N/D720N`, `H831A`) paired with wild-type `CHPF` completely abolish the corresponding sugar-transfer step, proving `CHPF` contributes **zero** intrinsic glycosyltransferase catalysis.
    3. Neither `CHSY` nor `CHPF` secretes or folds efficiently alone; obligate parallel heterodimerization via the antiparallel coiled-coil helix and cystatin-like domain stabilizes `CHSY1`/`CHSY3`, while basic cluster 3 in `CHPF`'s cystatin-like domain enhances polymerization on proteoglycan acceptors (bikunin).
  - UniProt has already updated `Q8IZ52` with `NOT|enables GO:0008376` (`IDA` `PMID:41298522`) and `enables GO:0030674` (`IDA` `PMID:41298522`), and PAINT updated `PTN000961885` on `2026-06-03` to `GO:0140378` (`protein complex scaffold activity`) while blocking `PTN000961849` `GO:0008376` at `PTN000961885` (`IRD`).

### 3. External Deep-Research Audit (`CHPF-deep-research-affinage.md`)
- Audited `CHPF-deep-research-affinage.md` in `references[].reference_review`: `relevance: HIGH`, `correctness: DISPUTED`, with a `CONFIRMED` `WRONG_STATEMENT` `source_defect` (`resource: AFFINAGE`, `cause: ROLE_CONFLATION`) because its opening sentence asserts `"CHPF is a chondroitin sulfate glycosyltransferase"` and its mechanism profile assigns `GO:0016740` (`transferase activity`), contradicting the cryo-EM/mutagenesis proof in the same record (`PMID:41298522`).

### 4. Summary of Annotation Decisions (22 Existing Rows)
- **`ACCEPT` (12 rows)**:
  - `GO:0000139` (`Golgi membrane`, `TAS` `Reactome:R-HSA-1971487`, `Reactome:R-HSA-1971491`)
  - `GO:0005794` (`Golgi apparatus`, `IBA` `GO_REF:0000033`, `IEA` `GO_REF:0000120`)
  - `GO:0032580` (`Golgi cisterna membrane`, `IEA` `GO_REF:0000120`)
  - `GO:0008376` (`negated: true`, `IDA` `PMID:41298522`)
  - `GO:0030674` (`protein-macromolecule adaptor activity`, `IBA` `GO_REF:0000033`, `IDA` `PMID:41298522`)
  - `GO:0050650` (`chondroitin sulfate proteoglycan biosynthetic process`, `IBA` `GO_REF:0000033`, `IDA` `PMID:12716890`, `IDA` `PMID:12761225`, `IDA` `PMID:41298522`) — kept by the participation test because `CHPF` is an obligate structural subunit of the active polymerase heterodimer.
- **`REMOVE` (1 row)**:
  - `GO:0016757` (`glycosyltransferase activity`, `IEA` `GO_REF:0000107` from mouse `Q6IQX7`), with `LOST` `residue_claims` across all 5 active-site coordinates (`P199`, `T201`, `G615`, `S704`, `Q729`) and donor `MGI` `source_defect`.
- **`MARK_AS_OVER_ANNOTATED` (3 rows)**:
  - `GO:0047238` (`IDA` `PMID:12761225`) and `GO:0050510` (`IDA` `PMID:12761225` and `IEA` `GO_REF:0000107`), calibrated per abstract-only experimental rule (`PMID:12761225` has `full_text_available: false`) with `PROBABLE`/`CHECK` `FLYBASE` `source_defects`, `full_text_request`, and `LOST` `residue_claims`.
- **`UNDECIDED` (6 rows)**:
  - `GO:0005739` (`mitochondrion`, `EXP` `PMID:22082830` + `IEA` `GO_REF:0000044`), `GO:0005759` (`mitochondrial matrix`, `EXP` `PMID:22082830` + `IEA` `GO_REF:0000044`), and `GO:0005829` (`cytosol`, `IDA` `GO_REF:0000052` + `IEA` `GO_REF:0000044`), all resting on abstract-only `PMID:22082830` describing N-terminally truncated splice isoform `Klokin1` (`Q8IZ52-2`) without isoform qualification on GOA rows.
