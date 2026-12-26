---
title: "Cytolysis: what the annotated gene products actually do"
species: [human, DROME, LAMBD, BPT4, BPT7, BPP2]
autolink_exclude: [E, K, L, S, R, Y, XV, GP]
---

# Cytolysis: what the annotated gene products actually do

A note for the owners of the cytolysis ticket, whose central question has been
open since 2017: is GO:0019835 *cytolysis* a phenotype, self-lysis, or the
killing of another cell? **All three, and they separate cleanly per gene.** This
note gives the per-gene evidence and the counts behind that claim. The choices
that remain — do-not-annotate, obsoletion, what replaces the regulation terms —
are editor decisions and are not made here.
[Back to the project page](../CYTOLYSIS_TERMS.md).

Scope: the 120 rows on 61 reviewed gene products that carry a non-obsolete term
in the GO:0019835 or GO:0031640 subtrees, re-read on 2026-12-24, plus GO-wide
annotation counts from QuickGO on the same date. Term states were checked live
against QuickGO and OLS; ontology structure against the 2026-07-26 `go.obo`
release and the current `go-edit.obo`.

## Four answers the corpus can give

### 1. The 2017 plan's expensive half and its free half are not the ones the thread assumed

The plan was to tag GO:0019835 do-not-annotate **and** obsolete the
regulation-of-cytolysis terms. Counting annotations GO-wide, not just here:

| Term | Direct annotations GO-wide | With descendants |
|---|---:|---:|
| GO:0019835 cytolysis | 15,951 | 23,104 |
| GO:0031640 killing of cells of another organism | 7,502 | 21,308 |
| GO:0051715 cytolysis in another organism | 1,999 | 7,153 |
| GO:0044659 viral release from host cell by cytolysis | 3,436 | 3,723 |
| **GO:0042268 regulation of cytolysis** | **1** | **3** |
| **GO:0045918 negative regulation of cytolysis** | **2** | **2** |
| **GO:0045919 positive regulation of cytolysis** | **0** | **0** |

**The three surviving regulation terms carry three annotations between them, in
all of GOA.** PomBase's 2020 "Can we go ahead with this?" has almost no migration
cost attached to it — but not quite none, and the exception is instructive. The
three are

- GO:0042268 — mouse Rraga, ISO, GO_REF:0000008, MGI. A projection, not
  experimental. Regulation of cytolysis on a Rag GTPase is surprising enough to
  be worth a look, but this note does not assert it is wrong.
- GO:0045918 — lambda S (UniProtKB:P03705), IDA PMID:21187415, CACAO; and
  chicken Cremp (Q9DEG0), IDA PMID:11123320, AgBase.
- GO:0045919 — none.

**Two of the three are free; the third is not.** The lambda S row is in this
corpus and this review **accepts** it as a core function: `genes/LAMBD/S` holds
GO:0045918 as ACCEPT, reasoned as the core regulatory function of the S-107
antiholin isoform of the dual-start S gene, and carries GO:0045918 in
`core_functions[].directly_involved_in`. So for one of the three terms this corpus
does rely on the term, with direct experimental evidence behind it (real-time
fluorescence microscopy of S105-GFP and S107-CFP fusions, PMID:21187415).

**And it has no fitting replacement.** The three candidates all fail:

- GO:0044659 *viral release from host cell by cytolysis* is where this review
  MODIFYs lambda S's **separate** GO:0031640 holin row, but it is not a
  negative-regulation term and cannot carry S-107's inhibitory claim.
- GO:0039639 *suppression by virus of host cell lysis in response to
  superinfection* is the term that works for the T4 antiholin rI, but it is
  specific to superinfection, while S-107 is the constitutive lysis-timing
  regulator.
- GO:0048525 *negative regulation of viral process* is the only live ancestor that
  fits the direction, and it is far too broad. There is no *negative regulation of
  viral release from host cell* term: searching OLS and QuickGO on 2026-12-24 for
  that phrase returns only GO:0044790 *suppression of viral release by host*,
  which is the host acting on the virus, the opposite agent.

So the honest statement is narrower than "costs nothing": **retiring GO:0042268
and GO:0045919 costs nothing, and retiring GO:0045918 costs one accepted core
function that would need a new term — most likely a negative-regulation sibling
under viral release, which GO does not yet have.** That is the same shape as the
NINJ1 finding in section 3, and it is on this project's plan to revisit the row.

By contrast GO:0019835 itself carries 15,951 direct annotations, so the
do-not-annotate half is the one with consequences — and it is the half the
evidence below argues against.

### 2. GO:0019835 is 99% a UniProt keyword projection — but the 1% is real, and one gene needs the term

