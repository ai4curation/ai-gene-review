# CLTA review notes

## Scope

PTHR10639 is a compact clathrin light-chain family. Human CLTA sits in SF1 and human CLTB in SF28, both below the Eukaryota root that carries the core PAINT clathrin coat rows.

`just deep-research-falcon human CLTA --fallback perplexity-lite` was attempted on 2026-12-07 but the local deep-research providers were unavailable (`falcon` and `perplexity` were not registered). I therefore reviewed the UniProt curated FUNCTION/SUBUNIT/SUBCELLULAR statements, all fetched GOA rows, the PTHR10639 PAINT/phylo slices, the cached Reactome entries, and the cached primary literature directly.

## Literature receipts

- PMID:3267234 is the key human sequence comparison for LCa/LCb and supports a conserved heavy-chain-binding central helix in both human light-chain paralogs.
- PMID:4066749 directly supports human LCa association with clathrin heavy chain and coordinate incorporation into coated vesicles.
- PMID:21297582 and PMID:23532825 support the TACC3/ch-TOG/clathrin kinetochore-fiber role, which is kept as non-core.
- PMID:30975920 supports a CLTA-specific cell-spreading and migration phenotype; its ComplexPortal GO:0072318 and GO:0072583 NAS rows were kept only where module, PAINT or Reactome evidence independently supported the term.
- A 2026-12-08 UniProt lookup of the rat TreeGrafter donor P08081 found exact RGD rows for GO:0042277 peptide binding and GO:0044877 protein-containing complex binding, a CAFA row for GO:0051020 GTPase binding, and SynGO rows for GO:0048488, GO:0098835 and GO:0098843. The SynGO-derived CLTA rows are therefore kept as non-core neuronal clathrin-coat contexts rather than left unresolved from the broader rat PAINT synaptic-vesicle-membrane IBD; the generic binding rows overgeneralize the specific clathrin-heavy-chain interaction.
- PMID:16595675 supports a CLTA/CALY interaction and calcyon-dependent transferrin uptake, but the GOA row is bare protein binding and is removed under the protein-binding policy.

## PAINT assessment

All five PTHR10639 IBD rows are sound for CLTA. The PTN000067451 heavy-chain-binding row is seeded directly by human CLTA; the PTN000067454 synaptic-vesicle membrane row is narrower and non-core but does not need pruning from the human CLTA lineage.
