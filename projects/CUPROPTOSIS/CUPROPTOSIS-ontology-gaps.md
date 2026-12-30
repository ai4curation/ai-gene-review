---
title: "Ontology-Gap Assessment: Cuproptosis and GO:0160119"
species: [human]
autolink_exclude: [gcvH]
---

# Ontology-Gap Assessment: Cuproptosis and `GO:0160119`

Companion to the [Cuproptosis project page](../CUPROPTOSIS.md) and the
[pathway summary](CUPROPTOSIS-pathway.md), written after all 17 selected human
genes were reviewed. It answers the two questions the project page left open:
whether GO represents cuproptosis adequately, and how to keep the canonical
TCA/lipoylation functions of these genes separate from the copper-induced death
process.

**All ontology and annotation counts below were checked live against QuickGO and
OLS on 2026-12-30**; the ids and labels are quoted from those services rather
than from memory. Counts in a young branch move, so re-check before acting.

## 1. The terms exist — the branch is simply unused

| Term | Label | Status |
|------|-------|--------|
| `GO:0160119` | cuproptosis | live; `is_a` `GO:0012501` programmed cell death; added 2023-11-01 |
| `GO:7770152` | negative regulation of cuproptosis | live |
| `GO:7770153` | positive regulation of cuproptosis | live |

`GO:0160119` is defined as "A programmed cell death process that is induced by
intracellular copper accumulation", with definition xrefs PMID:35298263 (the
defining *Science* paper) and PMID:35354936 (Tang, Chen & Kroemer, *Cell Res*
2022). The two regulation children carry the standard regulation definitions.

So the original project-page question — "is there (or should there be) a GO
biological-process term for cuproptosis, analogous to `GO:0097707` ferroptosis?"
— is answered: **yes, since November 2023, with both regulation children.** What
is missing is not the term but the annotations:

| Term (descendants included) | Annotations in GOA, all species |
|---|---|
| `GO:0160119` cuproptosis | **0** |
| `GO:7770152` negative regulation of cuproptosis | **0** |
| `GO:7770153` positive regulation of cuproptosis | **0** |
| `GO:0097707` ferroptosis (comparator) | 2857 |

This matters for how the cohort's reviews read. Under the project's comparator
rule, a term that no comparator gene carries usually signals a convention rather
than a gap. Here the comparator check is informative in the other direction: the
whole cuproptosis branch has zero annotations anywhere, so the absence of a
cuproptosis term from 16 of the 17 reviews says nothing about curation
convention. The branch is new and unused, and the `NEW` `GO:7770152` row on MTF1
would be its first annotation in GOA.

### Tooling note

`GO:0160119` resolves in OLS, but `GO:7770152` and `GO:7770153` return 404 there,
and none of the three appears in this repository's `cache/go/terms.csv`. Authored
ids in this branch therefore cannot be confirmed by the offline checks — the
`obsolete_authored_term` signal is mute on them — so they must be verified
against QuickGO by hand, which is what the MTF1 review recorded and what was
repeated here.

## 2. Who may carry a cuproptosis term: the participation test

The defining experiments are genome-wide CRISPR screens for resistance to
copper-ionophore killing. A resistance hit shows the gene product is
**necessary** for the death to occur. Necessity is what being a substrate looks
like, and the project's `NEW`-annotation rule is explicit that necessity evidence
does not establish participation. Asking which entity performs the step gives a
clean three-way split for this cohort:

- **Copper performs the chemistry.** Cu(I) binds the lipoyl moiety; the
  oligomerization and the Fe-S cluster loss follow from that binding
  [PMID:35298263]. No gene product catalyses the death step, so no gene product
  in the cohort is a candidate for `GO:0160119` itself on execution grounds.
- **The lipoylation machinery and the lipoylated enzymes are upstream of the
  substrate.** LIAS, LIPT1, LIPT2 and the E2/H proteins build and carry the
  moiety copper attacks; DLAT is the thing attacked. Removing any of them removes
  the target, which is why they score in a resistance screen.
