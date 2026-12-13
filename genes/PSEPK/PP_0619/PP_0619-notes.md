# PP_0619 notes

## 2026-12-13

- `just fetch-gene PSEPK PP_0619` seeded an empty local GOA file and the UniProt record; no pre-existing review was present on `main`.
- Deep-research generation was unavailable in this runtime: the installed provider list exposed only `claude_code`, and that path failed because `agentapi` was not on `PATH`. No provider research file was edited or created.
- PP_0619 is curated as the exported solute-binding protein of the PP_0615-PP_0619 predicted branched-chain amino acid ABC importer. The Tat signal, `IPR051010` BCAA transport family, `IPR028081` leucine-binding domain, and `IPR028082` periplasmic binding protein family support periplasmic amino-acid binding.
- No GOA rows existed. New rows are conservative: generic amino acid binding, periplasmic space, BCAA transporter contribution, BCAA transport, and membership in the substrate-binding subunit-containing ABC transporter complex.
