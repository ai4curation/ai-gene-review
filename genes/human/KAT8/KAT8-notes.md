# KAT8 notes

## 2026-12-04

- Reviewed in the PTHR10615 MYST family split with KAT5, KAT6A, KAT6B, and KAT7.
- Deep research is not available in this child checkout: the wrapper reports only the `claude_code` provider, and the attempted `perplexity-lite` run fails before writing a provider file. This review is therefore grounded in the cached UniProt record, GOA-seeded PMIDs, PANTHER/PAINT, Reactome where cited by GOA, and additional `just fetch-pmid` cache hits.
- `just paint-losses human KAT8` reports no IRD or IKR losses on the KAT8/Q9H7Z6 lineage.
- Working synthesis: KAT8/MOF is a nuclear MYST acetyltransferase that functions in two main complexes: MSL, where it catalyzes H4K16 acetylation, and NSL, where it catalyzes H4K5/H4K8 acetylation at promoters and also regulates mitochondrial transcription.
- UniProt carries several old KAT8 rows on PMID:11742995 and PMID:11965546 that match the MOZ/KAT6A and MORF/KAT6B RUNX literature, not KAT8; the exact KAT8 transcription rows are therefore supported from KAT8 NSL evidence, while unsupported myeloid/negative-transcription/RUNX-binding rows remain unresolved.
- The PAINT NuA4 row on PTN007449682 is a KAT5/TIP60 complex over-propagation into the KAT8 branch. The same node is acceptable for H4K16 acetyltransferase activity because it also has KAT8/MOF support.
- KAT8's mitochondrial transcription role is direct and supported by PMID:27768893, but it is reviewed separately from the nuclear MSL and NSL chromatin functions because the evidence identifies a smaller mitochondrial pool with mtDNA and KANSL3 rather than the canonical promoter or gene-body H4 acetyltransferase complexes.
- HPA ENSG00000103510 reports immunofluorescence support for KAT8 with `Reliability (IF)=Supported`, `Subcellular location=Nucleoplasm`, and `Subcellular main location=Nucleoplasm`; this independently supports the current GOA HPA nucleoplasm row and agrees with the Reactome NSL/MSL nucleoplasm rows.
