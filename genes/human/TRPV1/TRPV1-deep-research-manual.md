# TRPV1 human manual literature synthesis

No external deep-research provider was available in this checkout: Falcon and Perplexity were not registered in the deep-research client, so this note records the manual synthesis used for the review.

## Core conclusion

- TRPV1 is a capsaicin-, proton- and noxious-heat-gated Ca2+-permeable plasma-membrane channel in nociceptive signaling.
- `just paint-losses human TRPV1` reported no IRD or IKR loss on the TRPV1 lineage, so the broad PTHR10582 calcium-channel, plasma-membrane and calcium-import PAINT nodes were evaluated on biology rather than lineage-specific loss.
- Generic InterPro transport rows were narrowed to the directly supported plasma-membrane calcium-import activity where the row evidence only reached the TRPV channel family.
- Bare `GO:0005515` protein-binding rows were removed under the protein-binding policy while keeping more specific or mechanistically informative oligomerization and calmodulin-binding calls.

## Manual evidence highlights

- Human VR1/TRPV1 produced capsaicin-, pH- and temperature-gated inward currents and capsaicin-induced intracellular Ca2+ increases in heterologous cells [PMID:11050376; PMID:11226139; PMID:11243859].
- Capsazepine is a useful antagonist row but is a pharmacological context, not a separate core process.
