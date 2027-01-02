# SLC4A11 (Q8NBS3) curation notes

Gene: SLC4A11 (BTR1 / NaBC1 / "Sodium borate cotransporter 1"), human, chr20.
PANTHER PTHR11453 (ANION EXCHANGE PROTEIN), subfamily PTHR11453:SF127
(SOLUTE CARRIER FAMILY 4 MEMBER 11). TCDB 2.A.31 (anion exchanger family).
875 aa (displayed isoform 3). 14 TM helices (UniProt), large ~41 kDa N-terminal
cytoplasmic domain + membrane domain. Homodimer. Disease: CHED (MIM:217700),
FECD4 (MIM:613268), CDPD/Harboyan (MIM:217400).

## The central problem: SLC4A11's transport identity is contested

SLC4A11 is the most divergent member of the SLC4 (bicarbonate-transporter) family
and does NOT behave like the Cl-/HCO3- exchangers (AE1/AE2/AE3) or the Na+-coupled
HCO3- cotransporters. Its actual transported substrate(s) have been reported
differently by different groups:

1. **Na+-coupled borate cotransporter** (original model, Park/Muallem 2004).
   [source: PMID:15525507 "in the presence of borate, NaBC1 functions as an electrogenic, voltage-regulated, Na(+)-coupled B(OH)(4)(-) transporter"] [source: PMID:15525507 "In the absence of borate, NaBC1 conducts Na(+) and OH(-) (H(+))"]. This is the basis for the
   gene name NaBC1 and the Rhea catalytic-activity line in UniProt
   (tetrahydroxoborate + 2 Na+). The human borate activity has since been
   **disputed** by other groups.
   [source: PMID:31273259 "Although plant SLC4A11 orthologs can transport borate27, the report that human SLC4A11 can28, has been disputed21,22."].

2. **Electrogenic water-flux permease** (Casey group, 2013). SLC4A11 facilitates
   osmotic water movement at ~half the unitary rate of AQP1, uncoupled from
   solute flux, Na+-independent, stilbene-disulfonate (DNDS/H2DIDS)-inhibitable,
   and abolished by the CHED mutant R109H (R125H in v2-M1 numbering).
   [source: PMID:23813972 "SLC4A11-mediated water movement was: (i) similar to some AQPs in rate; (ii) uncoupled from solute-flux; (iii) inhibited by stilbene disulfonates (classical SLC4 inhibitors); (iv) inactivated in one CHED2 mutant (R125H)"] [source: PMID:23813972 "the function of SLC4A11 is to facilitate the movement of water across the basolateral corneal endothelium"]. Reproduced in
   [PMID:31273259] and [source: PMID:25007886 "rate of osmotically driven water flux"].
   Note: some authors argue the apparent "water flux" assay partly reflects
   H+/OH- flux; the two models are not fully independent.

3. **Na+-independent and Na+-coupled H+(OH-) transporter / NH3-dependent H+
   transporter** (Kurtz group, 2016). SLC4A11-B and -C move H+ equivalents both
   Na+-independently and Na+-coupled; in the presence of ammonia they run as an
   electrogenic NH3/H+ (NH3-Hn+) cotransporter.
   [source: PMID:27581649 "SLC4A11-B and SLC4A11-C were shown to be multifunctional ion transporters capable of transporting H+ equivalents in both a Na+-independent and Na+-coupled mode"] [source: PMID:27581649 "In the presence of ammonia, SLC4A11-B and SLC4A11-C generated inward currents that were comparable in magnitude"].
   UniProt FUNCTION captures all of these modes
   [source: file:human/SLC4A11/SLC4A11-uniprot.txt "In the absence of B(OH)4(-), acts as a Na(+)-coupled OH(-) or H(+) permeable channel"] (CC FUNCTION) [source: file:human/SLC4A11/SLC4A11-uniprot.txt "In the presence of ammonia, acts as an electrogenic NH3/H(+) cotransporter"].

**It is NOT a classic bicarbonate/Cl- exchanger.** UniProt's FUNCTION field,
despite family membership, lists borate, OH-/H+, water and NH3 — but NOT
bicarbonate. The GO bicarbonate-transporter annotations trace to the SLC4-family
assignment and to Park 2004 (which assayed borate, Na+ and OH-/H+, not a
dedicated HCO3- assay). The phylo file shows the bicarbonate IBA
(PTN000155408) is seeded ONLY by SLC4A11 itself (self-seed), i.e. it rests on
SLC4A11's own contested IDA, not on the HCO3--transporting AE paralogs. Treating
bicarbonate transport as over-annotated for this divergent member.

## Best-supported (reproduced, multi-group) activities -> treat as core/accept
- Water transmembrane transport (GO:0005372 / GO:0006833): IDA in
  [PMID:23813972], [PMID:31273259], [PMID:25007886]; disease-linked (R109H).
