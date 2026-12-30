## Curation notes

- QuickGO returned no GOA rows for this accession, so there are no existing GOA annotations to review in existing_annotations.
- PsbA was curated as a PSII D1 reaction-center protein, with complex-level oxygen-evolving activity represented using contributes_to.

## Second look, 2026-12-22

- **GOA has no rows because UniProt deleted the entry.** The UniProt REST API returns A0A0S2RMJ1 as inactive, reason "Not part of a reference proteome". Its last release was 2026_01. `psbA-uniprot.txt` is that last record; do not refetch it. The empty GOA file is correct, not an unfinished stub.
- **No NEW rows are proposed**, because GOA cannot hold a row for a deleted accession. `just validate` therefore warns that the core-function terms are not among the annotations; that is expected.
- **An identical protein is still in UniProt.** `projects/PROTEOME_REMOVAL/scripts/resolve_deleted_accessions.py` finds the reviewed sorghum entry A1E9Q4 with the same sequence. It is another species, so this review was not re-keyed. Other Miscanthus sinensis reviews may have the same problem.
- **D1-specific sites are intact.** The protein differs from maize D1 at one residue, Y350S, in the C-terminal extension that is removed. All six manganese ligands, Tyr-161, Ser-264 and His-215 are present.
- **Quote fixed.** The earlier quote was cut short; it is now the full sentence.
- **No GO-CAM applies.** A search of `gocams/` for the Arabidopsis accessions and locus codes (P83755, P56761, AtCg00020, AtCg00270) and for the photosystem II terms found no model.
