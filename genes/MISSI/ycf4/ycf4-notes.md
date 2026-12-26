## Curation notes

The GOA file for ycf4 contains only the header row, so there are no existing GOA annotations to review.

UniProt describes Ycf4 as required for photosystem I assembly at the plastid thylakoid membrane. I did not list UniProt/InterPro terms as `NEW`; they are used only to support the core-function summary.

## Re-review, 2026-12-25

Re-reviewed alongside `genes/MISSI/petA`, `genes/POPTR/ycf4` and `genes/POPTR/petA` as
part of a re-review of PANTHER family PTHR33288.

### What changed and why

- **Fixed a non-verbatim quote.** The review cited `'SUBCELLULAR LOCATION: Plastid
  thylakoid membrane'`, which is not a contiguous substring of this record: the entry
  reads `SUBCELLULAR LOCATION: Cellular thylakoid membrane {...HAMAP-Rule...}; Multi-pass
  membrane protein {...}. Plastid thylakoid membrane {...ARBA...}`. The quote was listed
  in `conf/local_quote_baseline.yaml` and so only warned. Replaced with the verbatim
  HAMAP-backed fragment. The baseline entry for this file (`4493d5f3c706760d`) is now
  stale; this branch is under instruction not to touch `conf/**`, so it is left for a
  central prune — the same non-verbatim pattern recurs across many MISSI reviews.
- **Took the chloroplast qualifier from the right place.** The chloroplast wording in
  this TrEMBL record carries `ECO:0000256|ARBA:ARBA00046286` *alone*, an unvetted
  association rule. The HAMAP-backed statement is taxon-neutral ("Cellular thylakoid
  membrane") because MF_00437 also covers cyanobacterial Ycf4. The chloroplast qualifier
  is grounded instead on the gene being a chloroplast-genome ORF in an angiosperm.
- **Added PMID:42759950**, the 2026 Plant Cell paper on the Arabidopsis PSA4–YCF4
  complex. This is the substantive addition: it upgrades Ycf4 from "seems to be required
  for assembly" (the hedged HAMAP wording, which is all the UniProt record offers) to a
  factor that physically engages the nascent reaction centre. See the Populus notes
  (`genes/POPTR/ycf4/ycf4-notes.md`) for the full participation-test and
  comparator-check reasoning, which applies identically here.
- **Added `PMID:28125648`**, the complete *Miscanthus sinensis* chloroplast genome, as a
  LOW-relevance reference for gene presence, plastome gene order and purifying selection.
- **Added a `knowledge_gaps` entry** (`BIOLOGY`, `MF_DARK`) for the unknown molecular
  activity, with the field's own admission of ignorance as `provenance` — "the precise
  molecular mechanisms governing the earliest and most critical steps regarding the
  formation of its reaction center PsaA-PsaB remain poorly understood" [PMID:42759950].
  This is a genuine wet-lab gap, not a curation one: no activity has been measured for
  Ycf4, which is why `core_functions` deliberately carries no `molecular_function`.
- Rewrote `description`, including the lumenal orientation of both termini; added
  `reference_review` blocks; `status` `INITIALIZED` → `DRAFT`.

### Agreement with the Populus pair

The two species share their evidence base entirely — the same HAMAP rules (MF_00437 for
ycf4, MF_00610 for petA), the same InterPro signatures, the same orthology-based
literature — so the two reviews should and now do agree on `GO:0048564` photosystem I
assembly as the process, `GO:0009535` chloroplast thylakoid membrane as the location,
and no molecular-function term. The Populus review additionally has GOA rows to action;
this one has none.

### Curation gap, not a knowledge gap

The GOA file for A0A0S2RM97 contains only its header row — QuickGO serves no GO
annotations for this entry — so `existing_annotations` is empty. A curation gap, recorded
here rather than as a `knowledge_gaps` entry.

### Family assignment

See `interpro/panther/PTHR33288/PTHR33288-review.yaml`. The PTHR33288 cross-reference on
this entry correctly reports what PANTHER says; PANTHER's family is what is wrong. In
this species the two genes are plastome neighbours, `MsiCp_p034` (ycf4) and `MsiCp_p036`
(petA), exactly as in Populus (`Poptr_cp034`, `Poptr_cp036`).
