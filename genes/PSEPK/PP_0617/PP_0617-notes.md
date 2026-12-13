# PP_0617 notes

## 2026-12-13

- `just fetch-gene PSEPK PP_0617` seeded the local GOA and UniProt files; no pre-existing review was present on `main`.
- Deep-research generation was unavailable in this runtime: the installed provider list exposed only `claude_code`, and that path failed because `agentapi` was not on `PATH`. No provider research file was edited or created.
- PP_0617 is curated as the LivM-like inner-membrane permease of the PP_0615-PP_0619 predicted branched-chain amino acid ABC importer. InterPro `IPR043428`, CDD `cd06581`, and the nine predicted transmembrane helices support a BCAA permease subunit role.
- The generic InterPro rows for `membrane`, `transmembrane transporter activity`, and `transmembrane transport` are true but less precise than the plasma-membrane and BCAA-transport rows.
