# Unnamed transcriptional regulators: batch 4

Date: 2026-12-13. Organism: Pseudomonas putida KT2440 (NCBITaxon:160488).

This batch reviews three calibration candidates from their current UniProt/GOA seeds. It adds generic computational function assignments while leaving targets, sign, ligands and regulated pathways unresolved. No target-specific regulatory sidecars are created.

| Gene | Accession | Reviewed biology and annotation decisions |
| --- | --- | --- |
| PP_2597 | Q88JQ2 | No existing GO rows. Propose generic TF activity and transcription regulation from sequence-matched TetR-like family/domain evidence. Partial family match and non-TF family members limit certainty. |
| PP_4754 | Q88DR9 | Refine its one DNA-binding row to sequence-specific DNA binding using that row's TetR-domain evidence. Propose generic TF activity and transcription regulation. |
| PP_4660 | Q88E08 | Review all five existing rows: retain TF, sequence-specific DNA-binding and transcription-regulation functions; DNA binding is too general; the RNA-synthesis process is over-annotated relative to the supported regulatory role. |

The derived census is regenerated from this checkout, including upstream review/rename changes already present on main. These background differences are not new biological edits by this batch. The candidate denominator and immutable source snapshots are unchanged.

## Evidence boundaries

The fresh PP_2597 record adds a TetR-like family assignment missing from the older census metadata. A compact reproducible InterPro inspection verifies the full protein sequence, taxon and mapped domains. It records the partial family match and acknowledges SlmA as a non-transcriptional family member. ProtNLM names, submitter names, ARBA-only statements and existing GO lines are not independent supporting evidence.

The PhhR paper mentions PP2597 expression below its threshold, with speculative genomic context; it does not identify PP2597's targets or substrate. PP_4754 is reported in a rehydration transcriptome, which supplies a condition for follow-up rather than a desiccation-response function. No PP_4660-specific experimental characterization was located in bounded searches. iModulon non-assignment is not negative evidence of regulatory activity.

Falcon authentication failed, the fallback provider reported exhausted quota, and FEBA data were unreachable. These outcomes and manual literature searches are recorded in gene notes. No provider output was invented or edited. Existing protected sources and source snapshots remain unchanged.

## Validation

All three scoped gene-validation commands pass; all 26 quotations verify with no missing or unchecked sources; all four scaffolded history records validate. The final read-only biological review found no blocking issue. Original GOA row payloads and downloaded gene sources are preserved, and the shared runtime and lockfile are unchanged.

The required aggregate command passed schema checks on the 1,029 available PSEPK reviews and reported no blocking term errors (one advisory label issue). It was stopped during reference validation because sparse-hidden tracked publications were being re-fetched. Generated differences were preserved in a recovery patch and the original publication/cache bytes restored; none are included in this PR. This is not a full-corpus pass. The earlier full-corpus run for batch 3 also encountered the retained runtime’s signed_excerpts_dir reference-validator error. GitHub CI must independently validate the branch. Generic computational inferences remain biological judgments, not experimentally certified functions.

## Worktree and storage

The batch branches independently from main at 29ce55ad06231161e88b3450f23aaebe01301922. The checkout is Orca-managed and has one writer. After sparse checkout reduction, measured campaign allocation was 22.15 GB (21,635,404 KiB), counting the shared Git store once, across the coordinator and two active batch checkouts. Three unfinished writing/PR workstreams were present; the read-only reviewer has delivered. This is allocated file storage, not a claim about APFS physical free-space recovery.
