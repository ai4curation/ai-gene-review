# PSKH2 notes

## 2026-12-01: review from the PSEUDOENZYMES literature search (issue #7440)

No provider deep research: the Falcon run failed authentication (HTTP 403).
The key paper, PMID:36520605 (first published 2023-01-01), was found by the
project's Europe PMC search, and its full text was read.

- Kinase assay: [source: PMID:36520605 "However, an in vitro kinase assay using immunoprecipitated PSKH2 in the presence of either 32P-ATP or ATP-γ-S suggested that human PSKH2 was incapable of autophosphorylation above background"], with [source: PMID:36520605 "PKA, Aurora A (AURA) and casein kinase 2 (CK2) were used as positive controls for auto- and substrate phosphorylation."]. Restoring the HRD Asp (N183D) does not activate it.
- Caveat stated by the authors: activity toward a specific physiological
  substrate missing from the assay is not excluded.
- Chaperone client: [source: PMID:36520605 "Finally, we confirm that PSKH2 is a prominent client of the HSP90/Cdc37 chaperone system, and that this interaction is driven by the unique PSKH2 C-terminal tail"].

Decision: NEW NOT GO:0004674 (IDA). The IBA (PTN000686485), EC-based IEA and
Rhea-based protein serine kinase rows are REMOVE (a propagated positive cannot stand beside a NOT),
with the substrate caveat recorded on the NOT row. HSP90 and CDC37 protein-binding rows become
Hsp90 protein binding and protein-folding chaperone binding. No core molecular
function is asserted: chaperone client status is not a function of PSKH2.
Source defects for the PAINT node and the UniProt EC number. just
paint-losses: no IRD or IKR on this lineage.
