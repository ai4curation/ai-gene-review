# PTCH2 notes

Reviewed 2026-12-19 as part of the hedgehog GO-CAM batch (projects/GOCAM_MODULE_ALIGNMENT).

## Sources and limits

- Every GOA row was reviewed against the publications cached under `publications/` for the PMIDs in
  `PTCH2-goa.tsv` and against `PTCH2-uniprot.txt`. Quotes in the review come only from those files.
- Provider deep research was not available for this review, so there is no `PTCH2-deep-research-*.md`.
- The PANTHER release could not be fetched, so `just phylo` was not run and there is no
  `PTCH2-phylo.yaml`. IBA rows were therefore not overruled unless gene-specific published evidence
  argued against them.
- Reactome pathway text was not read; any Reactome references carry a placeholder title and a note.

## Literature searches

- 2026-12-19, PubMed "PTCH2 cholesterol transport": one hit, PMID:30166346 (Fleet and Hamel 2018,
  J Biol Chem). It swaps Ptch1/Ptch2 sterol-sensing domains in chimeras and reads out Hh pathway
  repression; it does not measure sterol transport by PTCH2. This is the search behind the statement
  that no study has measured sterol transport by PTCH2, so the lipid carrier and translocation rows
  (transferred from PTCH1) stay UNDECIDED.
