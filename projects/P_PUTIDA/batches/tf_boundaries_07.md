# Chemotaxis and anti-sigma boundary controls: batch 7

Date: 2026-12-17. Reference organism: Pseudomonas putida KT2440 (NCBITaxon:160488).

| Gene | Accession | Outcome |
| --- | --- | --- |
| cheY / PP_4340 | Q88EW2 | Retain two ACCEPT rows and inherited response-regulator/chemotaxis NEW/IC proposals. Verify locus identity in the 2022 primary full text; correct overstatements about mutant availability and source provenance. |
| flgM / PP_4395 | Q88EQ8 | Retain negative transcription regulation and the inherited sigma-antagonist NEW/ISS proposal. Record the distinction between transcription of flgM and activity of FlgM protein. |

CheY is a receiver-only chemotaxis output and FlgM is a protein anti-sigma factor. Neither is assigned a DNA target or treated as a DNA-binding TF. No annotation payload, action or evidence code changes in this batch.

## Evidence boundaries

The full text of [PMID:36287825](https://pmc.ncbi.nlm.nih.gov/articles/PMC10656745/) directly identifies CheY/PP_4340 and detects CheA in a photocrosslinking experiment. It does not identify the construct used in the independent 2025 phosphotransfer study. The two papers have different author groups. The preserved provider report contains the correct DOIs, not the erroneous PMIDs previously attributed to it in curated reference assessments.

[PMID:38095456](https://pmc.ncbi.nlm.nih.gov/articles/PMC10807428/) supplies a published P. putida cheY-mutant lead. The exact strain/locus match requires its inaccessible supplementary strain table. The categorical no-mutant claim is withdrawn, while IC is retained. No plasmid-transfer function is assigned.

[PMID:30111852](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093933/) demonstrates flgM operon transcription and a FliA-dependent promoter. These are regulation of flgM, not a FlgM–FliA protein-binding assay. Specific family signatures support the conserved antagonist inference; direct KT2440 export and binding remain unverified.

## Validation and preservation

Both gene reviews pass scoped validation and all 28 supporting quotations verify. The annotation-reviewer consultation retains all six existing decisions, including three inherited NEW proposals. Original annotation payloads, downloaded records and provider research are preserved. PMID:38095456 was fetched with repository tooling as a new full-text cache; existing publications were not refreshed. FEBA acquisition failed for both genes without yielding a fitness source. No full-corpus validation pass is claimed. Runtime-version warnings and the FlgM advisory about unused provider support are retained transparently.

The batch uses one writer in a registered Orca checkout from main at dc06380ea26aeaecc08150a35fdccbf152731a77. Before intake, campaign allocation was approximately 20.6 GB with three unfinished workstreams; this checkout adds approximately 1.44 GB and is the fourth. Shared Git and the runtime are counted once. These are file-allocation measurements, not physical APFS free-space claims. Top-level project and calibration completion updates follow separately after this content merges.
