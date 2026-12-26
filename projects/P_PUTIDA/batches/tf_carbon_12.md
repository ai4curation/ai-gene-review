# Carbon- and aromatic-utilization regulator evidence: batch 12

Date: 2026-12-23. Reference organism: Pseudomonas putida KT2440.

| Regulator | Annotation outcome | Target and pathway evidence |
| --- | --- | --- |
| PhhR / PP_4489 / Q88EH4 | Complete 16 original rows. Accept the CollecTF binding, activator and protein-DNA complex rows (IPI/IMP). Mark DNA-templated transcription as over-annotated. Nucleotide binding, DNA binding and unsigned regulation are too general. Keep ATP binding (AAA+ motifs, untested) and cytoplasm as non-core. Add negative regulation as TAS, with an open full-text request for the assay. | Eight relationships: direct phhAB activation (ITC binding plus site mutation); activation of PP_2827 and PP_2078 (ligand-independent) and of PP_3122, PP_3434 and hmg (ligand-dependent); and repression of its own promoter and of paaY. Directness is unresolved where the abstract does not show the assay. Phenylalanine/tyrosine catabolism is regulated context. |
| GltR-II / PP_1012 / Q88P41 | Complete eight original IEA rows. Accept response-regulator, phosphorelay and cis-regulatory binding from the domain evidence. Generic DNA binding and unsigned regulation are too general. Keep cytoplasm, cytosol and protein-DNA complex as non-core. Add positive regulation (IMP, KT2440 mutant microarrays and fusions) and generic DNA-binding TF activity (IC). | One gtsABCD activation relationship, directness unresolved. Glucose uptake is regulated context. The P. aeruginosa ortholog GltR is a repressor released by GtrS phosphorylation; that sign and its targets are not transferred to KT2440. |

PhhR is an NtrC-family protein that activates sigma-70 promoters. Its ATP-binding motifs are kept as a domain property; no claim is made about ATP-dependent activation. No repressor MF is proposed for PhhR until the repression assay is read. GltR-II gets no signed activator MF, because KT2440 binding has not been tested. PaaX (PP_3286) was considered and dropped: its KT2440 evidence is a disruption phenotype only.

## Validation and evidence limits

- Both scoped gene validations pass.
- Both LinkML regulatory-evidence files pass `validate_regulatory_evidence.py` (structure, identity, reference links and quotes).
- The PhhR papers are cached as abstracts. Their strain is inferred from the CollecTF KT2440 genome anchor, not stated in the abstracts. The KT2440 GltR-2 paper is also abstract-only (PMC gave no full text). The P. aeruginosa GltR paper is cached as full text.
- Perplexity deep research was not available in this environment, so no provider report exists for either gene; this is recorded in the notes.
- UniProt, GOA and existing publication files were not edited.
- No full-corpus validation is claimed. Project-status updates are separate from this content PR.

## Capacity

Before intake: one unfinished content workstream besides the coordinator, which is PR 8791. This cloud session uses a single checkout with no extra worktrees. At delivery the measured allocation is **14 GB** for the checkout (repository, `.venv` and GO database cache) and **1.6 GB** for `~/.cache`. This is file allocation.
