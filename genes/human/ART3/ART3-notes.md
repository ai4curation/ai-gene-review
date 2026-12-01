# ART3 (UniProtKB:Q13508) Curation Notes

## Identity, Isoforms, and Pseudoenzyme Active-Site Degeneration
- **Gene / Protein**: Human `ART3` (`HGNC:725`, `UniProtKB:Q13508`, sequence version `2`, 389 aa; ARTC3 / TMART).
- **Family**: `PANTHER:PTHR10339` (`PANTHER:PTHR10339:SF4`, *ECTO-ADP-RIBOSYLTRANSFERASE 3*).
- **Catalytically INACTIVE pseudoenzyme**:
  - Alignment against active human `ART1` (`P52961`, `sv=2`, `Arg179` — `Ser202` — `Glu238` — `Glu240`) shows that human `ART3` (`Q13508`, `sv=2`) retains `Arg163` (`179:R -> 163:R`) and anterior `Glu220` (`238:E -> 220:E`), but has **lost** the `STS` beta-strand serine (`202:S -> 185:L`, giving `183-SL-L-185`) and **lost** the invariant catalytic glutamate (`240:E -> 222:I`, giving `220-EVI-222`).
  - Every `PTHR10339:SF4` member (`Q13508`, mouse `Q8R2G4`, rat `A0A8I6A9H4`) lacks the catalytic `R-S-EXE` triad, and recombinant human `ART3` lacks detectable NAD+-dependent mono-ADP-ribosyltransferase and NAD+ glycohydrolase activity in comparative insect-cell and *E. coli* assays (`PMID:12070318`, `PMID:16627471`, `PMID:20106667`, `PMID:37381178`).
- **Isoforms (`alternative_products`)**:
  - `Q13508-1` (Isoform `3`, canonical 389 aa): full-length GPI-anchored precursor (`aa 1-26` signal peptide, `aa 27-362` mature chain containing the degenerate `TR mART` fold `aa 64-251` and 3x10-aa tandem repeats `aa 283-312`, `aa 363-389` C-terminal GPI propeptide).
  - `Q13508-2` (Isoform `1`, `VSP_003375`, 367 aa; originally cloned in `PMID:8605984`): lacks an internal C-terminal linker segment upstream of the GPI signal (`PMID:16934346`).
  - `Q13508-3` (Isoform `2`, `VSP_003374`): alternative splice variant characterized among the two-promoter (`palpha`/`pbeta`), 12-exon `ART3` transcript classes (`PMID:16934346`). None of the splice variants restores `Leu185` or `Ile222` to a functional `R-S-EXE` catalytic site.

## Subcellular Localization and Known Non-Catalytic Roles
- **GPI-anchored plasma membrane & spermatocyte-restricted testicular expression**:
  - PI-PLC treatment of `ART3`-transfected HEK-293T cells releases surface `ART3`, confirming GPI-anchored attachment (`GO:0005886` `plasma membrane`, `GO:0009897` `external side of plasma membrane`) (`PMID:16625277`).
  - In human testis, immunohistochemistry and FACS demonstrate strict stage-specific expression on **spermatocytes** (absent from spermatogonia, spermatids, and mature spermatozoa) (`PMID:16625277`). Rare `ART3` variants have been observed in non-obstructive azoospermia cohorts (`PMID:28718531`).
- **Extracellular / urinary shed and exosomal pools**:
  - O-glycosylated `ART3` glycopeptides (`Thr346`) are detected in soluble human urine (`PMID:22171320`, consistent with `Reactome:R-HSA-8940388` GPLD1 cleavage, `GO:0005576` `KEEP_AS_NON_CORE`) and in expressed prostatic secretion urinary exosomes (`PMID:23533145`, `GO:0070062` `KEEP_AS_NON_CORE`).
- **Non-catalytic stabilization of `ART1` and TNBC signaling**:
  - In human cardiomyocytes, enzymatically inactive `hARTC3` physically binds active `hARTC1` (`P52961`), stabilizing `hARTC1` protein levels and promoting `hARTC1`-mediated `VAPB` `Arg50` ADP-ribosylation (`PMID:37381178`).
  - Overexpression of `ART3` in MDA-MB-231 triple-negative breast cancer cells promotes proliferation, invasion, xenograft growth, and AKT/ERK phosphorylation (`PMID:27374177`), through an uncharacterized non-catalytic mechanism (`MF_DARK` knowledge gap).

## GOA Annotation Review & Source Defects
- **`GO:0003950` (`IBA` `GO_REF:0000033`) & `GO:0106274` (`IEA` `GO_REF:0000120`)**: **`REMOVE`**. Both rows falsely attribute catalytic ADP-ribosyltransferase activity to an experimentally confirmed acatalytic pseudoenzyme (`Leu185` and `Ile222` substitutions; `PMID:12070318`, `PMID:37381178`). Recorded `residue_claims` against anchor `UniProtKB:P52961` (`sv=2`) and upstream `source_defects` on `GO_CENTRAL` (`PTN001619882`), `INTERPRO` (`InterPro:IPR000768`), and `UNIPROT` (`EC:2.4.2.31` / `RHEA:19149` in `CC:CATALYTIC ACTIVITY`, plus `OUTDATED_STATEMENT` on `CC:TISSUE SPECIFICITY: Testis specific.` given RT-PCR/proteomic expression in heart, skeletal muscle, macrophages, and tonsil in `PMID:16934346` and `PMID:37381178`).
- **Audit of `ART3-deep-research-affinage.md`**: Marked `LOW_QUALITY` with a confirmed `WRONG_STATEMENT` (`resource: AFFINAGE`, `cause: LABEL_WITHOUT_DEFINITION`): Affinage calls `ART3` *"a cell-surface ADP-ribosyltransferase"* and states *"the direct enzymatic substrates of ART3 ... have not been characterized"*, completely missing that `ART3` is an acatalytic pseudoenzyme lacking the `R-S-EXE` catalytic motif (`PMID:12070318`, `PMID:20106667`, `PMID:37381178`) and omitting `PMID:16625277` and `PMID:37381178`.
