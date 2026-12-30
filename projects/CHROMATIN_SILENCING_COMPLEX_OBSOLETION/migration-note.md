---
title: "GO:0005677: the per-gene migration map"
species: [ARATH, MAIZE, human, yeast, DROME]
---

# GO:0005677: the per-gene migration map

A note for the owners of the chromatin-silencing-complex ticket. It answers one
question only: **for each gene product annotated to GO:0005677 *chromatin
silencing complex*, which complex is it actually in, and does GO have a term for
that complex?** Whether the term should be obsoleted, merged or renamed is not
decided here. [Back to the project page](../CHROMATIN_SILENCING_COMPLEX_OBSOLETION.md).

Scope: the 27 GO:0005677 review rows on the 19 reviewed gene products in this
corpus, re-read on 2026-12-24. Those correspond to 28 GOA rows: SGD made the
claim twice for each of yeast SIR2 and SIR3, once as `part_of` and once as
`is_active_in`, and SIR2's review still folds its pair into one row because that
review is in flight in another pull request. Counts below are of review rows
unless stated. Term states were checked live against QuickGO and OLS on
that date, the ontology structure against the 2026-07-26 `go.obo` release, and
the logical definition against the current `go-edit.obo`. Complex identities were
checked against Complex Portal.

## The one-line answer

Every GO:0005677 row in this corpus names a complex that is either (a) already
annotated with a specific term, (b) has a specific term that nobody has used yet,
or (c) has no GO term at all. No row turned out to be a phenotype, a vague
assertion, or unsupportable. **The term's problem is not bad annotations — it is
that it is the only bucket available for complexes whose own terms live
elsewhere, or do not exist.**

| Bucket | Rows | Genes |
|---|---:|---:|
| (a) Specific complex term already in GOA — the GO:0005677 row adds nothing | 5 | 5 |
| (b) Specific complex term exists in GO but is not annotated to the gene | 12 | 8 |
| (c) No GO term for the complex exists | 10 | 6 |
| **Total** | **27** | **19** |

## The finding that bears hardest on the three options

**For 18 of the 19 gene products, the correct complex term is not inside the
GO:0005677 subtree.** GO:0005677 has exactly five asserted children — GO:0030869
*RENT complex*, GO:0061773 *eNoSc complex*, GO:0061793 *chromatin lock complex*,
GO:0140283 *HUSH complex* and GO:0140286 *HUSH2 complex*. The complexes its
annotations actually belong to sit elsewhere:

- GO:0035098 *ESC/E(Z) complex* is under GO:0031519 *PcG protein complex* and
  GO:0043527 *histone methyltransferase complex*;
- GO:0031519 *PcG protein complex* is a direct child of GO:0140513 *nuclear
  protein-containing complex*;
- GO:0090536 *NoRC complex* is under *ISWI-type complex*.

Only human SIRT1's complex, eNoSc, is a child of GO:0005677. So the specific
claim is not entailed by a GO:0005677 row and is not recoverable from it: it is
**lost, not merely left implicit**, if the term goes without each row being
repointed first. That applies equally to a merge into GO:0140513, which
preserves "nuclear complex" and nothing else.

## Per-gene table

"In GOA" means the specific term is already on the gene in its GOA file. "Review
action" is this corpus's action on the GO:0005677 row after the 2026-12-24 audit.

### (a) Redundant: the specific complex is already annotated

| Gene | GO:0005677 row | Review action | Complex it is in | Specific term | In GOA |
|---|---|---|---|---|---|
| human/BAZ2A | ISS GO_REF:0000024 | ACCEPT | NoRC | GO:0090536 | yes, IBA |
| human/EED | IEA GO_REF:0000107 | MODIFY → GO:0035098 | PRC2 | GO:0035098 | yes, 9 rows incl. 5 IDA |
| human/EZH2 | IEA GO_REF:0000107 | MODIFY → GO:0035098 | PRC2 | GO:0035098 | yes, 10 rows incl. 6 IDA |
| human/YY1 | IEA GO_REF:0000107 | KEEP_AS_NON_CORE | Polycomb complexes | GO:0031519 | yes, IBA + IEA |
| MAIZE/EZ1 | IEA GO_REF:0000107 | ACCEPT | plant PcG complex | GO:0031519 | yes, IEA |

These five rows can be dropped whenever the term is retired. BAZ2A is the
ticket's own example, and it resolves cleanly: NoRC is annotated by IBA already.

### (b) The term exists but the gene is not annotated to it

