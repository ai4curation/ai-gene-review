# OGT review notes

## 2026-12-23 review (AI, mTORC1-linked enzymes batch)

Sources read:
- `OGT-uniprot.txt` (O15294): three FUNCTION blocks (main enzyme; mOGT isoform cytotoxicity; sOGT substrate
  selectivity), both CATALYTIC ACTIVITY reactions (seryl and threonyl, EC 2.4.1.255), SUBUNIT (TPR oligomerisation,
  THAP1/THAP3-HCFC1-OGT, NSL, Sin3a-Tet1, MLL5-USP7, TET interactions), SUBCELLULAR LOCATION per isoform,
  ALTERNATIVE PRODUCTS, INTERACTION table (used only to map partner accessions to symbols).
- Cached publications with full text: 17882263, 20824293, 21240259, 21285374, 22865885, 22923583, 23103939, 23222540,
  23353889, 23629655, 24474760, 24842875, 26237509, 26678539, 27527864, 27713473, 28584052, 30699359, 30770249,
  37962578, 34667079. Abstract-only: 9083067, 9083068, 12150998, 12670868, 15361863, 18288188, 20018852, 20200153,
  21295698, 22984288, 23352454, 23777819, 24995978, 25419848, 26369908, 27505673, 27705803, 28554894, 28637651,
  31527085, 33406421, 34074792, 37541260, plus the interactome papers.
- Reactome R-HSA-3321805, R-HSA-5675482, R-HSA-5689630, R-HSA-9687828, R-HSA-9828175 (titles from the HEAD cache).
- PANTHER tree not reachable; OGT is itself a seed of node PTN002892972 and no IBA row was overruled.

Key findings:
- Core 1: protein O-acetylglucosaminyltransferase (GO:0097363), protein O-linked glycosylation, nucleoplasm and
  cytosol. 25 rows carry this activity, including structures with peptide substrate and reaction-coordinate snapshots
  [PMID:21240259, PMID:23103939, PMID:26237509].
- Core 2: OGT also cleaves HCF-1 in the same active site [PMID:21285374, PMID:28584052]. GO has no term for this
  activity, so a proposed_new_terms entry ("HCF-1 proteolytic maturation activity") backs the second core function and
  the protein processing / positive regulation of proteolysis rows are ACCEPTed.
- mTORC1 link (ACCEPTed): OGT O-GlcNAcylates RPTOR Thr-700, promoting Raptor-Rag binding and mTOR recruitment to the
  lysosome [PMID:37541260], with the FNIP1 arm [PMID:30699359] and UniProt's FUNCTION text behind it; the glucose
  response row is accepted with it.

Decisions:
- 39 bare GO:0005515 rows REMOVE, grouped by partner (29 partner groups), each naming the partner and saying where the
  informative claim is kept (substrates HCFC1, PFKL, EZH2, KMT2E, TRAK1, FNIP1, SNAP29; recruiters SIN3A, TET2/TET3,
  THAP1/THAP3, PROSER1).
- Reference problems. PMID:22865885 (row 0) and PMID:24842875 (row 115) are cached with full text and never mention
  OGT or O-GlcNAc; PMID:22984288 (rows 97, 98) is abstract-only and likewise does not. Three WRONG_REFERENCE source
  defects filed against GOA_EBI, all confidence SUSPECTED, requested_change CHECK (the cached copies could be
  incomplete, and for row 0 the claim itself is supported by PMID:12150998). Rows 97/98 are UNDECIDED.
- Rows 155/156 assert opposite directions of stem-cell-population maintenance from one abstract-only NAS reference
  that attributes the phenotypes to Fam60a/Sin3a: both UNDECIDED.
- Apoptotic process MARK_AS_OVER_ANNOTATED: ecdysone-inducible mOGT overexpression, isoform N-terminus-dependent.
- Cytoplasm (5 rows) and membrane TOO_GENERAL; signal transduction and response to nutrient KEEP_AS_NON_CORE on
  peripherality (neither has an asserted descendant in this review, checked against QuickGO ancestors).
- Mitochondrion / mitochondrial membrane KEEP_AS_NON_CORE: isoform mOGT only, rows carry no isoform qualifier.
- Chromatin DNA binding KEEP_AS_NON_CORE with the doubt recorded: every documented chromatin route is via TET, HCF-1,
  SIN3A or NSL; the mouse IDA behind the Ensembl transfer (PMID:22878500) could not be read.
- Mouse-transfer process rows (mitophagy, haemopoiesis, gluconeogenesis, circadian, synapse, thermogenesis,
  postsynaptic receptor localization) KEEP_AS_NON_CORE.

Limits: PMID:37541260 and PMID:18288188 are abstract-only, so the Rac-signalling IDA row could not be checked and was
deferred to the curator; PANTHER unreachable.
