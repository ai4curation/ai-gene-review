# Metal-responsive MerR regulators: batch 14

Date: 2026-12-23 UTC. Reference organism: Pseudomonas putida KT2440.

| Regulator | GO review | Regulatory evidence |
| --- | --- | --- |
| PP_0585 / Q88QA9, predicted CueR | Seven original rows: five ACCEPT, one DNA-binding refinement to sequence-specific DNA binding, one generic transcription over-annotation. Copper binding and activation are family-based inferences. | RegPrecise targets remain predictions in notes. The 2025 primary paper explicitly says native copA1 regulation has not been verified. No experimental sidecar is fabricated. |
| PP_5140 / Q88CP0, CadR | Six original rows: four ACCEPT, one DNA-binding refinement, one generic transcription over-annotation. Metal binding remains general; no new ion-specific binding row. | One PP_5139 promoter activation relationship, from a KT2440-derived reporter tested in E. coli W3110. Physical directness is unresolved. Native Cd/Zn fitness evidence is kept distinct. |

CadR reporter responsiveness is strain- and construct-dependent. The KT2440 construct's Hg response exceeds its Cd response under the tested conditions; homologs and engineered hybrids cannot substitute for this protein. Reporter output is not direct ligand affinity. CadR regulates a transport system; it does not perform the transport reaction. The 2025 paper's internal cobalt/cadmium wording discrepancy and cross-strain discussion are recorded in notes without editing the source cache.

The primary research is PMID:31730797 (abstract cache plus inspected full author manuscript) and PMID:40302248 (existing full-text cache). The original MerR-family assignments support the two DNA-binding refinements from their own annotation evidence. No NEW GO row is needed. Independent annotation-reviewer consultation approved the biological interpretations and the final refinement choice.

## Verification and provenance

Both scoped gene validations, LinkML regulatory-sidecar validation and all three history-record validations passed. No full-corpus validation is claimed. Final quotation checking verified 32 quotes with no missing, failed or unchecked sources, including the revised binding rows. Source matching of a notes excerpt does not itself certify the publisher context; that context was read separately.

All 13 original annotation payloads and four newly fetched immutable source files retain their baseline content. The existing PTHR30204 and PMID:40302248 caches are unchanged. PMID:31730797 is newly fetched. Neither Falcon (authentication failure) nor Perplexity-lite (quota failure) produced research. FEBA was unreachable. Authored notes record those limits and the primary literature audit. No provider content is manually written or edited.

The retained Python 3.12 runtime emits compatibility advisories against the project's 3.13 request. No local environment or lockfile changes are included. History records are scaffolded for both reviews and this batch page.

## Capacity

Four unfinished workstreams including the coordinator and two preceding open PRs. Measured allocation after research setup: 25,813,676 KiB (26.43 GB), counting shared Git and retained runtimes once, including the newly cached research-client runtime. This is file allocation, not APFS physical free space. The Orca-managed sparse checkout was fast-forwarded to current main before any curation; initial batch base efc13615f8533a7922df405179ea1c2a299d7034.
