# TRPV3 human manual literature synthesis

No external deep-research provider was available in this checkout: Falcon and Perplexity were not registered in the deep-research client, so this note records the manual synthesis used for the review.

## Core conclusion

- TRPV3 is a warm/agonist-gated Ca2+-permeable and Na+-permeable plasma-membrane channel with SNX11-dependent lysosomal trafficking.
- `just paint-losses human TRPV3` reported no IRD or IKR loss on the TRPV3 lineage, so the broad PTHR10582 calcium-channel, plasma-membrane and calcium-import PAINT nodes were evaluated on biology rather than lineage-specific loss.
- Generic InterPro transport rows were narrowed to the directly supported plasma-membrane calcium-import activity where the row evidence only reached the TRPV channel family.
- Bare `GO:0005515` protein-binding rows were removed under the protein-binding policy while keeping more specific or mechanistically informative oligomerization and calmodulin-binding calls.

## Manual evidence highlights

- Independent human TRPV3 papers support warm-activated Ca2+ entry, Na+ conductance, tetramer/pentamer channel assemblies and SNX11 routing of plasma-membrane TRPV3 to lysosomes [PMID:12077604; PMID:26818531; PMID:37648856; PMID:38691614].
- The large PMID:36115835 PDZ/PBM screen was kept out of core function; its bare binding rows were removed.
