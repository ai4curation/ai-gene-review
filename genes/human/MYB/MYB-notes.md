# MYB manual review notes

## 2026-12-05 MYB family review

- Built this review manually from the cached UniProt/GOA records, PAINT PTHR45614 context, Reactome event summaries, and primary PMID caches; no generated deep-research provider output was available in this workspace.
- The core MYB claim is nuclear sequence-specific DNA-binding RNAP II transcription-activator activity. UniProt summarizes the curated activity as recognition of `5'-YAAC[GT]G-3'`, and PMID:25857263 directly supports ANK1/miR-486 transactivation in human CD34+ progenitors.
- Kept the lineage and B-cell outputs as non-core contexts: PMID:25857263 supports erythroid promotion and megakaryocyte restraint through MYB, ANK1, miR-486-3p and MAF; PMID:20484083 supports MYB in the GATA3/Th2 program; PMID:20531406 supports MYB/FOXM1-dependent target activation and a smaller negative regulon in germinal-center-derived B cells.
- Treated the rat Ensembl Compara context transfers as UNDECIDED because the cached human review material has no primary support for direct MYB participation in those rat-specific hypoxia, ischemia, smooth-muscle, hepatic-stellate, or testosterone contexts.
- Recorded two row-specific source problems without letting them drive the term-level decision: the Complex Portal nucleus row cites PMID:20829347, an unrelated CHOP/PPARgamma ER-stress paper, and Reactome R-HSA-9011971 describes estrogen-responsive expression of the MYB gene, not MYB protein activity.
