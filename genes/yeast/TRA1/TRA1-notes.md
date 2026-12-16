# Curatorial & Bioinformatics Notes: *Saccharomyces cerevisiae* `TRA1` (`UniProtKB:P38811`)

## 1. Identity, Orthology, and Domain Architecture

- **Gene / Locus**: `TRA1` / `YHR099W` (`SGD:S000001141`), essential nuclear gene on chromosome VIII encoding the 3,744-residue (~433 kDa) Transcription-associated protein 1 (`UniProtKB:P38811`).
- **PANTHER 19.0 Clade**: `PANTHER:PTHR11139:SF1` (*TRANSFORMATION_TRANSCRIPTION DOMAIN-ASSOCIATED PROTEIN*), descending from the `PTN000124276` Tra1/TRRAP pseudokinase branch alongside human `TRRAP` (`UniProtKB:Q9Y4A5`), *Drosophila* `Nipped-A`, and fission-yeast SAGA-specific `tra1` (`SPBP16F5.03c`) + NuA4-specific `tra2` (`SPAC1F5.11c`). Unlike *S. pombe*, *S. cerevisiae* retains a single essential `TRA1` gene shared by both SAGA/SLIK and NuA4 [PMID:9756893, PMID:9885573, PMID:10487762, PMID:31769470].
- **Cryo-EM Architecture (`PMID:28767037`, `PMID:31969703`, `PMID:36198799`)**:
  - N-terminal alpha-solenoid HEAT-repeat Finger, Ring, and Clasp domains (`aa 2-2598`) organized into a diamond-ring cradle structurally analogous to DNA-PKcs, followed by the C-terminal Head (`aa 2599-3744`) comprising the FAT (`aa 2622-3177`), PI3K/PI4K-like pseudokinase (`aa 3374-3732`), and FATC (`aa 3712-3744`) domains [PMID:28767037].
  - Within SAGA, Tra1p docks onto the SPT/TAF core primarily via a narrow interface on its FAT domain (interacting with Spt20p and Taf12p), leaving extensive HEAT-repeat surfaces solvent-exposed for transcription-activator binding rather than serving as the internal structural core of SAGA (`PMID:25216679`, `PMID:28767037`, `PMID:31969703`). Within NuA4, Tra1p similarly forms the peripheral activator-targeting module tethered via Eaf1p (`PMID:29559617`, `PMID:36198799`).

## 2. Pseudokinase Active-Site Degeneration (`PTHR11139-bioinformatics/RESULTS.md`)

- Alignment across 511 `PTHR11139` sequences (`interpro/panther/PTHR11139/PTHR11139-bioinformatics/RESULTS.md`) confirms complete loss of every catalytic residue required for ATP binding, Mg2+ chelation, and phosphoryl transfer in `TRA1` (`P38811`):
  - **N-lobe P-loop lysine** (`K2717` in human ATM): substituted by **`Gln3406` (`Q3406`)**.
  - **Catalytic loop** (`2870-DRHVQN-2875` in human ATM): replaced by **`3566-NRTPHK-3571`** (`Asn3566` in place of catalytic `Asp`, `Thr3568` in place of `His`, `Lys3571` in place of Mg2+-liganding `Asn`).
  - **Activation-segment `DFG`/`DLG` aspartate** (`D2889` in human ATM): substituted by **`Glu3585` (`E3585`)**.
- Directly corroborated biochemically by Saleh et al. (`PMID:9756893`, `"Despite the similarity of Tra1p to a group of putative protein kinases, we have not detected protein kinase activity within immunoprecipitates of Tra1p or the Ada.Spt complexes."`) and structurally by Díaz-Santín et al. (`PMID:28767037`). Accordingly, the existing negated FlyBase-assigned GOA row `NOT | enables GO:0004672` (`protein kinase activity`, `IDA`, `PMID:9756893`) is **accepted** (`ACCEPT`).

## 3. Core Molecular Functions & Key Annotation Decisions

1. **Activator-Docking Coactivator Scaffold of SAGA/SLIK and NuA4**:
   - Brown et al. (`PMID:11423663`) demonstrated by affinity chromatography and photo-cross-linking label transfer that acidic transactivation domains (Gal4p, VP16, Gcn4p, Hap4p) directly contact Tra1p in vitro and in vivo, and that C-terminal `tra1` alleles (`tra1-2`) disrupt activator binding, promoter-specific histone acetylation, and RNA polymerase II transcription.
   - Remarkably, `TRA1-goa.tsv` currently lacks any positive Molecular Function annotation other than 38 uninformative IntAct `GO:0005515` (`protein binding`) rows against fellow SAGA/NuA4 subunits and one over-annotated `contributes_to GO:0004402` (`histone acetyltransferase activity`) row. We propose two `NEW` MF annotations grounded in `PMID:11423663` and `PMID:28767037`:
     - `enables GO:0003713` (`transcription coactivator activity`, `IMP`, `PMID:11423663`)
     - `enables GO:0140297` (`DNA-binding transcription factor binding`, `IDA`, `PMID:11423663`)
