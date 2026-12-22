# IHH notes

Reviewed 2026-12-19 as part of the hedgehog GO-CAM batch (projects/GOCAM_MODULE_ALIGNMENT).

## Sources and limits

- Every GOA row was reviewed against the publications cached under `publications/` for the PMIDs in
  `IHH-goa.tsv` and against `IHH-uniprot.txt`. Quotes in the review come only from those files.
- Provider deep research was not available for this review, so there is no `IHH-deep-research-*.md`.
- The PANTHER release could not be fetched, so `just phylo` was not run and there is no
  `IHH-phylo.yaml`. IBA rows were therefore not overruled unless gene-specific published evidence
  argued against them.
- Reactome pathway text was not read; any Reactome references carry a placeholder title and a note.

## Literature searches

- 2026-12-19, PubMed "Indian hedgehog thymocyte human": one hit, PMID:14566027 (Sacedón et al. 2003,
  "Expression of hedgehog proteins in the human thymus"). It shows IHH produced by human thymic
  epithelial cells and Hh pathway components on thymocytes, but tests no IHH effect on T cell
  differentiation. The thymus rows therefore stay UNDECIDED: the human evidence is expression only,
  and the mouse IMP sources behind the transfers are not cached.
