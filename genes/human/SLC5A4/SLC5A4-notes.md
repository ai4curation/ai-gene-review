# SLC5A4 (SGLT3 / SAAT1) — curation notes

UniProt: Q9NY91 · HGNC: SLC5A4 · SLC5 / sodium:solute symporter (SSS, TC 2.A.21)
family · PANTHER PTHR11819 subfamily **SF112 "GLUCOSE SENSOR PROTEIN
SLC5A4-RELATED"** (phylo: target leaf PTN002483498).

## Deep research provenance

Provider deep research unavailable in this container (perplexity provider not
installed; the available `asta` provider was off-target for the sibling SGLTs in
batch 32, so not run here to avoid a misleading artifact). Research below is
manual, grounded in the curated UniProt record (Q9NY91, all ECO:0000269) and the
cited primary papers.

## Core biology — a glucose SENSOR, not a glucose transporter

SGLT3 is the functional outlier of the human SGLT subfamily. Despite ~70%
similarity to SGLT1, it **does not transport sugar**. Instead, extracellular
D-glucose (and other SGLT substrates) binding generates a Na+-dependent inward
current / membrane depolarization — i.e. it acts as a glucose sensor.

- "Does not function as sodium/D-glucose symporter"; "may function as a D-glucose
  sensor by generating a D-glucose-induced depolarization which is pH-independent,
  Na(+)-dependent at neutral pH and probably H(+)-dependent at acidic pH"
  [file:human/SLC5A4/SLC5A4-uniprot.txt CC:FUNCTION], ECO:0000269 from
  PubMed:13130073, 17110502, 20421923, 22766068.
- PMID:13130073 (Diez-Sampedro et al. 2003, PNAS) — "A glucose sensor hiding in a
  family of transporters": human SGLT3 expressed in oocytes produces
  sugar-induced, phlorizin-sensitive Na+ currents but no measurable sugar uptake.
- PMID:20421923 (Bianchi & Díez-Sampedro 2010) — "A single amino acid change
  converts the sugar sensor SGLT3 into a sugar transporter": a point mutation
  restores transport, confirming WT SGLT3 is a non-transporting sensor.
- PMID:22766068 — SGLT3 (a novel SGLT) detected in human kidney; confirms no
  Na+/glucose symport.
- Inhibited by phlorizin [file:human/SLC5A4/SLC5A4-uniprot.txt CC:ACTIVITY REGULATION].
- The current is Na+-carried at neutral pH and probably H+-carried at acidic pH,
  so a proton-conductance aspect (GO:0015078) is a genuine but non-core facet of
  the same glucose-gated conductance; the mouse ortholog carries an experimental
  proton-transporter annotation (ECO:0000265, GO:0015078 IEA).
- Location: plasma membrane, direct EXP (PubMed:13130073). Multi-pass.
- Tissue: skeletal muscle (possibly neuromuscular junction), small-intestinal
  submucosal/myenteric cholinergic neurons, kidney (at protein level).

## Annotation decisions (18 GOA rows)

- **NOT GO:0005412 D-glucose:sodium symporter activity (IDA ×3) — ACCEPT.** The
  negation is the central experimental finding; correct and important.
- **GO:0005886 plasma membrane (EXP, IBA, IEA) — ACCEPT.** Direct EXP localization
  (PubMed:13130073); the sensor acts at the PM. IBA self-seed consistent.
- **GO:0015078 proton transmembrane transporter activity (IEA, mouse ortholog) /
  GO:1902600 proton transmembrane transport (IEA) — KEEP_AS_NON_CORE.** The
  glucose-gated current is H+-carried at acidic pH per the curated FUNCTION; a
  real but non-core facet, not the defining sensor function.
- **GO:0022857 transmembrane transporter activity (IBA + IEA) — TOO_GENERAL.** Root
  transporter term; the specific (proton) transporter activity GO:0015078 is
  asserted, and the core is the glucose-sensor MF.
- **GO:0016020 membrane (IEA) / GO:0055085 transmembrane transport (IEA) —
  TOO_GENERAL.** Root terms; plasma membrane and proton transport asserted.
- **GO:0035623 renal D-glucose absorption (IBA) / GO:0098708 D-glucose import
  across plasma membrane (IBA) — REMOVE.** Over-propagation; a glucose-transport
  claim on a protein shown 3x not to transport glucose is wrong, not merely broad
  (argued against on biological grounds, so REMOVE per CLAUDE.md). The
  PAINT IBD nodes (PTN000213824) seed glucose absorption/import from SGLT1/SGLT2
  **paralogs** (P13866, P31639) and mouse Sglt relatives; SLC5A4 sits in the
  distinct SF112 glucose-sensor subfamily and experimentally does NOT symport or
  import glucose (NOT GO:0005412, IDA ×3). Phylo: the seeds are paralogs of
  SLC5A4, and although SLC5A4 falls inside the seed clade the IBD over-reaches
  into the functionally diverged sensor lineage.
- **GO:0005515 protein binding (IPI ×4, PMID:32296183 HuRI) — REMOVE.** Bare
  protein-binding from a high-throughput binary interactome; uninformative
  (protein-binding policy). Partners Q8N6L0, Q8NBJ4, Q96HJ5, Q96Q45-2.

## Core function (no GO MF term yet)

Core MF = a **D-glucose-gated cation (Na+/H+) conductance / glucose-sensor
activity**: extracellular D-glucose binding opens a Na+(neutral pH)/H+(acidic pH)
inward current producing membrane depolarization, without net sugar transport. No
GO molecular-function term captures this, so `core_functions.proposed_molecular_function`
points to a top-level `proposed_new_terms` entry. BP: GO:0051594 detection of
glucose (NEW; SGLT3 is the sensor that receives the glucose stimulus and converts
it to a depolarizing signal). Location: GO:0005886 plasma membrane.

## Ontology checks (OLS, 2026-12-21)

- GO:0051594 detection of glucose — exists, live.
- No "glucose sensor activity" / "glucose-gated channel" MF term exists → proposed.
- GO:0015078 proton transmembrane transporter activity is a descendant of
  GO:0022857 transmembrane transporter activity (so GO:0022857 is TOO_GENERAL once
  GO:0015078 is kept).
