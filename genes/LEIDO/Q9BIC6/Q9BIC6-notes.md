# PFKA notes

## 2026-12-10

- Started a content-only review for *Leishmania donovani* PFKA from
  UniProtKB:Q9BIC6 on the fresh-main branch
  `cmungall/aigr-ros-tritryp-leido-pfka-20261210`.
- `just fetch-gene LEIDO Q9BIC6` seeded seven GOA rows: ATP-dependent
  6-phosphofructokinase activity, ATP binding, cytoplasm, fructose
  6-phosphate metabolism, glycolysis, glycosome, and an obsolete GO-CAM-model
  glycolysis-through-fructose-6-phosphate process.
- The InterPro API returned 404 while trying to fetch PANTHER family
  PTHR45770, so no local PANTHER family review or entries file was created.
- `just fetch-gene-pmids LEIDO Q9BIC6` found no PMIDs in the GOA seed. I
  fetched PMID 12180974 from the UniProt reference list for the direct LdPFK
  biochemical paper.
- The automated Falcon/Perplexity deep-research providers were unavailable in
  this runtime, so I wrote `Q9BIC6-deep-research-manual.md` from the cached
  Lopez et al. abstract and the UniProt record.
- Candidate PAINT/GOA scope query, not an asserted PAINT defect: Q9BIC6 is in
  PTHR45770 and has no GO-Central IBA rows in the seeded L. donovani GOA
  snapshot; this family should be checked for PAINT propagation of
  ATP-dependent 6-phosphofructokinase activity and glycolytic process to the
  experimentally characterized Leishmania PFK branch.
