# fem-1 (worm, UniProtKB:P17221) — Research & Curation Notes

## Architecture and Founding Clade Role (`PANTHER:PTHR24173:SF85`)
- *Caenorhabditis elegans* `FEM-1` (`UniProtKB:P17221`, `WB:WBGene00001411`, 656 aa, sequence version 1) is the founding member of the metazoan `FEM-1`/`FEM1A`/`FEM1B`/`FEM1C` `CRL2` VHL-box substrate-receptor clade (`PANTHER:PTHR24173:SF85`).
- Verified sequence determinants in `UniProtKB:P17221` (`sv=1`):
  - N-terminal ankyrin-repeat solenoid containing `Asp133` (homologous to human `FEM1C` `Asp126`, verified genetically in *C. elegans* `fem-1(Asp133His)` knock-in worms in `PMID:36336956`) and direct binding surfaces for the N-terminal scaffold domain (`NTD`) of PP2C phosphatase `FEM-2` (`PMID:23760267`) and `TRA-1` (`PMID:17609115`).
  - C-terminal VHL box comprising BC-box hydrophobic anchor **`Leu622`** (`622-LAGLVANAM-630`) and `Cul2`-box **`Pro646`** (`645-MPLELR-650`), mediating interaction with `ELC-1` (`Elongin C`) and `CUL-2` in the `CBC^FEM-1` (`CUL-2`–`ELC-1`–`ELB-1`–`FEM-1`–`FEM-2`–`FEM-3`) E3 ubiquitin ligase holoenzyme [PMID:17609115].

## Core Biological Functions
1. **`CBC^FEM-1` (`CUL-2`) Ubiquitylation and Proteasomal Degradation of `TRA-1` in Somatic and Germline Male Sex Determination (`PMID:6541600`, `PMID:2317869`, `PMID:17609115`, `PMID:23760267`)**:
   - Loss-of-function `fem-1` mutations feminize both XO and XX animals into fertile females (`PMID:6541600`), demonstrating an essential requirement in male somatic sex determination (`GO:0019102`), male germline sex determination (`GO:0019100`), and hermaphrodite germline spermatogenesis (`GO:0042006`).
   - Starostina et al. (2007) (`PMID:17609115`) resolved the molecular mechanism: `FEM-1` is the substrate-recognition subunit of a `CUL-2`-based E3 ubiquitin ligase complex (`CBC^FEM-1`, `GO:0031462`), assisted by cofactors `FEM-2` and `FEM-3`, that ubiquitylates and targets the Gli-family repressor `TRA-1A` for proteasomal degradation (`GO:0043161`).
2. **Conserved Degradation of Histone mRNA Regulator `CDL-1` (`SLBP`) & Synaptic Proteostasis (`PMID:28118078`, `PMID:36336956`)**:
   - `FEM-1` binds *C. elegans* `SLBP` ortholog `CDL-1` and downregulates `CDL-1` protein levels in oocytes (`PMID:28118078`), and knock-in `fem-1(Asp133His)` alters cholinergic synaptic transmission (`PMID:36336956`).

## Audit of Upstream GOA & WormBase Gene Description Defects
1. **ComplexPortal `GO:0008287` (`protein serine/threonine phosphatase complex`, `IDA`, `PMID:23760267`) & Cytosolic Localization (`GO:0005829`, `IC`)**:
   - Zhang et al. (2013) (`PMID:23760267`) crystallized `FEM-2` and showed its non-catalytic N-terminal domain scaffolds `FEM-1` and `FEM-3` without directly regulating `FEM-2` phosphatase activity; functionally for `FEM-1`, `FEM-1`/`FEM-2`/`FEM-3` operates as the substrate-recognition/cofactor module of the `CBC^FEM-1` `CUL-2` E3 ubiquitin ligase (`GO:0031462`, `PMID:17609115`). Marked `MODIFY` -> `GO:0031462` for `FEM-1` curation, with `source_defects` (`resource: COMPLEX_PORTAL`, `confidence: PROBABLE`, `requested_change: CHECK`) asking upstream Complex Portal curators to check whether `GO:0031462` should be added alongside `GO:0008287` (since `FEM-2` genuinely contains a catalytic PP2C phosphatase subunit) rather than strictly replacing it.
   - `NEW GO:0005829` (`cytosol`) is authored with `IC` (Inferred by Curator) from `FEM-1`'s soluble 656-aa sequence lacking transmembrane/signal features (`PMID:2317869`) plus soluble cytosolic `CBC^FEM-1` CRL2 complex composition (`PMID:17609115`), rendering `GO:0005737` (`cytoplasm`) `TOO_GENERAL` per `projects/CYTOPLASM.md`.
2. **Epistatic Background Over-Annotations from `PMID:15342467` (`GO:0010468`, `GO:1905936`)**:
   - Ciosk et al. (2004) (`PMID:15342467`) studied `ATX-2` translational control and used feminized `fem-1(hc17)` worms solely as an epistatic genetic background to test `atx-2(RNAi)` germline phenotypes; marked `MARK_AS_OVER_ANNOTATED`.
3. **WormBase Hand-Written Gene Description (`fem-1-deep-research-wormbase.md`)**:
   - Scored `DISPUTED` with two `source_defects`:
     - `OUTDATED_STATEMENT`: `"FEM-1 is widely expressed and functions as a second messenger in the sex determination pathway, connecting the membrane protein TRA-2A to the transcription factor TRA-1A which it negatively regulates"` — pre-2007 model superseded by `PMID:17609115`, which proved `FEM-1` is the VHL-box substrate-recognition subunit of the `CBC^FEM-1` (`CUL-2`–`ELC-1`–`ELB-1`) E3 ubiquitin ligase complex that degrades `TRA-1`.
     - `WRONG_STATEMENT`: `"The fem-1 gene encodes an ankyrin repeat-containing protein orthologous to human FEM1A"` — `fem-1` (`SF85`) is co-orthologous to all three vertebrate paralogs `FEM1A`, `FEM1B`, and `FEM1C` (`PMID:28118078`, `PANTHER:PTHR24173`), not solely `FEM1A`.
