# SLC2A8 (GLUT8) curation notes

UniProt: Q9NY64 (SL2A8_HUMAN), 477 aa, 12-TM MFS sugar transporter. HGNC:13812.
Class III facilitative glucose transporter (GLUT family). TC 2.A.1.1.89.

## Core biology (from curated UniProt record, Q9NY64, file:human/SLC2A8/SLC2A8-uniprot.txt)

- FUNCTION: "Insulin-regulated facilitative hexose transporter that" / "mediates the
  transport of glucose and fructose (By similarity)." Facilitates hepatic influx of
  dietary trehalose, which inhibits glucose/fructose influx, triggering a starvation
  signal and hepatic autophagy via AMPK and ULK1 [PMID:27922102]. "Also" / "able to
  mediate the transport of dehydroascorbate."
- CATALYTIC ACTIVITY: D-glucose(out)=D-glucose(in) (Rhea 60376); D-fructose(out)=D-fructose(in)
  (Rhea 60372); L-dehydroascorbate(out)=L-dehydroascorbate(in) (Rhea 60380);
  alpha,alpha-trehalose(in)=alpha,alpha-trehalose(out) (Rhea 17629, [PMID:27922102]).
- ACTIVITY REGULATION: inhibited by cytochalasin B.
- SUBUNIT: "Interacts with AP2B1." (AP-2 clathrin adaptor; basis of clathrin-mediated
  endocytosis / internalization).
- SUBCELLULAR LOCATION: Cell membrane; Cytoplasmic vesicle membrane; multi-pass.
  Note="Principally intracellular. May move between intracellular vesicles and the
  plasma membrane. The dileucine internalization motif is critical for intracellular
  sequestration." BINDING: D-glucose at residues 162, 267-268, 273, 394 (by similarity
  to GLUT1/P11169). Dileucine internalization motif at 12-13.
- TISSUE SPECIFICITY: "Highly expressed in testis", lower in most other tissues;
  down-regulated by estrogen in testis [PMID:10821868].
- SIMILARITY: MFS, sugar transporter (TC 2.A.1.1), glucose transporter subfamily.

## Key literature

- [PMID:10671487 (GLUTX1/GLUT8 cloning, Ibberson/Uldry/Thorens 2000)]: cloned GLUTX1,
  478 aa, 29-32% identity to rat GLUT1-5. "When expressed in Xenopus oocytes, GLUTX1
  showed strong transport activity only after suppression of a dileucine internalization
  motif". "Transport activity was inhibited by cytochalasin B and partly competed" "by
  D-fructose and D-galactose." Km(glucose) ~2 mM. Immunofluorescence: "into HEK293T
  cells showed an intracellular staining. Mutation of the dileucine" "internalization
  motif induced expression of GLUTX1 at the cell surface." mRNA in testis, hypothalamus,
  cerebellum, brainstem, hippocampus, adrenal. So endogenous GLUT8 is intracellular;
  surface expression is regulated (GLUT4-like). Supports glucose transporter activity
  (TAS), fructose as a competing substrate, intracellular/vesicular localization, and
  conditional plasma-membrane trafficking.
- [PMID:17897319 (lysosomal membrane proteomics, Schröder et al. 2007)]: HDA; placental
  lysosomal membrane fraction; "also 16 enzymes and transporters were detected that had
  not been assigned to lysosomal membranes previously." Basis of the HDA lysosomal
  membrane annotation.
- [PMID:27922102] (trehalose transporter / autophagy): curated into UniProt FUNCTION and
  CATALYTIC ACTIVITY (not cached here); trehalose transport + AMPK/ULK1 autophagy.

## Localization synthesis

Endogenous GLUT8 is principally intracellular (vesicular/endosomal/lysosomal), cycling to
the plasma membrane under regulation (dileucine-AP2 dependent). So the dominant functional
location is the cytoplasmic-vesicle membrane; plasma membrane, lysosomal membrane, synaptic
vesicle, and clathrin-coated endocytic vesicle membrane are all genuine but non-core
locations. Root `membrane` (GO:0016020) is uninformative given these specific terms.

## Phylogeny (file:human/SLC2A8/SLC2A8-phylo.yaml, PANTHER 19.0, PTHR48021:SF18)

Three IBA rows. GO:0055056 and GO:1904659 (D-glucose transport MF/BP) are seeded at
PTN002766427 (Euteleostomi) by a one-to-one mouse ortholog (Q9JIF3, MGI:1860103); the gene
is in subfamily SF18, dedicated to GLUT8 — strong support, ACCEPT as core. GO:0016020
membrane is seeded at the family root (horizontal-transfer node), broadly across the whole
transporter family; the claim is true but uninformative given the specific membrane terms,
so TOO_GENERAL (no REMOVE/MARK on any IBA row here).

## Action summary

- MF glucose transport (GO:0055056) = CORE; fructose (GO:0005353), dehydroascorbate
  (GO:0033300) genuine substrates; glucose binding (GO:0005536) = substrate recognition.
- Generic MF/CC/BP terms (GO:0022857 transmembrane transporter activity, GO:0016020
  membrane, GO:0055085 transmembrane transport) = TOO_GENERAL.
- GO:0005975 carbohydrate metabolic process = MARK_AS_OVER_ANNOTATED (a transporter runs
  no metabolic reaction).
- Localization rows (PM, vesicle membranes, lysosome, synaptic vesicle, clathrin vesicle)
  = KEEP_AS_NON_CORE (principally intracellular; cycles to surface).
- GO:0007141 male meiosis I (IEA from rat ortholog) = KEEP_AS_NON_CORE (testis role,
  indirect substrate-supply, pleiotropic; source not directly accessible).

NEW MF proposed: GO:0015574 trehalose transmembrane transporter activity. UniProt curates a
facilitative trehalose catalytic activity for GLUT8 with experimental support
(ECO:0000269|PubMed:27922102) [source: file:human/SLC2A8/SLC2A8-uniprot.txt "Reaction=alpha,alpha-trehalose(in) = alpha,alpha-trehalose(out)"];
GLUT8 itself performs the transport (participation test met) and GOA has no trehalose MF row,
so it is added as a NEW annotation. The autophagy/starvation phenotype is a downstream effect
(substrate-supply), not direct participation of the transporter in autophagy machinery, and is
kept out of the review.
