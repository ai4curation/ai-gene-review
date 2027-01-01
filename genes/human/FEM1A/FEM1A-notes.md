# FEM1A (human, UniProtKB:Q9BSK4) — Research & Curation Notes

## Architecture and Family Placement (`PANTHER:PTHR24173:SF12`)
- Human `FEM1A` (`UniProtKB:Q9BSK4`, 669 aa, sequence version 1; also termed `EPRAP`) is a `CRL2` (`Cul2`–`Rbx1`–`Elongin B/C`) VHL-box substrate-recognition receptor (`PANTHER:PTHR24173:SF12`, Clade I of `PANTHER:PTHR24173`).
- Verified sequence determinants in `UniProtKB:Q9BSK4` (`sv=1`):
  - N-terminal ankyrin-repeat solenoid carrying the conserved C-degron-coordinating aspartate dyad **`Asp77`** (`76-FDGET-80`) and **`Asp126`** (`125-FDGH-128`), which form a semi-open basic Arg/C-degron binding pocket selective for C-terminal `-K/R-X-R` and `-K/R-X-X-R` motifs [source: PMID:33398168 "Our structural research, complemented by binding assays and global protein stability (GPS) analyses, demonstrates that FEM1A/C and FEM1B selectively target distinct classes of Arg/C-degrons."].
  - Lacks `FEM1B`'s interfacial `Zn2+`-coordinating Cys-degron triad (`His185`/`Cys186`/`His218` in `Q9UK73` correspond to `Thr185`/`Ala186`/`Pro218` in `Q9BSK4`).
  - C-terminal VHL box comprising the BC-box hydrophobic anchor **`Leu639`** (`639-LQCLAARAL-647`) and `Cul2`-box **`Pro659`** (`658-IPEDLE-663`), mediating assembly into `CRL2^FEM1A` (`GO:0031462`).

## Physiological Substrates & Contextual Signaling Roles
1. **DesCEND Arg/C-degron Proteolysis & `SLBP` Cell-Cycle Turnover (`PMID:29779948`, `PMID:33398168`, `PMID:33398170`, `PMID:28118078`)**:
   - `CRL2^FEM1A` recognizes exposed C-terminal arginine degrons (`-K/R-X-R`, `-K/R-X-X-R`, e.g., `SIL1`, `OR51B2`) for ubiquitin-dependent proteasomal degradation (`GO:0140627`, `GO:0043161`) and collaborates with `FEM1B`, `FEM1C`, and `SCF^Cyclin F` to ubiquitylate and degrade `SLBP` [source: PMID:28118078 "We provide evidence that FEM1A, FEM1B, and FEM1C interact with and mediate the degradation of SLBP."].
2. **Macrophage `EP4` (`PTGER4`)–`NFKB1` p105 Anti-Inflammatory Axis vs. Microglial Context (`PMID:16424369`, `PMID:18270204`, `PMID:26439841`, `PMID:27315781`, `PMID:27799315`)**:
   - In human and mouse macrophages, cytoplasmic `FEM1A`/`EPRAP` binds the C-terminal cytoplasmic tail of prostaglandin E2 receptor `EP4` (`PTGER4`, `GO:0031867`) and interacts with `NFKB1` p105 to inhibit `LPS`-induced p105 phosphorylation/processing and attenuate macrophage inflammatory activation (`GO:0050728`) [PMID:16424369; PMID:18270204]. Conversely, in brain microglia (`Fem1a-/-` mice), `EPRAP` promotes `MKK4`-dependent microglial cytokine production (`PMID:27315781`), explaining the context-dependent `ISS` annotation to `GO:0050729`.
3. **Subcellular Localization (`PMID:16424369`, `PMID:19406122`, HPA `GO_REF:0000052`)**:
   - Cytosolic (`GO:0005829`) and nucleoplasmic (`GO:0005654`) pools support `CRL2^FEM1A` and `SLBP` turnover; striated/cardiac muscle mitochondrial localization (`GO:0005739`) is demonstrated by immunofluorescence, immunogold EM, and fractionation in `PMID:19406122` (retained as `KEEP_AS_NON_CORE` per `projects/ORGANELLES.md`). Uncorroborated single-source HPA antibody Golgi staining (`GO:0005794`, `GO_REF:0000052`) lacks independent orthogonal support (`UNDECIDED`).

## Audit of `FEM1A-deep-research-affinage.md`
- Scored `LOW_QUALITY` for automated grounding and excluded from `ACCEPT`/`NEW`/`MODIFY` annotations and `core_functions[].supported_by`, with **three** `WRONG_STATEMENT` `source_defects`:
  1. `molecular_activity` falsely assigns `GO:0140096` (`catalytic activity, acting on a protein`) and `GO:0016874` (`ligase activity`) to non-catalytic `CRL2` substrate adaptor `FEM1A`.
  2. `partners` falsely lists paralogs `FEM1B` and `FEM1C` as physical interaction partners of `FEM1A` (`- **partners:** SLBP, CUL2, FEM1B, FEM1C, EP4 (PTGER4)`), conflating parallel `CRL2` adaptors assayed side-by-side in `PMID:28118078`/`PMID:33398168` with physical complex partners.
  3. Dated finding for `PMID:11733146` conflates Krakow et al. (2001)'s misnamed `FEM1C` clone (`617 amino acid protein` at `5q23.1`, which is `UniProtKB:Q96JP0` `FEM1C`!) with `FEM1A` (`669 aa` at `19p13.3`), producing the chimeric statement `"Human FEM1A encodes a 617 amino acid protein containing six N-terminal ankyrin repeat elements, maps to chromosome 19p13.3 (5q23.1)"`.
