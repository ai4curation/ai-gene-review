# HAS3 manual review notes

Provider-generated deep research was not available in this checkout: the configured
research stack exposed only `claude_code`, while the Falcon and Perplexity fallbacks
failed. I completed this review from the fetched GOA and UniProt records, Reactome's
HAS1/HAS2/HAS3 hyaluronan-polymerization event, the local PTHR22913 PAINT slice, and
the cached primary publications.

## Core activity and localization

HAS3 is the third human HAS/NodC-family plasma-membrane hyaluronan synthase.
Spicer et al. first described human HAS3 from a genomic fragment and showed that
a mouse Has3 open reading frame drove high-level HA synthesis in COS-1 cells
`[PMID:9083017]`; a later comparison of human HAS1-3 found that HAS3 produces
HA rapidly even at low UDP-sugar supply `[PMID:23303191]`.

O-GlcNAcylation and UDP-sugar supply regulate HAS3 localization and output.
Vigetti et al. reported that UDP-GlcNAc and UDP-GlcA availability controls
HAS3 O-GlcNAcylation and rapid recycling between the plasma membrane and
endosomes `[PMID:26883802]`. The plasma membrane is therefore the core active
location, while early endosome and Golgi rows are kept as non-core trafficking
or oligomerization compartments.

## Oligomers and cable phenotypes

FRET and proximity ligation assays support HAS3-containing homomeric and
heteromeric HAS complexes and their detection in the Golgi and plasma membrane
`[PMID:25795779]`. I kept identical protein binding and the broad
UDP-N-acetylglucosamine transferase complex rows as non-core because they
capture supported assembly states rather than a separate catalytic function.

The renal epithelial cell paper shows that HAS3 overexpression increases
pericellular HA coats and cable formation `[PMID:16900089]`. I kept positive
regulation of hyaluronan cable assembly as a non-core overexpression phenotype
but removed the `hyaluronan cable` cellular-component row, because the paper
supports HAS3 increasing extracellular HA cable formation rather than HAS3
itself localizing in the cable.
