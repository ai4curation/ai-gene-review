# EEPD1 notes

## 2026-12-01: review from the PSEUDOENZYMES literature search (issue #7440)

No provider deep research: the Falcon run failed authentication (HTTP 403).
The key paper, PMID:41830330 (first published 2026-02-01), was found by the
project's Europe PMC search, and its full text was read.

- Nuclease activity: [PMID:41830330 "With EEPD1 expressed in mammalian cells, we
  did not see detectable hydrolytic activity against dsDNA substrates with AP
  lesion or its analog THF even when we incubated substrates with EEPD1 at
  excessive concentrations"]. APE1 is the positive control in the same incision
  assay. Trace activity in bacterial preparations came from host enzymes
  [PMID:41830330 "However, such activity was eliminated when EEPD1 was produced
  in RPC501(Xth-/Nfo-) strain that is devoid of bacterial AP-endonuclease
  homologs"].
- Function: [PMID:41830330 "Instead, EEPD1 prevents nucleolytic degradation of
  reversed replication forks by MRE11."]
- Plasma membrane and cholesterol efflux: [PMID:28082258 "EEPD1 specifically
  localizes to the plasma membrane owing to the presence of a myristoylation
  site in its N terminus."]

Decision: NEW NOT GO:0003906 (IDA). The IEA "catalytic activity" row from the
EEP signature is MARK_AS_OVER_ANNOTATED. Earlier literature describing EEPD1
as an AP-site and 5'-flap nuclease is not behind any current GOA row. A
replication-fork protection process term was not added in this round.
