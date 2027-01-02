# GET3 carrier and ATPase subfamily assignments

Checked 2027-01-01 03:08 UTC. [Curation history](../../history/modules/tail_anchored_protein_insertion/2027-01-01T030608Z-codex-fcca54.yaml)

- [x] Both GET3 steps use PTHR10803:SF3 (ATPASE GET3). The release-step representative is human O43681. The delivery step also includes Sal-1 A5K5W9 and Iowa II A3FPQ6. All three are assigned to SF3. [PANTHER membership records](../../interpro/panther/PTHR10803/PTHR10803-entries.csv)
- [x] The Iowa II cargo-binding statement in UniProt CC:FUNCTION comes from HAMAP rule MF_03112. The yeast and plasmodial studies provide the experimental comparison. The clients, localization and receptor of endogenous Iowa II ASNA1 remain unresolved. [ASNA1 record](../../genes/CRYPI/ASNA1/ASNA1-uniprot.txt) · [Yeast study](https://pubmed.ncbi.nlm.nih.gov/18724936/) · [Plasmodium study](https://pubmed.ncbi.nlm.nih.gov/34780541/)
- [x] QuickGO calls GO:0140597 “protein carrier activity” and lists “protein carrier chaperone” as an exact synonym. PTN000849294 identifies the 3D7 reference leaf in PANTHER 19.0. [QuickGO](https://www.ebi.ac.uk/QuickGO/term/GO:0140597) · [Tree placement](../../genes/PLAVS/PVX_089705/PVX_089705-bioinformatics/RESULTS.md)
- [x] Strict `just validate CRYPI ASNA1` and both history validations passed. All 18 quotations matched and the module rendered. `just validate-modules` reproduced the four warnings on SGTA, GET4, GET1 and CAMLG in the local merge-base run.

| SHA-256 receipt | Digest |
| --- | --- |
| Module YAML | `e39f419f7da0836d6d269b4433c04414872a205e7266ee230226061193f084ab` |
| Module validator output | `b22b4f3739be2f2c7b456bc90c8eb50e8c7a533e8cc62e2c26060c121c030b2e` |
