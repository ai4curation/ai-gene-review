# CLTB review notes

## Scope

CLTB is the human SF28 clathrin light-chain B paralog in PTHR10639. The CLTA and CLTB branches split after the craniate/tunicate node, but both vertebrate light chains retain the central clathrin-heavy-chain-binding region and the canonical three-heavy/three-light-chain coat role.

External deep research could not be generated in this checkout because the configured command reported that `falcon` and `perplexity` were unavailable. I used the UniProt curated record, all GOA rows, the PTHR10639 PAINT/phylo slices, cached Reactome events, and cached primary references instead.

## Literature receipts

- PMID:3267234 supports LCb as a human clathrin light-chain paralog with a conserved central heavy-chain-binding region.
- PMID:11889126 supports direct interaction of HIP1 and HIP12/HIP1R with clathrin light chain; the corresponding GOA rows remain bare protein-binding rows and are removed under the project policy.
- PMID:30975920 explicitly distinguishes CLCa-specific spreading and migration from CLCb depletion. Its GO:0072318 and GO:0072583 NAS rows were weighed carefully rather than treated as generic CLTB primary evidence.
- The exact rat TreeGrafter donor/source evidence was not cached for the GO:0048488 and GO:0098835 Ensembl rows, so those source-specific projections are unresolved rather than kept from the broader rat PAINT synaptic-vesicle-membrane IBD.
- PMID:21297582 and PMID:23532825 are the ComplexPortal sources for mitotic TACC3/ch-TOG/clathrin rows; the rows are kept as non-core because the complex is clathrin-based but the cached abstracts do not separate CLTB from the triskelion.

## PAINT assessment

The PTHR10639 PAINT rows are retained for CLTB. The only non-self molecular-function IBD is GO:0032050 at the Eukaryota root, seeded by human CLTA; the Jackson and Parham LCa/LCb sequence comparison plus the UniProt CLTB subunit statement support the same heavy-chain-binding core in CLTB, so no CLTB-specific loss is requested.
