# Curation Notes: *Caenorhabditis elegans* `atx-3` (`UniProtKB:O17850`, `WB:WBGene00006446`)

## 1. Sequence Architecture & Family Placement (`PANTHER:PTHR14159`)
- **Leaf & Subfamily**: `PTN000366365` in `PANTHER:PTHR14159:SF0` (*ATAXIN-3-RELATED*), 317 aa (`sequence_version: 1`, `CRC64: 31798FD62667FB19`).
- **Josephin Protease Domain (`7..178`)**: Conserves oxyanion-hole `Gln15`, catalytic triad `Cys20`, `His117`, `Asn132`, and S1 ubiquitin-binding hydrophobic patch `Ile75` and `Phe85` (aromatic conservative substitution for human `Trp87`), while the α2–α3 hairpin positions aligning to human `Arg59/Thr60` are gapped (`-(-)/-(-)` in `survey.tsv`).
- **C-Terminal UIMs & CDC-48-Binding Motif**: Contains two canonical UIMs (`218..234:DSQEEKDLAIAFAMSME` and `247..262:EIDEENLRKAIELSQA`; Ser232 and Ser260 required for full activity in `PMID:17234717`) and a validated basic VCP/CDC-48-binding motif `296..299:RRDR` (`R=3, RK=3`, mutated `RRDR->HNHH` in `PMID:21317884` to abolish `CDC-48.1`/`CDC-48.2` binding).
- **Polyglutamine Tract**: Absent (`max_polyq=2`, `max_2Q`); transmembrane hydropathy absent (`max_kd19=0.858` at `149..167`).

## 2. Audit of External Deep-Research Source (`atx-3-deep-research-wormbase.md`)
- **Source**: Hand-written WormBase `MOD_provided_gene_description` for `WB:WBGene00006446` served via Alliance of Genome Resources.
- **Audit**: `relevance: HIGH`, `correctness: VERIFIED`, with an `OUTDATED_STATEMENT` `source_defect` (`WORMBASE`). All statements in the WormBase paragraph accurately summarize the 2007 initial characterization (`PMID:17234717` — in vitro polyubiquitin DUB activity, `ATX-3::GFP` expression across stages/tissues, cytoplasmic > nuclear localization, basal viability of deletion alleles, and microarray deregulation of UPS/motility/signaling genes) plus early RNAi embryonic-lethality reports. However, it predates and omits:
  1. `PMID:19545544` (2009): physical `ATX-3`/`CDC-48.1`/`CDC-48.2`/`UBXN-5` trimolecular complex and 25 °C uncoordinated phenotype.
  2. `PMID:21317884` (2011): `ATX-3`/`CDC-48.1`/`UFD-2` complex, `296RRDR299` motif mutagenesis, and 50% `daf-16`-dependent lifespan extension in `cdc-48.1; atx-3` double mutants.
  3. `PMID:21526185` (2011): S100 cytosolic + H3 nuclear fractionation and `daf-16`-dependent enhanced heat-shock survival of `atx-3(gk193)` and `atx-3(tm1689)` knockouts.
  4. `PMID:27669035` (2016): ionizing-radiation-induced germline nucleolar `UFD-2`/`CDC-48`/`ATX-3` ubiquitylation hubs coordinating DSB repair and `cep-1`-dependent apoptosis.
- Also note that `UniProtKB:O17850` `CC -!- FUNCTION` carries two `ECO:0000250|UniProtKB:P54252` similarity sentences ("Interacts with key regulators of transcription and represses transcription (By similarity). Acts as a histone-binding protein that regulates transcription (By similarity).") not experimentally assayed in *C. elegans*; thankfully UniProt did not emit GOA rows for those two sentences.

## 3. Key Annotation Decisions
- **Core Catalytic, Compartment & Proteostasis Terms (`ACCEPT`)**:
  - `GO:0004843` (`cysteine-type deubiquitinase activity`: `EXP` `PMID:21317884`, `IBA` `PTN000366325`, `IDA` `PMID:17234717`, `IEA` `GO_REF:0000120`).
  - `GO:0016579` (`protein deubiquitination`: `IEA` `GO_REF:0000002`).
  - `GO:0005634` (`nucleus`: `EXP` `PMID:21526185`, `IBA` `PTN000366325`, `IDA` `PMID:17234717`, `IEA` `GO_REF:0000044`).
  - `GO:0006515` (`protein quality control for misfolded or incompletely synthesized proteins`: `IBA` `PTN000366325`) & `GO:0043161` (`proteasome-mediated ubiquitin-dependent protein catabolic process`: `IBA` `PTN000366325`) — corroborated in worms by `PMID:19545544`, `PMID:21317884`, and `PMID:21526185`.
- **Germline IR-Induced Nucleolar Hubs (`KEEP_AS_NON_CORE`)**:
  - `GO:0005730` (`nucleolus`, `IEA` `SL-0188`) — directly supported in pachytene germ cells after ionizing radiation (`PMID:27669035` Fig. 2a–b, Fig. 3a).
- **Cytoplasmic Refinement (`TOO_GENERAL` + `NEW` `GO:0005829`)**:
  - All three `GO:0005737` (`cytoplasm`: `EXP` `PMID:21526185`, `IDA` `PMID:17234717`, `IEA` `GO_REF:0000044`) rows -> `TOO_GENERAL`, paired with `NEW` `GO:0005829` (`cytosol`, `IDA`, `PMID:21526185`) because Figure 6D directly immunoblotted the soluble `S100` supernatant fraction.
- **CDC-48 Interaction Refinement (`REMOVE` bare HTP `GO:0005515` + `NEW` `GO:0051117`)**:
  - Bare HTP Y2H `GO:0005515` rows (`PMID:14704431`, `PMID:19123269` with `P54812` `CDC-48.2`) -> `REMOVE` per protein-binding policy; replaced by `NEW` `GO:0051117` (`ATPase binding`, `IPI`, `PMID:19545544`, `supporting_entities: [UniProtKB:P54811, UniProtKB:P54812]`).
- **Probable Human PolyQ Transgene Misattribution (`UNDECIDED` + `PROBABLE` `WRONG_GENE_PRODUCT` `source_defect` + `FIND_SUPPORT` `full_text_request`)**:
  - `GO:0007268` (`chemical synaptic transmission`, `IMP`, `PMID:16805848`) and its derived `GO:0045202` (`synapse`, `IEA`, `GO_REF:0000108`) -> `UNDECIDED` (`PMID:16805848` is abstract-only in cache; the abstract describes heterologous neuronal expression of polyQ-expanded human `ATXN3` transgenes in *C. elegans*, whereas endogenous worm `atx-3` lacks a polyQ tract, so full text must be checked to confirm endogenous `atx-3` was not also perturbed).
- **Mammal-Specific `PTN000366325` IBAs (`REMOVE`)**:
  - `GO:1904262` (`negative regulation of TORC1 signaling`) and `GO:1904294` (`positive regulation of ERAD pathway`) -> `REMOVE`, matching `PTHR14159-review.yaml` (`Mammalia` gate `PTN000366331`).
