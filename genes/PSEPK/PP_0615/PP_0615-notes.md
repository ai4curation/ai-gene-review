# PP_0615 notes

## 2026-12-13

- `just fetch-gene PSEPK PP_0615` seeded the local GOA and UniProt files; no pre-existing review was present on `main`.
- Deep-research generation was unavailable in this runtime: the installed provider list exposed only `claude_code`, and that path failed because `agentapi` was not on `PATH`. No provider research file was edited or created.
- PP_0615 is curated as the LivF-like ATP-binding subunit of the contiguous PP_0615-PP_0619 predicted branched-chain amino acid ABC importer. The assignment rests on the exact UniProt family/domain evidence in `PP_0615-uniprot.txt`, especially `IPR052156` and `cd03224`.
- I did not identify a primary KT2440 uptake or purified ATPase assay for PP_0615; keep the review explicit that the BCAA transport calls are family/locus inferences and subunit contributions to a multi-chain importer.
