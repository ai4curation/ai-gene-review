# SLC2A4 (GLUT4) — curation notes

UniProt **P14672** (GLUT4_HUMAN), 509 aa, 12-TM MFS sugar transporter (TC 2.A.1.1.80;
PANTHER PTHR23503:SF120). Human gene on chr17. Review branch `batch34-slc2-glut`.

## Core biology (from curated UniProt P14672)

- **Function (CC:FUNCTION, verbatim):** "Insulin-regulated facilitative glucose
  transporter, which plays a key role in removal of glucose from circulation. Response to
  insulin is regulated by its intracellular localization: in the absence of insulin, it is
  efficiently retained intracellularly within storage compartments in muscle and fat cells.
  Upon insulin stimulation, translocates from these compartments to the cell surface where
  it transports glucose from the extracellular milieu into the cell."
- **Catalytic (CC:CATALYTIC ACTIVITY, verbatim):** "D-glucose(out) = D-glucose(in)"
  (Rhea:RHEA:60376, ChEBI:CHEBI:4167). This is facilitative (uniport) glucose transport.
- **Subcellular (CC:SUBCELLULAR LOCATION):** "Cell membrane"; "Endomembrane system";
  "Cytoplasm, perinuclear region"; Note "Localizes primarily to the perinuclear region,
  undergoing continued recycling to the plasma membrane where it is rapidly reinternalized."
  Multi-pass membrane protein (12 TM helices confirmed by cryo-EM PDB 7WSM/7WSN).
- **Tissue specificity (CC:TISSUE SPECIFICITY, verbatim):** "Skeletal and cardiac muscles;
  brown and white fat." GLUT4 is the muscle/fat insulin-responsive transporter — it is NOT
  the blood-brain-barrier transporter (that is GLUT1/SLC2A1).
- **Subunit:** binds DAXX (PMID:11842083), SRFBP1 via N-terminus (PMID:16647043), TRARG1
  (recycling); interacts with NDUFA9 (by similarity).
- **Trafficking determinants:** C-terminal dileucine internalization motif (489-490)
  essential for intracellular sequestration (PMID:8300557); palmitoylation at Cys223 by
  ZDHHC7 controls insulin-dependent PM translocation (PMID:28057756); SGK1 phosphorylates
  Ser274. Disease: Type 2 diabetes (MIM:125853).

Core function = **insulin-regulated facilitative D-glucose uniporter** that executes
D-glucose import across the plasma membrane in muscle and adipose tissue, acting after
insulin-stimulated translocation from the GLUT4 storage vesicle / insulin-responsive
compartment to the cell surface.

## Decision rationale per annotation class

- **MF.** GO:0055056 (D-glucose transmembrane transporter activity) and GO:0015304
  (D-glucose uniporter activity) are reinforcing and both correct — ACCEPT both (uniporter
  is the mechanistic refinement; do not REMOVE to deduplicate). GO:0022857 (transmembrane
  transporter activity) is true but entailed by GO:0055056 asserted here → TOO_GENERAL.
- **BP core.** GO:1904659 (D-glucose transmembrane transport), GO:0098708 (D-glucose import
  across plasma membrane — GLUT4 genuinely imports glucose into muscle/fat), GO:0044381
  (glucose import in response to insulin stimulus), GO:0032869 (cellular response to insulin
  stimulus), GO:0042593 (glucose homeostasis) → ACCEPT. GO:0055085 (transmembrane transport)
  → TOO_GENERAL. GO:0005975 (carbohydrate metabolic process, TAS) → MARK_AS_OVER_ANNOTATED:
  GLUT4 transports glucose, it catalyses no metabolic (bond-making/breaking) reaction.
- **Locations.** GO:0005886 (plasma membrane) and GO:0032593 (insulin-responsive
  compartment = GLUT4 storage vesicle) are the two core locations → ACCEPT. The many
  trafficking/recycling compartments (TGN, clathrin-coated pit/vesicle, endosome, MVB,
  TGN transport vesicle, cytoplasmic vesicle membrane, vesicle membrane, vesicle,
  perinuclear region, endomembrane system, cell surface, external side of PM, sarcolemma,
  T-tubule, sarcoplasmic reticulum, membrane raft, extracellular exosome) are real but
  peripheral way-stations of the recycling itinerary → KEEP_AS_NON_CORE. GO:0016020
  (membrane) → TOO_GENERAL (which membrane?).
- **Cytoplasm policy (eukaryote).** GO:0005737 (cytoplasm, IEA) → TOO_GENERAL (never ACCEPT;
  GLUT4 is a membrane protein, cytoplasm says ~nothing). GO:0005829 (cytosol, IEA) on a
  12-pass integral membrane protein → MARK_AS_OVER_ANNOTATED (electronic bulk mapping; the
  row's own evidence does not resolve a soluble cytosolic pool, and an integral multi-pass
  transporter is not a cytosolic protein).
- **Protein binding.** 4× GO:0005515 IPI (DAXX-family/CHC22 PMID:19478182 P53675 & Q00610;
  CREB3 PMID:25910212 O43889-2; ALG13 PMID:33961781 Q9NP73) → REMOVE (protein-binding policy:
  uninformative; no evidence-backed specific MF to MODIFY into).
- **Pleiotropic/neuronal (mouse-genetics ISS/IEA).** learning/memory (GO:0007611/7614/7616),
  BDNF receptor signaling (GO:0031550), synaptic-vesicle budding (GO:0098694), presynapse
  (GO:0098793), white fat cell proliferation (GO:0070343), response to ethanol (GO:0045471),
  cellular response to hypoxia (GO:0071456) → KEEP_AS_NON_CORE (real but not the muscle/fat
  glucose-uptake core; mostly transferred from rat ortholog).
- **IBA rows (phylo):** PTHR23503 placement confirms GLUT4 (PTN002512307, SF120) is inside
  every seed clade and is itself a seed for PM, endomembrane, MF transporter, perinuclear,
  cellular-response-to-insulin IBAs → ACCEPT/KEEP as appropriate, no overrule.
  GO:0070837 (dehydroascorbic acid transport, IBA) — seeds are GLUT1/2/3 paralogs; DHA
  transport is a genuine conserved Class-I GLUT secondary activity, GLUT4 included →
  KEEP_AS_NON_CORE (not core; glucose is the physiological substrate).
- **GO:0150104 (transport across blood-brain barrier, NAS PMID:30280653)** →
  MARK_AS_OVER_ANNOTATED. The cited reference is a general BBB physiology review; the BBB
  glucose transporter is GLUT1 (SLC2A1), not GLUT4. UniProt tissue specificity restricts
  GLUT4 to muscle and fat. NAS (non-traceable author statement) does not establish GLUT4
  does BBB transport.

## Sources
Primary UniProt P14672 (file:human/SLC2A4/SLC2A4-uniprot.txt). Key experimental papers:
2649253 (cloning, insulin-responsive transporter), 12556481 (PM/insulin response),
14562105 (TUG; external side of PM, vesicle membrane), 8300557 (dileucine endomembrane
targeting), 19478182 (CHC22/GLUT4 vesicle), 25004245 (surface GLUT4 / transporter activity
in human adipocytes), 31112275 (insulin-stimulated PM trafficking, placenta), 12467732 (TGN).
No deep-research provider file was present; research compiled from cached publications and
curated UniProt.