- Proton / H+(OH-) transport (GO:0015078, GO:0015252, GO:1902600): reproduced by
  Park 2004 and the Kurtz group [PMID:27581649]; one of the most robust modes.

## Disputed-but-real (keep as non-core, do not remove) activities
- Borate transport (GO:0080139, GO:0046713, GO:0035445): Park 2004 IDA + plant/
  yeast ortholog evidence; human activity disputed [PMID:31273259].
  Provenance for GO:0080139: it is GO's remediation of the obsoleted GO:0046715
  (active borate transmembrane transporter activity, retired as ill-defined),
  made by HGNC-UCL on 2026-02-08 from PMID:15525507; the efflux direction follows
  UniProt's curated CC CATALYTIC ACTIVITY (RHEA:66817, PhysiologicalDirection=left-to-right,
  in->out). Mirrored obsoletion-review: issues/go-annotation/6259 (lists this exact
  UniProtKB:Q8NBS3 / PMID:15525507 annotation, resolution pointed at Rhea 66817).
- Na+ transport (GO:0006814, GO:0035725): Na+-coupled modes genuinely move Na+.
- "Sodium channel activity" (GO:0005272): the Park Na+ conductance is now largely
  reinterpreted as part of the H+(OH-)/Na+-coupled flux, not a selective Na+
  channel -> over-annotation.

## Over-annotated / family-propagated (mark over-annotated)
- Bicarbonate transporter activity + bicarbonate transport (GO:0015106,
  GO:0015701): see above.
- solute:inorganic anion antiporter (GO:0005452), monoatomic anion transport
  (GO:0006820): InterPro AE-family IEA; SLC4A11 is not a Cl-/HCO3- antiporter.
- Vesicle membrane (GO:0012506): ISS/IEA from rat ortholog D3ZVP9; no solid human
  evidence; likely reflects ER-retained/trafficking pool. Over-annotated.
- Regulation of mitochondrial membrane potential (GO:0051881): IMP from siRNA
  [PMID:28642546]; SLC4A11 is a plasma-membrane protein — the ΔΨm drop is a
  downstream consequence of increased ROS, not a direct mitochondrial function.
  (No evidence SLC4A11 localizes to mitochondria; not an MAM claim.)

## Localization (well supported)
- Plasma membrane / cell membrane, multi-pass: EXP/IDA [PMID:25007886],
  [PMID:31273259]; UniProt CC.
- Basolateral plasma membrane of corneal endothelium: IDA [PMID:23813972]
  ("SLC4A11 is present ... along the basal and lateral surfaces"), [PMID:17715183];
  disease-relevant pole for the fluid pump (AQP1 is apical).
- Apical plasma membrane (GO:0016324): IDA [PMID:17715183] — tissue-dependent
  (various epithelia: corneal epithelia, proximal tubule, collecting duct,
  pancreatic ducts, choroid plexus). Non-core relative to basolateral endothelium.

## Physiology / disease process (keep as non-core)
- Transendothelial fluid reabsorption / fluid transport (GO:0042044): the corneal
  endothelial "pump"; loss -> corneal oedema (Slc4a11-/- mice) [PMID:23813972].
- Cellular hypotonic response (GO:0071476): the water-flux assay readout.
- Oxidative stress response (GO:0034599): siRNA knockdown raises ROS and impairs
  NRF2 antioxidant signaling [PMID:28642546] — genuine protective role in corneal
  endothelium, but downstream/regulatory, non-core.
- Ion/cation homeostasis (GO:0030003, GO:0050801): pH/redox/ion balance.
- Regulation of mesenchymal stem cell differentiation (GO:2000739): ISS from mouse
  A2AJN7 (osteogenic commitment via integrin/BMPR1A synergy); By-similarity, non-core.

## Dimerization
- Homodimer: cross-linking + nondenaturing gels [source: PMID:22072594 "Chemical cross-linking and migration in nondenaturing gels showed that SLC4A11 exists as a dimer"]. GO:0046983 protein dimerization activity — keep (non-core, structural).

## Structure
- Cryo-EM structures 7X1G–7X1J (2.84–2.96 A), homodimer, 14 TM. AlphaFoldDB Q8NBS3.

## NH3 transport — not in GOA
NH3/H+ cotransport [PMID:27581649; Myint et al.] is a reported mode with no GOA
row. Left as a suggested question rather than a NEW annotation, because the
mechanism is one of several contested modes and I prefer not to overcommit a NEW
MF on a contested transport identity.

## Searches performed
- Read all 8 cached publications (15525507, 17715183, 22072594, 23813972,
  25007886, 27581649, 28642546, 31273259). 23813972, 28642546, 31273259 have
  full text; others abstract-only.
- Reviewed UniProt Q8NBS3 flat file (FUNCTION, CATALYTIC ACTIVITY, SUBCELLULAR
  LOCATION, topology, disease, family).
- Reviewed SLC4A11-phylo.yaml (PTHR11453) for the 5 IBA rows.
