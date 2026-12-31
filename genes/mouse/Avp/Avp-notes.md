# Curation Notes for Mouse `Avp` (`UniProtKB:P35455`, `PANTHER:PTHR11681:SF9`)

## 1. Gene Identity & Preprohormone Architecture
- **Gene / Accession**: Mouse *Avp* (`MGI:88121`, `UniProtKB:P35455`, 168 aa, sequence version 1), located on chromosome 2 tail-to-tail with *Oxt* (`P35454`) [PMID:2176709].
- **Subfamily & Phylogeny**: Member of `PANTHER:PTHR11681:SF9` (*Vasopressin-neurophysin 2-copeptin*), eutherian speciation clade `PANTHER:PTN000188254` (1-to-1 ortholog of human `AVP` `P01185` and rat `Avp` `P01186`).
- **Precursor Processing (`P35455` 1-based coordinates)**:
  - `1..23`: Signal peptide (`MLARMLNTTLSACFLSLLAFSSA`).
  - `24..32`: Mature **Arg-vasopressin** (`CYFQNCPRG-NH2`), cyclized by the `Cys24–Cys29` intramolecular disulfide bond, carrying the basic `Arg31` (mature position 8) vasopressin-receptor selectivity residue, and alpha-amidated at `Gly32` following PCSK1/PCSK2 cleavage and PAM oxidation of `Gly33-Lys34-Arg35`.
  - `36..128`: **Neurophysin 2** (93 aa), retaining all 14 conserved cysteines (7 disulfide bonds: `Cys45-Cys89`, `Cys48-Cys62`, `Cys56-Cys79`, `Cys63-Cys69`, `Cys96-Cys108`, `Cys102-Cys120`, `Cys109-Cys114`) and the `Glu82` (mature Neurophysin `Glu47`) carboxylate pocket that forms a salt bridge with the protonated alpha-amino group of `Cys24` on cleaved Arg-vasopressin inside acidic neurosecretory dense-core granules [PMID:2034668, PMID:8103767].
  - `130..168`: **Copeptin** (39 aa glycopeptide, N-glycosylated at `Asn135`).

## 2. In Vivo Murine Genetics & Core Functions
- **Murine Knock-In Model of Familial Neurohypophyseal Diabetes Insipidus (`PMID:14660745`)**:
  - Russell et al. (2003) [PMID:14660745, "Heterozygous C67X mice exhibited polyuria and polydipsia by 2 months of age, and these features progressively worsened with age."] generated knock-in mice carrying the human FNDI `Cys67Stop` neurophysin truncation (`P35455` missing `102..168`): homozygotes die perinatally, while heterozygotes develop progressive hypothalamic magnocellular vasopressinergic neuron loss, neurohypophyseal vasopressin depletion, and severe polyuria/polydipsia confirming the essential role of mouse *Avp* in renal water absorption (`GO:0070295`) and multicellular organismal water homeostasis (`GO:0050891`).
- **Core Endocrine & Receptor Functions**:
  - Secreted extracellularly (`GO:0005576`) from neuronal dense-core secretory granules (`GO:0098992`, `GO:0030141`), mature Arg-vasopressin binds V2 (`AVPR2`), V1A (`AVPR1A`, `GO:0031894`), and V1B (`AVPR1B`, `GO:0031895`) GPCRs (`GO:0005179`, `GO:0005184`, `GO:0005185`), activating Gs/adenylate cyclase (`GO:0007189`) in renal collecting duct principal cells to drive aquaporin-2-mediated water reabsorption (`GO:0070295`, `GO:0050891`) and Gq/11 signaling in vascular smooth muscle to drive vasoconstriction (`GO:0045907`) and arterial blood pressure maintenance (`GO:0003084`), while Neurophysin 2 acts as an intragranular hormone carrier (`GO:0140597`).

## 3. Key Annotation Audit Decisions (Harmonized with Human `AVP` `P01185` and `PTHR11681`)
- **Removed Donor Mis-Annotation**:
  - `GO:0004672` (`protein kinase activity`, `ISO` from `UniProtKB:P01185`): Propagated from a mis-annotation of `PMID:18402937` on human `AVP`, where exogenous vasopressin activated V1 receptors upstream of MAPK/CaMK/PKC in H32 neurons. Prepro-vasopressin is a secreted peptide ligand + carrier protein with no kinase domain -> `REMOVE` (with `propagation_review` `SOURCE_ANNOTATION_ERROR`).
- **Over-Annotated Ligand-vs-Downstream / Overexpression Assays**:
  - `GO:0035556` (`intracellular signal transduction`, `IBA` `PTN000913415` + `ISO` `P01185`): Conflates extracellular peptide receptor agonism with intracellular signal transduction -> `MARK_AS_OVER_ANNOTATED` (matching `PTHR11681` `NOT_APPLICABLE` and `human/AVP`).
  - `GO:0046718` (`symbiont entry into host cell`, `ISO` `P01185` from `PMID:33713620`): Overexpressed FLAG-AVP / soluble ACE2 / SARS-CoV-2 spike co-IP assay in cultured HK-2 cells -> `MARK_AS_OVER_ANNOTATED` (matching `human/AVP`).
  - `GO:0002125` (`maternal aggressive behavior`, `IBA` `PTN008523751` + `ISO` `RGD:2184`): Seeded from a rat review paper (`PMID:18655888`) correlating intracerebral microdialysis neuropeptide levels during resident-intruder tests -> `MARK_AS_OVER_ANNOTATED` (matching `PTHR11681` `NOT_APPLICABLE`).
- **Unverified Rat `RGD:2184` (`P01186`) Behavioral & Stimulus-Response Transfers**:
  - Behavioral, cellular, and xenobiotic/stimulus `ISO`/`IEA` transfers from rat `Avp` (`RGD:2184` / `UniProtKB:P01186`) whose underlying rat donor primary publications are not cited on the rows (`GO:0007621`, `GO:0007625`, `GO:0007626`, `GO:0008284`, `GO:0009410`, `GO:0009651`, `GO:0014049`, `GO:0030307`, `GO:0030425`, `GO:0031394`, `GO:0033555`, `GO:0033574`, `GO:0035094`, `GO:0035176`, `GO:0042711`, `GO:0045471`, `GO:0051452`, `GO:0051602`, `GO:0051970`, `GO:1901652`, `GO:1904612`, `GO:1990089`) -> `UNDECIDED` (matching `human/AVP`).
