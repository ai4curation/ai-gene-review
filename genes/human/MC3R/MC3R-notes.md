# MC3R notes

Reviewed 2026-12-19 as part of the melanocortin GO-CAM batch (projects/GOCAM_MODULE_ALIGNMENT).

## Sources and limits

- Every GOA row was reviewed against `MC3R-uniprot.txt` and the publications cached under
  `publications/` for the PMIDs in `MC3R-goa.tsv`, plus PMID:11145747, PMID:9311920 and PMID:37524700
  for AgRP antagonism and the cryo-EM structure. Full text is cached only for PMID:37524700; the other
  papers are abstract-only.
- Provider deep research was not available for this review, so there is no `MC3R-deep-research-*.md`.
- The PANTHER release could not be fetched (PANTHER data hosts are blocked here), so `just phylo` was
  not run and there is no `MC3R-phylo.yaml`. IBA rows were kept unless gene-specific evidence argued
  against them.
- Reactome was not reachable, so the Reactome plasma membrane rows carry placeholder titles and a note.

## Open questions kept in review reasons

### Rat-derived physiology rows: UNDECIDED

Four Compara rows (GO_REF:0000107) come from rat Mc3r annotations that could not be traced to any
cached publication:

- GO:0002027 regulation of heart rate
- GO:0008217 regulation of blood pressure
- GO:0042309 homoiothermy
- GO:0055078 sodium ion homeostasis

No cached source shows MC3R in heart-rate or body-temperature control. For blood pressure and sodium
handling, rodent work on gamma-MSH acting through MC3R is known but none of it was available here, and
there is no human evidence. What would settle them: the papers behind the rat source annotations,
read for whether the effect was shown with Mc3r loss or only with gamma-MSH treatment.

### Other points

- GO:0007218 neuropeptide signaling pathway is accepted for MC3R: its hypothalamic inputs, the MSH
  peptides from POMC neurons and the antagonist AgRP, are neuropeptides. See the MC2R and MC5R notes
  for how the same inferred row was handled there.
- Circadian regulation of gene expression, locomotor rhythm and feeding behaviour rows are kept as
  non-core: they rest on mouse knockout phenotypes (food-anticipatory activity, clock regulation)
  reported by UniProt by similarity, and MC3R acts upstream as a receptor.
- Phospholipase C-activating signalling (PMID:8175743, abstract-only) is kept as non-core, as a
  secondary pathway seen in transfected cells.
- Neuropeptide binding (PMID:15927146) is kept as non-core; the cached abstract discusses MC4R only, and
  AgRP action at MC3R is shown in other papers.
- Calcium ion binding (GO:0005509) was added from PMID:37524700, which resolves a Ca2+ ion in the
  ligand pocket that raises gamma-MSH potency; as for MC5R, it serves the receptor activity.
- The ACTH-analogue protein binding row (PMID:19743876) was refined to corticotropin receptor activity
  (GO:0004978).
