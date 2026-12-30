# dlc (DeltaC, Q9IAT6, DLLC_DANRE) review notes

Module: zebrafish segmentation clock and somite boundary formation.

## Source files

- `dlc-uniprot.txt`: UniProt Swiss-Prot entry Q9IAT6 fetched from the EBI Proteins API
  (rest.uniprot.org is blocked here). Entry version 139 (04-NOV-2026). PE 2 (transcript level).
- `dlc-goa.tsv`: 65 GOA rows fetched by the repo's `fetch_goa_data` from QuickGO.
- Stub review seeded with all 65 rows. The two UniProt-cited papers (PMID:10585570, PMID:11100729)
  were not in `publications/` despite the setup note, so they were fetched with `fetch-pmid`, as were
  PMID:17417625, 17702912, 18248098, 21653612, 18430417, 40069165 (found by Europe PMC title search).
- QuickGO annotation search was used to see WITH/FROM and extensions (e.g. GO:0007219 TAS row has
  occurs_in UBERON:0002329 somite; GO:0045746 IBA seeds are only MGI:1859388 and RGD:70953, both Dll3).

## Protein

664 aa single-pass type I membrane protein: signal peptide 1-20, extracellular 21-511 with MNNL
(Notch_ligand_N), DSL (154-198) and eight EGF-like repeats (4 and 7 calcium-binding type), TM 512-532,
cytoplasmic tail with C-terminal ATEV PDZ-binding motif (UniProt FT, sequence analysis).

## Literature findings

- Expression: tailbud, PSM stripes and posterior half of somites; also retina, cranial ganglia,
  sensory epithelia, notochord, vessels, pronephros [source: PMID:10585570 "In the mesoderm, expression is visible by 50% epiboly; it is seen subsequently in the tail bud, in stripes in the presomitic mesoderm and in the posterior half of each somite."].
- Synchronisation: [source: PMID:11100729 "the essential function of Notch signalling in somite segmentation is to keep the oscillations of neighbouring presomitic mesoderm cells synchronized"].
- bea = dlc: [source: PMID:16125692 "we show that the final member of the group, beamter (bea), codes for the Notch ligand DeltaC"]; also [source: PMID:16607654 "we show here that bea mutants are defective in the zebrafish dlC gene"].
- dlc is an oscillator component: [source: PMID:15766754 "We find that dlc is required for coherence of wavelike expression domains of cyclic genes her1 and her7 and maintenance of their expression levels, as well as for cyclic transcription of dlc itself, confirming that dlc is a component of the segmentation oscillator."]
- DeltaC synchronises in posterior PSM, DeltaD primes: [source: PMID:17417625 "Oscillations of adjacent cells are synchronized and amplified by deltaC in the posterior presomitic mesoderm as cell movement subsides and cells maintain stable neighbour relationships."]
- Coupled oscillators: [source: PMID:17702912 "This clock comprises a multicellular genetic network of synchronized oscillators, coupled by intercellular Delta-Notch signaling."]
- Mechanism: [source: PMID:18248098 "The oscillating levels of these proteins also drive oscillating expression of the Notch ligand DeltaC, and thereby activate Notch cyclically in the neighbouring cells."]
- Direct test: [source: PMID:24715465 "In DeltaC-defective embryos, in which endogenous Notch signalling fails, the artificial pulses restore synchrony, thereby rescuing somite formation."]
- Dimers: [source: PMID:21653612 "We use our antibodies to show that these Delta proteins can bind to one another homo- and heterophilically"]; [source: PMID:40069165 "DeltaC and DeltaD proteins form homo- and heterodimers"];
  2025 work also finds Notch promotes deltaC/deltaD transcription (positive feedback).
- Trafficking: Mib/Mib2 ubiquitylate and internalise DeltaC [source: PMID:17196985 "They function similarly in Notch signaling by using DeltaC as a common substrate."]; endogenous DeltaC mainly in cytoplasmic puncta
  [source: PMID:19056830 "we showed that DeltaA, DeltaC and DeltaD is primarily located in cytoplasmic puncta"].
- MAGI binding via C terminus [source: PMID:15509766 "These ATEV Deltas include Delta1 and Delta4 in mammals and DeltaD and DeltaC in the zebrafish."].
- Non-clock roles: HSC specification from somite with dld, via Notch3 in sclerotome [PMID:21654806,
  PMID:25230933, PMID:25428693]; V2a/V2b interneuron fate [source: PMID:24768892 "On the other hand, DeltaA, DeltaC, and Notch1a mainly contribute to the V2a/V2b cell fate determination."]; hindbrain neurogenesis
  and hypochord [PMID:16125692]; arterial Notch activation redundantly with dll4 [source: PMID:24598161 "which are both required for early Notch activation in etv2 -positive cells, alone are dispensable for arterial differentiation"]; trunk vessel patterning secondary to somite guidance cues [PMID:16607654].
- deltaC(tv2) splice variant signals poorly in somitogenesis but strongly in midline [PMID:18430417].

## Decisions of note

- GO:0005737 cytoplasm IDA (PMID:19056830) MODIFY to GO:0031410 cytoplasmic vesicle (punctate staining;
  cytoplasm policy).
- GO:0045746 negative regulation of Notch signaling IBA: UNDECIDED. Seeds are only Dll3 (cis-inhibitor);
  DeltaC behaves as an activating ligand. PANTHER tree could not be read (phylo tooling blocked).
- Broad ARBA/InterPro terms entailed by kept specific terms marked TOO_GENERAL (ancestry checked via
  QuickGO ancestors: somitogenesis has ancestors GO:0048646, GO:0035282, GO:0009952; GO:0048514 under
  GO:0035239; GO:0060218 under GO:0048863 and GO:0030097; GO:0021514 under GO:0007417; GO:0060842 under
  GO:0030855; GO:0061056 under GO:0048513; GO:0030165 under GO:0019904).
- No NEW rows: no GO term for "segmentation clock" synchronisation exists (QuickGO search), and the core
  claims are already covered by Notch binding, Notch signaling pathway, somitogenesis, plasma membrane.

## Not verified

- PMID:18296487 (identical protein binding): DeltaC homophilic hit is only in Fig. 2, not in cached prose.
- PMID:16225858 and PMID:16545363: abstracts do not mention dlc; ZFIN attached dlc genotypes, deferred.
- PMID:17196985 perinuclear location (IGI) and PMID:16125692 neuron development phenotypes: full text
  not cached.
- No direct biochemical DeltaC-Notch ectodomain binding assay in zebrafish was found; Notch binding rests
  on the IBA and functional Notch activation data.
- PANTHER tree for IBA rows not readable here.

## Deep research

No deep-research provider file (`dlc-deep-research-*.md`) was generated for this review: the deep-research providers were not run in this environment. These notes and the cached publications under `publications/` are the literature record. Generate a provider file with `just deep-research DANRE dlc` where the providers are available.
