---
title: "Chromatin Silencing Complex (GO:0005677): Obsolete, Merge or Rename?"
maturity: IN_PROGRESS
tags: [OBSOLETION]
species: [ARATH, yeast, human, DROME, MAIZE]
genes: [CLF, FIE, MSI1, SWN, VIN3, VRN2, VRN5, EZ1, BAZ2A, SIRT1, EZH2, EED, YY1, SIR2, SIR3, SIR4, Elba1, Elba2, Elba3]
collections: [GO_TRACKER_BACKLOG]
index_group: GO_TRACKER_BACKLOG
---

# Chromatin Silencing Complex (GO:0005677): Obsolete, Merge or Rename?

**Bottom line:** PomBase opened a GO tracker issue in 2020 to obsolete the
grouping term GO:0005677 *chromatin silencing complex*, because "silencing"
is no longer a GO process. The thread stalled in 2022 between three options:
obsolete it, merge it into GO:0140513 *nuclear protein-containing complex*
(which now exists), or rename it *gene silencing complex*. Meanwhile the
term gained a logical definition (protein-containing complex capable of
part_of GO:0031507 *heterochromatin formation*), so it now has a computable
meaning. Nineteen reviewed genes carry it. Every option
needs a specific complex for each annotated gene, and gene reviews can
supply that. For two groups GO has no specific term: yeast SIR2/SIR3/SIR4
and the fly Elba proteins.

**The audit is done.** The per-gene migration map is in
[migration-note.md](CHROMATIN_SILENCING_COMPLEX_OBSOLETION/migration-note.md),
written for the issue owners. Its headline: every one of the 27 review rows names a real
complex, so the term's problem is not bad annotations but that it is the only
bucket available for complexes whose own terms live elsewhere or do not exist.
For 18 of the 19 gene products the correct complex term sits **outside** the
GO:0005677 subtree, so the specific claim is not entailed by the row and is lost
rather than left implicit if the term goes unrepointed — which a merge into
GO:0140513 does not avoid. Two new-term requests (SIR complex, Elba complex) are
drafted in the gene reviews and grounded in Complex Portal.

## Upstream ticket

