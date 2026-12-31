# Curation Notes for *Escherichia coli* K-12 `atpG` (`UniProtKB:P0ABA6`)

## 1. Identity, Nomenclature, and Family Placement

- **Gene / Protein**: *Escherichia coli* K-12 `atpG` (synonyms `uncG`, `papC`, `b3733`, `JW3711`), encoding the F1Fo-ATP synthase central-stalk gamma chain (`UniProtKB:P0ABA6`, sequence version 1, 287 aa; initiator Met1 is cleaved post-translationally in mature protein so literature crystal/cross-linking numbering is offset by `-1`, e.g., `gammaTyr205` in `PMID:8910457` = `Tyr206` in `P0ABA6`).
- **PANTHER 19.0 & PAINT seed status**: Leaf `PANTHER:PTN000190474` in `PANTHER:PTHR11693:SF22` (*ATP SYNTHASE SUBUNIT GAMMA, MITOCHONDRIAL* — named after the majority mitochondrial leaves, though the Eubacteria branch `PANTHER:PTN008524255` comprises 34 bacterial plasma-membrane `atpG` orthologs). `UniProtKB:P0ABA6` is an experimental PAINT seed on root node `PANTHER:PTN000190379` (`GO:0046933`, `GO:0015986`) and the sole PAINT seed on Eubacteria node `PANTHER:PTN008524255` (`GO:0045259`).
- **Conserved rotor coordinates (`file:interpro/panther/PTHR11693/PTHR11693-bioinformatics/RESULTS.md`)**:
  - Leaderless bacterial N-terminus (`Met1`–`Ala2`).
  - N-terminal DELSEED-contacting collar: `Lys19`, `Thr21` (`KITK` within `DIQKITK`, positions 16–22).
  - Globular Rossmann-like alpha/beta core: `Asp84`, `Arg85`, `Gly86`, `Cys88`, `Gly89` (`DRGLCG`, positions 84–89).
  - Fo `c10`-ring and `epsilon` (`atpC`) coupling foot loop: `Tyr206` (mature `gammaTyr205`, disulfide cross-linked to `cGln42Cys`/`cPro43Cys`/`cAsp44Cys` and `epsilonSer38Cys`/`epsilonPro43Cys` in `PMID:8910457`) and `Tyr208` (`SWDYLYEP`, positions 203–210).
  - C-terminal catch-loop and central bearing: `Lys267` (conservative basic substitution for eukaryotic `Arg277`), `Arg269`, `Gln270`, `Glu276`, `Gly283` (`NKTRQAVITKELIEIISGA`, positions 266–284).

## 2. Primary Structural, Genetic, and Single-Molecule Literature in *E. coli*

- **Subunit reconstitution and in vivo F1 assembly (`PMID:146491`, `PMID:2863270`)**:
  - `PMID:146491`: Purified isolated *E. coli* `alpha`, `beta`, and `gamma` (`atpG`) subunits reconstitute functional coupling-factor F1 ATPase activity in vitro (`alpha` + `beta` alone are inactive without `gamma`).
  - `PMID:2863270`: In vivo `uncG` (`atpG`) mutations abolish assembly of the `alpha3beta3gamma` F1 catalytic core in *E. coli*, just like `uncA` (`atpA`) and `uncD` (`atpD`) mutations [source: PMID:2863270 "Mutations of the uncA(alpha), uncG(gamma), or uncD(beta) genes result in a defective assembly of the F1 complex."].
- **Fo–F1 stalk interface and rotary mechanics (`PMID:7628612`, `PMID:8910457`, `PMID:11279047`, `PMID:21602818`, `PMID:28001127`)**:
  - `PMID:7628612` & `PMID:8910457`: Site-directed disulfide cross-linking proves `atpG` extends through the central stalk and directly contacts the polar loop of the Fo `c`-oligomer (`c42`–`c44`) and `epsilon` (`atpC`) via `Tyr206` (mature `Tyr205`), without inhibiting rotary ATPase activity when gamma is covalently linked to the `c`-ring!
  - `PMID:11279047`: Single-molecule actin-filament rotation assays on engineered *E. coli* `F0F1` demonstrate that the `gamma-epsilon-c10` subcomplex rotates as a single mechanical rotor unit generating equal torque whether the `c`-ring or `alpha3beta3` is immobilized.
  - `PMID:21602818` (2.1-3.2 Å crystal structure of autoinhibited *E. coli* `F1` `alpha3beta3gamma-epsilon`) and `PMID:28001127` (cryo-EM structures of intact autoinhibited *E. coli* `F1Fo` in three rotational states separated by 120 degrees): Resolve the curved antiparallel coiled-coil of `atpG` inside `alpha3beta3`, its foot contacts with `c10` and `epsilon`, and reversible bidirectional coupling between Δp-driven ATP synthesis and low-PMF ATP-hydrolysis-driven proton pumping.

## 3. Source Defects Identified on `ECOLI/atpG`

