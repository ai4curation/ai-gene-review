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
- **Expression**: Broadly expressed during early zebrafish embryogenesis, becoming enriched in the developing brain by `48-72 hpf`, and maintained across adult brain regions including the cerebellum [PMID:19085187].
- **Cytoplasmic Solo Overexpression vs `ATXN1`-Mediated Nuclear Co-Transport (`GO:0005737` `IDA` vs `GO:0005634` `IBA`)**:
  - Because `E7FB74` lacks the autonomous C-terminal NLS lysine (`Gln715`), HA-tagged zebrafish `Atxn1l` expressed alone in COS-1 cells localizes predominantly to the cytoplasm (`GO:0005737`), just like human `ATXN1L` (`Gln645`) [PMID:19085187, "Consistent with this sequence similarity, zebrafish Atxn1l as well as human ATXN1L localized predominantly to the cytoplasm when transfected into COS-1 cells."].
  - Co-expression with human `ATXN1` or zebrafish `Atxn1b` (and partially `Atxn1a`) shifts `Atxn1l` into the nucleus via NBA/AXH heterooligomerization (`GO:0005634`, site of native `CIC` corepressor function) [PMID:19085187, "Similar to the ability of human ATXN1 to transport human ATXN1L to the nucleus, human ATXN1, as well as zebrafish Atxn1b, localized zebrafish Atxn1l largely to the nucleus (Figure 6B)."].
- **Direct Experimental Verification of `Ser719` Phosphorylation**:
  - Western blotting with anti-phospho-S776 antibody `PN1168` directly detected phosphorylated zebrafish `Atxn1l`, and alkaline phosphatase treatment abolished the `PN1168` signal, proving `Ser719` is genuinely phosphorylated in cells [PMID:19085187, "Western blot analysis using PN1168 clearly detected phosphorylated zebrafish Atxn1a, Atxn1b, and Atxn1l at levels slightly higher than human ATXN1 (Figure 7)."].

## 3. Summary of GO Curation Decisions (`9` Existing GOA Rows)
- **Core (`ACCEPT`)**:
  - `GO:0000122` (`negative regulation of transcription by RNA polymerase II`, `IBA` `PTN000333489`): conserved `AXH` `CIC`-binding pocket (`Val511`, `Ser522`, `Val607`) and nuclear co-import with `Atxn1a`/`Atxn1b`.
  - `GO:0005634` (`nucleus`, `IBA` `is_active_in` + `IEA` `SL-0191`): active nuclear compartment when complexed with `Atxn1`/`Cic` partners (explicitly documenting `Gln715` loss of *autonomous* NLS via `ResidueClaim` on `PANTHER:PTHR13392#cterm_nls_lys771` while `Val511`, `Ser522`, and `Ser719` are `RETAINED`).
- **True but Entailed (`TOO_GENERAL`)**:
  - `GO:0006355` (`regulation of DNA-templated transcription`, `IEA` `InterPro:IPR043404`).
- **Contextual / Peripheral (`KEEP_AS_NON_CORE`)**:
  - `GO:0005737` (`cytoplasm`, `IDA` `PMID:19085187`): genuine cytoplasmic pool when uncomplexed due to `Gln715` NLS substitution, peripheral to nuclear corepression.
  - `GO:0003682` (`chromatin binding`, `IBA`) and `GO:0007420` (`brain development`, `IBA`).
- **Over-Annotated (`MARK_AS_OVER_ANNOTATED`)**:
  - `GO:0003723` (`RNA binding`, `IBA` + `IEA`): propagated from `ATXN1` in vitro homopolymer assays with zero experimental support in `SF6`.
