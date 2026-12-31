# WNT7A review notes

UniProt: O00755 (WNT7A_HUMAN), 349 aa precursor, signal peptide 1-31, mature chain 32-349.
HGNC:12786. Secreted, lipid-modified (O-palmitoleoyl Ser-206 by PORCN) Wnt-family ligand.

## Core identity
- Secreted Frizzled ligand acting in the canonical Wnt/beta-catenin pathway.
  UniProt CC:FUNCTION: "Ligand for members of the frizzled family of seven transmembrane
  receptors that functions in the canonical Wnt/beta-catenin signaling pathway" [file:genes/human/WNT7A/WNT7A-uniprot.txt].
- PANTHER family PTHR12027 (WNT RELATED), subfamily SF78 PROTEIN WNT-7A. PAINT node
  PTN000246517 carries frizzled binding (GO:0005109), extracellular region (GO:0005576) and
  canonical Wnt signaling (GO:0060070) IBDs; O00755 is inside the clade and among the
  GO:0005576/GO:0060070 seed lists [file:interpro/panther/PTHR12027/PTHR12027-paint.tsv].

## Receptor binding / mechanism
- Signals through a FZD5 x LRP6 receptor complex; modulated by Dickkopf proteins
  [source: PMID:12857724 "interaction with A FZD5 x LRP6 receptor complex and modulation by Dickkopf proteins"].
- Interacts with FZD5; promotes synapse formation via FZD5 [source: PMID:20530549 "Frizzled-5, a receptor for the synaptic organizer Wnt7a"] (file UniProt SUBUNIT/FUNCTION; PMID:26908622 INTERACTION WITH FZD5).
- Wnt7-specific CNS vascular signaling requires GPR124/RECK: "Interacts (via intrinsically
  disordered linker region) with RECK; interaction with RECK confers ligand selectivity for
  Wnt7 in brain endothelial cells" and WNT7A is "Required for central nervous system (CNS)
  angiogenesis and blood-brain barrier regulation" [PMID:30026314; file UniProt CC:FUNCTION].
- Palmitoleoylation at Ser-206 required for efficient Frizzled binding [file UniProt PTM/LIPID].
- Maintained soluble/active by serum glycoprotein afamin (AFM) 1:1 complex [PMID:26902720].

## Pathway assignment
- Primarily CANONICAL (GO:0060070): FZD5xLRP6 beta-catenin activation (PMID:12857724), CNS
  angiogenesis/BBB via RECK (PMID:30026314), canonical in hippocampal neurons increasing
  presynaptic inputs (PMID:18986540 "Wnt7a and Wnt7b activate canonical signaling").
- Also NON-CANONICAL/PCP in some contexts: corneal wound healing activates beta-catenin AND
  Rac (beta-catenin-independent) and the GOA carries a GO:0060071 PCP IDA from this paper
  [source: PMID:15802269 "Wnt-7a induced the accumulation of beta-catenin and the activation of Rac... in addition to the beta-catenin pathway, Wnt-7a might induce a beta-catenin-independent pathway"].
  JNK-cascade IBA (sub-node PTN000246687) reflects the non-canonical branch. Treated as non-core.

## Developmental / context roles (all downstream of ligand activity -> non-core)
- Limb dorsoventral patterning; FUHRS/LPHAS/Santos syndrome; functionally validated in chick
  limb [PMID:16826533]. Drives forelimb/hindlimb/digit morphogenesis, embryonic axis specification.
- Sexually dimorphic reproductive-tract (Mullerian duct) development and fertility
  [PMID:9790192].
- Chondrogenesis: Wnt-7a/beta-catenin degrades Sox9; BMP-2/p38 downregulates it; cartilage
  condensation and chondrocyte differentiation IDA from chick limb mesenchyme [PMID:17202865].
- Cortical neural progenitor maturation/proliferation; stem cell development; negative
  regulation of neurogenesis [PMID:12843296].
- Synaptic organizer: FZD5-dependent synaptogenesis, dendritic spine growth via CaMKII,
  excitatory synapse assembly/strength [PMID:20530549, PMID:21670302, PMID:18986540]. SynGO
  is_active_in glutamatergic synapse.
- Corneal epithelial wound healing / MMP-12 / epithelial proliferation [PMID:15802269].

## Annotation handling
- GO:0005109 frizzled binding (IBA, IEA) and GO:0060070 canonical Wnt signaling (IBA, IDA x5,
  IEA): ACCEPT, core.
- GO:0048018 receptor ligand activity (IC, IDA x2): ACCEPT as secreted-ligand MF (matches
  merged WNT1/WNT3/WNT3A corpus).
- GO:0005125 cytokine activity (IBA root; IDA PMID:18986540): MODIFY -> GO:0048018 receptor
  ligand activity. The Wnt-family root IBD mis-scopes the secreted ligand as a cytokine;
  matches the merged WNT-family convention.
- GO:0005102 signaling receptor binding (IEA, IPI FZD5, NAS): TOO_GENERAL (parent of the
  accepted frizzled binding; the IPI is itself an FZD5 interaction).
- GO:0005515 protein binding (IPI x12, interactome/WIF1/WLS/RECK/aggregation screens): REMOVE
  under generic-binding policy.
- GO:0005576 extracellular region (EXP, IBA, IEA, TAS): ACCEPT. GO:0005886 plasma membrane and
  GO:0070062 exosome (Reactome TAS): KEEP_AS_NON_CORE (surface-release/carrier). GO:0005788 ER
  lumen, GO:0005796 Golgi lumen, GO:0030666 endocytic vesicle membrane (Reactome TAS):
  MARK_AS_OVER_ANNOTATED (biogenesis/trafficking transit, not a signaling site).
- GO:0016055 Wnt signaling pathway (IEA): TOO_GENERAL (canonical child asserted as core).
- All developmental, synaptic, transcriptional, proliferation and context BP rows:
  KEEP_AS_NON_CORE.

## Diseases
LPHAS (MIM:276820), Fuhrmann syndrome (MIM:228930), Santos syndrome (MIM:613005) — recessive
limb malformation spectrum from partial/null WNT7A loss [file UniProt DISEASE; PMID:16826533].
