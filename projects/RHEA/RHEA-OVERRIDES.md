---
title: "Rhea-derived annotations that gene reviews override"
---

# Rhea-derived annotations that gene reviews override

**Parent project:** [RHEA.md](../RHEA.md) · **Generated report:** [overrides/RHEA-OVERRIDES-SUMMARY.md](overrides/RHEA-OVERRIDES-SUMMARY.md) · **Rows:** [overrides/rhea_overrides.tsv](overrides/rhea_overrides.tsv)

**Bottom line:** gene reviews keep 92% of the GO annotations that reach GOA through Rhea
(5,479 of 5,933 rows, 91 of them sharpened to a more specific term) and override 403. Another
48 are left undecided and 3 are unreviewed stubs. Two patterns dominate the overrides, and
neither is a wrong reaction:

- **Complex reactions recorded on subunits.** UniProt's Rhea2GO projection only ever asserts
  `enables`. When a complex's reaction sits on every subunit, each subunit is projected as
  carrying out the activity alone. Reviews correct 19 such rows to `contributes_to`, and REMOVE
  the projected term from accessory subunits such as the DNA polymerase clamp loader, RNA
  polymerase alpha and omega, and urease alpha and beta. A further 70 rows are kept as `enables`
  although GOA itself also has a `contributes_to` row for the same term. These are not counted as
  overrides, but they are the ones to re-check (see below).
- **One mapping that splits what reviewers keep together.** RHEA:17989 (protein serine
  phosphorylation) maps to GO:0106310 *protein serine kinase activity*, whose only parent is
  *protein kinase activity* (GO:0004672). It is not a subclass of *protein serine/threonine kinase
  activity* (GO:0004674). Reviews override it in 59 genes, mostly by replacing it with GO:0004674
  or with a more specific kinase class.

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

Each Rhea-derived GOA row is matched to its review row on (GO term, evidence code, reference,
qualifier), and classified by the review's action on that row first.

| Group | Class | Meaning | Rows (2026-12-21) |
|---|---|---|---:|
| override | REJECT | REMOVE or MARK_AS_OVER_ANNOTATED | 236 |
| override | RELATION | MODIFY to the same term (relation-only correction), or the review row carries a different qualifier from GOA's | 19 |
| override | GENERALIZE | MODIFY to an ancestor | 16 |
| override | LATERAL | MODIFY to a term outside the projected term's lineage | 116 |
| override | GENERAL | TOO_GENERAL | 16 |
| kept | AGREE | ACCEPT or KEEP_AS_NON_CORE | 5,318 |
| kept | REFINE | MODIFY to a descendant: the projection is true but general | 91 |
| kept | BOTH_RELATIONS | ACCEPT or KEEP_AS_NON_CORE, while another row for the same term has `contributes_to` | 70 |
| no verdict | UNDECIDED | UNDECIDED | 48 |
| no verdict | PENDING | unreviewed seeded stub | 3 |

**BOTH_RELATIONS** is the queue that the subunit gotcha produces. GOA carries both the Rhea
`enables` row and a `contributes_to` row for the term, and the review kept the `enables` row
without deciding between them. All 70 of the current rows are like this: the `contributes_to`
row comes from GOA (another curated or propagated annotation), not from the review. The test
matches a `contributes_to` row for the same term with any evidence or reference. Yeast RNR1 is an
example. GOA has the Rhea row for ribonucleotide reductase activity as `enables`, and two SGD IDA
rows for the same term as `contributes_to`; the review accepted all of them.

The REFINE, GENERALIZE and LATERAL split uses GO's is_a and part_of closure through OAK
(`sqlite:obo:go`; the counts above use GO release 2026-07-26). The script checks a known is_a pair
before it classifies anything, and stops with an error rather than writing a degraded report if
the closure is missing or broken.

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

The outputs are derived from the whole review corpus, so they go stale with every gene-review
merge. Regenerate them in a dedicated refresh PR, not inside a content PR, so that two branches do
not both rewrite them.