| Issue | Opened | Last substantive comment |
|---|---|---|
| [go-ontology#19574](https://github.com/geneontology/go-ontology/issues/19574) | 2020-06-03 | 2022-02-09 |

Thread summary as of 2026-11-16, and term states from a go-ontology checkout
of 2026-11-12. Nothing has been posted to the issue.

## Where the thread stands

- **The case for obsoletion** (2020-07-20): "This term was intended as a
  grouping term for complexes involved in "silencing". However, the concept
  of silencing as a process is no longer included in GO". PomBase found the
  direct annotations poor. Mouse Baz2a belongs in GO:0090536 *NoRC complex*,
  and mouse Suv39h1 is an adaptor rather than a clear complex member. About
  30 experimental rows were counted, some sound, such as the yeast RENT
  complex rows.
- **Merge** (2020-09-21): into *nuclear protein-containing complex*, once
  that was created. It now exists as GO:0140513.
- **Obsolete rather than merge** (2021-02-12): 34 experimental rows could be
  made more specific.
- **Rename** (2022-02-09): an editor offered *gene silencing complex*.
  PomBase replied that most transcriptional-silencing complexes are not
  children of the term anyway.

In go-edit.obo the definition is unchanged ("Any protein complex that
mediates changes in chromatin structure that result in transcriptional
silencing."). The is_a children are RENT, eNoSc, chromatin lock, HUSH and
HUSH2 complexes. The new logical definition means the reasoner will classify
any complex capable of part of heterochromatin formation under it. That
argues against simply obsoleting it.

## What this repo already has

Computed 2026-11-16 with
[`term_actions.py`](GO_TRACKER_BACKLOG/term_actions.py)
(`--descendants GO:0005677`).

| Term | Rows | Genes | ACCEPT | KEEP_AS_NON_CORE | MODIFY | MARK_AS_OVER_ANNOTATED | REMOVE | UNDECIDED | Other | Core in |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| GO:0005677 chromatin silencing complex | 24 | 17 | 17 | 6 | 1 | 0 | 0 | 0 |  | 2 |
| GO:0030869 RENT complex | 3 | 2 | 3 | 0 | 0 | 0 | 0 | 0 |  | 0 |
| GO:0061793 chromatin lock complex | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |  | 0 |
| GO:0061773 eNoSc complex | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  | 0 |
| GO:0140283 HUSH complex | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  | 0 |
| GO:0140286 HUSH2 complex | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  | 0 |

**The counts above are the 2026-11-16 scoping snapshot and are now stale**: the
2026-12-24 re-read found 27 review rows (28 GOA rows) on 19 gene products,
because human EED and YY1 were reviewed after the snapshot was taken and because
SIR3's second GOA row, folded into one review row, is now reviewed separately. The GO_TRACKER_BACKLOG index still
carries the old 24/17 figure.

The 19 genes, after the 2026-12-24 audit, grouped by what migrating the row
would need. The full table, with evidence codes and references, is in
[migration-note.md](CHROMATIN_SILENCING_COMPLEX_OBSOLETION/migration-note.md).

| Bucket | Rows | Genes | Which |
|---|---:|---:|---|
| Specific complex already in GOA; the GO:0005677 row adds nothing | 5 | 5 | human BAZ2A (GO:0090536), EED, EZH2 (GO:0035098), YY1, MAIZE EZ1 (GO:0031519) |
| Specific term exists in GO but is not annotated to the gene | 12 | 8 | ARATH CLF, FIE, MSI1, SWN, VIN3, VRN2, VRN5 (GO:0035098); human SIRT1 (GO:0061773) |
| No GO term for the complex exists | 10 | 6 | yeast SIR2, SIR3, SIR4 (SIR complex); DROME Elba1, Elba2, Elba3 (Elba complex) |

The PRC2 rows come mostly from UniProt IDA, the SIR rows from SGD IDA, and
the Elba rows from FlyBase and ComplexPortal. Every plant IDA row traces to a
single paper, PMID:18854416, which purified the cold-formed PHD-PRC2 and named
its seven subunits; none of those genes has a GO:0035098 row in GOA, so
repointing them is one decision over one reference.

## What gene review can and cannot settle

- **Can settle, per gene:** the specific complex each GO:0005677 row should
  name. This is the migration map any of the three options needs.
- **Can identify:** complexes that would be left with no term. The SIR
  complex and the Elba complex are the clear cases, and either is a
  `proposed_new_terms` candidate (Complex Portal can be the source).
- **Cannot settle:** obsolete versus rename versus merge. The new logical
  definition shifts that choice, and it is the editors' call.

What the audit added to this list:

- **The subtree does not contain its own annotations' complexes.** GO:0005677 has
  five asserted children (RENT, eNoSc, chromatin lock, HUSH, HUSH2). GO:0035098
  sits under GO:0031519 and GO:0043527; GO:0090536 under ISWI-type complex. Only
  SIRT1's eNoSc is inside. So a GO:0005677 row does not entail the specific claim,
  and merging into GO:0140513 preserves "nuclear complex" and nothing else.
- **Elba is not a silencing complex, but the logical definition says it is.**
  PMID:23240086 characterises Elba as a developmentally restricted chromatin
  *boundary* factor with insulator activity; Complex Portal gives its process as
  GO:0033696 heterochromatin boundary formation, which limits heterochromatin
  spreading. But GO:0033696 is a descendant of GO:0031507, so the
  `capable_of_part_of GO:0031507` definition keeps classifying it here under any
  name. This is the strongest evidence against the rename option specifically.
- **Both term-less complexes are cross-referenced to GO:0005677 by Complex
  Portal.** CPX-1811 (SIR) and CPX-2439 (Elba) both use it as their
  cellular-component xref, so the fallback behaviour is not GO's alone.
- **PRC2 accessory subunits do take the complex term.** The VIN3 and VRN5 reviews
  had reasoned that a PHD-finger accessory subunit should stop at the grouping
  term. A comparator query (QuickGO by term id, GO:0035098, taxon 9606,
  2026-12-24) returns PHF1 and PHF19 by IDA plus MTF2, JARID2, AEBP2 and EPOP, so
  GO annotates accessory subunits to PRC2. Both reviews were corrected to MODIFY.

## Plan

- [x] Re-check the ACCEPT reviews: does each also carry the specific
      complex term? If so, GO:0005677 is redundant there. If not, record the
      specific term.
  - [x] ARATH CLF, FIE, MSI1, SWN, VIN3, VRN2, VRN5; MAIZE EZ1: GO:0035098.
        None carries it in GOA. VIN3 and VRN5 gained a NEW GO:0035098 row, which
        is how the other five subunits of the same complex from the same paper
        were already encoded; all eight keep their GO:0005677 rows, because
        GO:0035098 is not a descendant of GO:0005677 and the general term is not
        wrong for PHD-PRC2.
  - [x] human BAZ2A: GO:0090536 present by IBA, so the row is redundant.
        human SIRT1: GO:0061773 absent from GOA; row corrected to MODIFY.
  - [x] yeast SIR2, SIR3, SIR4: no specific term. SIR complex NTR drafted in
        SIR3 and SIR4, mapped to ComplexPortal:CPX-1811. SIR2's review is in
        flight in another PR; the same entry belongs on it.
- [x] DROME Elba1-3: confirmed the Elba complex has no GO term (OLS and QuickGO,
      2026-12-24). The existing NTR was grounded in ComplexPortal:CPX-2439, given
      the parent GO:0140513 and the boundary-formation evidence, and the six
      GO:0005677 rows were changed from KEEP_AS_NON_CORE to MODIFY with an `NTR`
      replacement, so the action now matches a reason that says the term is wrong
      for a boundary complex rather than merely broad.
- [x] Draft the per-gene migration table as a note for the issue owners:
      [migration-note.md](CHROMATIN_SILENCING_COMPLEX_OBSOLETION/migration-note.md).
      Posting it is the project lead's decision.
- [ ] Add the SIR complex NTR to yeast SIR2 once its in-flight PR has merged.
- [ ] Decide whether the 12 rows that need a specific complex term added should
      be filed as an annotation change request to UniProt, SGD and TAIR, which is
      where they originate.

## STATUS

- 2026-12-24: audit complete. All 27 review rows (28 GOA rows) on 19 gene
  products re-read; term states re-checked live. Reviews corrected: human SIRT1 to
  MODIFY → GO:0061773; ARATH VIN3 and VRN5 given a NEW GO:0035098 row apiece;
  DROME Elba1-3 to MODIFY with an NTR replacement; yeast SIR3's second GOA row
  reviewed. Two new-term requests grounded in Complex Portal (SIR complex in yeast
  SIR3 and SIR4, Elba complex in DROME Elba1-3), and the per-gene migration note
  written. Nothing posted
  upstream. Remaining: the SIR complex entry on yeast SIR2, blocked on its
  in-flight PR.
- 2026-11-16: project scoped from the GO tracker backlog. No reviews started.

## NOTES

### 2026-12-24

- The 2026-11-16 footprint (24 rows, 17 genes) is superseded: human EED and YY1
  were reviewed in the interval, giving 27 review rows on 19 gene products. The
  GO_TRACKER_BACKLOG index table still shows the old figure and is owned
  elsewhere.
- The scoping page's claim that GO:0005677 gained a logical definition is
  confirmed: `go-edit.obo` on master carries `intersection_of: GO:0032991` ∩
  `capable_of_part_of GO:0031507`, plus `relationship: part_of GO:0005634`. The
  2026-07-26 `go.obo` release shows its effect as `is_a: GO:0140513`, so the
  "merge into nuclear protein-containing complex" option is already half-realised
  by the reasoner.
- No SIR complex or Elba complex term exists under any name searched. Both
  complexes are in Complex Portal (CPX-1811, CPX-2439) and both of those entries
  cross-reference GO:0005677 as their cellular component.
- GO:0019835 and the cytolysis terms were audited in the same batch; see
  [CYTOLYSIS_TERMS](CYTOLYSIS_TERMS.md).

### 2026-11-16

- Created from the [GO tracker backlog](GO_TRACKER_BACKLOG.md). Thread read
  in full.
- GO:0005677 carries no term_tracker_item, so the logical definition's
  origin is not linked from the term.
- No SIR complex term was found by name or synonym in go-edit.obo
  (2026-11-12). Check Complex Portal before drafting an NTR.
