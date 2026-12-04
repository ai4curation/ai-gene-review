# KAT5 notes

## 2026-12-04

- Reviewed in the PTHR10615 MYST family split with KAT6A, KAT6B, KAT7, and KAT8.
- Deep research is not available in this child checkout: the wrapper reports only the `claude_code` provider, and the attempted `perplexity-lite` run fails before writing a provider file. This review is therefore grounded in the cached UniProt record, GOA-seeded PMIDs, PANTHER/PAINT, Reactome where cited by GOA, and additional `just fetch-pmid` cache hits.
- `just paint-losses human KAT5` reports no IRD or IKR losses on the KAT5/Q92993 lineage.
- Working synthesis: KAT5/TIP60 is the catalytic MYST acetyltransferase of the NuA4 and Piccolo NuA4 complexes, acetylating histone H2A/H4 residues in chromatin regulation and DNA double-strand break repair and also acetylating several non-histone substrates in mitosis, autophagy, innate immunity, and lipid metabolism.
- HPA ENSG00000172977 reports immunofluorescence support for KAT5 with `Reliability (IF)=Supported`, `Subcellular location=Nucleoplasm,Vesicles,Cytosol`, and `Subcellular main location=Nucleoplasm`; this independently supports the current GOA HPA nucleoplasm row and the matching Reactome nucleoplasm assertions.