Breaking the 15,951 direct annotations down GO-wide:

| Evidence | Count |
|---|---:|
| IEA | 15,848 (99.4%) |
| IBA | 66 |
| ISS | 10 |
| ISO | 6 |
| IDA | 15 |
| IMP | 5 |
| EXP | 1 |
| **Total** | **15,951** |

| Assigned by | Count |
|---|---:|
| UniProt | 15,505 (97.2%) |
| InterPro | 265 |
| Ensembl | 78 |
| GO_Central | 68 |
| EnsemblMetazoa | 21 |
| RGD | 4 |
| EnsemblProtists | 3 |
| dictyBase | 2 |
| PseudoCAP | 2 |
| AgBase, CACAO, DisProt | 1 each |
| **Total** | **15,951** |

Both tables are exhaustive and reconcile to the direct-annotation total. One
caution for anyone re-running these numbers: QuickGO's `evidenceCode` filter
defaults to `descendants`, so a query for `ECO:0000250` (ISS) silently includes
`ECO:0000266` (ISO), and one for `ECO:0000269` returns all 21 experimental rows
rather than the single row coded EXP. An earlier draft of this note double-counted
on exactly that, and the tables above use `evidenceCodeUsage=exact` per code.

So the original 2017 objection is right about the bulk of the term: it is fed by
the KW-0204 (Cytolysis) keyword mapping that the term's own definition cites as
its source. **But the 21 experimental rows are not phenotypes, and they are not
noise.** They are the whole of the manual evidence on the term, GO-wide:

| Gene product | Evidence | Reference | Reading |
|---|---|---|---|
| NINJ1 (human) ×3, Ninj1 (mouse) ×4, NijA, NijB (fly) | IDA | PMID:33472215 and 5 others | self-lysis |
| **NINJ2 (human) ×3, `NOT\|involved_in`** | IDA | PMID:33472215, 38614101, 39667936 | self-lysis, negated |
| lytM (*S. aureus*) | IMP | PMID:8095258 | autolysin |
| pys2, PA3866 (*P. aeruginosa*) | IDA | PMID:8491711, 7721800 | pyocins, killing another cell |
| CAMP (human LL-37) | EXP | PMID:9452503 | antimicrobial peptide |
| HMSD (human) | IMP | PMID:17409267 | minor histocompatibility antigen |
| DDB_G0270070, DDB_G0272074 (*Dictyostelium*) | IMP | PMID:40320828, 33614529 | — |
| Q90633 (chicken) | IDA | PMID:2587932 | — |
| W0TVU0 | IMP | PMID:29495305 | — |

**The three NINJ2 rows are the strongest single argument against the phenotype
reading.** A curator has asserted that NINJ2 does *not* perform cytolysis, three
times, from three papers, by direct assay. A negated annotation only means
something if the term names a process a gene product can be responsible for; you
cannot usefully say a gene "does NOT" have a phenotype that is merely an observed
outcome. The thread's framing — "if cytolysis is just the observed outcome of
membrane rupture then it's a phenotype rather than a process, and it shouldn't be
in GO" — does not fit what the ninjurin curation is doing with the term.

HMSD is the one row in the experimental set that looks like the phenotype case
the thread worried about: a minor histocompatibility antigen whose connection to
cytolysis is plausibly the CTL killing assay that detected it rather than
anything HMSD does. It is not in this corpus and this note does not adjudicate it,
but it is where an editor looking for the phenotype reading should look first.

### 3. Tagging GO:0019835 do-not-annotate would strand NINJ1, and GO's own asymmetry is why

human/NINJ1 and DROME/NijA carry GO:0019835 on six rows, all ACCEPT. NINJ1 is the
executioner of plasma membrane rupture — the terminal, active step of lytic cell
death, experimentally separable from the gasdermin pores upstream of it: Ninj1-null
macrophages die and still form pores, but fail to rupture and persist as ballooned
corpses (PMID:33472215). This review accepts the rows with the reason that
GO:0019835 is "the closest term GO currently offers to plasma membrane rupture",
and the NINJ1 review already carries a `proposed_new_terms` request for
**plasma membrane rupture**, whose `proposed_parent` is GO:0019835 itself.

The gap is structural, and it is a direct consequence of the 2017 split:

- GO has **GO:0051673 disruption of plasma membrane integrity in another
  organism**, and GO:0140976 for the host's defence against it.
- GO has **no self-directed counterpart**. Searching OLS, QuickGO and `go.obo`
  for "plasma membrane rupture", "membrane rupture" and "membrane integrity"
  returns nothing for the self case; the only term in GO whose name contains
  "rupture" at all is GO:0001543 ovarian follicle rupture.

