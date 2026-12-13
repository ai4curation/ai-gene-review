# PP_0616 notes

## 2026-12-13

- `just fetch-gene PSEPK PP_0616` seeded the local GOA and UniProt files; no pre-existing review was present on `main`.
- Deep-research generation was unavailable in this runtime: the installed provider list exposed only `claude_code`, and that path failed because `agentapi` was not on `PATH`. No provider research file was edited or created.
- PP_0616 is curated as the LivG-like ATP-binding subunit of the PP_0615-PP_0619 predicted branched-chain amino acid ABC importer. CDD `cd03219`, InterPro `IPR032823`, and FunFam `3.40.50.300:FF:000421` support a BCAA-import ATPase role.
- The existing plasma membrane annotation is retained as peripheral association with the inner-membrane permease pair, not as evidence that PP_0616 is itself an integral membrane protein.

## Localization reassessment

The plasma membrane row is now UNDECIDED. The KT2440 UniProt record identifies a LivG-like ATPase and provides no localization measurement or evidence of membrane attachment. The core function describes ATP coupling.
