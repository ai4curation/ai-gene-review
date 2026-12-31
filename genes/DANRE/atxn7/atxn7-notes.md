# atxn7 (E7F640, Danio rerio) Review Notes

## 2026-12-29: Batch 79 (`PANTHER:PTHR15117` — ATAXIN 7 RELATED) Curation

### Summary & Phylogenetic/Motif Conservation
- **Gene / Accession**: Zebrafish `atxn7` (`ZFIN:ZDB-GENE-110621-1`, `Ensembl:ENSDARG00000074804`, `UniProtKB:E7F640`, 866 aa).
- **PANTHER 19.0 Clade (`atxn7-phylo.yaml` & `survey.tsv`)**:
  - Single bona fide zebrafish 1:1 ortholog of human `ATXN7` (`O15265`, 54.4% identity over 728 aligned columns) and mouse `Atxn7` (`Q8R4I1`, 52.6% identity over 720 aligned columns) in `PANTHER:PTHR15117:SF2` (*ATAXIN-7*, leaf `PTN001031565`, 3 steps below `PANTHER:PTN002688728` across 0 duplications).
  - Strictly conserves all three `SF2` signature zinc/chromatin modules in `survey.tsv`:
    - N-terminal 5Q tract (`Gln13-Gln17`);
    - **Block I** DUBm-docking C3H finger (`Cys103, Gln106, Cys114, Cys117, His129, Tyr130` = `intact_C3H`; note `[1-232]` human `ATXN7` encompassing Block I rescues zebrafish `atxn7` morphants in `PMID:23226359`!);
    - **Block II `SCA7` domain** (`Cys306, Cys317, Cys323, His326` = `CCCH`, `Cys306-Gly307-Val308` hook, and canonical dibasic `Gly336-Arg337-Arg338` nucleosome-binding elbow);
    - **Block III** SAGA-core-anchoring CCCH module (`Cys467, His468, Cys480, Cys503, His512` = `intact_CCCH`).

### Review of Existing GOA Annotations (9 Rows)
1. **Core SAGA transcriptional coactivator & nuclear terms (`ACCEPT`)**:
   - `GO:0005634` (`nucleus`, `IBA` from `PANTHER:PTN002688728`): `ACCEPT` (`NO_FAILURE_CORE`). Conserved nuclear SAGA subunit across Euteleostomi (`PMID:10441328`, `PMID:15115762`, `PMID:23226359`).
   - `GO:0045944` (`positive regulation of transcription by RNA polymerase II`, `IBA` from `PANTHER:PTN002688728`): `ACCEPT` (`NO_FAILURE_CORE`). Core SAGA coactivator role conserved across Euteleostomi, corroborated in zebrafish by altered `crx` expression upon `atxn7` inactivation [source: PMID:30445451 "At later developmental stages, malformations of photoreceptors due to incomplete formation of their OSs are observed and correlate with altered expression of crx, a key transcription factor involved in the formation of photoreceptor OS."] and functional rescue by human `ATXN7` [source: PMID:23226359 "Finally, the ability of human atxn7 to compensate the loss of the zebrafish protein in D. rerio embryos emphasizes the conservation of the function of this protein during evolution and thus, the interest of this fish as model to test therapeutic hypotheses."].
2. **Non-core cytoplasmic microtubule & developmental morphant/loss-of-function phenotypes (`KEEP_AS_NON_CORE`)**:
   - `GO:0000226` (`microtubule cytoskeleton organization`, `IBA` from `PANTHER:PTN002688728`): `KEEP_AS_NON_CORE` (`NO_FAILURE_NON_CORE`), harmonized with human `ATXN7` (`O15265`) and mouse `Atxn7` (`Q8R4I1`) (`PMID:22100762`, `PMID:16314424`).
   - `GO:0021702` (`cerebellar Purkinje cell differentiation`, `IMP` `PMID:23226359`), `GO:0021707` (`cerebellar granule cell differentiation`, `IMP` `PMID:23226359`), `GO:0043009` (`chordate embryonic development`, 2 `IMP` rows `PMID:23226359` for `MOzatxn7AUG` and `MOzatxn7SPL`), `GO:0046530` (`photoreceptor cell differentiation`, `IMP` `PMID:23226359`), and `GO:0060042` (`retina morphogenesis in camera-type eye`, `IMP` `PMID:30445451`): all 6 developmental rows are well-supported in vivo loss-of-function consequences of depleting the SAGA coactivator subunit `atxn7` (including non-cell-autonomous Purkinje cell differentiation defects in `PMID:23226359` since adult Purkinje cells lack detectable `atxn7` mRNA, and elevated forebrain Hedgehog signaling causing optic-vesicle patterning defects/ocular coloboma plus altered `crx` expression in `PMID:30445451`) -> **`KEEP_AS_NON_CORE`** (downstream developmental processes of a pleiotropic transcriptional coactivator, per `ActionEnum.KEEP_AS_NON_CORE`).
3. **Proposed `NEW` Annotation**:
   - `GO:0031491` (`nucleosome binding`, `ISS` from `UniProtKB:O15265`, `PMID:20634802`): harmonized with human `ATXN7`, mouse `Atxn7`, and `PTHR15117-review.yaml` (`sca7_zn_tetrad` and `sca7_nucleosome_elbow` positive control `E7F640`), backed by 100% conservation of the SCA7 CCCH zinc tetrad (`306,317,323,326`), `Val308`/`Leu321` hooks, and `Gly336-Arg337-Arg338` nucleosome-binding elbow in `E7F640`.
