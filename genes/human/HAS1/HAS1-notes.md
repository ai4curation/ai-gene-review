# HAS1 manual review notes

Provider-generated deep research was not available in this checkout: the configured
research stack exposed only `claude_code`, while the Falcon and Perplexity fallbacks
failed. I completed this review from the fetched GOA and UniProt records, Reactome's
HAS1/HAS2/HAS3 hyaluronan-polymerization event, the local PTHR22913 PAINT slice, and
the cached primary publications.

## Core activity and localization

HAS1 is a processive plasma-membrane hyaluronan synthase. Reactome summarizes the
human paralogs as integral membrane dual-action glycosyltransferases that use
UDP-GlcA and UDP-GlcNAc to polymerize HA and extrude it from the cell
`[Reactome:R-HSA-2160851]`. The original HAS1 cDNA cloning paper established that
human HAS1 expression increases hyaluronan production in transfected cells and
confers hyaluronan-dependent CD44 adhesiveness `[PMID:8798544]`. Spicer et al.
reported that the three human/mouse HAS genes encode predicted plasma-membrane
proteins with multiple transmembrane domains `[PMID:9169154]`.

The PAINT family review keeps the broad root `GO:0000271` polysaccharide
biosynthetic process placement because it is sound for processive polymer
synthases in the family, but the hyaluronan synthase activity and hyaluronan
biosynthetic process root placements are too deep for Alg8/NodC-like relatives.
The human HAS1 IBA rows are therefore accepted as valid within the vertebrate HAS
subfamilies, while the family review asks PAINT to move those more specific gains
from the LUCA root to the vertebrate HAS clade.

## Oligomerization and non-core contexts

Fluorescence resonance energy transfer and proximity ligation assays showed that
human HAS1, HAS2 and HAS3 form homomeric and heteromeric complexes with each other
and that HAS-containing complexes are detected in both Golgi apparatus and plasma
membrane `[PMID:25795779]`. I kept the complex and Golgi rows as supported but
non-core because they describe assembly or trafficking pools around the core
plasma-membrane polymerase.

The PDGF response row is kept as a non-core stimulus response: PDGF-BB induced
HAS1 and HAS2-linked hyaluronan synthesis in fibroblasts `[PMID:17324121]`. The
cell-adhesion TAS row from the original HAS1 cloning paper was marked
over-annotated because HAS1 produces the HA matrix ligand rather than itself
performing cell adhesion `[PMID:8798544]`. The fibrosarcoma migration row from
`PMID:19577615` was generalized away from fibroblast migration because the
abstract supports HT1080 motility, not normal fibroblast identity.
