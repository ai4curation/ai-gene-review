## Curation notes

The GOA file for petA contains only the header row, so there are no existing GOA annotations to review.

UniProt describes PetA as cytochrome f, a heme-binding subunit of the cytochrome b6f complex. The core function treats electron transfer activity as the direct molecular function and keeps heme binding in the supporting evidence without creating `NEW` existing annotations from UniProt cross-references.

## Re-review, 2026-12-25

Re-reviewed alongside `genes/MISSI/ycf4`, `genes/POPTR/petA` and `genes/POPTR/ycf4` as
part of a re-review of PANTHER family PTHR33288.

### What changed and why

- **Fixed a non-verbatim quote.** The review cited `'SUBCELLULAR LOCATION: Plastid,
  chloroplast thylakoid membrane'`, which is not a contiguous substring of this record:
  the entry reads `SUBCELLULAR LOCATION: Cellular thylakoid membrane {...HAMAP-Rule...};
  Single-pass membrane protein {...}. Plastid, chloroplast thylakoid membrane {...ARBA...}`.
  The quote was listed in `conf/local_quote_baseline.yaml` and so only warned. Replaced
  with the verbatim HAMAP-backed fragment. The baseline entry for this file
  (`d1c0c6a9a21a7756`) is now stale; this branch is under instruction not to touch
  `conf/**`, so it is left for a central prune — the same non-verbatim pattern appears
  across many MISSI reviews (petL, psaB, psaJ, ndhB/C/E/K, rbcL, ycf3, atpF and others),
  so a sweep is the right vehicle rather than this PR.
- **Took the chloroplast qualifier from the right place.** In this TrEMBL record the
  chloroplast wording carries `ECO:0000256|ARBA:ARBA00004581` *alone*, and an ARBA
  association rule is an unvetted prediction, not evidence. The HAMAP-backed statement
  is taxon-neutral ("Cellular thylakoid membrane") because MF_00610 also covers
  cyanobacterial cytochrome f. The chloroplast qualifier is therefore grounded on the
  gene being a chloroplast-genome ORF in an angiosperm, which has no non-plastid
  thylakoids — stated in `reference_review.review_notes` rather than smuggled in via an
  ARBA quote.
- **Added PMID:28125648**, the complete *Miscanthus sinensis* chloroplast genome, as a
  LOW-relevance reference: it establishes that petA is a plastid-encoded protein-coding
  gene here, that the plastome has the canonical grass gene order, and that the 76
  chloroplast protein-coding genes are under purifying selection (dN/dS well below 1) —
  which is worth having for an entry whose protein existence level is only "Inferred
  from homology".
- Rewrote `description` to describe the protein, including its single C-terminal
  transmembrane anchor and lumen-facing heme domain; added `reference_review` blocks;
  `status` `INITIALIZED` → `DRAFT` (there are no PENDING annotations to review).
- `core_functions` left pointing at `GO:0009767` photosynthetic electron transport chain,
  which the Populus review has now been brought into line with.

### Curation gap, not a knowledge gap

The GOA file for this gene contains only its header row: QuickGO serves no GO annotations
at all for A0A0S2RM94, so `existing_annotations` is legitimately empty and there is
nothing to action. That is a curation gap (no annotator has reached this TrEMBL plastid
entry), not a biological unknown, so per CLAUDE.md it is recorded here rather than as a
`knowledge_gaps` entry. Four of the validator's warnings on this file are the unavoidable
consequence — every `core_functions` term is reported as "not reflected in
existing_annotations" because there are no existing annotations to reflect it.

### Family assignment

See `interpro/panther/PTHR33288/PTHR33288-review.yaml`. In short: the PTHR33288
cross-reference on this entry is correct as a report of what PANTHER says, and PANTHER's
family is the thing that is wrong — it unites cytochrome f (SF10) with the unrelated
Ycf4 (SF4). Note that in this species too the two genes are plastome neighbours,
`MsiCp_p036` (petA) and `MsiCp_p034` (ycf4).
