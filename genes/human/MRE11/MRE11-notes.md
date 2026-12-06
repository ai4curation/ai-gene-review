# MRE11 curation notes

## 2026-12-05 fetch and family scope

`just fetch-gene human MRE11` seeded 257 existing GO annotations for the single human member of PTHR10139. `just fetch-gene-pmids human MRE11` found the GOA publication set already cached or fetched new missing PMIDs.

Deep research through `deep-research-client` was unavailable in this runtime: both the OpenAI and Perplexity providers reported that only `claude_code` was configured. I therefore built the review directly from the cached UniProt/GOA records, cached Reactome entries, the fetched primary papers, and the PANTHER IBA tree context rather than creating a synthetic `*-deep-research-*.md` file.

`just paint-losses human MRE11` reported no current IRD/IKR losses for MRE11. `just phylo human MRE11` generated `MRE11-phylo.yaml`; the PAINT row for `GO:0097552 mitochondrial double-strand break repair via homologous recombination` traces to an assertion at the Eukaryota family root with the yeast MRE11 ortholog as the only resolved seed, so the review treats that row as a mitochondrial over-propagation rather than evidence for human mitochondrial MRN activity.

## Functional synthesis

Human MRE11 is the nuclease subunit of the RAD50-MRE11-NBN/MRN complex. The retained core focuses on the two MRE11 catalytic activities, single-stranded DNA endonuclease and 3'-5'-DNA exonuclease, at broken DNA ends in the nucleoplasm and at chromosomal double-strand-break sites. Direct and curated evidence also supports MRN roles in ATM/checkpoint signaling, end resection for homologous recombination, replication-fork restart, NHEJ/MMEJ contexts, telomere damage responses, R-loop suppression, and cytosolic DNA sensing, but these are broader or more contextual than the nuclease activities themselves.

The many bare `GO:0005515` protein-binding rows are removed under the project protein-binding policy. Specific MRN-complex, DNA-binding, nuclease, site-of-double-strand-break, and repair-process annotations preserve the mechanistic relationships; individual generic IPI rows for RAD50, NBN, CtIP/RBBP8, SAMHD1, DYNLL1, ATF2, and other partners do not add an informative molecular function term.
