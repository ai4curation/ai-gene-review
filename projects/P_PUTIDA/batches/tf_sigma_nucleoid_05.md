# Sigma and nucleoid regulators: batch 5

Date: 2026-12-13. Organism: Pseudomonas putida KT2440 (NCBITaxon:160488).

| Gene | Accession | Biological outcome |
| --- | --- | --- |
| pvdS / PfrI / PP_4244 | Q88F55 | Retain DNA binding as non-core. The sigma signatures support the core promoter-recognition and initiation roles. Replace the prior inference-only siderophore proposal with primary IMP evidence from constitutive pfrI expression and pyoverdine output. |
| turB / PP_3765 | Q88GF9 | Map TurB-containing assemblies to low-G+C regions of the bacterial nucleoid and pCAR1. Deletion transcriptomics supports transcription regulation. Record a positive car-cluster relationship in early stationary KT2440(pCAR1), with unresolved directness. |

## Evidence boundaries

Amador 2010 explicitly maps PfrI to PP4244 in KT2442, a KT2440 derivative. Becker 2018 supplies independent KT2440 gain-of-function evidence; its construct was not independently resequenced. The 3E2 nonproducer in that experiment is a synthetase mutant, not a pfrI deletion. An older pvdS-mutant citation chain remains unresolved. No named direct PfrI promoter is assigned.

TurB is distinct from TurA. ChAP-chip measures association by homo/heteromeric assemblies and does not isolate every subunit's DNA contacts. Occupancy was measured in logarithmic phase; expression effects depend on growth phase and plasmid carriage. The pCAR1 car cluster is not assigned a reference-chromosome PP locus. Neither carbazole degradation nor a universal repressor activity is attributed to TurB.

The annotation-reviewer consultant checked the biological scope and TurB sidecar and located the primary PfrI identity crosswalk. Structured reference assessments record each paper's scope. Existing GOA payloads, downloaded records, publications and provider artifacts are preserved. The manual pvdS research file now has the manual suffix. Its contents are preserved verbatim and its origin is recorded in notes and reference review. Missing TurB provider research could not be generated because of authentication/quota failures; FEBA retrieval was unavailable. No output was invented.

## Validation

At the original batch submission, both gene reviews and the TurB regulatory sidecar passed scoped validation, all 27 quotations verified, all three original history records validated, and all 32 census/iModulon tests passed. Protected-source hashes, all six original GOA payloads and the other 18 calibration cases are unchanged. The retained Python 3.12 runtime produces version warnings against the project’s 3.13 request; PvdS also has an expected advisory that its historical manually assembled research artifact is not used for annotation support. Full-corpus validation was attempted earlier in this session: schema/best-practice checks passed, but reference validation crashed on the retained runtime's missing signed_excerpts_dir attribute in an unrelated review. A second sparse-checkout attempt began automatic source retrieval and was stopped; generated deltas were retained and original tracked sources restored. No full-corpus pass is claimed, and that source-mutating run is not repeated here. The rebased content PR delivers the gene reviews and regulatory evidence. Shared TF census updates belong in a separate status PR after merge.

## Worktree and storage

This independent Orca-managed branch starts from main at 59127d1220c8ce628e688bd1470f267fd4b811af, with one writer and the retained shared runtime. Measured campaign allocation after adding this checkout is 19,884,424 KiB (20.36 GB), counting shared Git once, across four unfinished writing/PR workstreams including the coordinator. The read-only reviewer has delivered. This measures allocated files, not APFS physical free-space recovery. Unique evidence, source caches and retention receipts remain retained.
