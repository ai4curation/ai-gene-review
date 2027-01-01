# EPHB6 (O15197) curation notes

## Sources and search

No provider deep-research file is available for this gene (no API keys in this
session). This synthesis is written from the cached publications for every PMID
in GOA plus the experimental papers cited in the UniProt record (O15197), all
fetched with `just fetch-pmid`:

- PMID:9207182 (abstract only) - cloning of HEP/EPHB6, lack of kinase activity
- PMID:10984508 (abstract only) - EPHB6/EFNB2/EFNB3 in neuroblastoma
- PMID:11713248 (abstract only) - transphosphorylation by EphB1, Cbl binding
- PMID:12517763 (abstract only) - JNK inhibition in T cells
- PMID:15955811 (abstract only) - biphasic adhesion/migration, Fyn association
- PMID:19234485 (abstract only) - breast carcinoma invasiveness
- PMID:34431498 (full text) - biochemistry of the EphB6/EphA10 intracellular regions
- PMID:22939624, PMID:35384245, PMID:36115835 - high-throughput interaction screens

## Identity and architecture

EPHB6 is a single-pass type I membrane protein of the Eph receptor family with an
ephrin ligand-binding domain, fibronectin type III repeats, a transmembrane helix,
a juxtamembrane (JM) region, a pseudokinase domain, a SAM domain and a C-terminal
PDZ-binding motif [source: PMID:34431498 "Besides their ectodomains, Eph receptors harbour four major intracellular components: an N-terminal juxtamembrane (JM) region, a kinase domain, a sterile α-motif (SAM) domain, and a PDZ domain-binding motif (PBM) located at the C-terminus: a domain architecture shared by EphB6 and EphA10"].
UniProt places the signal peptide at 1-31 (N-terminal sequencing, PMID:15340161)
and the TM helix at 595-615.

## Kinase-dead pseudokinase

- Six invariant catalytic residues are substituted and no kinase activity was
  detected [source: PMID:9207182 "six invariant amino acids such as a lysine in the ATP-binding site and an aspartic acid in the phosphotransfer site of a conserved catalytic domain were substituted with other amino acid residues in HEP. Thus, no intrinsic tyrosine kinase activity was detectable in the catalytic domain expressed in CHO-K1 cell transfectants"].
- Recombinant intracellular region shows no autophosphorylation [source: PMID:34431498 "neither exhibited any residual catalytic activity, with no autophosphorylation observed upon addition of ATP/Mg2+"].
- Substitutions are in the beta3 Lys and the Asp residues of the activation and
  catalytic loops [source: PMID:34431498 "as would be expected for EphB6 and EphA10, which have substitutions of the β3 Lys, and Asp residues in both the activation and catalytic loops"].
- Mammal-specific loss: [source: PMID:34431498 "Interestingly, only EphB6 orthologues in mammals are predicted to be catalytically inactive, while those in fish, reptiles and birds are predicted to be catalytically active owing to the retention of all the essential catalytic residues to catalyse ATP hydrolysis."]
  This matters for the IBA rows: the kinase-bearing PAINT terms are placed at a
  Bilateria node and the catalytic loss is recent (mammalian), so propagation of
  the parent kinase term is a PAINT/ontology issue, not a tree-placement error.
- Still binds ATP (KD ~94 uM) [source: PMID:34431498 "Each of EphB6 and EphA10 bound ATP with an apparent KD of 94 μM and 95 μM, respectively"].
  Biological meaning unknown [source: PMID:34431498 "Although the biological consequences of EphB6 and EphA10 binding to ATP in cells remains to be investigated"].

## Signalling by trans-phosphorylation

- Phosphorylated in trans by kinase-active EphB1, ligand dependent, in a
  hetero-complex; binds c-Cbl constitutively [source: PMID:11713248 "EphB1-induced EphB6 phosphorylation was ligand-dependent and required the functional catalytic activity of EphB1. EphB1 not only transphosphorylated EphB6, but together they also formed a stable hetero-complex."].
- Phosphorylated by EphB4 on JM tyrosines, which then dock SH2 domains
  [source: PMID:34431498 "We identified tyrosine residues in the JM region of EphB6 as EphB4 substrates, which can bind the SH2 domains of signalling effectors, including Abl, Src and Vav3, consistent with cellular roles in recruiting these proteins for downstream signalling."].
  pJX2 (pY651) is the principal docking site [source: PMID:34431498 "indicating that pJX2 is the principal site for SH2 domain binding"].
- Constitutive association with Fyn; Src-family-dependent phosphorylation at high
  ephrin-B2 [source: PMID:15955811 "EphB6 is constitutively associated with the Src family kinase Fyn. High concentrations of ephrin-B2 induced tyrosine phosphorylation of EphB6 through an Src family kinase activity."].

## Ligands and cellular outcomes

- Ephrin-B ligands: ephrin-B1 [source: PMID:12517763 "stimulation with the EphB6 ligand, ephrin-B1"], ephrin-B2 [PMID:15955811].
  Neuroblastoma paper names ephrin-B2 and ephrin-B3 as its ligands [source: PMID:10984508 "High-level expression of transcripts encoding EPHB6 receptors (EPHB6) and its ligands ephrin-B2 and ephrin-B3 (EFNB2, EFNB3) is associated with low-stage NB"].
- Biphasic regulation of adhesion/migration; cytoplasmic domain required for the
  repulsive arm [source: PMID:15955811 "EphB6 promoted cell adhesion and migration when stimulated with low concentrations of ephrin-B2, whereas it induced repulsion and inhibited migration upon stimulation with high concentrations of ephrin-B2"].