1. **`GO:0005524` (`ATP binding`, `IEA` `GO_REF:0000104` `with=UniRule:UR000031305` `by=UniProt`) -> `REMOVE` + `CONFIRMED` `UNIPROT` `WRONG_TERM` (`SCOPE_OVER_REACH`)**:
   - Subunit gamma (`atpG`) contains no Walker A/B motif and binds no nucleotide in any crystal or cryo-EM structure (`PMID:21602818`, `PMID:28001127`); catalytic and non-catalytic MgATP/MgADP sites reside in `atpA`/`atpB` (`alpha3beta3`) and regulatory ATP binding resides in `atpC` (`epsilon`). Matches `NOT_APPLICABLE` in `PTHR11693-review.yaml`.
2. **`GO:0042777` (`proton motive force-driven plasma membrane ATP synthesis`, `IMP` `PMID:2874137` `by=ComplexPortal`) -> `ACCEPT` + `PROBABLE` `COMPLEX_PORTAL` `WRONG_GENE_PRODUCT`**:
   - The GO term itself is core and true for `atpG`, so `action: ACCEPT` is required (consistent with `IEA` `GO:0042777` and `ECOLI/atpD`). However, `PMID:2874137` ("Impaired proton conductivity resulting from mutations in the a subunit of F1F0 ATPase in Escherichia coli") isolated and characterized mutations in `uncB` (`atpB`, Fo subunit `a`, `UniProtKB:P0AB98`), not `uncG` (`atpG`, `UniProtKB:P0ABA6`); ComplexPortal projected the complex-level mutant phenotype across all subunits of `CPX-4449`. Because only the abstract is cached (`full_text_available: false`), recorded with `confidence: PROBABLE` and `requested_change: CHECK`.
3. **UniProt `CC:FUNCTION` and `CC:SUBUNIT` chloroplastic nomenclature (`file:ECOLI/atpG/atpG-uniprot.txt`) -> `CONFIRMED` `UNIPROT` `WRONG_STATEMENT`**:
   - Both `CC:FUNCTION` (`"the flow of protons through the CF(0) complex"`) and `CC:SUBUNIT` (`"F-type ATPases have 2 components, CF(1) - the catalytic core - and CF(0) - the membrane proton channel."`) erroneously apply chloroplastic `CF(1)`/`CF(0)` nomenclature to bacterial plasma-membrane `F(1)`/`F(0)` ATP synthase.

## 4. Annotation Review Summary (20 GOA Rows)

- **Core accepted terms (`ACCEPT`)**:
  - `GO:0046933` (`proton-transporting ATP synthase activity, rotational mechanism`; `IBA` `contributes_to`, `IEA` `enables` with `INTERPRO`/`UNIPROT` `WRONG_QUALIFIER` `source_defects`, `IDA` `PMID:146491` `enables` with `ECOCYC` `WRONG_QUALIFIER` `source_defects`, `IDA` `PMID:2863270` `contributes_to`).
  - `GO:0015986` (`proton motive force-driven ATP synthesis`; `IBA`, `IEA`) and `GO:0042777` (`proton motive force-driven plasma membrane ATP synthesis`; `IEA`, `IMP` `PMID:2874137`).
  - `GO:0045259` (`proton-transporting ATP synthase complex`; `IBA` from `PTN008524255`, `IEA`, `IPI` `PMID:28001127`).
  - `GO:0005886` (`plasma membrane`; `IEA`, `NAS` `PMID:10358096`).
- **Secondary / non-core kept terms (`KEEP_AS_NON_CORE`)**:
  - `GO:0046961` (`proton-transporting ATPase activity, rotational mechanism`, `IDA` `PMID:146491`): Reverse ATP-hydrolysis-driven proton-pumping mode used by *E. coli* under fermentative/anaerobic conditions to maintain inner-membrane PMF (`PMID:21602818`).
  - `GO:1902600` (`proton transmembrane transport`, `IEA` `GO_REF:0000108` from `GO:0046961`): Entailed complex-level proton translocation mediated directly by Fo subunits `AtpB`/`AtpE` (`a`/`c10`) and coupled via `AtpG` rotation.
- **Imprecise terms (`TOO_GENERAL`)**:
  - `GO:0016020` (`membrane`, `HDA` `PMID:16858726`): 2D BN/SDS-PAGE pooled total membrane/cytosolic complexes without separating inner vs outer membrane; subsumed by `GO:0005886` (`plasma membrane`).
- **Removed terms (`REMOVE`)**:
  - `GO:0005524` (`ATP binding`, `IEA` `UniRule:UR000031305`): False transfer onto nucleotide-free rotor shaft (`source_defects` on `UNIPROT`).
  - `GO:0005515` (`protein binding`; 3 `IPI` rows with `atpC`/epsilon `UniProtKB:P0A6E6` from `PMID:15690043`, `PMID:24561554`, `PMID:24627523`): Uninformative bare protein-binding rows for intra-complex central-stalk contact already captured by `GO:0045259` and `GO:0046933`.
