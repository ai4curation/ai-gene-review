# atxn1l (`UniProtKB:E7FB74`) — Curation Notes

## 1. Gene Identity, Evolutionary Transition State in `SF6`, and Sequence Coordinates
- **ZFIN / UniProtKB**: `atxn1l` (`ZFIN:ZDB-GENE-090908-1`, `UniProtKB:E7FB74`, sequence version `2`, `765` aa).
- **PANTHER Clade**: `PANTHER:PTHR13392:SF6` (*ATAXIN-1-LIKE*; leaf `PTN001001934`, `AN41`), the single zebrafish ortholog of mammalian `ATXN1L` / `BOAT1` (`P0C7T5` / `P0C7T6`) descending from the Euteleostomi `SF6` speciation root `PTN002667583` (`AN4`, `20` leaves) [PMID:19085187; file:interpro/panther/PTHR13392/PTHR13392-bioinformatics/RESULTS.md].
- **Unique Stepwise Motif Evolution Captured by `E7FB74` (`765` aa)**:
  1. **Conserved `SF6`-Type `NBA` (`aa 10-18`, `ECLPPKKRD`) and `0Q` at the N-Terminal Mammalian PolyQ Locus** (carries a short `5Q` run much further C-terminal in an unaligned disordered linker at `aa 419-423`) [file:interpro/panther/PTHR13392/PTHR13392-bioinformatics/RESULTS.md].
  2. **Conserved `AXH` `CIC`-Binding Pocket (`aa 483-615`)**: Retains `Val511` (`P54253` `Val590`), `Ser522` (`P54253` `Ser601`), invariant deep core `Phe573`/`Trp579`/`Leu593`, and conservative branched aliphatic `Val607` (`P54253` `Leu685`; `Ile580` in human `P0C7T5`) [file:interpro/panther/PTHR13392/PTHR13392-bioinformatics/RESULTS.md].
  3. **Intermediate C-Terminal Motif (`SQRRWSAPG`, `aa 714-722`) — Lost NLS `Lys771` (`Gln715`) BEFORE Amniote Loss of Phospho-Site `Ser775` (`Ser719`)**:
     - Like all `20/20` `SF6` proteins, `E7FB74` has already substituted the essential autonomous NLS basic residue `Lys771` -> `Gln715` (`SQRRWSAPG`).
     - Unlike mammalian `ATXN1L` (`Pro649` in `AQACWPAPS` on `P0C7T5`; `Pro647` on `P0C7T6`), all `3` actinopterygian `SF6` proteins (`DANRE` `E7FB74` `Ser719`, `ORYLA` `A0A3B3HIU4` `Ser769`, `LEPOC` `W5MA31` `Ser637`) retain both the upstream `Arg-Arg` kinase recognition determinants and the `Ser719` phospho-acceptor! Combined with basal chordate `BRAFL` `A0A9J7LAW6` (`RKRRWSAPE`), this proves that `RKRRWSAPE` was ancestral to the vertebrate `ATXN1`/`ATXN1L` duplication: `Lys771` -> `Gln` occurred on the `SF6` stem (`PTN002667583`), whereas `Ser775` -> `Pro` occurred later within amniote/mammalian `SF6` [PMID:19085187; file:interpro/panther/PTHR13392/PTHR13392-bioinformatics/RESULTS.md].

## 2. Experimental Characterization in Carlson et al. 2009 (`PMID:19085187`)
- **Expression**: RT-PCR on pooled adult zebrafish cerebella and anti-ATXN1 immunohistochemistry demonstrate `atxn1l` transcript expression in the adult zebrafish cerebellum (`Figure 4C`) [source: PMID:19085187 "By this analysis, atxn1, atxn1b, and atxn1l transcripts were detected in the adult zebrafish cerebellum (Figure 4C)."].
- **Cytoplasmic Solo Overexpression vs `ATXN1`-Mediated Nuclear Co-Transport (`GO:0005737` `IDA` vs `GO:0005634` `IBA`/`IEA`)**:
  - Because `E7FB74` lacks the autonomous C-terminal NLS lysine (`Gln715`), Flag-tagged zebrafish `atxn1l` expressed alone in COS-1 cells localizes predominantly to the cytoplasm (`GO:0005737`, `Figure 3B`) [source: PMID:19085187 "As shown previously, zebrafish atxn1l transfected by itself was predominately cytoplasmic (Figure 3B)."].
  - Co-expression with human `ATXN1` shifts zebrafish `atxn1l` into the nucleus (`GO:0005634`, `Figure 3D`), matching human `ATXN1L` nuclear co-import where native `CIC` corepressor complexes act [source: PMID:19085187 "Like human ATXN1L, when zebrafish atxn1l was cotransfected with human ATXN1, the protein localized to the nucleus (Figure 3D)."].
- **Direct Experimental Verification of `Ser719` Phosphorylation**:
  - Immunofluorescence in COS-1 cells and western blotting with anti-P-S776 antibody (`Emamian et al., 2003`) directly detected phosphorylated Flag-tagged zebrafish `Atxn1l` (`Figure 4D`) as well as endogenous phosphorylated `Atxn1/Axh` in adult zebrafish whole brain lysate (`Figure 4E`) [source: PMID:19085187 "An anti-P-S776 antibody (Emamian et al., 2003) that cross-reacts with all three zebrafish proteins (Figure 4D) recognized phosphorylated Atxn1/Axh in zebrafish whole brain lysate (Figure 4E)."].

## 3. Summary of GO Curation Decisions (`9` Existing GOA Rows + `2` `NEW` `ISS` Rows)
- **Core (`ACCEPT` / `NEW`)**:
  - `GO:0000122` (`negative regulation of transcription by RNA polymerase II`, `IBA` `PTN000333489`): conserved `AXH` `CIC`-binding pocket (`Val511`, `Ser522`, `Val607`) and nuclear co-import with `ATXN1`.
  - `GO:0005634` (`nucleus`, `IBA` `is_active_in` + `IEA` `SL-0191`): active nuclear compartment upon co-import with `ATXN1`/`CIC` partners (`PMID:19085187` `Figure 3D`).
  - **`NEW` `ISS` (`with: UniProtKB:P0C7T5`)**: `GO:0003714` (`transcription corepressor activity`) and `GO:0140297` (`DNA-binding transcription factor binding`), inferred from conserved `AXH` `CIC`-binding pocket residues (`Val511`, `Ser522`, `Phe573`, `Trp579`, `Leu593`, `Val607`) with human `ATXN1L` (noting `PMID:19085187` assayed nuclear co-import and `Ser719` phosphorylation rather than transcriptional repression directly).
- **True but Entailed (`TOO_GENERAL`)**:
  - `GO:0006355` (`regulation of DNA-templated transcription`, `IEA` `InterPro:IPR043404`).
- **Contextual / Peripheral (`KEEP_AS_NON_CORE`)**:
  - `GO:0005737` (`cytoplasm`, `IDA` `PMID:19085187`): genuine cytoplasmic pool when overexpressed uncomplexed due to `Gln715` NLS substitution, peripheral to nuclear corepression.
  - `GO:0003682` (`chromatin binding`, `IBA`) and `GO:0007420` (`brain development`, `IBA` transferred from mouse `Atxn1`/`Atxn1l` knockout forebrain phenotypes in `PMID:28288114`, noting no zebrafish `atxn1l` knockout has been reported yet).
- **Over-Annotated (`MARK_AS_OVER_ANNOTATED`)**:
  - `GO:0003723` (`RNA binding`, `IBA` + `IEA`): propagated from `ATXN1` in vitro homopolymer assays with zero experimental support in `SF6`.
