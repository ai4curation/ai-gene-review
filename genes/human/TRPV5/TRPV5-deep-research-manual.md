# TRPV5 human manual literature synthesis

No external deep-research provider was available in this checkout: Falcon and Perplexity were not registered in the deep-research client, so this note records the manual synthesis used for the review.

## Core conclusion

- TRPV5 is an apical epithelial Ca2+ channel for renal transcellular calcium reabsorption.
- `just paint-losses human TRPV5` reported no IRD or IKR loss on the TRPV5 lineage, so the broad PTHR10582 calcium-channel, plasma-membrane and calcium-import PAINT nodes were evaluated on biology rather than lineage-specific loss.
- Generic InterPro transport rows were narrowed to the directly supported plasma-membrane calcium-import activity where the row evidence only reached the TRPV channel family.
- Bare `GO:0005515` protein-binding rows were removed under the protein-binding policy while keeping more specific or mechanistically informative oligomerization and calmodulin-binding calls.

## Manual evidence highlights

- WNK3 experiments support TRPV5-mediated Ca2+ uptake and regulated plasma-membrane delivery [PMID:18768590].
- Renal absorption was accepted as the physiological context of the apical calcium-entry step, while urine-volume phenotypes were treated as downstream.