The 2017 work pushed every killing concept into "in another organism" terms while
leaving self-lysis with GO:0019835 alone, and the plan then proposed to retire
GO:0019835 from annotation. Carried out as written, that removes the only term
the ninjurins have and removes the proposed parent of the term they need. The
cheapest fix that is consistent with the rest of the 2017 work is to create the
self-lysis term first and let GO:0019835 become the grouping term over the
self and non-self branches — which is what the plan wanted it to be.

### 4. Phage lysis is the dominant real use, it already has a home, and the keyword mapping is what keeps sending it to the wrong one

Of the 39 GO:0031640 rows on 38 gene products in this corpus, **31 (79%) come
from GO_REF:0000043, the UniProt keyword-to-GO mapping.** Only 8 come from
anything else (1 IBA, 1 ISO, 1 IC, 4 IDA/IMP, 1 other IEA). Of the 29 rows this
corpus MODIFYs, marks TOO_GENERAL or REMOVEs, 28 are GO_REF:0000043 rows; the
single exception, BPT7/17.5, is GO_REF:0000120, which is also a UniProt automatic
assignment. No manually made GO:0031640 row in this corpus is repointed or
removed.

**Where the MODIFY rows go.** All 22 were checked against the ontology
(2026-12-24). **21 of 22 target the GO:0044659 subtree:**

| Target | Rows | Relation to GO:0044659 |
|---|---:|---|
| GO:0044659 viral release from host cell by cytolysis | 17 | the term itself |
| GO:0090680 viral release via disruption of host outer membrane (with GO:0044659) | 2 | `is_a` child |
| GO:0044660 viral release via pore formation in host cell membrane | 1 | `is_a` child |
| GO:0039640 viral release via suppression of host peptidoglycan biosynthetic process | 1 | `is_a` child |
| GO:0039639 suppression by virus of host cell lysis in response to superinfection | 1 | **not in the subtree** |

The single exception is right. BPT4/rI is the T4 antiholin that mediates lysis
inhibition on superinfection, so the correct term is the *suppression* of lysis,
which sits under GO:0016032 viral process and not under any lysis term. That one
row is also the clearest statement in the corpus of what should replace the
regulation-of-cytolysis terms for phage: a specific, mechanism-named term, not a
`regulates` term over GO:0019835.

**The 4 TOO_GENERAL rows** are the same picture without a replacement needed:
BPPGK/lysK, BPPH2/15, BPPHS/E and BPPRD/XV each carry a keyword-derived
GO:0031640 row *and* an accepted specific term in the GO:0044659 or GO:0001897
branch. The broad term is true and uninformative once the specific one is there.

**The 3 REMOVE rows are a mapping defect, not a curation error**, and two of
them are the same defect:

| Gene | Keyword behind the row | Why it is wrong |
|---|---|---|
| ARATH/LCR1 | KW-0295 Fungicide | Family-level inference on a defensin-like protein with no reported antimicrobial activity of its own |
| BPT4/5 | KW-0081 Bacteriolytic enzyme | Baseplate central spike lysozyme: local peptidoglycan hydrolysis so the tail tube can penetrate — lysis for genome **entry**, not host killing |
| BPT7/16 | KW-0081 Bacteriolytic enzyme | Ejected internal core transglycosylase: opens a passage through peptidoglycan at the **start** of infection |

The entry-versus-exit confusion is the generalisable finding, and the records
refute themselves. Both phage entries carry, beside KW-0081, the keywords
"Degradation of host peptidoglycans during virus entry", "Degradation of host
cell envelope components during virus entry", "Viral genome ejection through host
cell envelope" and "Viral penetration into host cytoplasm". For BPT7 gp16 there
is no viral-release keyword on the record at all, so nothing on it supports
GO:0031640; that defect is recorded as `CONFIRMED` with `requested_change:
DELETE_VALUE`. BPT4 gp5 does also carry "Viral release from host cell", which
cuts the other way and is not something this corpus can resolve, so it is
recorded as `PROBABLE` with `requested_change: CHECK`.

A condition of the shape "suppress KW-0081 → GO:0031640 where the entry carries
the virus-entry keywords and no viral-release keyword" is what this repository
records as a curated rule. Drafting it is the obvious next step and is listed on
the project page rather than done here.

This is the second failure mode found for the same keyword. The reviews of BPPGK
lysK and BPPRD P15 already record KW-0081 mis-mapping in the *other* direction,
to GO:0042742 *defense response to bacterium*, which inverts the interspecies
direction for a phage endolysin — the phage kills the bacterium, it does not
defend against one.

## The thread's own example classes

