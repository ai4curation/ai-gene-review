# Curation Notes for Caenorhabditis elegans mca-3 (UniProtKB:Q95XP5)

## 1. Gene Identity and Phylogenetic Placement in PANTHER:PTHR24093
- **Gene / Locus / UniProt**: `mca-3` (`cup-7`, `Y67D8C.10b`, `WB:WBGene00003153`, `UniProtKB:Q95XP5`, sequence version `1`, 1234 aa).
- **PANTHER 19.0 Subfamily & Clade**: Classified in `PANTHER:PTHR24093:SF369` (`CALCIUM-TRANSPORTING ATPASE`, leaf `PTN000643936`), nested inside the **Eumetazoa/Bilateria/Nematoda plasma-membrane PMCA lineage** (`PTN001184744` -> `PTN001184751` -> `PTN000643847` -> `PTN001184772`), in direct phylogenetic contrast to fungal vacuolar `PMC1` (`PTN002515583`), which shares the paraphyletic PANTHER subfamily label `SF369`.
- **Conserved Catalytic, Single-Site-II, and C-Terminal CaMBD Residues**: Native sequence analysis (`interpro/panther/PTHR24093/PTHR24093-bioinformatics/RESULTS.md`) confirms complete retention of the metazoan PMCA architecture:
  - A-domain dephosphorylation loop: `214-TGES-217` (`Glu216`).
  - TM4 Site II Ca2+ ligand: `PEGLP` (`Glu390`, homologous to `Glu433` in human `ATP2B1`).
  - P-domain 4-aspartylphosphate active site: `DKTGTLT` (`Asp432`, homologous to `Asp475` in human `ATP2B1`).
  - P-domain Mg2+-coordinating dyad: `TGDGTND` (`Asp765`/`Asp769`).
  - TM6 Site II Ca2+ dyad: `WVNLIMD` (`Asn859`/`Asp863`, homologous to `Asn891`/`Asp895` in human `ATP2B1`).
  - C-terminal autoinhibitory calmodulin-binding anchor tryptophan: `Trp1070` (`WVRGLTR`, homologous to `Trp1107` in human `ATP2B1`).

## 2. Key Literature Synthesis & Existing Annotation Decisions
- **Somatic Plasma-Membrane Ca2+ Extrusion & Coelomocyte Clathrin-Mediated Endocytosis**:
  - Among the three *C. elegans* plasma-membrane Ca2+-ATPases (`mca-1`, `mca-2`, `mca-3`), `mca-3` is broadly expressed in body-wall muscle, nervous system, intestine, hypodermis, and scavenger coelomocytes, and is the only *C. elegans* PMCA essential for embryonic/larval viability ([PMID:17343680], [file:genes/worm/mca-3/mca-3-deep-research-wormbase.md]).
  - Viable hypomorphic `mca-3` (`cup-7`) alleles isolated in coelomocyte uptake-defective screens ([PMID:11560892]) disrupt early clathrin-mediated endocytosis by failing to clear submembranous Ca2+, causing mislocalization of PIP2, clathrin, and RME-1; crucially, lowering extracellular/cytosolic Ca2+ rescues the endocytic defect ([source: PMID:17343680 "This defect in endocytosis in the coelomocytes can be reversed by lowering calcium. Together, these data support a function for PMCAs in the regulation of endocytosis in the C. elegans coelomocytes."]).
- **Annotation Judgements**:
  - Core enzymatic/transport/compartment rows (`GO:0005388`, `GO:0005524`, `GO:0016887`, `GO:0005886`, `GO:0070588`, `GO:0051480`, `GO:0051481`) are `ACCEPT`ed; `GO:0006816` (`calcium ion transport`, IMP [PMID:17343680]) is refined via `MODIFY` to `GO:0070588` (`calcium ion transmembrane transport`, already carried on this gene).
  - Generic `GO:0000166` (`nucleotide binding`) and `GO:0016020` (`membrane`) IEA rows are `TOO_GENERAL`.
  - `GO:0045807` (`positive regulation of endocytosis`), `GO:0009792` (`embryo development ending in birth or egg hatching`), and `GO:0002119` (`nematode larval development`) are retained as `KEEP_AS_NON_CORE` physiological roles of somatic Ca2+ clearance, whereas `GO:0006897` (`endocytosis` from the pre-cloning `cup-7` forward screen [PMID:11560892]), `GO:0040010` (`positive regulation of growth rate`), and `GO:0040017` (`positive regulation of locomotion`) are marked `MARK_AS_OVER_ANNOTATED` because MCA-3 is a plasma-membrane Ca2+ pump whose loss causes secondary Ca2+-toxicity defects in endocytosis, growth, and muscle coordination rather than acting as a structural endocytic component or dedicated growth/locomotion regulator.

## 3. External MOD Description Audit (`mca-3-deep-research-wormbase.md`)
- WormBase's hand-written description accurately summarizes tissue expression (`mca-3::gfp` in body wall muscle, nervous system, intestine, and coelomocytes), plasma-membrane `MCA-3::GFP` localization, and requirements in early coelomocyte endocytosis, locomotion, and embryonic/larval development, but contains an outdated homology hedge (`"by homology, MCA-3 is predicted to function as a molecular pump that couples ATP hydrolysis to extrusion of cytosolic Ca2+"` despite in vivo Ca2+-rescue demonstration in [PMID:17343680]), a minor typographical error (`"coelomoycte"`), and no inline citations (recorded in `reference_review.source_defects`).
