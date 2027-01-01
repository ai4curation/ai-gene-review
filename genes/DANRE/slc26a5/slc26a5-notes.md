# slc26a5 (DANRE) curation notes

Curated 2026-12-25 as part of a review of prestin across species and of PANTHER family PTHR11814.

## What the protein does

Zebrafish prestin is a coupled sulfate- or oxalate-for-chloride exchanger. It produces a weak, slow voltage-dependent charge movement but no electromotility
[source: PMID:17272340 "are not associated with electromotile responses"], and zebrafish hair cells themselves show none
[source: PMID:39484049 "However, zHCs have only weak expression of slc26a5, and subsequently showed no voltage-dependent electromotility when measured"].
Structurally it performs the full elevator movement of a transporter [source: PMID:43231551 "In contrast, nanodisc structures of nonmotor prestin from zebrafish show lipid-independent elevator motions characteristic of transporters"].

## Evidence read

- Transport and stoichiometry: PMID:17442754; retained transport capacity: PMID:21047933; formate as a test substrate: PMID:22399806.
- Charge movement without motility: PMID:17272340; hair cell transcriptomes and recordings: PMID:39484049.

## Decisions on existing annotations

- The NOT annotation for the electromotile response is accepted: it is correct and is supported twice over.
- Genus-level transport rows are modified to the coupled antiporter terms, consistently across evidence codes.
- Monoatomic ion transporter activity is marked too general: the cited paper measured charge movement, not transport, but the term is still true through chloride exchange.
- Regulation of membrane potential is marked as over-annotated: charge movement inside the protein is not control of a cell's membrane potential.
- The cytoplasm row is kept as non-core, most likely protein in transit in expressing cells.

## Open questions and upstream reports

- The chloride-transport IBA on this gene descends from a node seeded by only two animal genes but placed above the fungal sulfate permeases; that placement is disputed in the family review.
## Structure and sequence analysis

A reproducible analysis in `genes/human/SLC26A5/SLC26A5-bioinformatics/` asks what in the structure distinguishes the motor from the transporters. In short: the anion site is
the same in both, three positions in and beside it separate mammalian from non-mammalian prestin (P136, F101, L93), and prestin expands in the middle and cytoplasmic half of the
membrane while pendrin trades area between the two leaflets. The same analysis rejects PANTHER's placement of SLC26A7 inside the prestin clade.
See `file:human/SLC26A5/SLC26A5-bioinformatics/RESULTS.md`.