The 2017 objection rested on three kinds of annotation. Where each now stands:

| Example class | Status here |
|---|---|
| *E. coli* autolysis or same-species killing | **Not reviewed here.** Characterised below from GOA and UniProt. |
| An antimicrobial peptide | **Covered.** human/CAMP (LL-37), GO:0019835, EXP PMID:9452503, ACCEPT. |
| An immune effector (perforin) | **Covered, and the answer is a surprise.** See below. |

### The E. coli rows are colicin lysis proteins, and they are the bacterial twin of the phage case

GO:0019835 has 28 annotations in *E. coli* (taxon 562) today, on **28 distinct
accessions, one row each**. **All 28 are IEA**: 12 from GO_REF:0000120, 6 from
GO_REF:0000104 (both UniProt automatic) and 10 from GO_REF:0000002 (InterPro2GO).
Not one is experimental. Resolving every accession against UniProtKB:

| What the entry is | Accessions | Count |
|---|---|---:|
| Colicin / bacteriocin lysis protein | P02987, P05821, P06963, P09181, P10099, P13344, P13345, P15176, Q03709, Q46785, Q47127, Q51611, Q57131, Q79D20, Q7B490, Q9XB45, O52991, T2D2Z6, A0A068B5H9, A0A0B5E6E2, B9VMA2 | **21** |
| Lysozyme or other lytic enzyme | A0A0H2Z0I8 (yegX), A0A0H3EJ03, A7ZNS1, B7L9X3, B7MEF7, B7UFB9 | 6 |
| Uropathogenic specific protein (Usp) | Q9LCC7 | 1 |
| **Total** | | **28** |

**Three quarters of them are bacteriocin release proteins**, and UniProt names one
of them exactly that: P02987 is "Lysis protein (Bacteriocin release protein) (BRP)
(Protein H)". The named colicins run E1 through E9 plus N.

Colicin lysis proteins are plasmid-encoded outer-membrane lipoproteins that
permeabilise the **producing cell's own** envelope so the colicin can get out. That is self-lysis in the service of
releasing a toxin, and it is structurally the same thing as a phage holin lysing
its host to release virions. The thread's "autolysis or same-species killing"
reading is correct for these rows, and they sit in the one place the 2017 work
left for self-lysis.

GO has **no term for it**. GO:0044659 covers *viral* release by cytolysis and has
four mechanism-specific children; there is no bacterial counterpart. Searching
OLS, QuickGO and `go.obo` for "bacteriocin release", "colicin release" and
"bacteriocin secretion" returns only GO:0043213 bacteriocin transport and its
transporter terms, which describe moving the toxin, not lysing the producer. So
the migration target that worked for the 22 phage rows does not exist for the 28
*E. coli* rows. This is the single largest concrete gap the ticket needs filled,
and reviewing one colicin lysis protein is the cheapest way to pin it down.

### Perforin carries no term in either subtree

human/PRF1 is reviewed here, and the immune-effector axis turns out not to touch
these terms at all. PRF1 carries GO:0001909 *leukocyte mediated cytotoxicity*,
GO:0001913 *T cell mediated cytotoxicity*, GO:0042267 *natural killer cell
mediated cytotoxicity*, GO:0022829 *wide pore channel activity*, GO:0140911
*pore-forming activity* and GO:0044194 *cytolytic granule* — and **nothing** in
the GO:0019835 or GO:0031640 subtrees. The canonical cytolytic effector of the
immune system is annotated entirely through the cell-mediated-cytotoxicity branch.

That is why the thread never considered immune killing: it is a separate axis
that does not compete for these terms. The exception is the neutrophil-mediated
killing block (GO:0070943 to GO:0070947), which *is* under GO:0031640 and which
this corpus carries on ELANE, MPO, ARG1, DAO, F2 and Scnn1b — 17 rows on 6 gene
products that the thread does not discuss. If GO:0031640 is restructured, that block is the part of
the subtree that has nothing to do with lysis mechanisms.

## Per-term table, as reviewed here

Actions as of the 2026-12-24 re-read. The 2026-11-16 scoping snapshot gave 104
rows on 51 genes; the corpus has grown to 120 rows on 61 gene products, and
GO:0051715, recorded then as carried by no review, now has four rows.

