# TRPA1 manual review notes

## Seed and family

- Seed: human **TRPA1** / UniProtKB:O75762, reviewed Swiss-Prot.
- PANTHER: **PTHR47143**, Transient receptor potential cation channel.
- Human reviewed members in PTHR47143: TRPA1 only. The other reviewed family entries are
  mouse/rat TRPA1, *C. elegans* trpa-1, and three Drosophila channels; this PR therefore
  reviews a singleton human family.
- Because PTHR47143 has only one reviewed human member, this PR reviews the human TRPA1
  GOA rows directly and does not add a separate family-review file.
- `just paint-losses human TRPA1` reported that O75762 is not a leaf of the PTHR47143
  tree, so lineage-specific IRD/IKR losses could not be checked.

## Research sources

- Falcon deep research failed locally because `agentapi` was not on `PATH`, and the
  Perplexity fallback was unavailable. I therefore used the seeded GOA rows, the UniProt
  record, cached Reactome summaries, and primary publications cached under `publications/`.
- PMID:10066796 cloned the human cDNA then called ANKTM1/p120 and recognized the
  C-terminal six-transmembrane ion-channel-like region. This is an early sequence paper,
  not a direct plasma-membrane or channel-conductance assay.
- PMID:17164327 showed that mustard-oil isothiocyanates and other thiol-reactive
  electrophiles activate TRPA1 through covalent modification of N-terminal cysteines.
- PMID:20547126 mapped familial episodic pain syndrome to human TRPA1 N855S and showed in
  HEK293 cells that wild-type and mutant human TRPA1 respond to cinnamaldehyde,
  4-hydroxynonenal, mustard oil, menthol, and cold, with enhanced inward current for the
  mutant at neuronal resting potentials.
- PMID:21195050 directly measured single-channel currents through human TRPA1 in HEK293T
  cells and showed Ca2+, Ba2+, Mg2+, Li+, Na+, K+, Rb+, and Cs+ permeability. Calcium-channel
  GO terms can therefore be kept as Ca2+ conductance terms, without claiming Ca2+
  selectivity.
- PMID:21873995 reported O2 regulation of TRPA1: PHD-dependent inhibition in normoxia,
  direct cysteine oxidation in hyperoxia, and relief from PHD inhibition in hypoxia. The
  local cache is abstract-only, so only abstract text is quoted.
- PMID:25389312 purified and reconstituted human TRPA1 into lipid bilayers and recorded
  single-channel cold and chemical activation independent of accessory proteins. The local
  cache is abstract-only, so only abstract text is quoted.
- PMID:25605129 assayed mouse gut TRPA1, MGN3-1 mouse ghrelinoma cells, and mouse feeding
  after cinnamaldehyde treatment; it supports a rodent ortholog inference but not a core
  human TRPA1 food-response role.
- PMID:25855297 provided a human TRPA1 cryo-EM structure and biochemical evidence for a
  tetrameric channel.
- PMID:30990108 expressed human TRPA1 and human EDNRA in HEK293 cells and found that
  endothelin-1 sensitized H2O2-evoked TRPA1-mediated Ca2+ responses; the in vivo
  hyperalgesia part of the paper used mice.
- PMID:32641835 gave later structural and electrophysiological support for human TRPA1
  electrophile sensing and Ca2+ regulation.

## Curation decisions

- Core accepted functions are plasma-membrane Ca2+-permeable nonselective cation-channel
  activity, intracellular/electrophile gating, cold/chemical stimulus detection in pain,
  temperature-gated cation-channel activity, and Ca2+ import into the cytosol.
- Broad parents such as channel activity, gated channel activity, monoatomic ion transport,
  transmembrane transport, membrane, cellular response to stress, and response to
  oxygen-containing compound were treated as too general because the review already keeps
  specific child terms for TRPA1's channel and stimulus-response biology.
- `GO:0005245` voltage-gated calcium channel activity over-specifies the gating mechanism:
  voltage can modulate TRPA1 gating, but the experimentally supported core mechanisms are
  ligand/electrophile, intracellular-Ca2+, oxygen-redox, and temperature gating.
- `GO:0070588` calcium ion transmembrane transport was narrowed to `GO:0097553` calcium ion
  transmembrane import into cytosol because Reactome and the Ca2+ imaging papers describe
  extracellular-to-cytosolic Ca2+ influx.
- The rat Ensembl-Compara rows for bladder contraction, heat response, insulin secretion,
  vasodilation, CO2/caffeine responses, ureteric peristalsis, blood circulation, anion
  transport, and osmolarity-sensing cation-channel activity were left out of the core and
  marked over-annotated for human TRPA1. Some may be true in specialized rodent tissues,
  but the annotations make context-specific orthologous physiology look like central human
  TRPA1 function.
- The inner-ear stereocilium and direct mechanosensation rows were marked over-annotated.
  Kremeyer et al. explicitly noted that Trpa1 knockout mice did not show the hearing
  phenotype expected of an essential stereociliary mechanotransduction channel, and direct
  mechanical gating of human TRPA1 remains separate from the strong chemical/cold channel
  evidence. The same mouse inner-ear model still lingers in a UniProt by-similarity
  FUNCTION statement and is now recorded as an upstream statement to check.
