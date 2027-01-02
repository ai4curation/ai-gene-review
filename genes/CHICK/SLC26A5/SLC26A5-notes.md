# SLC26A5 (CHICK) curation notes

Curated 2026-12-25 as part of a review of prestin across species and of PANTHER family PTHR11814.

## What the protein does

Chicken prestin is a coupled anion exchanger: it moves sulfate or oxalate in strict 1:1 exchange for chloride, and the currents follow the ion gradients
[source: PMID:17442754 "the prestin orthologs are electrogenic antiporters, exchanging sulfate or oxalate for chloride in a strictly coupled manner with a 1:1 stoichiometry"].

Whether it is also a motor in chicken hair cells is disputed. Hair cell recordings reported a prestin-like force generator
[source: PMID:23746629 "Our results imply that the first use of prestin as a motor protein occurred early in amniote evolution and was not a mammalian invention as is usually supposed"],
while the protein expressed in cell lines shows little or no nonlinear capacitance [source: PMID:34294052 "an ancient frog species showed that chick and zebrafish prestin lacked NLC"].
The review annotates only the transport, which is directly measured, and records the motor question as a knowledge gap.

## Evidence read

- Transport: PMID:17442754 (coupled exchange, stoichiometry), PMID:21047933 (robust transport retained), PMID:24710176 (binding site mutants alter selectivity).
- Motor question: PMID:23746629 (force in hair cells), PMID:34294052 (no nonlinear capacitance in cell lines), PMID:26635354 (the STAS anion site is mammal-specific).

## Decisions on existing annotations

- The two coupled-antiporter rows (sulfate:chloride, oxalate:chloride) are accepted as the core activities.
- Genus-level rows (sulfate transporter activity, oxalate transporter activity, secondary active sulfate transport) are modified to the coupled terms the recordings support,
  consistently across evidence codes so that rows on one term do not disagree.
- The InterPro sulfate mapping, which is wrong for mammalian prestin, is right here and is modified rather than removed.

## Open questions and upstream reports

- No motor annotation is made for chicken prestin. If the hair cell force generation is confirmed, GO:0170085 would apply to this protein too; that is recorded as a question and an experiment.
## Structure and sequence analysis

A reproducible analysis in `genes/human/SLC26A5/SLC26A5-bioinformatics/` asks what in the structure distinguishes the motor from the transporters. In short: the anion site is
the same in both, three positions in and beside it separate mammalian from non-mammalian prestin (P136, F101, L93), and prestin expands in the middle and cytoplasmic half of the
membrane while pendrin trades area between the two leaflets. The same analysis rejects PANTHER's placement of SLC26A7 inside the prestin clade.
See `file:human/SLC26A5/SLC26A5-bioinformatics/RESULTS.md`.