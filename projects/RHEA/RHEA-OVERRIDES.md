---
title: "Rhea-derived annotations that gene reviews override"
---

# Rhea-derived annotations that gene reviews override

**Parent project:** [RHEA.md](../RHEA.md) · **Generated report:** [overrides/RHEA-OVERRIDES-SUMMARY.md](overrides/RHEA-OVERRIDES-SUMMARY.md) · **Rows:** [overrides/rhea_overrides.tsv](overrides/rhea_overrides.tsv)

**Bottom line:** gene reviews accept 90% of the GO annotations that reach GOA through Rhea
(5,318 of 5,933 rows). They also sharpen 91 to a more specific term and override the other 524.
Two patterns dominate the overrides, and neither is a wrong reaction:

- **Complex reactions recorded on subunits.** UniProt's Rhea2GO projection only ever asserts
  `enables`. When a complex's reaction sits on every subunit, each subunit is projected as
  carrying out the activity alone. Reviews record `contributes_to` on 94 such rows. In 75 of
  them the projected `enables` row is accepted as well, so the review contradicts itself.
  Reviews REMOVE the projected term from another set of accessory subunits outright, among them
  the DNA polymerase clamp loader, RNA polymerase alpha and omega, and urease alpha and beta.
- **One mapping that splits what reviewers keep together.** RHEA:17989 (protein serine
  phosphorylation) maps to GO:0106310 *protein serine kinase activity*, which is not a subclass
  of *protein serine/threonine kinase activity* (GO:0004674). Reviews replace it 63 times, mostly
  with GO:0004674 or with a more specific kinase class.

Rhea-derived rows are trusted, so they are easy to wave through. This report lists the cases
where reviewers did not, so the override is visible when the same row reappears with
experimental evidence.

## What counts as Rhea-derived

A GOA row is Rhea-derived when its WITH/FROM column names a RHEA reaction. This is broader than
the direct projection, GO_REF:0000116 (1,187 rows in the reviewed genes): about four times as
many Rhea-carrying rows come in through GO_REF:0000120, which combines Rhea with EC, InterPro,
UniRule and ARBA. Filtering on GO_REF:0000116 alone would miss most of them.

The report keys on WITH/FROM, not on the evidence code or GO_REF, so it keeps working when
Rhea-derived rows change evidence code.

## Classes

Each Rhea-derived GOA row is matched to its review row on (GO term, evidence code, reference).

| Class | Meaning | Rows (2026-12-21) |
|---|---|---:|
| AGREE | ACCEPT or KEEP_AS_NON_CORE, no `contributes_to` on the term | 5,318 |
| REFINE | MODIFY to a descendant: the projection is true but general | 91 |
| RELATION | review records `contributes_to` for the term and does not accept the projected `enables` row | 19 |
| RELATION_ACCEPTED | review records `contributes_to` for the term **and** accepts the projected `enables` row | 75 |
| GENERALIZE | MODIFY to an ancestor | 14 |
| LATERAL | MODIFY to a term outside the projected term's lineage | 116 |
| REJECT | REMOVE or MARK_AS_OVER_ANNOTATED | 233 |
| GENERAL | TOO_GENERAL | 16 |
| UNDECIDED | UNDECIDED or no action | 51 |

REFINE is not counted as an override, because it keeps the projected claim. RELATION_ACCEPTED is
a review problem, not a Rhea problem: these reviews say both that the protein carries out the
activity and that it only contributes to it. Yeast RNR1 is an example. Its review accepts the
projected `enables` row for ribonucleotide reductase activity next to two IDA `contributes_to` rows.
Those rows are the queue to work through.

The REFINE, GENERALIZE and LATERAL split uses GO's is_a and part_of closure from OAK's GO SQLite
file. Without that file, these rows are reported as TERM.

## Using the report

- **Reviewing a gene:** check whether any of its Rhea-derived rows has an override here before
  accepting the same claim again under a new evidence code.
- **Mapping feedback:** a reaction overridden in several unrelated genes points at the mapping
  (as RHEA:17989 does). A reaction overridden across the subunits of one complex points at
  UniProt's practice of recording a complex's reaction on every subunit
  ([SUBUNIT-PROJECTION.md](completeness/SUBUNIT-PROJECTION.md)).

## Reproduce

```bash
just rhea-overrides
```

This runs `projects/RHEA/rhea_overrides.py` over `genes/` and rewrites both files in
`projects/RHEA/overrides/`. The counts above are from `main` at `a3e9d5e2a65`.
