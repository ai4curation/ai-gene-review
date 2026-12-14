# BICC1 (human) notes

## 2026-12-13 Single-organism IBA distance review (Batch J)

- Generated `BICC1-phylo.yaml` (`PANTHER 19.0`, `PTHR10627:SF78`), synced `supporting_entities` across all nine GOA rows in `BICC1-ai-review.yaml` (`UniProtKB:Q9H694`), and added cached primary references `PMID:29290488` (Rothé et al. 2018, *Structure*, full text) and `PMID:37733651` (Rothé et al. 2023, *PLOS Biol*, full text) alongside `BICC1-uniprot.txt`, `BICC1-phylo.yaml`, and `BICC1-deep-research-falcon.md`.
- Replaced four legacy `NEW` rows that used invalid `evidence_type: IBA` / `GO_REF:0000033` / `NAS` metadata with two literature-backed `NEW` `ISS` rows (`supporting_entities: [UniProtKB:Q99MQ1]`, `PMID:29290488` / `PMID:37733651`):
  - `GO:0017148` (`negative regulation of translation`, `involved_in`): mouse `HA-Bicc1` represses `Luc-AC6` 3'UTR reporter translation in HEK293T cells and endogenous `Adcy6` translation in kidneys; human and mouse `BICC1` share 93% overall, 97% KH-domain, and 100% SAM-domain identity (`PMID:29290488`; `PMID:37733651`).
  - `GO:0036464` (`cytoplasmic ribonucleoprotein granule`, `is_active_in`): human `BICC1` SAM domain crystallizes as a 6-subunit/turn helical polymer (`PDB:4RQM`/`4RQN`) and full-length `HA-Bicc1` concentrates MS2-tagged `AC6` 3'UTR target mRNAs into cytoplasmic RNP granules (`PMID:29290488`; `PMID:37733651`).
- Updated both `GO:0005737` (`cytoplasm`) rows (`IBA` at Opisthokonts `PTN000066435` seeded by *C. elegans* `gld-3`/`WB:WBGene00001597`, 15% identity over 314 aligned columns, and `IEA` `GO_REF:0000044`) from `ACCEPT` to `TOO_GENERAL` (`TERM_SCOPING_PROBLEM` / `GRANULARITY_MISMATCH`) and updated `core_functions[0].locations` to `[GO:0036464]` (`cytoplasm_policy`).