| Gene | GO:0005677 rows | Review action | Complex it is in | Specific term | In GOA |
|---|---|---|---|---|---|
| ARATH/CLF | IEA GO_REF:0000107 | ACCEPT | PRC2 (EMF-PRC2) | GO:0035098 | no; GO:0031519 is, by IEA |
| ARATH/SWN | IDA PMID:18854416 | ACCEPT | PHD-PRC2 | GO:0035098 | no; GO:0031519 is, by IEA |
| ARATH/FIE | IBA GO_REF:0000033; IDA PMID:18854416 | ACCEPT ×2 | PHD-PRC2 | GO:0035098 | no |
| ARATH/MSI1 | IDA PMID:18854416 | ACCEPT | PHD-PRC2 | GO:0035098 | no |
| ARATH/VRN2 | IBA GO_REF:0000033; IDA PMID:18854416 | ACCEPT ×2 | PHD-PRC2 | GO:0035098 | no |
| ARATH/VIN3 | IBA GO_REF:0000033; IDA PMID:18854416 | ACCEPT ×2, + NEW GO:0035098 | PHD-PRC2 | GO:0035098 | no |
| ARATH/VRN5 | IBA GO_REF:0000033; IDA PMID:18854416 | ACCEPT ×2, + NEW GO:0035098 | PHD-PRC2 | GO:0035098 | no |
| human/SIRT1 | IDA PMID:18485871 | MODIFY → GO:0061773 | eNoSc | GO:0061773 | no |

Two things are worth the owners' attention here.

**The plant rows are one paper.** Every IDA in this block is PMID:18854416, which
purified the cold-formed PHD-PRC2 and names its composition outright: "a PHD-PRC2
complex forms composed of core PRC2 components (VRN2, SWINGER [an E(Z) HMTase
homologue], FIE [an ESC homologue], MSI1 [p55 homologue]), and three related PHD
finger proteins, VRN5, VIN3, and VEL1." So seven Arabidopsis genes carry
GO:0005677 because one purification was annotated to the grouping term rather
than to PRC2. Not one of them has a GO:0035098 row in GOA. Repointing them is a
single curation decision over one reference.

**Accessory subunits take the complex term.** VIN3's and VRN5's reviews had
argued that a PHD-finger accessory subunit should stop at the grouping term while
only the catalytic core carries GO:0035098. GO does not annotate PRC2 that way:
querying QuickGO by term id for GO:0035098 in taxon 9606 (2026-12-24) returns
PHF1 and PHF19 by IDA, and MTF2, JARID2, AEBP2 and EPOP besides — exactly the
mammalian Polycomb-like and PRC2.2 accessory subunits. PMID:18854416 draws that
comparison itself, likening Arabidopsis PHD-PRC2 to [source: PMID:18854416 "Pcl-PRC2 of Drosophila and PHF1-PRC2 of mammals"]. The query returns positives, so this is not a
malformed-query false negative. This audit therefore added a `NEW` GO:0035098 row
to each of VIN3 and VRN5.

**One encoding for one complex.** All eight genes in this block are encoded the
same way on purpose: the GO:0005677 row is **kept**, and GO:0035098 is asserted
as a separate row. An earlier draft of this audit instead had VIN3 and VRN5
MODIFY their GO:0005677 rows to GO:0035098, which would have exported two
different change requests for subunits of one complex from one purification. Keep
plus add is the right encoding here for a reason that matters to this ticket:
GO:0035098 is **not** a descendant of GO:0005677, so the two rows are independent
claims rather than a general and a specific form of one claim, and GO:0005677 is
true of PHD-PRC2 under the term's current logical definition. Dropping the row
would assert that GO:0005677 is wrong for these genes — which this audit does not
hold, and which would pre-commit to an obsoletion that is the editors' decision.
The contrast is DROME Elba1-3 in bucket (c), where the term genuinely is wrong
and the rows are MODIFYed accordingly.

**SIRT1 is the one in-subtree case, and it was mis-filed.** Its GO:0005677 row
cites PMID:18485871, which is the paper that named eNoSC ([source: PMID:18485871 "eNoSC contains Nucleomethylin, which binds histone H3 dimethylated Lys9 in the rDNA locus, in a complex with SIRT1 and SUV39H1"]). GO:0061773 *eNoSc complex* has existed since
then and SIRT1 is not annotated to it anywhere in GOA. This is the only row in
the corpus where the migration is a true refinement down an existing is_a edge.

### (c) No GO term exists for the complex

| Gene | GO:0005677 rows | Review action | Complex it is in | GO term | Complex Portal |
|---|---|---|---|---|---|
| yeast/SIR2 | IDA PMID:9122169, 2 GOA rows (`part_of`, `is_active_in`) folded into 1 review row | ACCEPT | Sir2-Sir3-Sir4 | none | CPX-1811 |
| yeast/SIR3 | IDA PMID:9122169, 2 GOA rows (`part_of`, `is_active_in`), both now reviewed | ACCEPT ×2 | Sir2-Sir3-Sir4 | none | CPX-1811 |
| yeast/SIR4 | IDA PMID:9122169 | ACCEPT | Sir2-Sir3-Sir4 | none | CPX-1811 |
| DROME/Elba1 | IDA + IPI PMID:23240086 | MODIFY ×2 → NTR | Elba | none | CPX-2439 |
| DROME/Elba2 | IDA + IPI PMID:23240086 | MODIFY ×2 → NTR | Elba | none | CPX-2439 |
| DROME/Elba3 | IDA + IPI PMID:23240086 | MODIFY ×2 → NTR | Elba | none | CPX-2439 |

