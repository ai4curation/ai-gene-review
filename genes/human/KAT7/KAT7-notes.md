# KAT7 notes

## 2026-12-04

- Reviewed in the PTHR10615 MYST family split with KAT5, KAT6A, KAT6B, and KAT8.
- Deep research is not available in this child checkout: the wrapper reports only the `claude_code` provider, and the attempted `perplexity-lite` run fails before writing a provider file. This review is therefore grounded in the cached UniProt record, GOA-seeded PMIDs, PANTHER/PAINT, Reactome where cited by GOA, and additional `just fetch-pmid` cache hits.
- `just paint-losses human KAT7` reports no IRD or IKR losses on the KAT7/O95251 lineage.
- Working synthesis: KAT7/HBO1 is the catalytic subunit of HBO1 acetyltransferase complexes; BRPF scaffold complexes direct H3K14 acetylation, JADE scaffold complexes direct H4K5/H4K8/H4K12 acetylation, and these activities support transcription and DNA replication licensing.
- HPA ENSG00000136504 reports immunofluorescence support for KAT7 with `Reliability (IF)=Supported`, `Subcellular location=Nucleoplasm,Cytosol`, and `Subcellular main location=Nucleoplasm`; this independently supports the current GOA HPA nucleoplasm row and agrees with the ComplexPortal/UniProt/Reactome nucleoplasm assertions.
