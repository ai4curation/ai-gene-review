# atxn1a (`UniProtKB:Q1L966`) — Curation Notes

## 1. Gene Identity, Teleost Duplication History, and Sequence Coordinates
- **ZFIN / UniProtKB**: `atxn1a` (`ZFIN:ZDB-GENE-060503-759`, `UniProtKB:Q1L966`, sequence version `1`, `781` aa).
- **PANTHER Clade & Teleost Paralogs**:
  - `atxn1a` (`Q1L966`) belongs to `PANTHER:PTHR13392:SF5` (*ATAXIN-1*; leaf `PTN000333530`, `AN92`), inside the canonical actinopterygian `SF5` clade `PTN002667594` (`AN85`, `5` leaves) alongside its teleost 3R co-ortholog `atxn1b` (`UniProtKB:E7F6Z5`, `ZFIN:ZDB-GENE-061218-2`, `827` aa) [PMID:19085187; file:interpro/panther/PTHR13392/PTHR13392-bioinformatics/RESULTS.md].
  - Zebrafish also encodes two divergent `ATXN1`-lineage paralogs in sister actinopterygian clade `PTHR13392:SF14` (`PTN007613696`: `A0A8N7UW40` `zmp:0000000926`, `546` aa, and N-terminally truncated `A0A8M6Z3B8` `LOC101886356`, `448` aa) that arose at actinopterygian duplication `PTN004419743` (`AN77`) and lost the extreme C-terminal `I[P/S]QEVK...IEGRSN` tail while retaining the `RKRR[W/F][S/T]APE` NLS/phospho-motif, plus a single `SF6` ortholog `atxn1l` (`UniProtKB:E7FB74`, `ZFIN:ZDB-GENE-090908-1`, `765` aa) [file:interpro/panther/PTHR13392/PTHR13392-bioinformatics/RESULTS.md].
- **Exact Sequence Features on `Q1L966` (`781` aa)**:
  - **Conserved `NBA` (`aa 10-18`, `ECLPPKKRE`), `0Q` at the N-Terminal Mammalian PolyQ Locus (`MSA cols 174..180`), and Intact `AXH` `CIC`-Binding Pocket (`aa 518-649`: `Val546` = `P54253` `Val590`, `Ser557` = `P54253` `Ser601`, `Phe607`/`Trp613`/`Leu627`, `Leu641` = `P54253` `Leu685`)** [PMID:19085187; file:interpro/panther/PTHR13392/PTHR13392-bioinformatics/RESULTS.md].
  - **Intact C-Terminal Autonomous NLS + Phospho-Motif (`aa 736-744`, `RKRRWSAPE`: `Lys737` = `P54253` `Lys771`, `Ser741` = `P54253` `Ser775`) and Extreme C-Terminal Tail (`IPQELK...IEGRSN`)** [file:interpro/panther/PTHR13392/PTHR13392-bioinformatics/RESULTS.md].

## 2. Experimental Characterization in Carlson et al. 2009 (`PMID:19085187`)
- **Expression**: `atxn1a` is expressed throughout embryonic brain development (`28-72 hpf`), with prominent enrichment in the cerebellar anlage at `28 hpf` (`Fig. 5C`), and across adult zebrafish brain subdivisions including the corpus cerebelli Purkinje cell layer, optic tectum, and telencephalon [PMID:19085187].
- **Subcellular Localization (`GO:0005634` `IDA`)**: Consistent with retention of `Lys737` in its C-terminal `RKRRWSAPE` NLS, HA-tagged zebrafish `Atxn1a` localizes predominantly to the nucleus in transfected COS-1 cells, mirroring human `ATXN1` and zebrafish `Atxn1b` [PMID:19085187, "Consistent with the conservation of the functional NLS sequence in their C-termini, both Atxn1a and Atxn1b localized primarily to the nucleus much like their human homolog ATXN1."].
- **Phosphorylation at `Ser741` (`P54253` `Ser775` / lit `Ser776`)**: Western blotting with the phospho-S776-specific `PN1168` antibody confirmed robust phosphorylation of zebrafish `Atxn1a` at its conserved C-terminal `RKRRWSAPE` serine in transfected cells [PMID:19085187, "Western blot analysis using PN1168 clearly detected phosphorylated zebrafish Atxn1a, Atxn1b, and Atxn1l at levels slightly higher than human ATXN1 (Figure 7)."].

## 3. Summary of GO Curation Decisions (`9` Existing GOA Rows; Conservative — Zero `NEW` Rows)
- **Core (`ACCEPT`)**:
  - `GO:0000122` (`negative regulation of transcription by RNA polymerase II`, `IBA` from `PTN000333489`): supported by `100%` retention of the `AXH` `CIC`-binding pocket (`Val546`, `Ser557`, `Leu641`) and nuclear localization (`Lys737`).
  - `GO:0005634` (`nucleus`, `IBA`, `IDA` `PMID:19085187`, `IEA` `SL-0191`): directly confirmed experimentally and phylogenetically.
- **True but Entailed (`TOO_GENERAL`)**:
  - `GO:0006355` (`regulation of DNA-templated transcription`, `IEA` `InterPro:IPR043404`): strictly entailed by `GO:0000122`.
- **Contextual / Peripheral (`KEEP_AS_NON_CORE`)**:
  - `GO:0003682` (`chromatin binding`, `IBA`): indirect promoter recruitment via conserved `CIC`/`CBF1` complexes.
  - `GO:0007420` (`brain development`, `IBA` from vertebrate `PTN002667577`): consistent with embryonic cerebellar anlage expression (`PMID:19085187`) and mouse `Atxn1`/`Atxn1l` loss-of-function brain phenotypes (`PMID:28288114`), peripheral to core molecular corepression.
- **Over-Annotated (`MARK_AS_OVER_ANNOTATED`)**:
  - `GO:0003723` (`RNA binding`, `IBA` `PTN000333489` + `IEA` `InterPro:IPR003652|IPR036096`): propagated from human `ATXN1` in vitro synthetic homopolymer bead binding (`PMID:11136710`) with no physiological RNA target in vivo.
- **Note on `NEW` Terms**: Kept conservative with no `NEW` MF annotations on `atxn1a` because direct zebrafish `Cic` binding / reporter repression has not yet been biochemically assayed on `Q1L966` (captured as a `suggested_experiment`).