- **Threshold-setting regulators act on the process.** MTF1 controls
  metallothionein expression, so losing it raises the labile copper pool and
  permits death — a regulatory relationship directed at the process, not a step
  within it.

### The ferroptosis branch shows the convention

Because the cuproptosis branch is empty, the sibling branch is the only available
precedent, and it is unambiguous (human annotations, exact term, QuickGO
2026-12-30):

| Term | Human annotations | Which genes |
|---|---|---|
| `GO:0097707` ferroptosis | 4 | GPX4, NINJ1, PRNP |
| `GO:0110076` negative regulation of ferroptosis | 35 | GPX4, SLC7A11, AIFM2, NFE2L2, HMOX1, FTH1, NQO1, GSTP1, ... |
| `GO:0160020` positive regulation of ferroptosis | 15 | ACSL4, TMEM164, DHCR7, PCK2, LAMP2, HSPA8, ... |
| `GO:0110075` regulation of ferroptosis | 1 | SLC39A7 |

Two readings follow directly:

1. **Threshold setters go on the regulation children, not the death term.** The
   negative-regulation set is dominated by the antioxidant and cystine-import
   genes that set the lipid-peroxide threshold. That is structurally the same
   role MTF1 plays for copper, which supports the MTF1 → `GO:7770152` proposal.
2. **Substrate-building enzymes go on *positive* regulation.** ACSL4, which
   esterifies the polyunsaturated fatty acids that are subsequently peroxidized —
   the ferroptosis analogue of the lipoylation machinery — carries `GO:0160020`
   positive regulation of ferroptosis on three IDA rows (PMID:27842070,
   PMID:35027735, PMID:38720107, all assigned by UniProt), and does **not** carry
   `GO:0097707`.

The ACSL4 precedent is the one open decision this cohort leaves. It would permit
`GO:7770153` positive regulation of cuproptosis on FDX1 and on the lipoylation
enzymes. Nothing here proposes those rows: a precedent shows that a convention
exists, never that a particular gene does the work, and a screen-resistance
phenotype on its own does not distinguish "regulates the process" from "is
required because it makes the substrate". Resolving it needs evidence that the
gene's level or activity *sets the rate* of copper-induced death — which for FDX1
is plausible (it is both the Cu(II) reductase and a lipoylation factor, so
over-expression should be rate-affecting) and for LIPT2 is not currently in hand.
Flagged for a maintainer decision rather than curated either way.

## 3. Molecular-function gaps found by the reviews

### 3.1 Ferredoxin-dependent cupric reduction — a genuine gap

FDX1's copper-reducing activity has no usable GO molecular function. The only
copper-specific child of `GO:0016722` oxidoreductase activity, acting on metal
ions is `GO:0008823` cupric reductase (NADH) activity, defined as catalysis of
"2 Cu2+ + NADH = 2 Cu+ + H+ + NAD+", which sits under `GO:0016723` oxidoreductase
activity, acting on metal ions, NAD or NADP as acceptor. FDX1 is a matrix
[2Fe-2S] ferredoxin reduced by ferredoxin reductase; it is not an
NAD(P)-dependent reductase, so that term is the wrong reaction, not a broader
one. `GO:0008823` has 5 human annotations, all on the STEAP metalloreductases and
all propagated (IBA via GO_REF:0000033, ISO via GO_REF:0000107).

Consequence in the curated record: the FDX1 review asserts the Cu(II)→Cu(I)
activity in its `description` but gives it no core function and no annotation,
while both of its curated core functions use `GO:0009055` electron transfer
activity. That is the honest call with the current ontology, and it is the one
place this project should file a term request — a donor-agnostic *cupric
reductase activity* parent under `GO:0016722`, or a ferredoxin-dependent sibling
of `GO:0008823`.

