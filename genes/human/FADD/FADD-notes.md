# FADD notes

## 2026-09-30

- The core human FADD/MORT1 activity is a death-fold adaptor function, not a catalytic one. The
  two original discovery papers identify FADD as a Fas/APO1 death-domain interactor and already
  separate its C-terminal death-domain receptor contact from an N-terminal self-association
  region [source: PMID:7538907 "identified a novel interacting protein, FADD"] (FADD, a novel death domain-containing protein, interacts with the death domain of Fas and initiates apoptosis) [source: PMID:7536190 "the region upstream to the death domain prompts self-association of the protein"] (A novel protein that interacts with the death domain of Fas/APO1 contains a sequence motif related to the death domain).
- In FAS/CD95 signaling, FADD is the DISC adaptor between the receptor death domain and
  initiator-caspase DEDs. Medema et al. found that CD95 recruits FADD/MORT1 into the DISC and
  that FLICE/CASP8 contacts FADD through its N-terminal DED [source: PMID:9184224 "Here we show that FLICE binds to FADD through"] (FLICE is activated by association with the CD95 death-inducing signaling complex (DISC)). Later NMR/mutational data refine this to a death-domain contact with
  CD95 and a DED contact with procaspase-8 [source: PMID:16762833 "self-association surface necessary to form a productive complex"] (The structure of FADD and its mode of interaction with procaspase-8).
- CASP10 and CFLAR/cFLIP bind the same FADD DED assembly logic: caspase-8 and caspase-10 DEDs
  both interact with FADD [source: PMID:11717445 "both interact with the death-effector domain of FADD"] (Caspase-10 is an initiator caspase in death receptor signaling), and 2024 structures of
  FADD-procaspase-8-cFLIP complexes describe the ternary DED assemblies that route death-receptor
  inputs to apoptosis or survival/necroptosis decisions [source: PMID:38710704 "Fas-associated protein with death domain (FADD), procaspase-8, and cellular"] (Deciphering DED assembly mechanisms in FADD-procaspase-8-cFLIP complexes regulating apoptosis).
- The TRAIL and TNFR1 rows should be curated as the same class of FADD adaptor biology rather
  than as many standalone generic `protein binding` assertions. In death-receptor pathways,
  ligand-bound FAS and TRAIL receptors recruit FADD, while TNFR1 can form a secondary TRADD/RIPK1
  complex that recruits FADD and caspase-8; enteropathogenic E. coli NleB1 blocks this by
  GlcNAcylating FADD Arg117 [source: PMID:24025841 "FADD then recruits pro-caspase-8 forming the death-inducing signalling complex (DISC)"] (Bacterial blockade of death receptor signaling by glycosylation of death domains). The NleB1 physical interaction itself belongs on the pathogen
  effector, not as a FADD molecular function.
- FADD also has noncanonical cytosolic branches that should remain non-core: it is part of
  RIPK1/CASP8/CFLAR ripoptosome complexes [source: PMID:21737330 "It contains RIP1, FADD, caspase-8, caspase-10"] (cIAPs block Ripoptosome formation, a RIP1/caspase-8 containing intracellular cell death complex differentially regulated by cFLIP isoforms), and human FADD deficiency impairs
  both Fas-dependent apoptosis and interferon-mediated antiviral immunity [source: PMID:21109225 "viral infections result from impaired interferon immunity"] (Whole-exome-sequencing-based discovery of human FADD deficiency).
- I kept the broad mouse-derived lymphoid-organ, T-cell homeostasis, kidney, cocaine, mechanical
  stimulus, NF-kappaB, cytokine, and pathogen-response rows out of the core review. They read as
  downstream loss-of-function phenotypes or ARBA/Compara transfers, while the direct molecular
  work of FADD is assembling death receptor, ripoptosome, and antiviral adaptor complexes.
