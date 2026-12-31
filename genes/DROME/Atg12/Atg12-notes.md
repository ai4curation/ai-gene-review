# Curation Notes for *Drosophila melanogaster* `Atg12` (`UniProtKB:Q9VTU1`)

## 1. Sequence & Structural Verification (`PTHR13385:SF0`)
- **UniProtKB**: `Q9VTU1` (`APG12_DROME`), `111 aa`, `SV=3`, FlyBase `FB:FBgn0036255` (`CG10861`).
- **Programmatically verified coordinates (`survey_pthr13385.py`)**:
  - Disordered N-terminal segment: `1..22` (`1-MAETPESQAALSTSSSTPADKD-22`).
  - Backside `Atg3`-binding pocket: `Lys25` (`22-DGSKICI-28`), `Thr43` (`40-KKRTWTV-46`; preceded by `Lys40-Lys41-Arg42`), `Trp44` (`41-KRTWTVD-47`).
  - Continuous E3-activating surface patch: `Gly34` (`31-NATGNVP-37`) and penultimate `Trp110` (`107-NQAWG-111`).
  - `Atg5`-interface patch: `Phe79` (`76-NQTFAPA-82`) and `Asp84` (`81-PAPDQII-87`).
  - Exposed C-terminal catalytic glycine: `Gly111` (`108-QAWG-111`, `FT CROSSLNK 111`, interchain glycyl-lysine isopeptide with `Lys132` of `Atg5`).
- **Source Defect in `Atg12-uniprot.txt`**:
  - `CC -!- PTM` states `"Conjugation of the G-112 to the K-132 of Autophagy protein 5-like is a covalent modification that is essential for autophagy."` However, canonical `Q9VTU1` (`SV=3`) is `111 aa` long and `FT CROSSLNK` is at residue `111` (`Gly111`), making `G-112` a stale off-by-one coordinate from an earlier sequence version.
- **MOD Description Check**:
  - `mod_description_deep_research DROME Atg12` confirmed FlyBase has no hand-written gene summary for `FBgn0036255` (`no_curated`).

## 2. Primary Literature Synthesis & Tissue-Specific Nuance
- **Canonical starvation-induced fat-body and muscle autophagy / glycophagy**:
  - Scott et al. (`PMID:15296714`), Chang & Neufeld (`PMID:20798940`), Tang et al. (`PMID:21169990`), Zirin et al. (`PMID:24265594`), Xu et al. (`PMID:25882046`), and Wen et al. (`PMID:29144896`) establish that *Drosophila* `Atg12` is covalently attached to `Atg5` via `Atg7`/`Atg10`, forms the `Atg12–Atg5–Atg16` complex, and is essential for `GFP-Atg8a` autophagosome assembly during starvation-induced macroautophagy in the fat body, adult midgut enterocytes (`NP1-Gal4`), and chloroquine-treated skeletal muscle (where `Atg12` RNAi blocks glycogen-laden autophagosome formation, `GO:0061723` `glycophagy`, serving as the sole experimental seed for `PTN000333039` `GO:0061723`).
- **Context-specific role in larval midgut programmed cell death (`PMID:23873149`, `PMID:25882046`)**:
  - Chang et al. (`PMID:23873149`) showed `Atg12`, `Atg5`, and `Atg16` RNAi block programmed cell size reduction of dying larval midgut cells even though `Atg7` and `Atg3` are dispensable (`Uba1`-dependent pathway). Xu et al. (`PMID:25882046`) subsequently refined this by showing `Atg12`, `Atg5`, or `Atg16` knockdown causes a moderate, significant delay in larval midgut removal (`GO:0035096`) without blocking `pmCherry-Atg8a` puncta in the midgut, whereas `Atg12` IS strictly required for starvation-induced fat-body macroautophagy. Accordingly, `GO:0035096` is retained as `KEEP_AS_NON_CORE` with this tissue-specific nuance noted.
- **Over-propagated PAINT annotation**:
  - `GO:0034727` (`piecemeal microautophagy of the nucleus`) from `PTN000333039` (`SGD:S000000421`, `PMID:18701704`) is `REMOVE` (`LINEAGE_OR_TAXON_MISMATCH`), as budding-yeast `Nvj1–Vac8` nucleus-vacuole junctions do not exist in *Drosophila*.