### 3.2 Copper-induced lipoyl-protein aggregation — not a gap

There is no MF for "copper-induced protein aggregation", and the cuproptosis
module records the absence. It should stay absent. The aggregation happens *to*
DLAT; the protein does not catalyse its own oligomerization, and the only
autoprocessing-style exception in GO (`GO:0016540`) does not apply. The event is
adequately represented as the execution step of `GO:0160119` at the process
level, which is how the module models it. DLAT keeps `GO:0004742`
dihydrolipoyllysine-residue acetyltransferase activity as its molecular function.

### 3.3 Lipoylation-branch requests already raised by the reviews

Two `proposed_new_terms` entries from this cohort are live requests, both in the
lipoylation branch rather than the death branch:

- **LIPT1** — *lipoyl-GcvH:protein N-lipoyltransferase activity*. The existing
  `GO:0017118` lipoyltransferase activity rows (IBA, IEA, ISS) were marked
  `MARK_AS_OVER_ANNOTATED`: the human enzyme transfers the lipoyl group from
  GCSH to the E2 subunits rather than ligating free lipoate.
- **GCSH** — *lipoyl-dependent carrier activity*, proposed under `GO:0140104`
  molecular carrier activity, which the review added as an IC row
  [PMID:36190515].

These are the cohort's substantive ontology output. Both describe the machinery
that *builds* the copper target and would be needed regardless of cuproptosis.

## 4. Keeping canonical function separate from the death process

The rule the reviews applied, stated for reuse:

- A gene's **molecular function and primary process stay canonical.** DLAT is an
  acetyltransferase, LIAS a lipoate synthase, SLC31A1 a copper importer, GLS a
  glutaminase, CDKN2A a CDK inhibitor. Cuproptosis sensitivity does not displace
  any of them, and none of the 17 reviews weakened a canonical term on the
  strength of a screen hit.
- **Copper handling is upstream physiology, not death.** SLC31A1, ATOX1, ATP7A
  and ATP7B were annotated for transport and homeostasis only. Their influence on
  cuproptosis is a threshold effect mediated by metabolite concentration, which
  GO does not represent as process participation.
- **A modifier hit is not a regulatory activity.** GLS and CDKN2A are screen
  modifiers with no mechanism directed at the death process, so no cuproptosis
  term was proposed for either.
- **A paralog that does not substitute is a specificity control, not a
  participant.** FDX2 was reviewed precisely to keep the FDX1 trigger claim
  specific; its review removes the P450 electron transport chain row that FDX1
  legitimately carries.
- **Watch the direction of over-annotation.** The risk in a young, fashionable
  pathway is a generic cell-death process term appearing on every lipoylation and
  TCA gene from indirect support. The empty branch means that has not happened
  yet in GOA; it is worth re-checking as the branch fills.

## 5. Open items

| # | Item | Kind | Who decides |
|---|------|------|-------------|
| 1 | Request a donor-agnostic *cupric reductase activity* parent, or a ferredoxin-dependent sibling of `GO:0008823`, so FDX1's copper-reducing activity can be annotated | ontology request | GO |
| 2 | Submit the LIPT1 and GCSH lipoylation-branch term requests already drafted in the reviews | ontology request | GO |
| 3 | Decide whether the ACSL4 precedent licenses `GO:7770153` positive regulation of cuproptosis on FDX1 and/or the lipoylation enzymes | curation policy | maintainer |
| 4 | FDX1 has a curated core function `directly_involved_in` `GO:0009249` protein lipoylation but no GOA row and no `NEW` row proposing one | curation gap | this project |
| 5 | Whether MTF1-dependent buffering sets the cuproptosis threshold in normal (non-tumour) human cells — all three supporting studies use tumour cells or xenografts | knowledge gap, recorded in the MTF1 review | wet lab |

Items 1–3 are feedback to resources or policy questions; item 4 is ordinary
curation work, tracked on the project page plan rather than as a knowledge gap.
