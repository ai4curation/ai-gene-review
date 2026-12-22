# Carbon-utilization regulator evidence: batch 11

Date: 2026-12-22 UTC. Reference organism: Pseudomonas putida KT2440.

| Regulator | Annotation outcome | Target and pathway evidence |
| --- | --- | --- |
| GlpR / PP_1074 / Q88NX9 | Review four original rows; add native negative regulation (IMP) and composite DNA-binding repressor activity (IC). Refine DNA binding through the original DeoR signature; retain generic TF activity because the signature does not determine sign. | One native glpD promoter repression relationship, PP_1073. Deletion and complementation establish the effect; physical occupancy remains unresolved. The computationally identified promoter is not a mapped GlpR operator. |
| PcaR / PP_1375 / Q88N41 | Review 13 original rows; add composite DNA-binding activator activity (IC). Retain activation/autorepression; refine experimental binding to core promoter binding. Record two CollecTF CC scope queries and one InterPro pathway-scope query. | One conserved pcaIJ activation relationship, corresponding KT2440 target PP_3951. PRS2000 binding/footprinting and RNAP assembly are separated from KT2442 pathway-expression context. Directness remains unresolved for native KT2440. |

GlpR controls the timing and heterogeneity of growth on glycerol; this does not establish antibiotic persistence, direct G3P binding, or native mevalonate biosynthesis. PcaR contributes to RNAP-promoter assembly, supporting transcription participation, while the chemical transformations of protocatechuate are performed by its regulated enzymes. The 1999 assembly assay used E. coli RNAP and did not measure RNA output or establish a DNA-twisting mechanism.

The 2024 PcaR structure's deposited sequence (8EJU entity 1) exactly matches Q88N41, whereas its Methods-cited legacy GenBank translation differs at nine positions. This construct-provenance discrepancy remains a question; recombinant ligand and yeast biosensor results are not relabeled as native KT2440 regulon evidence.

## Validation and evidence limits

Both scoped gene validations and both LinkML regulatory sidecars pass. **61 cached quotations verify**, with no failed or missing-source quotations; **11 external PROSITE/GO excerpts remain unchecked** by the cache matcher and were inspected directly. PcaR's RNAP-assembly and autorepression excerpts use `supporting_text_fulltext` because the immutable local publication cache is abstract-only; automatic quote matching does not certify them. Three history records accompany the two gene reviews and this page. Independent annotation-reviewer consultation found no remaining substantive blocker after correcting the GlpR promoter/operator distinction.

All **17 original annotation payloads** and **10 protected source files** match their baselines. Four publications were newly fetched; two existing cached publications were restored verbatim from Git. Existing provider research and publication caches were not manually edited. Falcon authentication and Perplexity-lite quota failures prevented generation of missing research; authored notes record primary research and the failures. FEBA was unavailable and no negative fitness conclusion was inferred.

The retained Python 3.12 runtime emits compatibility advisories against the project's 3.13 request. No local environment or lockfile mutation occurred. No full-corpus validation is claimed. CollecTF source queries follow the cross-corpus scope issue in [COLLECTF_EVALUATION](../../COLLECTF_EVALUATION.md); no bulk corpus correction or upstream notification is included.

## Capacity

Before intake: 25.14 GB across five unfinished workstreams. This sparse Orca-managed checkout is the sixth workstream, based on `f0023cc4b05e3d125984700846990b00b019c2a2`; no additional intake is started at the six-workstream limit. Delivery measurement: **26,007,288 KiB (26.63 GB)**, including shared Git/runtime once, retained research-client environments, and task temporary files. This is file allocation, not APFS physical free-space recovery.
