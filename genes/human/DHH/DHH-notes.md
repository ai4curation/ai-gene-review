# DHH notes

Reviewed 2026-12-19 as part of the hedgehog GO-CAM batch (projects/GOCAM_MODULE_ALIGNMENT).

## Sources and limits

- Every GOA row was reviewed against the publications cached under `publications/` for the PMIDs in
  `DHH-goa.tsv` and against `DHH-uniprot.txt`. Quotes in the review come only from those files.
- Provider deep research was not available for this review, so there is no `DHH-deep-research-*.md`.
- The PANTHER release could not be fetched, so `just phylo` was not run and there is no
  `DHH-phylo.yaml`. IBA rows were therefore not overruled unless gene-specific published evidence
  argued against them.
- Reactome pathway text was not read; any Reactome references carry a placeholder title and a note.