2. **Over-annotated `contributes_to GO:0004402` (`histone acetyltransferase activity`, `IDA`, `PMID:10911987`, `SGD`) -> `MARK_AS_OVER_ANNOTATED` + `source_defects` (`CHECK`)**:
   - While SGD deliberately uses `contributes_to` for holo-NuA4 subunits, Esa1p is the sole catalytic acetyltransferase subunit of NuA4 (`PMID:10487762`, `PMID:10911987`), and the trimeric Piccolo NuA4 subcomplex (`Esa1p-Epl1p-Yng2p`) catalyzes nucleosomal H4/H2A acetylation independently of Tra1p. Tra1p is the peripheral activator-docking module that recruits NuA4 to promoters (`PMID:11423663`, `PMID:28767037`) rather than contributing to the acetyltransferase catalytic core.
3. **Erroneous `part_of GO:0110078` (`TTT Hsp90 cochaperone complex`, `HDA`, `PMID:19040720`, `SGD`) -> `REMOVE` + `source_defects`**:
   - GO defines `GO:0110078` as *"A Hsp90 cochaperone complex acting as an adapter between Hps90 and its substrates, members of the PIKK kinase family."* In Shevchenko et al. (`PMID:19040720`), nascent Tra1p co-purified with Tel2p-Tti1p-Tti2p-Rvb1p/Rvb2p-Asa1p (termed ASTRA before TTT's PIKK-chaperone mechanism was established). Subsequent mechanistic studies (`PMID:31769470`) established that Tra1/TRRAP is a *folding client/substrate* of the Tel2-Tti1-Tti2 (TTT) cochaperone during de novo biogenesis and complex assembly, not an integral cochaperone subunit.
4. **`GO:0046695` (`SLIK (SAGA-like) complex`) -> `KEEP_AS_NON_CORE`**:
   - SLIK/SALSA arises by Pep4p-dependent C-terminal proteolytic truncation of Spt7p and loss of Spt8p (`PMID:12186975`, `PMID:12446794`), and cryo-EM plus biochemical analyses (`PMID:33864814`) show SAGA and SLIK are structurally and biochemically equivalent. Kept as non-core alongside core `GO:0000124` (`SAGA complex`).
5. **`GO:0006351` (`DNA-templated transcription`, `NAS`, `PMID:24843044`, `ComplexPortal`) -> `MARK_AS_OVER_ANNOTATED` + `source_defects`**:
   - `PMID:24843044` characterizes the independent `Eaf5/7/3` trimer that associates with elongating RNA polymerase II outside NuA4; ComplexPortal (`CPX-3155`) propagated `GO:0006351` across all NuA4 subunits. Tra1p regulates RNA polymerase II transcription (`GO:0006357`, `GO:0045944`) rather than catalyzing DNA-templated RNA synthesis.
6. **38 IntAct `GO:0005515` (`protein binding`) IPI rows -> `REMOVE`**:
   - Every interactor (`Q02336` Ada2p, `P32494` Ngg1p/Ada3p, `P35177` Spt7p, `Q12060` Hfi1p/Ada1p, `Q6WNK7` Sus1p, `Q08649` Esa1p, `Q06337` Eaf1p) is a fellow subunit of SAGA/SLIK or NuA4 co-purified in complex pull-downs. Per `protein_binding_policy`, bare `GO:0005515` is uninformative and complex membership is already captured by `GO:0000124`, `GO:0046695`, and `GO:0035267`.

## 4. Audit of SGD Gene Description (`TRA1-deep-research-sgd.md`, `SGD:S000001141`)

- Accurate on SAGA and NuA4 membership, acidic activator binding (e.g., Gal4p) driving transcriptional activation, and orthology to human TRRAP.
- Two `SGD` `source_defects` recorded in `references[].reference_review`:
  1. `WRONG_STATEMENT` (`SCOPE_OVER_REACH`): asserts `"subunit of the TTT Hsp90 cochaperone complex that is involved in chromatin remodeling and telomeric chromatin regulation"` — conflating transient nascent-chain client interaction with the TTT/ASTRA chaperone assembly machinery (`PMID:19040720`, `PMID:31769470`) with cochaperone subunit membership.
  2. `MISSING_STATEMENT`: omits that Tra1p is a catalytically inactive PIKK-family pseudokinase lacking protein kinase catalytic motifs (`PMID:9756893`, `PMID:28767037`, `PMID:31769470`).
