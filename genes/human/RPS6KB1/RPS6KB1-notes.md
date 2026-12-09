# RPS6KB1 curation notes

## 2026-12-09 family review

Falcon/perplexity deep research was unavailable for this run, so the review rests on the cached primary PMID records, Reactome event caches, UniProt, and the generated PTHR24351 PAINT node snapshot.

Key calls:

- RPS6KB1 is retained as a core mTORC1-regulated p70 S6 kinase: UniProt curates both serine and threonine phosphotransfer reactions, and the Reactome S6K1 events directly model phosphorylation of RPS6, EEF2K, EIF4G and EIF4B.
- The p70 S6K/Sch9 TORC1 PAINT node `PTN000682103` is too deep for the p90 RSK branches, but the TORC1-signaling term remains correct for human RPS6KB1/RPS6KB2.
- The `PMID:22797923` ZNRF2 row was not retained as GO:0004712: the cached abstract does not show a direct RPS6KB1 assay, and RPS6KB1 is a serine/threonine kinase rather than a dual-specificity serine/threonine/tyrosine kinase.
- Reactome reaction rows support S6K1 kinase activities but their cached text does not assert cytosol; the five cytosol rows were left undecided rather than backed with a generic cytoplasm quote.
