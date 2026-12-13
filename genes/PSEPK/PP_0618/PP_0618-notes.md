# PP_0618 notes

## 2026-12-13

- `just fetch-gene PSEPK PP_0618` seeded the local GOA and UniProt files; no pre-existing review was present on `main`.
- Deep-research generation was unavailable in this runtime: the installed provider list exposed only `claude_code`, and that path failed because `agentapi` was not on `PATH`. No provider research file was edited or created.
- PP_0618 is curated as the LivH-like inner-membrane permease of the PP_0615-PP_0619 predicted branched-chain amino acid ABC importer. InterPro `IPR052157`, PANTHER `PTHR11795`, and seven predicted transmembrane helices support a BCAA permease subunit role.
- GOA stopped at generic transmembrane transporter/activity rows; the LivH-family evidence supports new branched-chain amino acid transport annotations for this permease.
