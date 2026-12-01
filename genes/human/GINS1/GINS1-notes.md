# GINS1 notes

Deep research via Falcon with a Perplexity-lite fallback was attempted on 2026-11-30 and failed because neither provider was available in this runtime. This review is therefore based on the cached GOA rows, the UniProtKB entry, GOA-seeded primary papers, the Reactome GINS-complex event, and the PTHR12914 PAINT slice.

GINS1 encodes the human PSF1 subunit of the tetrameric GINS complex. Together with CDC45 and MCM2-7, GINS is part of the CMG helicase that activates MCM2-7 and supports leading-strand synthesis at eukaryotic replication forks.

The cached annotations split cleanly into a core nuclear/chromatin CMG/GINS DNA-replication function, generic protein-binding rows, and two compartment calls that overreach the available location evidence:

- `GO:0000811` GINS complex and `GO:0071162` CMG complex are supported by the human GINS crystal structures, the human CMG purification/rolling-circle helicase paper, Reactome, and UniProt's curated complex descriptions.
- `GO:0006260` DNA replication, `GO:0006270` DNA replication initiation, and `GO:1902983` DNA strand elongation involved in mitotic DNA replication are the conserved process context for the GINS/CMG replicative helicase.
- `GO:0005634` nucleus and `GO:0005694` chromosome are supported by the curated UniProt localization statement; GINS1 associates with chromatin as part of human CMG.
- `GO:0005654` nucleoplasm is asserted by a Reactome TAS row, but GINS1's supported functional pool is chromatin-associated and the Reactome event itself is a nuclear GINS-complex assembly event, so the nucleoplasm-specific projection is over-specified.
- `GO:0005737` cytoplasm is present from an old GFP-fusion screen of uncharacterized human cDNAs and a mouse electronic transfer; that evidence does not show a stable endogenous human cytoplasmic GINS1 pool.
