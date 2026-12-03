# Bacterial NHEJ audit notes


## 2026-11-25 — review follow-up

Direct DNA-end-binding evidence now accompanies the Ku function and family judgments; the exonuclease result is bounded to Ku-(1-253), and the Bacillus reconstitution to its tested construct. The source replication-process question and its downstream LigD IBAs remain UNDECIDED while the full seed paper is unavailable. Curation coverage work moved out of biological knowledge gaps:

- Ku-LigD systems with split catalytic proteins or backup ligases require separately grounded implementation variants. The canonical fused-LigD implementation is modeled here; accessory and replacement routes remain outside the core.


## 2026-11-28 — explicit disclosure of the PA2280 report change

The review-round10-20261126 GO_CENTRAL regeneration reduced the report from 117 to 116 entries by dropping the orphaned WRONG_REFERENCE / CONFIRMED entry for PANTHER:PTN008682975 (GO:0016655), recorded in genes/PSEAE/PA2280/PA2280-ai-review.yaml and concerning PMID:22304305. The 2026-11-03 PA2280 history record explicitly preserves the earlier upgrade to CONFIRMED. That GO_CENTRAL source_defects block had already been removed on main in the PA2280 revision delivered through #6958; the generator therefore had no current source row to emit. At the reviewed 925b9c51c5 head, the sibling PSEUDOCAP report still advertised the old WRONG_REFERENCE / CONFIRMED entry. This was a report/source disagreement, not a new NHEJ judgment about ArsH or permission to erase historical provenance.

Current main fe2e9453d4 has since reconciled those generated reports: GO_CENTRAL already omits the orphaned entry and PSEUDOCAP now reports the remaining PA2280 WRONG_EVIDENCE_CODE / PROBABLE / CHECK. The live PA2280 reason says the family-level PAINT term is reasonable and places the evidence-code concern on the PseudoCAP seed. This integration retains that source decision and regenerates GO_CENTRAL from the complete merged PAO1 corpus. No PA2280 review or historical session is edited in this PR, and no report entry is hand-edited. The PseudoCAP owner can revisit the source assessment and regenerate both reports if new evidence warrants restoring or retiring a request; the earlier discrepancy and its subsequent main-side resolution are now recorded explicitly.
