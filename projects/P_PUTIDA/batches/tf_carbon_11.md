# Carbon-utilization regulator evidence: batch 11

Date: 2026-12-22 UTC. Reference organism: Pseudomonas putida KT2440.

| Regulator | Annotation outcome | Target and pathway evidence |
| --- | --- | --- |
| GlpR / PP_1074 / Q88NX9 | Review four original rows; add native negative regulation (IMP) and composite DNA-binding repressor activity (IC). Refine DNA binding through the original DeoR signature; retain generic TF activity because the signature does not determine sign. | One native glpD promoter repression relationship, PP_1073. Deletion and complementation establish the effect; physical occupancy remains unresolved. The Results identify a computationally predicted GlpR-binding sequence; this is not measured occupancy. |
| PcaR / PP_1375 / Q88N41 | Review 13 original rows; add composite DNA-binding activator activity (IC). Retain activation/autorepression; refine experimental binding to core promoter binding. Accept the two functional protein–DNA-complex rows; retain one InterPro pathway-scope query. | One conserved pcaIJ activation relationship, corresponding KT2440 target PP_3951. PRS2000 binding/footprinting and RNAP assembly are separated from KT2442 pathway-expression context. Directness remains unresolved for native KT2440. |

GlpR controls the timing and heterogeneity of growth on glycerol; this does not establish antibiotic persistence, direct G3P binding, or native mevalonate biosynthesis. PcaR enhances RNAP-promoter assembly, supporting transcriptional activation without establishing an additional RNA-synthesis execution role. The chemical transformations of protocatechuate are performed by its regulated enzymes. The 1999 assembly assay used E. coli RNAP and did not measure RNA output or establish a DNA-twisting mechanism.

The 2024 PcaR structure's deposited sequence (8EJU entity 1) exactly matches Q88N41, whereas its Methods-cited legacy GenBank translation differs at nine positions. This construct-provenance discrepancy remains a question; recombinant ligand and yeast biosensor results are not relabeled as native KT2440 regulon evidence.

## Validation and evidence limits

Both scoped gene validations and both LinkML regulatory sidecars pass. **66 quotations match local sources**: 64 publication/UniProt quotations and two copies of a primary full-text excerpt preserved in authored notes. There are no failed or missing-source quotations; **nine external PROSITE/GO excerpts remain unchecked** by the cache matcher and were inspected directly. Matching authored notes is not independent verification of the publisher source. PcaR's RNAP-assembly and autorepression excerpts use `supporting_text_fulltext` because the immutable local publication cache is abstract-only; automatic quote matching does not certify them. Six history records accompany the two gene reviews and this page, including the review follow-up. Independent annotation-reviewer consultation found no remaining substantive blocker after checking the corrected GlpR prediction/occupancy distinction and the protein–DNA-complex scope.

All **17 original annotation payloads** and **10 protected source files** match their baselines. Four publications were newly fetched; two existing cached publications were restored verbatim from Git. Existing provider research and publication caches were not manually edited. Falcon authentication and Perplexity-lite quota failures prevented generation of missing research; authored notes record primary research and the failures. FEBA was unavailable and no negative fitness conclusion was inferred.

The retained Python 3.12 runtime emits compatibility advisories against the project's 3.13 request. No local environment or lockfile mutation occurred. No full-corpus validation is claimed. The earlier two CollecTF scope queries are withdrawn. GO:0032993 includes functional DNA-containing assemblies: its child GO:0034206 (enhanceosome) explicitly contains transcription factors and enhancer DNA. This clarifies class scope without assigning enhanceosome to bacterial proteins. The same correction is applied to the open CatR, NtrC and RpoN reviews; no bulk corpus correction or upstream notification is included. The InterPro pathway query remains separate.

## Capacity

Before intake: 25.14 GB across five unfinished workstreams. This sparse Orca-managed checkout is the sixth workstream, based on `f0023cc4b05e3d125984700846990b00b019c2a2`; no additional intake is started at the six-workstream limit. Delivery measurement: **26,007,288 KiB (26.63 GB)**, including shared Git/runtime once, retained research-client environments, and task temporary files. This is file allocation, not APFS physical free-space recovery.
