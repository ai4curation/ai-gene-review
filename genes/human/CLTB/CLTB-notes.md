# CLTB review notes

## Scope

CLTB is the human SF28 clathrin light-chain B paralog in PTHR10639. The CLTA and CLTB branches split after the craniate/tunicate node, but both vertebrate light chains retain the central clathrin-heavy-chain-binding region and the canonical three-heavy/three-light-chain coat role.

External deep research could not be generated in this checkout because the configured command reported that `falcon` and `perplexity` were unavailable. I used the UniProt curated record, all GOA rows, the PTHR10639 PAINT/phylo slices, cached Reactome events, and cached primary references instead.

## Literature receipts

- PMID:3267234 supports LCb as a human clathrin light-chain paralog with a conserved central heavy-chain-binding region.
- PMID:11889126 supports direct interaction of HIP1 and HIP12/HIP1R with clathrin light chain; the corresponding GOA rows remain bare protein-binding rows and are removed under the project policy.
- PMID:30975920 explicitly distinguishes CLCa-specific spreading and migration from CLCb depletion. Its GO:0072318 and GO:0072583 NAS rows were kept only where module, PAINT or Reactome evidence independently supported the term.
- A 2026-12-08 UniProt lookup of the rat TreeGrafter donor P08082 found exact RGD rows for GO:0042277 peptide binding and the GO:0060170 ciliary membrane / GO:0005802 trans-Golgi network locations, plus IDA/SynGO rows for GO:0048488 and GO:0098835. The SynGO-derived CLTB rows are therefore kept as non-core neuronal clathrin-coat contexts rather than left unresolved from the broader rat PAINT synaptic-vesicle-membrane IBD, while the generic peptide-binding row overgeneralizes the specific clathrin-heavy-chain interaction.
- The mouse-derived ciliary and trans-Golgi CLTB TreeGrafter locations still need curator review against their donor evidence; the ciliary row is plausible because worm CLIC-1 marks the periciliary membrane compartment, but this is not the same compartment as GO:0060170 ciliary membrane.
- PMID:21297582 and PMID:23532825 are the ComplexPortal sources for mitotic TACC3/ch-TOG/clathrin rows; the rows are kept as non-core because the complex is clathrin-based but the cached abstracts do not separate CLTB from the triskelion.

## PAINT assessment

The PTHR10639 PAINT rows are retained for CLTB. The only non-self molecular-function IBD is GO:0032050 at the Eukaryota root, seeded by human CLTA; the Jackson and Parham LCa/LCb sequence comparison plus the UniProt CLTB subunit statement support the same heavy-chain-binding core in CLTB, so no CLTB-specific loss is requested.
