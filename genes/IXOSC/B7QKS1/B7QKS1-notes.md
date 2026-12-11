# B7QKS1/CIAO1 review notes

## Research

- `just deep-research-falcon IXOSC B7QKS1 --fallback perplexity-lite --timeout 900` failed because neither the Falcon nor Perplexity provider was available in this runtime; no provider research file was generated.
- `just fetch-gene-pmids IXOSC B7QKS1` found no PMIDs in the seeded GOA rows.
- `just mod-description-deep-research IXOSC B7QKS1` skipped IXOSC because no MOD provider is configured for this organism.
- I found no paper that directly assayed I. scapularis B7QKS1/CIAO1 activity, cytosolic Fe/S assembly complex membership, or cytosolic Fe/S protein maturation.

## PANTHER / PAINT

- `just phylo IXOSC B7QKS1` was run against the shared PANTHER 19 sqlite database. B7QKS1 is the I. scapularis leaf PTN001837359 in PTHR19920:SF0, "CYTOSOLIC IRON-SULFUR PROTEIN ASSEMBLY PROTEIN CIAO1-RELATED".
- `just paint-losses IXOSC B7QKS1` reported no IRD or IKR loss on the B7QKS1 lineage.
- The GO:0016226 iron-sulfur cluster assembly and GO:0097361 cytosolic [4Fe-4S] assembly targeting complex IBA rows are both placed at the PTHR19920 root. B7QKS1 is nine steps below that root with no duplications on the path.
- The human O76071 CIAO1 seed and the Drosophila FBgn0033972 seed sit in the Opisthokonts/Arthropoda branch that contains B7QKS1.

## Annotation decisions

- Kept GO:0016226 iron-sulfur cluster assembly for both the PAINT and combined InterPro/PANTHER/UniRule rows.
- Kept GO:0097361 cytosolic [4Fe-4S] assembly targeting complex for both the PAINT and combined InterPro/PANTHER rows.
- Modified the ISS GO:0051604 protein maturation row to GO:0016226 iron-sulfur cluster assembly because the human CIAO1 evidence supports Fe/S protein maturation through cytosolic Fe/S cluster assembly, not generic maturation of proteins.
