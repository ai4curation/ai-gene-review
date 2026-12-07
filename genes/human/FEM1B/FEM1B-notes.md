# FEM1B (human, UniProtKB:Q9UK73) — Research & Curation Notes

## Architecture and Paralog Specialization (`PANTHER:PTHR24173:SF78`)
- Human `FEM1B` (`UniProtKB:Q9UK73`, 627 aa, sequence version 1) is the `CRL2` (`Cul2`–`Rbx1`–`Elongin B/C`) VHL-box substrate-recognition receptor that combines C-degron surveillance with redox-gated `Zn2+` and heme-dependent substrate recognition (`PANTHER:PTHR24173:SF78`).
- Verified sequence determinants in `UniProtKB:Q9UK73` (`sv=1`):
  - **C-degron binding pocket (`Arg126`, `Asp131`)**: Recognizes hydrophobic-proline (`Ψ-Pro`) C-degrons via a bipartite aromatic + C-terminal proline pocket (`PMID:38670995`) and `-Gly-Leu-Asp-Arg` (`CDK5R1`) / `SMCR8` C-degrons (`PMID:33398168`, `PMID:33892462`), distinct from the basic `-K/R-X-R` / `-K/R-X-X-R` selectivity of `FEM1A`/`FEM1C`. De novo missense mutation `p.Arg126Gln` causes gain-of-function hyperactivation and a severe human syndromic neurodevelopmental disorder (`PMID:38465576`).
  - **`FEM1B`-specific interfacial `Zn2+`-coordinating Cys-degron claw (`His185`, `Cys186`, `His218`)**: Uniquely conserved in `SF78` `FEM1B` orthologs (absent in `FEM1A`, `FEM1C`, and *C. elegans* `FEM-1`). Coordinates two interfacial `Zn2+` ions (`GO:0008270`) that act as a molecular glue to recruit reduced `FNIP1` Cys-degron loops during reductive stress (`PMID:34562363`), gated by `BEX` pseudosubstrates and druggable by covalent `Cys186` recruiter `EN106` (`PMID:34994556`).
  - **C-terminal VHL box (`Leu597` BC-box in `597-LKCLAARAV-605`, `Pro617` `Cul2`-box in `616-IPRTLE-621`)**: Mediates selective binding to `Elongin B/C` and `Cul2`–`Rbx1` (`GO:0031462`, `PMID:15601820`), assembling into a neddylation-activated `CRL2^FEM1B` dimer (`PMID:38670995`).

## Physiological Substrates & Subcellular Pools
1. **Mitochondrial Import Gate & Reductive Stress Response (`PMID:34562363`, `PMID:39642856`)**:
   - Under reductive stress (depletion of mitochondrial complex III basal ROS), `CRL2^FEM1B` ubiquitylates reduced `FNIP1` via `Zn2+` molecular glue (`PMID:34562363`) and undergoes regulated ROS-gated recruitment to mitochondrial `TOM` complexes to degrade import-gate substrates and sustain mitochondrial protein import (`GO:0072671`, `PMID:39642856`). Per `projects/ORGANELLES.md` rule 7 (as `FEM1B` lacks `FT TRANSMEM`, `FT SIGNAL`, or `FT TRANSIT`, and its association reflects regulated ROS-gated recruitment rather than constitutive membrane tethering), mitochondrial localization stays at the root `GO:0005739` (`mitochondrion`, `ACCEPT`).
2. **Heme-Dependent `BACH1` Redox Sensing (`PMID:42086045`)**:
   - `CRL2^FEM1B` recognizes a heme-induced degron on nuclear transcription factor `BACH1` to trigger `BACH1` ubiquitylation and degradation, derepressing `SLC7A11` and protecting cells against ferroptosis (`GO:0051775`).
3. **Nuclear/Cytosolic `GLI1` and `SLBP` Turnover (`PMID:24076122`, `PMID:28118078`, `PMID:39140134`)**:
   - Directly binds `GLI1` (the mammalian homolog of *C. elegans* `TRA-1`) via its N-terminal/central ankyrin repeats and requires the C-terminal VHL-box (`Leu597`) to promote `GLI1` ubiquitylation and transcriptional suppression (`PMID:24076122`); also ubiquitylates `SLBP` (`PMID:28118078`).
4. **Over-Annotated Early Death-Receptor Overexpression Claims (`PMID:10542291`, `PMID:10623617`)**:
   - Prior to discovery of `CRL2^FEM1B` (`PMID:15601820`), `PMID:10542291` isolated `"F1Aalpha"` in a Fas cytoplasmic-tail yeast two-hybrid screen and overexpressed it to induce apoptosis; `GO:0005123`, `GO:0006915`, and `GO:1902041` are marked `MARK_AS_OVER_ANNOTATED`.

## Audit of `FEM1B-deep-research-affinage.md`
- Scored `LOW_QUALITY` for automated grounding and excluded from `ACCEPT`/`NEW`/`MODIFY` annotations and `core_functions[].supported_by`, with **two** `WRONG_STATEMENT` `source_defects`:
  1. `molecular_activity` falsely assigns `GO:0140096` (`catalytic activity, acting on a protein`) and `GO:0016874` (`ligase activity`) to non-catalytic `CRL2` substrate receptor `FEM1B`.
  2. Narrative and dated finding for `PMID:24076122` falsely assert `"Through its VHL-box, FEM1B binds and ubiquitylates the transcription factor Gli1"` / `"Fem1b directly binds Gli1 (mammalian homolog of nematode TRA-1) via its VHL-box"`, whereas `PMID:24076122` explicitly proved the opposite: C-terminal fragment `480–627` containing the VHL-box failed to co-IP `Gli1`, and VHL-box mutant `Fem1b L597A` bound `Gli1` directly just like wild-type `Fem1b` while losing `Elongin B/C`-dependent `Gli1` ubiquitylation!