| Term | Rows | Genes | ACCEPT | KEEP_AS_NON_CORE | MODIFY | MARK_AS_OVER_ANNOTATED | REMOVE | TOO_GENERAL | NEW | UNDECIDED |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GO:0031640 killing of cells of another organism | 39 | 38 | 4 | 2 | 22 | 1 | 3 | 4 | 3 |  |
| GO:0044659 viral release from host cell by cytolysis | 30 | 24 | 20 |  | 1 | 1 |  | 2 | 6 |  |
| GO:0001897 symbiont-mediated cytolysis of host cell | 7 | 3 | 6 | 1 |  |  |  |  |  |  |
| GO:0019835 cytolysis | 7 | 3 | 7 |  |  |  |  |  |  |  |
| GO:0070947 neutrophil-mediated killing of fungus | 5 | 3 | 3 | 1 |  |  |  |  |  | 1 |
| GO:0070944 neutrophil-mediated killing of bacterium | 5 | 3 | 3 | 1 |  |  | 1 |  |  |  |
| GO:0051715 cytolysis in another organism | 4 | 3 | 2 |  |  | 2 |  |  |  |  |
| GO:0070945 neutrophil-mediated killing of gram-negative bacterium | 4 | 3 |  | 4 |  |  |  |  |  |  |
| GO:0039640 viral release via suppression of host peptidoglycan biosynthesis | 3 | 2 | 3 |  |  |  |  |  |  |  |
| GO:0044179 hemolysis in another organism | 3 | 2 | 2 | 1 |  |  |  |  |  |  |
| GO:0070943 neutrophil-mediated killing of symbiont cell | 3 | 2 | 1 |  |  |  |  | 2 |  |  |
| GO:0019836 symbiont-mediated hemolysis of host erythrocyte | 2 | 2 |  |  |  | 1 |  |  | 1 |  |
| GO:0001907 symbiont-mediated killing of host cell | 2 | 1 | 2 |  |  |  |  |  |  |  |
| GO:0090680 viral release via disruption of host outer membrane | 2 | 2 | 2 |  |  |  |  |  |  |  |
| GO:0052151 symbiont-mediated activation of host apoptosis | 2 | 2 | 1 |  |  |  |  |  | 1 |  |
| GO:0044696 killing by virus of host cell by post-segregational killing | 1 | 1 | 1 |  |  |  |  |  |  |  |
| GO:0044660 viral release via pore formation in host cell membrane | 1 | 1 | 1 |  |  |  |  |  |  |  |

## Answering the thread's question

**Is cytolysis a phenotype, self-lysis, or the killing of another cell?** All
three readings have experimental annotations, and no gene product in this corpus
is ambiguous between them:

- **Self-lysis.** NINJ1, Ninj1, NijA, NijB (plasma membrane rupture); lytM
  (autolysin); the *E. coli* colicin lysis proteins. Needs a term GO does not
  have, whose only candidate parent is GO:0019835.
- **Killing another organism's cells.** The phage lysis block, which GO:0044659
  and its children already serve well; toxins and effectors (GNLY, CAMP, cwhA,
  GBP1, plcH, ECE1, Ebola GP); and the neutrophil-mediated killing block, which
  is a separate axis.
- **Phenotype or mis-mapping.** Not an inherent property of the term but of the
  keyword mappings that feed it: 4 REMOVE rows (3 on GO:0031640, 1 on GO:0070944)
  and 5 MARK_AS_OVER_ANNOTATED rows here, every one of them from an automated
  source, plus HMSD GO-wide.

**What gene review cannot settle**: whether GO:0051715 should still be obsoleted
now that it has children and 1,999 direct annotations; whether GO:0019835 becomes
a do-not-annotate grouping term; and what, if anything, replaces the regulation
terms. Those are editor decisions. What the evidence does say is where the costs
actually fall. Retiring GO:0042268 and GO:0045919 costs nothing: one ISO
projection and zero annotations. Retiring GO:0045918 costs one accepted core
function, the lambda S-107 antiholin, which has no fitting replacement term.
Retiring GO:0019835 from annotation is the expensive one: without a self-lysis
term created first it strands the ninjurins and the 21 colicin lysis proteins, and
removes the proposed parent of the term NINJ1 already needs.

## Provenance

| What | Source | Date checked |
|---|---|---|
| Term states, definitions, synonyms, searches | QuickGO `ontology/go/terms` and `search`, OLS4 | 2026-12-24 |
| Subtree membership and ancestry | `go.obo` release 2026-07-26 | 2026-12-24 |
| GO:0005677-style logical definitions | `go-edit.obo`, repository master | 2026-12-24 |
| GO-wide annotation counts and breakdowns | QuickGO `annotation/search` by `goId`, with `evidenceCode` and `assignedBy` filters | 2026-12-24 |
| *E. coli* protein identities | UniProtKB REST, all 28 accessions | 2026-12-24 and 2026-12-26 |
| Rows, actions, replacement targets | this corpus's review YAML and `GENE-goa.tsv` files | 2026-12-24 |
