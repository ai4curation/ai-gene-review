# TRPV6 human manual literature synthesis

No external deep-research provider was available in this checkout: Falcon and Perplexity were not registered in the deep-research client, so this note records the manual synthesis used for the review.

## Core conclusion

- TRPV6 is an epithelial plasma-membrane Ca2+-selective channel important for intestinal and placental calcium uptake.
- `just paint-losses human TRPV6` reported no IRD or IKR loss on the TRPV6 lineage, so the broad PTHR10582 calcium-channel, plasma-membrane and calcium-import PAINT nodes were evaluated on biology rather than lineage-specific loss.
- Generic InterPro transport rows were narrowed to the directly supported plasma-membrane calcium-import activity where the row evidence only reached the TRPV channel family.
- Bare `GO:0005515` protein-binding rows were removed under the protein-binding policy while keeping more specific or mechanistically informative oligomerization and calmodulin-binding calls.

## Manual evidence highlights

- Human CaT1/TRPV6 promotes saturable Ca2+ uptake in oocytes, is regulated by Ca2+/calmodulin, and has open and closed human channel structures [PMID:11097838; PMID:11248124; PMID:29258289].
- Placental variant evidence supports the calcium-uptake role but was not inflated into every systemic phenotype of neonatal hyperparathyroidism [PMID:29861107].
