# Curation Notes for *Caenorhabditis elegans* `sqv-5` (`UniProtKB:Q7Z1Z1`, `WormBase:WBGene00005023`, `PTHR12369:SF11`)

## 2027-01-01 — Batch 96 (`PANTHER:PTHR12369`) Family-Guided Review

### 1. Evolutionary Placement & Active-Site Architecture
- **Family & Subfamily**: Member of `PANTHER:PTHR12369` (*CHONDROITIN SYNTHASE*), subfamily `PTHR12369:SF11` (*HEXOSYLTRANSFERASE*, invertebrate ortholog clade of vertebrate `CHSY1`/`CHSY3` under bilaterian node `PTN000271262`).
- **Domain Architecture & Catalytic Motifs (`PTHR12369-bioinformatics/RESULTS.md`)**:
  - 736-aa single-pass type II Golgi transmembrane protein (`Q7Z1Z1`, SV=1; transmembrane signal-anchor `aa 17–37`).
  - Retains **both** canonical glycosyltransferase catalytic sites in full alignment with human `CHSY1` (`Q86X52`, SV=3):
    - **N-terminal GT31 beta-1,3-glucuronosyltransferase domain**: `D169-D170-D171` (`DxD` Mn2+/UDP-GlcA motif, matching `CHSY1` `D171-D172-D173`), `E249-D250` (`xED` catalytic base, matching `CHSY1` `E251-D252`), and `H300` (matching `CHSY1` `H304`).
    - **C-terminal GT7 beta-1,4-N-acetylgalactosaminyltransferase domain**: `D581-V582-D583` (`DxD` motif, matching `CHSY1` `D631-V632-D633`), `E669-D670` (`WGGED` catalytic base, matching `CHSY1` `E719-D720`), and `H695` (direct Mn2+ ligand, matching `CHSY1` `H744`).
  - Unlike vertebrates and *Drosophila* (which retain `CSGALNACT1`/`CSGALNACT2` / `Csgalnact`), *C. elegans* lacks a separate monofunctional `CSGALNACT` paralog; `SQV-5` performs **both** GalNAcT-I chain initiation (`GO:0047237`, EC `2.4.1.174`) and GalNAcT-II/GlcAT-II chain elongation (`GO:0047238` EC `2.4.1.175` + `GO:0050510` EC `2.4.1.226`).
  - Crucially, *C. elegans* retains the non-catalytic `CHPF` ortholog **`mig-22` (`PAR2.4`, `UniProtKB:P45895`, `PTHR12369:SF13`)**, whose GT31-like (`K186-D187-S188`, `P314`) and GT7-like (`S626-P627-H628`, gapped `xED`, `I762`) domains are degenerated.

### 2. Primary Literature Synthesis (Resolving the 2003 vs 2004 Enzymology)
- **Genetic Discovery (`PMID:9927677`)**: Herman, Hartwieg & Horvitz (1999) isolated `sqv-5(n3039)` in a screen for *squashed vulva* mutants defective in L4 vulval extracellular space expansion, showing normal vulval cell division lineages and normal HSN/vulval muscle presence alongside reduced hermaphrodite fertility, embryonic cytokinesis failure, and impaired egg laying.
- **2003 Cloning Papers (`PMID:12761549`, `PMID:12761550`)**:
  - Hwang et al. (`PMID:12761549`) cloned `sqv-5`, localized SQV-5 to dispersed cytoplasmic Golgi puncta colocalizing with `SQV-1`/`SQV-7`, proved selective loss of unsulfated chondroitin (not heparan sulfate) in `sqv-5` mutants, and detected both GalNAcT-I initiation and GlcAT-II activities in crude extracts (which contained endogenous `MIG-22`).
  - Mizuguchi et al. (`PMID:12761550`) independently cloned `sqv-5` (`cChSy`), demonstrated GalNAcT-I initiation activity on the linkage tetrasaccharide using purified soluble `SQV-5`, and showed that `sqv-5` RNAi/deletion causes embryonic cytokinesis reversion.
- **2004 Obligate `MIG-22` Cofactor Discovery (`PMID:15485872`)**:
  - Izumikawa et al. (`PMID:15485872`) cloned `PAR2.4` (`mig-22`), showing it has little standalone glycosyltransferase activity (`K186/S188`, `I762`) and that **co-expression of `MIG-22` with `SQV-5` is required to reconstitute chondroitin chain polymerization in vitro** and cytokinesis/chondroitin biosynthesis in vivo.

