# Atxn1l (`UniProtKB:P0C7T6`) — Curation Notes

## 1. Gene Identity, Sequence Architecture, and Essential In Vivo Role
- **MGI / UniProtKB**: `Atxn1l` (`MGI:3694797`, `UniProtKB:P0C7T6`, sequence version `1`, `687` aa; alias `Boat1`).
- **PANTHER Clade**: `PANTHER:PTHR13392:SF6` (*ATAXIN-1-LIKE*; leaf `PTN000333500`), one-to-one Euarchontoglires ortholog of human `ATXN1L` (`P0C7T5`, `92.4%` identity over `660` aligned columns) [file:genes/mouse/Atxn1l/Atxn1l-phylo.yaml; file:interpro/panther/PTHR13392/PTHR13392-bioinformatics/RESULTS.md].
- **Key Sequence Coordinates on `P0C7T6` (`687` aa)**:
  - **Conserved `NBA` (`aa 10-18`, `ECLPPKKRD`) and `AXH` `CIC`-Binding Pocket (`aa 455-586`: `Val483` = `P54253` `Val590`, `Ser494` = `P54253` `Ser601`, `Ile578` = `P54253` `Leu685`)** [file:interpro/panther/PTHR13392/PTHR13392-bioinformatics/RESULTS.md].
  - **Lacks N-Terminal `polyQ` (`0Q`), Autonomous C-Terminal NLS (`Gln643` at `P54253` `Lys771`), and `14-3-3`/`RBM17` Phospho-Motif (`Pro647` in `AQACWPAPS` at `P54253` `Ser775`)** [file:interpro/panther/PTHR13392/PTHR13392-bioinformatics/RESULTS.md].
- **Genetic & Biochemical Function in Mouse**:
  - Unlike `Atxn1-/-` mice (viable and fertile), constitutive `Atxn1l-/-` (`MGI:5301616`) mice exhibit `>50%` perinatal lethality from defective lung alveolarization, abdominal wall (`omphalocele`), and hydrocephalus phenotypes caused by destabilization of Capicua (`Cic`), derepression of `Etv1`/`Etv4`/`Etv5`, and downstream `Mmp9` overexpression in alveolar macrophages [PMID:22014525].
  - Double `Atxn1-/-;Atxn1l-/-` mice are synthetically embryonic/perinatally lethal with severe hydrocephalus and profound `Cic` loss, while conditional forebrain/hypothalamic/PVH deletion (`Emx1-Cre`, `Otp-Cre`, `Sim1-Cre`) causes cortical layer 2-4 pyramidal maturation defects, learning/memory deficits, hyperactivity, and social behavior impairments that phenocopy `Cic` deletion [PMID:28288114].
  - Conversely, `Atxn1l` duplication in `Sca1[154Q/2Q]` knock-in mice suppresses SCA1 neuropathology by competitively displacing polyQ-expanded `Atxn1` from native `Cic` complexes [PMID:17322884].

## 2. Sign-Inverted MGI Annotation on Hematopoietic Stem Cell Proliferation (`PMID:23555280`)
- **Existing Row [26]**: `GO:1902035` (`positive regulation of hematopoietic stem cell proliferation`), `IMP`, `PMID:23555280`, `with: MGI:5301616` (`Atxn1ltm1Hzo`).
- **Full-Text Verification (`PMID:23555280`, Kahle et al. 2013 *PLoS Genetics*)**:
  - `Atxn1l-/-` (`MGI:5301616`) mice have *expanded* HSC pools, faster 5-FU hematopoietic repopulation, higher BrdU/Ki-67 cycling, and reduced quiescence; reciprocally, retroviral `Atxn1l` overexpression *reduces* colony formation!
  - Verbatim quotes in `PMID:23555280`:
    - `"We discovered that Atxn-1L is a strong negative regulator of hematopoietic stem cells, as knock-out mice exhibit greater numbers of more active stem cells."`
    - `"Stem and progenitor cells over-expressing Atxn1L generated fewer colonies compared to cells transduced with an empty vector control (P<0.01) (Figure 4C), consistent with a role for Atxn1L in negatively regulating HSC proliferation."`
- **Action**: **`MODIFY`** -> `proposed_replacement_terms: [{id: GO:1902034, label: negative regulation of hematopoietic stem cell proliferation}]` + structured `source_defects` (`resource: MGI`, `defect_type: WRONG_TERM`, `requested_change: REPOINT`, `asserted_value: GO:1902035`, `corrected_value: GO:1902034`, `corrected_label: negative regulation of hematopoietic stem cell proliferation`, `cause: OTHER`, `confidence: CONFIRMED`). Curators inverted the mutant loss-of-function hyperproliferation phenotype into a positive regulatory annotation!

## 3. Summary of Remaining GO Curation Decisions
- **Core (`ACCEPT` / `NEW`)**: `GO:0000122` (`negative regulation of transcription by RNA polymerase II`, `ACCEPT` on `IBA` and `IGI` rows `PMID:20628574`, `PMID:22014525`), `GO:0005634` (`nucleus`, `ACCEPT`), `GO:0005654` (`nucleoplasm`, `ACCEPT`), plus **`NEW`** `GO:0003714` (`transcription corepressor activity`) and **`NEW`** `GO:0140297` (`DNA-binding transcription factor binding`).
- **True but Entailed (`TOO_GENERAL`)**: `GO:0006355` (`regulation of DNA-templated transcription`).
- **Contextual / Peripheral (`KEEP_AS_NON_CORE`)**: `GO:0003682` (`chromatin binding`), `GO:0005730` (`nucleolus`), `GO:0007420` (`brain development`), `GO:0007612` (`learning`), `GO:0007613` (`memory`), `GO:0035176` (`social behavior`), and `GO:0048286` (`lung alveolus development`, `IMP`/`IGI` `PMID:22014525`).
- **Over-Annotated (`MARK_AS_OVER_ANNOTATED`)**:
  - `GO:0003723` (`RNA binding`, `IBA` + `IEA`): propagated from `ATXN1` in vitro homopolymer assays with no experimental support on `ATXN1L`/`Atxn1l`.
  - `GO:0030198` (`extracellular matrix organization`, `IMP` `PMID:22014525`): indirect 3-step downstream consequence of nuclear `Cic` destabilization -> `Etv4` transcriptional derepression -> alveolar macrophage `Mmp9` overexpression (`Atxn1l` does not directly organize ECM).
  - `GO:0030425` (`dendrite`, `IEA` `UniProtKB-SubCell:SL-0283`): peripheral cytoplasmic staining outside nuclear site of corepressor action.
  - `GO:0031208` (`POZ domain binding`, `IPI` `PMID:37261953` `with: PR:Q6GQW0`): `PMID:37261953` screened a `552`-aa N-terminal `Btbd11` bait (`ankyrin` + disordered + `66`-aa `BTB/POZ`) in a commercial Y2H screen without mapping binding to the POZ domain.
- **Removed (`REMOVE`)**: `2` bare `GO:0005515` (`protein binding`, `IPI`) rows per repository protein-binding policy.
