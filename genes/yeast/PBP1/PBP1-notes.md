# Curation Notes for *Saccharomyces cerevisiae* `PBP1` (`UniProtKB:P53297`, `SGD:S000003410`)

## 2026-12-29 — Batch 77 (`PANTHER:PTHR12854`, *ATAXIN 2-RELATED*)

### 1. Domain Architecture & Secondary Loss of Canonical `PAM2` (`PTHR12854:SF7`)
- *Saccharomyces cerevisiae* `Pbp1p` (`UniProtKB:P53297`, `722 aa`, `PANTHER:PTHR12854:SF7`) is the budding-yeast co-ortholog of vertebrate `ATXN2` (`PTHR12854:SF11`) and `ATXN2L` (`PTHR12854:SF8`).
- In `PTHR12854-bioinformatics/RESULTS.md`, `P53297` retains the N-terminal Like-Sm (`LSm`) beta-barrel (`Gly61`/`Tyr74`/`Gly76`) and the universally conserved `LSmAD` core (`Trp192`, `Phe219`, `Asn222` corresponding to human `ATXN2` `Trp374`, `Phe402`, `Asn405`), plus a methionine-enriched C-terminal low-complexity region (`482 aa` post-`LSmAD`) without transmembrane helices (`max 19-aa KD = 0.905` at `63..81`), **but lacks a canonical `[LVIMF].{3}A.{2}[FYW].P` `PAM2` motif** (gapped at alignment column `493` corresponding to human `ATXN2` `Phe921`), binding the C-terminal domain of `Pab1p` via a divergent C-terminal interface (`PMID:9819425`; `PMID:17392519`).

### 2. Core Molecular Mechanisms vs. Secondary Compartments & Phenotypes
- **mRNA-binding, `Pab1p` polyadenylation control, and `Mkt1p`–`Pbp1p` translational activation (`PMID:9819425`, `PMID:15082763`, `PMID:15121841`, `PMID:23222640`)**:
  - `Pbp1p` carries an SGD HDA mRNA-binding annotation from the global yeast mRNP UV-crosslinking interactome supplemental dataset (`PMID:23222640`; main cached article text reports the 120-protein survey without naming `Pbp1p`), cosediments with polysomal mRNPs (`PMID:9819425`; `PMID:15082763`), regulates pre-mRNA 3'-end polyadenylation via `Pab1p`/`Fir1p`/`Ref2p` (`PMID:9819425`; `PMID:15121841`), and forms a cytosolic polysome-associated complex with `Mkt1p` (`SGD:S000005029`) to positively regulate *HO* mRNA translation via its 3'-UTR (`PMID:15082763`).
  - `GO:0005840` (`ribosome`, `PMID:15082763`) is `MODIFY` -> `GO:1990904` (`ribonucleoprotein complex`, also added as `NEW` `part_of`), because sucrose-gradient polysome cosedimentation reflects mRNP association rather than structural ribosome residency.
- **Cytoplasmic stress-granule assembly and redox-sensitive TORC1 inhibition (`PMID:18981231`, `PMID:26777405`, `PMID:30982600`)**:
  - `Pbp1p` localizes to glucose-deprivation stress granules and promotes their assembly (`GO:0010494`, `GO:0034063`; `PMID:18981231`, `PMID:26777405`), serving as an experimental PAINT seed (`SGD:S000003410`) in `PTHR12854-review.yaml`.
  - During respiratory growth, the C-terminal methionine-rich low-complexity domain of `Pbp1p` forms reversible phase-separated condensates that bind and inhibit `TORC1` (`GO:0044877`, `GO:1904262`) to induce autophagy and mitophagy (`PMID:30982600`).
- **Root organelle & secondary phenotypes**:
  - `GO:0005634` (`nucleus`, root organelle rule) and `GO:0043007` (`maintenance of rDNA`, `PMID:25073155`) are `KEEP_AS_NON_CORE` based on nuclear GFP pools (`PMID:11914276`; `PMID:14562095`), nuclear polyadenylation (`PMID:9819425`), and rDNA R-loop suppression (`PMID:25073155`).
  - `GO:0005739` (`mitochondrion`, root organelle rule; `PMID:14576278`, `PMID:16823961`) is `MARK_AS_OVER_ANNOTATED`: `Pbp1p` lacks a mitochondrial targeting sequence or transmembrane span and acts in cytosolic mRNPs/condensates that co-fractionate peripherally with crude mitochondrial preparations.

### 3. SGD MOD Description Audit (`PBP1-deep-research-sgd.md`)
- SGD's curated summary (`SGD:S000003410`) is accurate and up to date (`correctness: VERIFIED`), covering glucose-deprivation stress-granule localization and P-body-dependent assembly (`PMID:18981231`), TORC1/autophagy regulation (`PMID:30982600`), `Pab1p`-linked polyadenylation (`PMID:9819425`), `Mkt1p`-linked *HO* translation (`PMID:15082763`), respiratory/gluconeogenic gene regulation, and orthology to human `ATXN2`; no `source_defects` required.