### 3. External MOD Description Audit (`sqv-5-deep-research-wormbase.md`)
- Generated via `python -m ai_gene_review.etl.mod_description_deep_research worm sqv-5` and audited in `references[].reference_review`:
  - `relevance: HIGH`, `correctness: DISPUTED`, with a `CONFIRMED` `OUTDATED_STATEMENT` `source_defect` (`resource: WORMBASE`, `record: WB:WBGene00005023`) on `"sqv-5 encodes a chondroitin synthase that both initiates and elongates chondroitin chains (unlike human chondroitin synthase, which only elongates them);"` — written in 2003 prior to `PMID:15485872`, omitting `MIG-22` (`PAR2.4`), which is indispensable for `SQV-5`-mediated chondroitin chain elongation/polymerization.

### 4. Summary of Annotation Decisions (18 Existing Rows)
- **`ACCEPT` (10 rows)**:
  - `GO:0005794` (`Golgi apparatus`, `IBA` `GO_REF:0000033`), `GO:0032580` (`Golgi cisterna membrane`, `IEA` `GO_REF:0000120`)
  - `GO:0047237` (`EXP` `PMID:12761549`, `EXP` `PMID:12761550`, `IEA` `GO_REF:0000120`)
  - `GO:0047238` (`IBA` `GO_REF:0000033` with `RETAINED` `residue_claims` on `D581`, `D670`, `H695`; `IEA` `GO_REF:0000003`)
  - `GO:0050510` (`IBA` `GO_REF:0000033` with `RETAINED` `residue_claims` on `D169`, `D171`; `IEA` `GO_REF:0000003`)
  - `GO:0050650` (`chondroitin sulfate proteoglycan biosynthetic process`, `IBA` `GO_REF:0000033` — GO groups unsulfated chondroitin proteoglycan backbone synthesis under `GO:0050650` / `GO:0030206`).
- **`KEEP_AS_NON_CORE` (2 rows)**:
  - `GO:0002009` (`morphogenesis of an epithelium`, `IMP` `PMID:9927677`) and `GO:0040025` (`vulval development`, `IMP` `PMID:9927677`): under the participation test (`"forms a structure a step needs"`), `SQV-5` is the chondroitin polymerase itself that assembles the luminal chondroitin proteoglycan matrix whose osmotic expansion directly performs L4 vulval epithelial lumen invagination (`PMID:9927677`, `PMID:27482894`).
- **`MODIFY` (1 row)**:
  - `GO:0008376` (`acetylgalactosaminyltransferase activity`, `IEA` `GO_REF:0000117`) -> `GO:0047237` + `GO:0047238`.
- **`TOO_GENERAL` (2 rows)**:
  - `GO:0005737` (`cytoplasm`, `IDA` `PMID:12761549` + `IEA` `GO_REF:0000117`), entailed by `GO:0005794` (`Golgi apparatus`) and `GO:0032580` (`Golgi cisterna membrane`); punctate cytoplasmic staining in *C. elegans* reflects dispersed Golgi mini-stacks.
- **`MARK_AS_OVER_ANNOTATED` (2 rows)**:
  - `GO:0018991` (`egg-laying behavior`, `IMP` `PMID:9927677`, a downstream organismal consequence with HSN neurons and vulval muscle contractions intact) and `GO:0040026` (`positive regulation of vulval development`, `IMP` `PMID:27482894`, where `sqv-5(k175)` was only a comparison control in Fig. 4I and `SQV-5` is a biosynthetic enzyme rather than a developmental regulator, recorded with a `CONFIRMED` `UNIPROT` `WRONG_TERM` `source_defect`).
- **`UNDECIDED` (1 row)**:
  - `GO:0019899` (`enzyme binding`, `IPI` `PMID:17237233` `WITH=WB:WBGene00003253` `mig-22`) — `PMID:17237233` has `full_text_available: false` (abstract is on `rib-1`/`rib-2`) and `mig-22` is a non-catalytic pseudoenzyme rather than an enzyme; accompanied by `PROBABLE`/`CHECK` `WORMBASE` `source_defect` and `full_text_request`.