All ten rows are experimental, from two papers. Neither complex has a GO term
under any of its names: OLS and QuickGO were searched on 2026-12-24 for "SIR
complex", "silent information regulator", "Elba", "Elba complex" and "insulator
complex", and GO:0005677's asserted children were enumerated from `go.obo`.
Both are in Complex Portal. The Elba rows carry `MODIFY` with
`proposed_replacement_terms: [{id: NTR, label: Elba complex}]`, the encoding this
corpus uses when the right replacement is a term that does not exist yet; the SIR
rows stay `ACCEPT`, because GO:0005677 is not wrong for a silencing complex,
merely less specific than the SIR holocomplex. Two new-term requests are drafted
in the gene reviews, as `proposed_new_terms`:

- **SIR complex**, in yeast/SIR3 and yeast/SIR4, mapped `skos:exactMatch` to
  ComplexPortal:CPX-1811 *Sir2-3-4 silent chromatin complex*, proposed parent
  GO:0005677. (yeast/SIR2's review is in flight in another PR and was left
  alone; the same entry belongs on it.)
- **Elba complex**, in DROME/Elba1, Elba2 and Elba3, mapped `skos:exactMatch` to
  ComplexPortal:CPX-2439 *ELBA boundary factor complex*, proposed parent
  GO:0140513 *nuclear protein-containing complex*.

#### Elba is the case against the rename

The ticket's 2022 suggestion was to rename GO:0005677 *gene silencing complex*.
The Elba rows argue against any name in that family, and against relying on the
new logical definition.

Elba is a **chromatin boundary factor**, not a silencing complex: PMID:23240086
reports [source: PMID:23240086 "the isolation and characterization of a novel developmentally restricted boundary factor, Elba"] and shows it [source: PMID:23240086 "requires all three proteins for DNA binding and insulator activity"]. Complex Portal gives its process as
GO:0033696 *heterochromatin boundary formation*, which by definition "forms a
boundary that limits the spreading of heterochromatin along a chromosome" — the
opposite end of the process from silencing.

It nevertheless satisfies GO:0005677's new logical definition. `go-edit.obo`
now carries `intersection_of: GO:0032991` ∩ `capable_of_part_of GO:0031507`
*heterochromatin formation*, and GO:0033696 is a descendant of GO:0031507 (GO's
definition of GO:0031507 says the process "ends with heterochromatin boundary
formation"). So **a reasoner will go on classifying a boundary factor as a
silencing complex**, under whatever name the term is given, until a term for
Elba exists. The logical definition makes the term computable; it does not make
it correct for the things annotated to it.

The same observation cuts at the resources, not at the ticket: Complex Portal's
own CPX-2439 entry lists GO:0005677 as its cellular-component cross-reference,
and so does CPX-1811. Both of the complexes with no GO term are cross-referenced
to GO:0005677 by the resource that curates them. The term is doing duty as the
fallback for "nuclear complex involved in silencing-ish chromatin business", in
GO and in Complex Portal alike.

## What this corpus can and cannot tell the owners

**Can tell you:**

- the specific complex for every annotated gene product, and whether GO has a
  term for it (tables above);
- that 5 of 27 rows are safely droppable today, 12 need a specific term added
  beside them, and 10 need two new terms first;
- that the plant block is one reference and one decision;
- that GO:0005677's subtree does not contain the complexes its own annotations
  belong to, so neither obsoletion nor a merge into GO:0140513 preserves them;
- that at least one annotated complex (Elba) is not a silencing complex at all,
  yet is entailed to be one by the current logical definition.

**Cannot tell you:** whether to obsolete, merge or rename. That turns on whether
GO wants a grouping class for RENT, eNoSc, chromatin lock, HUSH, HUSH2 and
(if created) the SIR complex, which is an editors' decision about the
cellular-component hierarchy and not about any gene.

One practical remark, offered as such. The two new terms are needed on any of
the three paths, and so is adding the specific complex term to the 12 rows in
bucket (b). None of that work depends on the choice between obsoletion, merge and
rename, so none of it needs to wait for it.

## Provenance

| What | Source | Date checked |
|---|---|---|
| Term states, definitions, synonyms, children | QuickGO `ontology/go/terms`, OLS4 search | 2026-12-24 |
| Ancestry and asserted children | `go.obo` release 2026-07-26 | 2026-12-24 |
| Logical definition of GO:0005677 | `go-edit.obo`, repository master | 2026-12-24 |
| GO:0035098 comparator cohort | QuickGO `annotation/search` by `goId`, taxon 9606 | 2026-12-24 |
| Complex identities and members | Complex Portal `complex-ws` CPX-1811, CPX-2439 | 2026-12-24 |
| Rows, actions, GOA state | this corpus's review YAML and `GENE-goa.tsv` files | 2026-12-24 |