- T cells: inhibits TCR-induced JNK, IL-2 and CD25 (overexpression in Jurkat,
  dominant-negative) [source: PMID:12517763 "overexpression of EphB6 in Jurkat T cells and stimulation with the EphB6 ligand, ephrin-B1, results in the selective inhibition of TCR-mediated activation of JNK but not the MAPK pathway"].
- Tumour suppression-like phenotypes in neuroblastoma (PMID:10984508) and breast
  carcinoma (PMID:19234485) overexpression models; these are context phenotypes,
  not core function.

## Interaction screens

- HSP90AB1 (PMID:22939624, PMID:35384245): HSP90 client binding of a kinase-like
  domain. Uninformative as GO MF.
- PMID:36115835 is a PDZ-domain/PBM affinity survey (holdup); all 23 partners
  (DLG1-3, MAGI1/2, SCRIB, PATJ, GRIP1/2, TJP1, LNX1/2, MPDZ, GOPC, GORASP2...)
  are PDZ proteins binding the EPHB6 C-terminal PBM [source: PMID:36115835 "Here, we measure the affinities of 65,000 interactions involving PDZ domains and their target PDZ-binding motifs (PBM)"].
  Supports GO:0030165 PDZ domain binding.
- PMID:35384245 (RTK interactome; AP-MS/BioID) - GOPC, GORASP2, HSP90AB1; method
  does not resolve binding mode.

## Ontology issue (kinase inheritance)

GO:0005003 ephrin receptor activity is_a GO:0004714 transmembrane receptor protein
tyrosine kinase activity, and GO:0005005 is_a GO:0005003, so every positive row to
these terms entails protein kinase activity, contradicting the curated
NOT|enables GO:0004672 rows (IDA, IKR). Decision: MODIFY those rows to GO:0004888
transmembrane signaling receptor activity (the non-catalytic parent, supported by
ligand-induced signalling evidence). A GO request to reparent the ligand-named
ephrin receptor terms off the kinase class is being drafted in the receptor-kinase
inheritance project (open PR, not yet on main).

## Review decisions summary

- NOT protein kinase activity (3 rows): ACCEPT.
- GO:0005003 TAS, GO:0005005 IBA, GO:0038023 TAS: MODIFY -> GO:0004888.
- ATP binding (IDA, IEA): KEEP_AS_NON_CORE.
- SH2 domain binding IDA: ACCEPT.
- Protein binding: PDZ-survey rows MODIFY -> PDZ domain binding; HSP90 and
  AP-MS rows REMOVE.
- Ephrin receptor signaling pathway IBA: ACCEPT; RTK signaling IEA: MODIFY to it.
- Axon guidance IBA: MARK_AS_OVER_ANNOTATED; dendrite IBA: KEEP_AS_NON_CORE.
- Plasma membrane (IBA, IEA, 31 TAS): ACCEPT; membrane IEA: TOO_GENERAL;
  extracellular region: KEEP_AS_NON_CORE (secreted isoform 3); cytosol TAS
  (gamma-secretase CTF inferred from EPHB2): MARK_AS_OVER_ANNOTATED.

## Revision after PR review (2026-12-07)

- GORASP2 (Q9H8Y8) and GOPC (Q9HD26) PMID:35384245 AP-MS/BioID rows changed
  from REMOVE to MODIFY -> GO:0030165 PDZ domain binding: both are PDZ-domain
  proteins and both appear in the PMID:36115835 holdup set (PDZ domain to EPHB6
  C-terminal PBM), so the binding mode is resolved for these partners. HSP90AB1
  stays REMOVE (chaperone client).
- Ephrin binding: the GO:0005003 TAS and GO:0005005 IBA rows now list both
  GO:0004888 (receptor role) and the NTR ephrin binding (ligand identity:
  ephrin-B1 [source: PMID:12517763 "the EphB6 ligand, ephrin-B1"], ephrin-B2
  [PMID:15955811]). Added a matching proposed_new_terms entry (same name as in
  the EPHA10 review) and an ephrin-binding core function. The GO:0038023 row
  keeps GO:0004888 only, since its cloning paper has no ligand data.

## Second revision after PR review (2026-12-08)

- HSP90AB1 rows (PMID:22939624, PMID:35384245): REMOVE -> MODIFY to
  GO:0051087 protein-folding chaperone binding ("Binding to a chaperone
  protein", checked in OLS). The binding mode is the subject of the cited
  paper [source: PMID:22939624 "HSP90 is a molecular chaperone that associates with numerous substrate proteins called clients."];
  EPHB6 is the client. Non-core; not carried into core_functions.
- Axon-guidance IBA reason: the negative is now scoped to the papers searched
  (GOA PMIDs plus the UniProt-cited experimental papers, no provider deep
  research), not "any species".
- Reactome: one SUSPECTED / CHECK source defect on the R-HSA-3928578 plasma
  membrane TAS row. Participant lists read from the Reactome content service on
  2026-12-08: EPHB6 (O15197) is a participant of R-HSA-3928578 (catalyst:
  protein tyrosine kinase activity of EPH-ephrin oligomers), R-HSA-3928627 and
  R-HSA-4093332, i.e. a kinase-dead receptor sits in catalytic sets.
- Core functions 1 (GO:0004888) and 3 (ephrin binding NTR) stay separate: a
  core function cannot carry both molecular_function and
  proposed_molecular_function.
- Status set to COMPLETE (no PENDING rows; validation clean apart from
  environment warnings). Provider deep research is still absent; the search
  scope is recorded under "Sources and search".
