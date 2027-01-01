# PHLPP2 notes

## 2026-12-01: review from the PSEUDOENZYMES literature search (issue #7440)

No provider deep research: the Falcon run failed authentication (HTTP 403) and
was not retried with another provider. The review rests on the papers cited in
GOA plus PMID:40168118, found by the project's Europe PMC search
(`projects/PSEUDOENZYMES/literature_search/`).

### The catalytic question

- The founding work describes PHLPP2 as an Akt hydrophobic-motif phosphatase
  [source: PMID:17386267 "Here we describe a second family member, PHLPP2, which also inactivates Akt"]. Only the abstract is cached.
- Recombinant phosphatase-domain preparations were characterised in
  PMID:24892992 [source: PMID:24892992 "Mutational analysis of PHLPP2 reveals an unusual active site architecture compared to the canonical architecture of PP2C phosphatases"].
- A 2025 study (first published 2025-04-01) purified full-length PHLPP2 from
  insect cells and found no activity [source: PMID:40168118 "We show that PHLPP2 has a divergent catalytic site, exhibits no activity in vitro"], with lambda
  phosphatase as the positive control [source: PMID:40168118 "As a positive control, pNPP was robustly dephosphorylated by lambda phosphatase under the same conditions"]. Residual activity was okadaic-acid sensitive [source: PMID:40168118 "Since previous reports have implicated PP2A in Akt1 dephosphorylation (10, 11, 21), we suspected contamination of purified PHLPP2 with PP2A."].
- The same paper places loss of activity at the base of the PHLPP lineage
  [source: PMID:40168118 "We corroborate the absence of phosphatase activity by showing that PHLPP evolved from an ancestral phosphatase that lost activity in the metazoan ancestor."].

Decision: a NEW NOT row (IDA, PMID:40168118) for GO:0004722. The two EXP rows for
the same term are UNDECIDED: they faithfully reflect their papers, whose assays
could not be fully read here. The IBA and IEA rows are MARK_AS_OVER_ANNOTATED,
with source defects for the PAINT node (GO_CENTRAL) and the UniProt EC/Rhea
lines, which contradict the entry's own CAUTION [source: file:human/PHLPP2/PHLPP2-uniprot.txt "Purified PHLPP2, after the removal of contaminating phosphatases, exhibits no detectable enzymatic activity against Akt in vitro (PubMed:40168118)."].
just paint-losses: no IRD/IKR found, but Q6ZVD8 is not a leaf of the cached
PTHR48051 tree. This is the case to report to GO and
PAN-GO: the NOT contradicts EXP and IBA rows, and the IBA node
(PTN009184913) is seeded by PHLPP1 and PHLPP2 themselves.

### Non-catalytic role

PHLPP2 binds NHERF1 PDZ2 [source: PMID:21804599 "PHLPP1 interacted with both NHERF1 PDZ domains while PHLPP2 interacted mainly with NHERF1 PDZ2 domain"], and NHERF1
scaffolds PHLPP with PTEN. The core function is recorded as PDZ domain binding.
