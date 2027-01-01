# ASPFU fleA

## 2026-12-04

FleA / AFL is the `Q4WW81` fucose-specific lectin from the FungiDB first batch.
`just fetch-gene ASPFU fleA --no-fetch-titles` reported no UniProt PANTHER
family, so this is a classification or family-coverage gap rather than a
missing terminal IBA row.

The provider-backed Perplexity deep-research run was unavailable in this sparse
worker; I recorded the local primary-literature synthesis in
`fleA-deep-research-manual.md` instead.

The key GO review points are compact:

- Accept the SigSci `GO:0141025 adhesion of symbiont to host cell surface via
  host glycoprotein` EXP row. Kerr et al. showed that recombinant FleA and
  A. fumigatus conidia bind purified lung mucin glycoproteins in a
  fucose-dependent manner, that three independent `fleA` deletions have much
  weaker mucin binding, and that FleA binds RAW264.7 and primary human alveolar
  macrophage surfaces in a fucose-dependent manner [source: PMID:27058347 "Our studies show that FleA protein and Aspergillus fumigatus conidia bind avidly to purified lung mucin glycoproteins in a fucose-dependent manner."] [source: PMID:27058347 "We first explored binding of recombinant FleA to macrophages by flow cytometry and showed that FleA binds very strongly to the surface of RAW264.7 mouse macrophages and primary human alveolar macrophages in a fucose-dependent manner."].
- Add `GO:0042806 fucose binding`. The original Kuboi et al. purification found
  a 32 kDa native L-fucose lectin, Houser et al. 2013 measured recombinant
  FleA/AFL hemagglutination and glycan-array binding to fucosylated glycans,
  and Houser et al. 2015 structurally analyzed AFL bound to several
  fucose-containing glycans [source: PMID:23695231 "The hemagglutinin is a 32-kilodalton protein that shows activity as an L-fucose lectin."] [source: PMID:24340081 "The glycan array data revealed the ability of AFL to bind to various fucosylated oligosaccharides."] [source: PMID:25760594 "A detailed study of structures of AFL complexed with several monosaccharides and oligosaccharides, including blood-group epitopes, was combined with affinity data from SPR and discussed in the context of previous findings."].
- Add `GO:0009986 cell surface` as a direct location for the resting-conidial
  adhesin pool. Kerr et al. detected endogenous FleA-RFP strongly in resting
  conidia, weaker in swollen conidia, and almost not at all in hyphae, and
  Houser et al. detected AFL in conidia by anti-AFL antibody staining
  [source: PMID:27058347 "FleA fluorescence was high on resting conidia (with some variation among conidia), low in swollen conidia, and largely absent in hyphae (Fig 3B and 3C)."] [source: PMID:24340081 "The observation of stained conidiophores (Figure 7C-E) shows the antibody binding, predominantly on the conidia, whereas the hyphal part exhibits no or very little interaction."].
- Do not add `GO:0005576 extracellular region` from the Kerr et al. culture
  supernatant result. FleA was detected in concentrated resting-conidium
  supernatants, but the protein lacks a canonical signal peptide, so that
  experiment does not establish a secretory pathway or distinguish regulated
  export from shedding or release.
- Do not add `GO:0008270 zinc ion binding` from the three curated UniProt
  Zn(2+) binding features at residues 244, 246, and 252. UniProt maps them to a
  PDB 4D52 structure from Houser et al. 2015, but the available FleA papers
  establish fucose binding rather than a zinc-dependent physiological activity.
- Do not add a host inflammatory-response process from the IL-8 induction
  assay. Houser et al. showed that purified AFL stimulates IL-8 production by
  cultured human bronchial cells in a fucose-inhibitable manner, but this
  exogenous-protein assay does not show that FleA modulates host cytokine
  signaling during fungal growth in vivo.

FleA is not a straightforward fungal virulence factor in immunocompetent lungs:
the 2016 paper found worse infection after `fleA` deletion and concluded that
host mucins and macrophages recognize FleA to protect the host [source: PMID:27058347 "These findings demonstrate that FleA is not a virulence factor for Aspergillus fumigatus. Instead, host recognition of FleA is a critical step in mechanisms of mucin binding, mucociliary clearance, and macrophage killing that prevent Aspergillus fumigatus pneumonia."]. Its natural environmental ligand
therefore remains the main open biological question.
