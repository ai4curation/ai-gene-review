---
title: "Worm, Fly and Fission Yeast Genes Re-Review: REMOVE actions"
species: [worm, DROME, SCHPO]
autolink_exclude: [old]
---

# Re-review of REMOVE actions in worm, fly and fission yeast gene reviews

Back to the [human REMOVE re-review](REMOVE_RE_REVIEW.md). This is the fourth
pass of that re-review, after the human reviews, the mouse and rat reviews
([ai4curation/ai-gene-review#6513](https://github.com/ai4curation/ai-gene-review/pull/6513))
and the [yeast reviews](YEAST_REMOVE_RE_REVIEW.md).
Tracked in [#4097](https://github.com/ai4curation/ai-gene-review/issues/4097).

**Bottom line:** every annotation row with `action: REMOVE` in `genes/worm`,
`genes/DROME` and `genes/SCHPO` was examined against the current review rules
(read and applied on 30 November 2026 at commit `209fb12dcd` of main). There
were 1,135 such rows, in 475 of the 1,673 review files. 717 are bare
`protein binding` rows, which the protein-binding policy removes as
uninformative; they were audited by script and none changed action. Of the
other 418 rows, in 272 reviews, 127 are `IBA` rows that the
[IBA re-review](../IBA_REVIEW/rereview-2026-11-21/README.md) of 21 November
2026 had upheld against their PAINT trees; they were checked for consistency
only.
The remaining 291 rows were read one at a time.
**22 of them (8%) no longer say REMOVE**, 16 rows that stay REMOVE have a
corrected record, and 7 of those carry a new structured `source_defects`
entry. 26 review files were edited. No row was changed
to REMOVE.

The row-level record is in
[`worm_fly_pombe_remove_rereview_changes.yaml`](worm_fly_pombe_remove_rereview_changes.yaml):
every changed row with its old and new action and the rule applied, the
REMOVE rows that were examined closely and kept, and the rows outside this
pass that it shows to need another look.

## Numbers

| | Worm | Fly | Fission yeast | Total |
|---|---:|---:|---:|---:|
| Review files | 481 | 560 | 632 | 1,673 |
| Reviews with REMOVE rows | 157 | 218 | 100 | 475 |
| REMOVE rows | 352 | 594 | 189 | 1,135 |
| Bare `protein binding` | 192 | 421 | 104 | 717 |
| Substantive rows | 160 | 173 | 85 | 418 |
| `IBA`, upheld by the IBA re-review | 63 | 43 | 21 | 127 |
| Read in this pass | 97 | 130 | 64 | 291 |
| No longer REMOVE | 8 | 13 | 1 | 22 |
| REMOVE kept, record corrected | 4 | 7 | 5 | 16 |
| Reviews edited | 10 | 10 | 6 | 26 |

New actions of the 22 rows: `ACCEPT` 10, `MARK_AS_OVER_ANNOTATED` 6,
`TOO_GENERAL` 3, `KEEP_AS_NON_CORE` 2, `UNDECIDED` 1. By evidence code they are
9 `IEA`, 8 `TAS`, 2 `IDA` and one each of `IMP`, `IGI` and `IPI`.

## Why so few rows changed

In the human and in the mouse and rat reviews, 23% of the substantive REMOVE
rows changed; in yeast it was 6%. Here it is 8% of the rows read, and 5% of
all substantive rows.

- **Most removals rest on a stated argument.** These reviews were written or
  revised recently. Most REMOVE reasons on experimental rows say that the full
  text was read and report what it shows: a marker allele in a compound
  genotype, a phenotype that a later null allele refuted, a reporter used as a
  readout.
- **The phylogenetic rows were settled first.** All 127 `IBA` rows carry a
  verdict from the IBA re-review, each with a ground in the tree. This pass did
  not read them again.
- **The no-data rows follow the policy.** All nine are removed as stale on
  literature about the gene itself.
- **Source errors were already structured.** 29 of the 291 rows already
  carried a `source_defects` entry for the error that justifies the removal.

Eight of the 22 changes come from one misreading, described next.

## Method

The method is that of the earlier passes: a triage by script, then every row
read in its review, with the cited paper where the argument depends on it. A
REMOVE that rests on a biological argument was left alone, also where another
action would have been defensible. Three things were new.

- **The IBA rows were taken as settled** by the IBA re-review, and only
  compared with the other rows on the same term.
- **Reactome location rows were checked against the participant list** of the
  event, read from the Reactome ContentService, and not against its title.
- **The cytoplasm policy** (generality is not a reason to remove) was applied.
  The three REMOVE rows on `cytoplasm` are IBA rows on nuclear proteins, which
  the policy leaves as they are.

## Rows changed

### Reactome location rows of a complex member (8)

DROME/Dsor1 (four `cytosol` rows), DROME/Raf (two `cytosol` rows) and
DROME/Ras85D (two `plasma membrane` rows) had been removed because the cited
Reactome events are titled after other proteins: PKA-C1 phosphorylating
Cubitus interruptus or Smoothened, and CK2 phosphorylating Timeless or Period.
Reactome lists all three proteins among the participants of these events, as
members of the KSR-scaffolded complex that also holds CK2. The rows record the
compartment that Reactome gives each protein in that complex. The locations
are right for the proteins, and the same rows were already accepted in the
reviews of the other complex members (DROME/mts, DROME/Pp2A-29B) and on the
two `plasma membrane` rows of Raf. All eight are now `ACCEPT`. Two cached
Reactome entries were refreshed so that they list their participants.

Accepting cytosol has a consequence under the cytoplasm policy: the
`cytoplasm` rows of DROME/Dsor1 (one) and DROME/Raf (two) are now
`TOO_GENERAL`, and the core location of both reviews is cytosol where it was
cytoplasm. These three rows were not REMOVE rows; the record lists them under
`related_changes`.

### Same term on another row of the review (3)

- worm/ced-5, apoptotic process involved in development (`IMP`): the two
  rows on this term from another paper are marked as over-annotations, on the
  ground that engulfment genes promote the death from the engulfing cell. The
  claim is the same on all three rows. Now `MARK_AS_OVER_ANNOTATED`.
- worm/sel-12, egg-laying behavior (`IEA`): the mutant-phenotype row on the
  same term is marked. Now `MARK_AS_OVER_ANNOTATED`.
- SCHPO/ssd1, mitochondrial matrix (`IEA`): the curator-inference row on the
  same term is left undecided. Now `UNDECIDED`.

### Ancestor of a term the review keeps (3)

- worm/lis-1, cell communication and signaling (`IEA`): the review keeps
  synaptic transmission, GABAergic as a non-core role. Now `TOO_GENERAL`.
- DROME/tin, nervous system development (`IEA`): the review keeps
  neuroendocrine cell differentiation as a non-core role. Now `TOO_GENERAL`.

### Projection of a function row that the review keeps (2)

worm/unc-10 (maintenance of presynaptic active zone structure) and
worm/unc-26 (phosphatidylinositol-3-phosphate biosynthetic process) are
automatic projections of function rows that their reviews keep as non-core.
The reasons did not dispute the ontology link, only the biology of the
projected process. While the function row is kept, the process cannot be
called unlikely. Both are now `MARK_AS_OVER_ANNOTATED` and would fall with
their function rows. Rows whose reason disputes the ontology link itself, such
as excitatory postsynaptic potential on the glutamate-gated chloride channels,
stay REMOVE.

### A true term removed as uninformative (2)

- worm/pgl-3, hydrolase activity (`IEA`): the curated reaction is a net
  hydrolysis, and GO does not place the accepted ribonuclease T1 activity under
  hydrolase activity. The review of the paralog PGL-1 accepts the same row. Now
  `ACCEPT`.
- DROME/sws, lipid catabolic process (`IEA`): the summary called the term
  correct but uninformative, and the review asserts no narrower catabolic
  term. Now `ACCEPT`.

### A real result read as more than it shows (2)

- worm/rhgf-2, positive regulation of transcription by RNA polymerase II
  (`IDA`): a reporter used as a readout of RhoA activation. Now
  `MARK_AS_OVER_ANNOTATED`, like two other rows from the same paper.
- DROME/Dscam1, detection of mechanical stimulus involved in sensory
  perception of touch (`IGI`): the paper does test touch perception, which the
  removal reason had denied; the result concerns the wiring of the circuit.
  Now `MARK_AS_OVER_ANNOTATED`.

### The row's own paper supports the claim (2)

- DROME/drk, protein-containing complex (`IDA`): Drk co-purified
  specifically with Ack. Now `KEEP_AS_NON_CORE`.
- DROME/rpr, ubiquitin conjugating enzyme binding (`IPI`): dBruce binds
  Reaper directly. That Reaper is the target makes the row non-core, not wrong.
  Now `KEEP_AS_NON_CORE`.

## REMOVE rows kept, with a corrected record (16)

Seven rows gained a source defect (next section). Nine rows had no `reason`
and now have one, written from the argument in the row's own summary:
worm/tax-4 (voltage-gated potassium channel activity), DROME/Ccs (four
rows that follow from a rule-assigned superoxide dismutase name),
SCHPO/gpd3 (NADP binding), SCHPO/trr1 (removal of superoxide radicals) and
SCHPO/ggt1 and SCHPO/ggt2 (plasma membrane).

## Source defects

| Review | Rows | Defect | Resource | Confidence | Depth |
|---|---:|---|---|---|---|
| DROME/Dcp-1 | 3 | `WRONG_GENE_PRODUCT`: the decapping protein Dcp1 recorded on the caspase Dcp-1 | UniProt | CONFIRMED | Full texts and annotation records |
| SCHPO/mst1 | 1 | `WRONG_GENE_PRODUCT`: a budding-yeast Esa1 result recorded on the fission-yeast entry | UniProt | CONFIRMED | Abstract, cached full text and annotation records |
| worm/unc-13 | 2 | `WRONG_GENE_PRODUCT`: a marker mutation in a compound genotype | UniProt | CONFIRMED | Every mention in the cached full text, and annotation records |
| worm/unc-32 | 1 | `WRONG_GENE_PRODUCT`: a marker mutation carried with mpk-1 | UniProt | CONFIRMED | Every mention in the cached full text, and annotation records |

All seven rows were made by UniProt, which is therefore the resource named
in each defect. For each paper every annotation made from it was listed in
QuickGO. The decapping protein has no row from either Dcp-1 paper. The
acylation paper has rows on three human proteins (KAT5, HDAC2 and HDAC3) and
on the fission-yeast entry, and none on the budding-yeast protein
(yeast/ESA1). The marker-allele rows have reciprocal rows, made on the same
day, on fog-3 and on mpk-1 with the marker gene as the interacting partner.

The mst1 defect is also recorded on the row for peptide
2-hydroxyisobutyryltransferase activity from the same paper. That row is
marked as an over-annotation and was not a REMOVE row.

## Protein binding audit

The 717 bare `protein binding` REMOVE rows (263 reviews) are all `IPI` rows
and none is negated. No action changed. Nine rows have no `reason`; each has a
summary, and the policy is the reason.

## Close calls and follow-ups

The record marks five retained removals as close calls: worm/met-2 (a
histone mark lost in the mutant, read as a catalytic activity), the fly
no-data rows of DROME/Mo25 and DROME/unc79, the seven keyword-derived
meiotic cell cycle rows on fission yeast autophagy genes, and SCHPO/ypt7
(cytosol from a C-terminal tag on a prenylated Rab).

Rows outside this pass that it shows to need another look:

- worm/cdc-14: the IBA row on microtubule cytoskeleton organization is
  marked, while the mutant-phenotype row on the same term is removed on
  null-allele evidence.
- worm/pgl-3: the keyword rows for lyase, nuclease and endonuclease activity
  predate the ruling on general terms. They should be revisited together with
  the keyword rows of the paralog pgl-1, since the hydrolase activity rows of
  both reviews now rest on the same argument.
- Source-defect candidates that were not recorded: DROME/Dif and DROME/aub
  (the cited source states the opposite), DROME/hh (nucleus from a paper
  that localises the transcript) and the rule-assigned name of DROME/Ccs.
- The three marker-allele defects carry `cause: OTHER`, because the cause
  vocabulary has no value for a linked marker mutation read as an interacting
  gene.

A sweep for transfers of the changed rows found none that disagrees with its
source.

## Later re-check of ten worm reviews (2026-12-29)

A later pass re-examined the ten worm reviews carrying the most REMOVE and
MARK_AS_OVER_ANNOTATED rows against the original curator calls
([ai4curation/ai-gene-review#10440](https://github.com/ai4curation/ai-gene-review/pull/10440),
merged 29 December 2026): `ced-4`, `ced-9`, `ced-5`, `daf-11`, `nud-2`,
`zyg-1`, `ced-3`, `ced-1`, `ndx-4` and `unc-26`. It read the 92
non-`protein binding` rejections in those files and changed 18 rows. The
numbers above are as of this pass's own date and commit and are not restated;
what follows is only where the later pass departs from them.

**Two REMOVE rows that this pass kept no longer say REMOVE.** Neither appears
in the change list or the retained-with-note record above, so both were among
the rows read and kept without an individual entry.

| Review | Row | Term | Evidence | Change | Why |
|---|---:|---|---|---|---|
| worm/ndx-4 | 10 | apoptotic process (GO:0006915) | TAS | REMOVE to MARK_AS_OVER_ANNOTATED | A TAS needs only an author statement, and the crystal-structure paper makes one: that the Ap3A/Ap4A ratio may influence apoptosis. The claim is too indirect to keep as a process, but the row is not unsourced. |
| worm/nud-2 | 20 | synapse (GO:0045202) | IEA | REMOVE to MARK_AS_OVER_ANNOTATED | The location is projected from the GABAergic synaptic transmission annotation, which the review keeps. A projection of a kept row is an over-annotation rather than a wrong row, the same reading this pass applied to worm/unc-26 index 18. |

The other 16 changes are 14 MARK_AS_OVER_ANNOTATED rows softened to
KEEP_AS_NON_CORE and the two `ced-9` GO:0043065 rows, all outside this pass's
REMOVE-only scope.

**Two findings of this pass gained a structured record.** Both rows stay
REMOVE; the prose argument is unchanged and is now machine-readable.

| Review | Rows | Defect | Resource | Confidence | Depth |
|---|---:|---|---|---|---|
| worm/ced-9 | 40, 41 | `WRONG_TERM`: CED-9 is the CED-3 substrate of the protease assay, not a protein-processing participant | UniProt | CONFIRMED on index 40, SUSPECTED on index 41 | Cached full text for index 40; index 41 does not assay CED-9 in the cached text |
| worm/ced-3, worm/ced-4 | 1 each | `WRONG_TERM`: a Complex Portal annotation of the CED-3/CED-4/MAC-1 complexes given to each member, where MAC-1 is the inhibitor | Complex Portal | PROBABLE | Abstract and the annotation record |

The `ced-9` entry is the one this pass had retained with a note making exactly
the participation argument; the defect now carries it upstream. The `ced-3`
and `ced-4` rows name Complex Portal, where every defect recorded by this pass
named UniProt; they are not the first in the repo, which held 165 Complex
Portal defects across 95 reviews immediately before the re-check PR, and 167
across 97 just after it. The corpus has grown since; `COMPLEXPORTAL.md` carries
the current count.

Both Complex Portal defects carry `cause: OTHER`, as the three marker-allele
defects above do, but for a weaker reason. The marker-allele case has no
candidate value at all. The complex case has two partial ones:
`OVER_PROPAGATION` is written for a clade, family or node rather than a
complex, yet its fix clause describes this exactly, and across the corpus the
same mechanism is recorded under four different causes, with more than a
third of the defects giving none at all. The breakdown is deliberately not
restated here: it moves whenever a review lands, which is how the figures in
this paragraph went stale once already. The companion section carries it,
pinned to a commit. That is a vocabulary decision for
[COMPLEXPORTAL](../COMPLEXPORTAL.md#rejected-rows-recorded-as-source-defects)
to settle, not a per-row one, and these two rows should be repointed with the
rest once it is.
