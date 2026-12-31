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
- **Expression**: Whole-mount in situ hybridization at `28 hpf` shows `atxn1a` expression in the developing brain and cerebellar anlage (`Fig. 5C`), and RT-PCR plus immunohistochemistry confirm adult cerebellar Purkinje cell layer expression [source: PMID:19085187 "Both atxn1a and atxn1b are expressed in the developing zebrafish brain and specifically in the cerebellar anlage at 28 hpf (Fig 5C)."].
- **Subcellular Localization (`GO:0005634` `IDA`)**: Consistent with retention of `Lys737` in its C-terminal `RKRRWSAPE` NLS, Flag-tagged zebrafish `Atxn1a` localizes to the nucleus in transfected COS-1 cells, mirroring human `ATXN1` and zebrafish `Atxn1b` [source: PMID:19085187 "As predicted by sequence analysis, like human ATXN1 (Klement et al., 1998) both zebrafish Atxn1a and Atxn1b localized to the nucleus of the cell while Atxn1l remained mostly cytoplasmic."].
- **Phosphorylation at `Ser741` (`P54253` `Ser775` / lit `Ser776`)**: Immunofluorescence and western blotting with the anti-P-S776 antibody (`Emamian et al., 2003`) confirmed phosphorylation of zebrafish `Atxn1a` in COS-1 cells and adult zebrafish brain lysates [source: PMID:19085187 "An anti-P-S776 antibody (Emamian et al., 2003) that cross-reacts with all three zebrafish proteins (Figure 4D) recognized phosphorylated Atxn1/Axh in zebrafish whole brain lysate (Figure 4E)."].

## 3. Summary of GO Curation Decisions (`9` Existing GOA Rows + `2` `NEW` `ISS` Rows)
- **Core (`ACCEPT` / `NEW`)**:
  - `GO:0000122` (`negative regulation of transcription by RNA polymerase II`, `IBA` from `PTN000333489`): supported by `100%` retention of the `AXH` `CIC`-binding pocket (`Val546`, `Ser557`, `Leu641`) and nuclear localization (`Lys737`).
  - `GO:0005634` (`nucleus`, `IBA`, `IDA` `PMID:19085187`, `IEA` `SL-0191`): directly confirmed experimentally and phylogenetically.
  - **`NEW` `ISS` (`with: UniProtKB:P54253`)**: `GO:0003714` (`transcription corepressor activity`) and `GO:0140297` (`DNA-binding transcription factor binding`), inferred by sequence/pocket conservation (`Val546`, `Ser557`, `Phe607`, `Trp613`, `Leu627`, `Leu641`) with human `ATXN1` (noting that `PMID:19085187` assayed nuclear localization and `Ser741` phosphorylation rather than transcriptional repression directly).
- **True but Entailed (`TOO_GENERAL`)**:
  - `GO:0006355` (`regulation of DNA-templated transcription`, `IEA` `InterPro:IPR043404`): strictly entailed by `GO:0000122`.
- **Contextual / Peripheral (`KEEP_AS_NON_CORE`)**:
  - `GO:0003682` (`chromatin binding`, `IBA`): indirect promoter recruitment via conserved `CIC`/`CBF1` complexes established in mammalian orthologs.
  - `GO:0007420` (`brain development`, `IBA` from vertebrate `PTN002667577`): orthology transfer from mouse `Atxn1`/`Atxn1l` knockout forebrain phenotypes (`PMID:28288114`), consistent with `28 hpf` cerebellar anlage expression (`PMID:19085187`) while noting no zebrafish `atxn1a` knockout has been reported yet.
- **Over-Annotated (`MARK_AS_OVER_ANNOTATED`)**:
  - `GO:0003723` (`RNA binding`, `IBA` `PTN000333489` + `IEA` `InterPro:IPR003652|IPR036096`): propagated from human `ATXN1` in vitro synthetic homopolymer bead binding (`PMID:11136710`) with no physiological RNA target in vivo.
