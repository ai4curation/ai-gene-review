# P12076 notes

2026-12-11:
- `just fetch-gene LEIMA P12076` seeded four IEA rows: InterPro2GO ATP binding, protein folding, ATP hydrolysis activity, and UniProtKB-SubCell mitochondrion.
- `just fetch-gene-pmids LEIMA P12076` found no GOA PMIDs to cache. The curation instead cached the *L. major* mitochondrial-stress-protein paper, PMID:8314893, and the trypanosomatid HSP70 family paper, PMID:27371955.
- Perplexity deep research was unavailable, so the manual synthesis was recorded in `P12076-deep-research-manual.md`.
- UniProtKB:P12076 maps to TriTrypDB `LmjF.30.2460` and PANTHER `PTHR19375`. PMID:27371955 identifies `LmjF.30.2460` as `LmjF_HSPA9A`, one of the chromosome-30 genes clustering with human mitochondrial HSPA9.
- `just phylo LEIMA P12076` could not run because the local PANTHER release sqlite was absent; the review instead used the committed PTHR19375 PAINT slice, family review, and tree-node summaries for family-level `GO:0016887` and `GO:0044183` support.
- P12076 has no GO-Central IBA rows despite the PTHR19375 assignment and LEIMA having IBA rows elsewhere. The missing family-root Hsp70 and mitochondrial-HSPA9 branch propagations were recorded as a candidate accession-scope PAINT/GOA question.
