# LTK (leukocyte tyrosine kinase receptor) review notes

## Literature search scope

No provider deep-research file exists for LTK (no API keys in this campaign). The
literature work below is my own. Searches run against PubMed E-utilities on
2026-12-11:

- "Deorphanization leukocyte tyrosine kinase extracellular proteome" -> PMID:25331893
- "LTK ER-resident receptor tyrosine kinase secretion" -> PMID:31227593
- "leukocyte tyrosine kinase zebrafish iridophore" -> PMID:18369445, PMID:29317532 (and others not used)
- "ALKAL ligands in vivo neural crest zebrafish ltk" -> PMID:29317532
- "Ltk knockout mice" -> no mammalian loss-of-function study of Ltk itself found among the hits
- "LTK lupus" -> PMID:14695357

Read (abstract or full text as cached in publications/): every PMID cited in
LTK-goa.tsv (PMID:10445845, 17910947, 26418745, 30061385, 34646012, 34819663,
35384245, 7650032, 7685902, 8084603, 8910363, 9223670) plus PMID:25331893,
26630010, 31227593, 18369445, 29317532, 20548102, 14695357.

## Key facts with provenance

- LTK is an RTK of the ALK/insulin-receptor superfamily; the full-length cDNA
  encodes extracellular, transmembrane and kinase domains, and splicing also gives
  kinase-less and soluble products [source: PMID:7685902 "These cDNAs predict a truncated receptor protein lacking the tyrosine kinase domain and a soluble receptor protein that has neither a transmembrane nor a tyrosine kinase domain."].
- Ligands: FAM150A/ALKAL1 and FAM150B/ALKAL2 were found by an extracellular
  proteome screen [source: PMID:25331893 "Only two related secreted factors, FAM150A and FAM150B (family with sequence similarity 150 member A and member B), stimulated LTK phosphorylation."] [source: PMID:25331893 "FAM150A binds LTK extracellular domain with high affinity (K(D) = 28 pM)."]. AUG-alpha (ALKAL2) activates both ALK and LTK, while
  AUG-beta (ALKAL1) is LTK-specific [source: PMID:26630010 "We show that the previously established LTK ligand FAM150A (AUG-β) is specific for LTK and only weakly binds to ALK."]. Structure: ALKAL1/2 bind the TNF-like/glycine-rich ectodomain and
  drive two-fold symmetric dimeric receptor assemblies (two receptors tenting one
  cytokine molecule) [PMID:34646012].
- Kinase signaling: chimeric EGFR-LTK receptors autophosphorylate and couple via
  Shc/Grb2 to Ras [PMID:7650032], via IRS-1 (Tyr485) and Shc (Tyr862) to growth
  and survival [PMID:8910363], and via direct p85 binding at Tyr753 to PI3K-
  dependent survival [PMID:9223670]. Wild-type LTK in COS cells associates with
  PLC-gamma1, p85, GAP and Raf-1 in a kinase-dependent way [PMID:8084603].
- Location: LTK is reported as an ER-resident RTK in HepG2 cells, where it
  regulates ER exit-site number and ER-to-Golgi transport and phosphorylates Sec12
  [source: PMID:31227593 "Here, we show that leukocyte tyrosine kinase (LTK) is an ER-resident receptor tyrosine kinase. Depletion of LTK as well as its pharmacologic inhibition reduces the number of ER exit sites and slows ER-to-Golgi transport."]. In LTK transgenic mice activated LTK was seen on intracellular
  membranes, presumably ER [PMID:10445845]. Ligand activation by extracellular ALKALs
  in transfected cells nevertheless implies a functional surface pool, and UniProt
  records cell membrane from PMID:34646012. This location question is unresolved.
- In vivo: zebrafish ltk (shady) is required for iridophore specification from
  neural crest [PMID:18369445]; zebrafish Alkals are in vivo Ltk ligands and the
  triple alkal mutant phenocopies ltk loss [PMID:29317532]. No mammalian Ltk
  loss-of-function phenotype was found in this search.
- Disease: CLIP1-LTK fusion is an oncogenic driver in NSCLC [PMID:34819663];
  a gain-of-function Ltk polymorphism near the p85 YXXM motif is associated with
  murine and human SLE [PMID:14695357].

## Review decisions worth flagging

- GO:0030298 receptor signaling protein tyrosine kinase activator activity (IDA
  PMID:30061385, UniProt; and the ARBA IEA copy). This term describes the ligand
  (ALKAL2) that activates the kinase, not the receptor. The same paper was
  annotated on the same day (2022-02-04) with GO:0030298 on ALKAL2, ALK and LTK
  (QuickGO by reference). I read the full text of PMID:30061385; it shows ALKAL2
  activating LTK and nothing in which LTK activates another kinase. REMOVE, with a
  WRONG_TERM source defect to UniProt.
- GO:0007169 IMP PMID:9223670 and protein-binding IPIs are fine/handled per policy.
- PMID:17910947 (RNAi screen in SH-SY5Y; abstract does not name LTK): the two
  BHF-UCL IMP rows are kept as non-core / undecided since the screen data are in
  the full text, which is not cached.
- Added NEW rows: ER membrane (IDA) and positive regulation of ER to Golgi
  vesicle-mediated transport (IMP), both from PMID:31227593.
