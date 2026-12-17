# TRPV2 human manual literature synthesis

No external deep-research provider was available in this checkout: Falcon and Perplexity were not registered in the deep-research client, so this note records the manual synthesis used for the review.

## Core conclusion

- TRPV2 is a Ca2+-permeable nonselective cation channel; inherited growth-cone and brown-fat phenotypes were treated as peripheral or over-annotated.
- `just paint-losses human TRPV2` reported no IRD or IKR loss on the TRPV2 lineage, so the broad PTHR10582 calcium-channel, plasma-membrane and calcium-import PAINT nodes were evaluated on biology rather than lineage-specific loss.
- Generic InterPro transport rows were narrowed to the directly supported plasma-membrane calcium-import activity where the row evidence only reached the TRPV channel family.
- Bare `GO:0005515` protein-binding rows were removed under the protein-binding policy while keeping more specific or mechanistically informative oligomerization and calmodulin-binding calls.

## Manual evidence highlights

- The original VRL-1 paper established a high-temperature-activated TRPV1 paralog [PMID:10201375], and UniProt curates human TRPV2 as a Ca2+-permeable nonselective cation channel.
- The SARS-CoV-2 spike IPI row and the cold-induced thermogenesis rows were not promoted to core molecular function.
