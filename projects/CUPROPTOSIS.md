---
title: "Cuproptosis (Copper-Dependent Cell Death) Project"
maturity: MATURE
description: Copper-induced regulated cell death; all 17 selected human genes reviewed, with a pathway summary and an ontology-gap assessment of GO:0160119.
tags: [BIOLOGY_DOMAIN]
species: [human]
autolink_exclude: [CTR1]
genes: [FDX1, FDX2, LIAS, LIPT1, LIPT2, DLD, DLAT, PDHA1, PDHB, GCSH, SLC31A1, ATOX1, ATP7A, ATP7B, MTF1, GLS, CDKN2A]
manifest:
  slides:
    - href: CUPROPTOSIS/slides/CUPROPTOSIS-slides.html
      description: AI generated
  artifacts:
    - href: https://claude.ai/artifact/85LwTAVJUnCY6yJFKHcXnh
      title: Project brief
index_group: CROSS_CUTTING
---

# Cuproptosis (Copper-Dependent Cell Death) Project

**Bottom line:** cuproptosis is a form of regulated cell death, defined in 2022,
in which copper reduced by the ferredoxin FDX1 binds lipoylated TCA-cycle
enzymes such as DLAT and makes them aggregate. **All 17 selected human genes are
now reviewed** (793 annotation rows), together with a draft
[cuproptosis module](../modules/cuproptosis.html) grounded in the GO term
`GO:0160119` cuproptosis, a
[pathway summary](CUPROPTOSIS/CUPROPTOSIS-pathway.md) and an
[ontology-gap assessment](CUPROPTOSIS/CUPROPTOSIS-ontology-gaps.md). We chose the
pathway because it is young, so its GO annotations are likely incomplete, and it
pairs with the Ferroptosis project as a second metal-dependent death pathway.

The headline curation result is that **almost none of these genes performs
cuproptosis**: copper does the chemistry, the lipoylation machinery builds the
moiety it attacks, and the lipoylated enzymes are what is attacked, so the
CRISPR-screen resistance hits show necessity rather than participation. Exactly
one cuproptosis annotation came out of the cohort — a `NEW` IMP row on
`GO:7770152` negative regulation of cuproptosis for MTF1, which sets the
threshold through metallothionein-mediated copper buffering. `GO:0160119` and
both of its regulation children have **zero annotations anywhere in GOA** (checked
2026-12-30), so that row would be the branch's first.

## Overview

Cuproptosis is a recently defined form of regulated cell death driven by the
direct binding of copper to **lipoylated** proteins of the mitochondrial
tricarboxylic acid (TCA) cycle. It is mechanistically distinct from apoptosis,
necroptosis, ferroptosis, and pyroptosis. When intracellular Cu²⁺ is reduced to
Cu⁺ by the ferredoxin **FDX1**, copper binds lipoylated **DLAT** (the E2
component of the pyruvate dehydrogenase complex), triggering its disulfide-bond–
dependent oligomerization/aggregation, alongside destabilization of Fe–S cluster
proteins. The resulting proteotoxic stress kills the cell. Because cuproptosis
sensitivity tracks with reliance on mitochondrial respiration, it has rapidly
become a focus in cancer therapy and copper-overload disease.

The pathway was named and mechanistically defined by Tsvetkov et al. in 2022
(building on their 2019 identification of FDX1 as the target of the copper
ionophore elesclomol), so the literature — and the corresponding GO
annotations — are still young and incomplete. This makes it a good candidate for
focused review, and it parallels the existing **Ferroptosis** project as a
metal-dependent regulated-cell-death pathway.

## Model Species

**Primary: Homo sapiens (human)**
- UniProt species code: HUMAN
- The pathway was defined in human cell lines (genome-wide CRISPR screens)
- Direct disease relevance: Wilson disease / Menkes disease (copper handling),
  and cancer therapy (copper-ionophore strategies)

## Core Pathway Architecture

### 1. Copper Delivery and Homeostasis
Copper must enter the cell and reach mitochondria for cuproptosis to occur;
exporters and chaperones set the threshold:
- **SLC31A1** (CTR1) — high-affinity copper importer; raises cuproptosis sensitivity
- **ATP7A** — copper-exporting P-type ATPase (Menkes disease); lowers intracellular Cu
- **ATP7B** — copper-exporting P-type ATPase (Wilson disease); lowers intracellular Cu
- **ATOX1** — cytosolic copper chaperone delivering Cu to ATP7A/ATP7B

### 2. Copper Reduction — the Trigger
- **FDX1** — reduces Cu²⁺ → Cu⁺ and is the upstream master regulator of
  cuproptosis; also required for protein lipoylation. The single strongest hit
  in the defining CRISPR screens.

### 3. Protein Lipoylation Machinery
The lipoic acid post-translational modification on TCA-cycle E2 enzymes is the
"bait" that copper attacks; loss of this machinery confers resistance:
- **LIAS** — lipoyl synthase (inserts sulfur into the lipoyl moiety)
- **LIPT1** — lipoyl(amido)transferase 1
- **LIPT2** — lipoyl/octanoyl transferase 2
- **DLD** — dihydrolipoamide dehydrogenase (E3; shared component)

### 4. Lipoylated Targets — the Death Effectors
- **DLAT** — dihydrolipoamide S-acetyltransferase (PDH E2); copper-bound
  lipoylated DLAT oligomerizes/aggregates — a hallmark of cuproptosis
- **PDHA1** / **PDHB** — pyruvate dehydrogenase E1 α/β subunits
- **GCSH** — glycine cleavage system H protein (lipoylated)

### 5. Regulators and Specificity Controls
- **MTF1** — metal-regulatory transcription factor 1; induces metallothioneins
  and is **protective** (negative regulator)
- **GLS** — glutaminase; modulates sensitivity (negative regulator hit)
- **CDKN2A** — modulates sensitivity (negative regulator hit)
- **FDX2** — FDX1 paralog that does **not** substitute for FDX1 in cuproptosis;
  useful specificity control

## Genes for Review (Priority Order)

### Priority 1: Core Execution Machinery (~7 genes)
| Gene | UniProt | Function |
|------|---------|----------|
| FDX1 | P10109 | Cu²⁺→Cu⁺ reduction; master regulator; promotes lipoylation |
| LIAS | O43766 | Lipoyl synthase |
| LIPT1 | Q9Y234 | Lipoyltransferase 1 |
| DLD | P09622 | Dihydrolipoamide dehydrogenase (E3) |
| DLAT | P10515 | Lipoylated PDH E2; copper-induced aggregation effector |
| PDHA1 | P08559 | Pyruvate dehydrogenase E1 alpha |
| PDHB | P11177 | Pyruvate dehydrogenase E1 beta |

### Priority 2: Copper Handling and Regulation (~6 genes)
| Gene | UniProt | Function |
|------|---------|----------|
| SLC31A1 | O15431 | Copper importer (CTR1) |
| ATP7A | Q04656 | Copper exporter (Menkes) |
| ATP7B | P35670 | Copper exporter (Wilson) |
| ATOX1 | O00244 | Cytosolic copper chaperone |
| MTF1 | Q14872 | Metal-responsive TF; protective regulator |
| GLS | O94925 | Glutaminase; sensitivity modulator |

### Priority 3: Supporting / Specificity Genes (~4 genes)
| Gene | UniProt | Function |
|------|---------|----------|
| LIPT2 | A6NK58 | Lipoyl/octanoyl transferase 2 |
| GCSH | P23434 | Lipoylated glycine cleavage H protein |
| CDKN2A | P42771 | Sensitivity modulator |
| FDX2 | Q6P4F2 | FDX1 paralog; non-redundant specificity control |

## Key Recent Discoveries

1. **FDX1 as the target of the copper ionophore elesclomol** (Tsvetkov et al.,
   *Nat Chem Biol* 2019, PMID:31133756) — established the FDX1–copper axis in
   regulated cell death.
2. **Definition of cuproptosis** (Tsvetkov et al., *Science* 2022,
   PMID:35298263; erratum PMID:36356160) — genome-wide CRISPR screens identified
   FDX1 and the lipoylation pathway; showed copper binds lipoylated DLAT causing
   aggregation and Fe–S cluster protein loss.
3. **Mechanistic/therapeutic syntheses** (Cobine & Brady, *Mol Cell* 2022,
   PMID:35594843; Tang, Chen & Kroemer, *Cell Res* 2022, PMID:35354936, which is
   the second xref on the `GO:0160119` definition) — placed cuproptosis among
   regulated-cell-death pathways and outlined cancer-therapy implications.

## Disease and Therapeutic Relevance

- **Copper-handling disorders**: Wilson disease (ATP7B loss → copper overload)
  and Menkes disease (ATP7A loss → copper deficiency) frame the homeostatic
  thresholds for cuproptosis.
- **Cancer therapy**: copper ionophores (elesclomol, disulfiram–Cu) selectively
  kill cells dependent on mitochondrial respiration / high lipoylation; copper
  chelators (e.g. tetrathiomolybdate) block cuproptosis.
- **Biomarker biology**: FDX1 and lipoylation status are emerging predictors of
  cuproptosis susceptibility across tumor types.

## Curation Focus / Open Questions

Resolved by the [ontology-gap assessment](CUPROPTOSIS/CUPROPTOSIS-ontology-gaps.md):

- *Is there (or should there be) a GO term for cuproptosis?* — Yes: `GO:0160119`
  cuproptosis plus `GO:7770152`/`GO:7770153` for negative and positive regulation.
  The gap is in annotation, not in the ontology: all three have zero annotations
  in GOA. (`GO:7770152`/`GO:7770153` are new — their definition xref is a
  September 2026 paper — and are served by QuickGO only, not by OLS4,
  `api.geneontology.org` or `cache/go/terms.csv`, so authored ids in this branch
  must be checked against QuickGO's ontology service by hand. The
  [ontology-gap assessment](CUPROPTOSIS/CUPROPTOSIS-ontology-gaps.md) carries the
  transcribed receipt.)
- *Are FDX1's roles captured by appropriate terms?* — Partly. The P450 shuttle and
  the lipoylation role are both curated as `GO:0009055` electron transfer activity
  in context. The Cu(II)→Cu(I) activity has **no usable MF**: `GO:0008823` cupric
  reductase (NADH) activity names an NAD(P)-dependent reaction, so it is the wrong
  reaction rather than a broader one. This is the project's one genuine ontology
  request.
- *DLAT's canonical MF vs. its effector behaviour* — kept separate. DLAT retains
  `GO:0004742`; the copper-induced oligomerization is the execution step of
  `GO:0160119` at the process level, and no MF for it is wanted (the protein is
  the substrate of the chemistry, not its catalyst).
- *Over-annotation watch* — nothing to report: no lipoylation or TCA gene in the
  cohort carries a generic cell-death process term on indirect support, and the
  empty GOA branch means it has not happened upstream either. Worth re-checking as
  the branch fills.

Still open:

- Whether the ACSL4 precedent in the ferroptosis branch (a substrate-building
  enzyme annotated to *positive regulation of ferroptosis*) licenses `GO:7770153`
  on FDX1 and/or the lipoylation enzymes. Needs a maintainer decision; screen
  resistance alone does not establish a regulatory relationship.
- FDX1 has a curated core function `directly_involved_in` `GO:0009249` protein
  lipoylation, but no GOA row and no `NEW` row proposing one.

## Key References

- Tsvetkov P et al. (2019) *Nat Chem Biol* — FDX1/elesclomol (PMID:31133756)
- Tsvetkov P et al. (2022) *Science* — Cuproptosis definition (PMID:35298263; erratum PMID:36356160)
- Cobine PA, Brady DC (2022) *Mol Cell* — Mechanisms review (PMID:35594843)
- Tang D, Chen X, Kroemer G (2022) *Cell Res* — Mechanism synthesis; second xref on the `GO:0160119` definition (PMID:35354936)

## Project Status

- [x] Gene folder setup (`just fetch-gene human <GENE>`) — all 17 genes
- [x] Priority 1 genes reviewed (7/7: FDX1, LIAS, LIPT1, DLD, DLAT, PDHA1, PDHB)
- [x] Priority 2 genes reviewed (6/6: SLC31A1, ATP7A, ATP7B, ATOX1, MTF1, GLS)
- [x] Priority 3 genes reviewed (4/4: LIPT2, GCSH, CDKN2A, FDX2) — CDKN2A's
  review is complete (no pending rows) but still carries `status: DRAFT`; see the
  open item below
- [x] [Pathway summary](CUPROPTOSIS/CUPROPTOSIS-pathway.md) +
  [ontology-gap assessment](CUPROPTOSIS/CUPROPTOSIS-ontology-gaps.md)
- [ ] File the `GO:0008823`-adjacent cupric-reductase term request, plus the LIPT1
  and GCSH lipoylation-branch requests already drafted in those reviews
- [ ] Maintainer decision on `GO:7770153` for FDX1 / the lipoylation enzymes
- [ ] Add the missing FDX1 `GO:0009249` protein lipoylation row
- [ ] Promote the CDKN2A review out of `DRAFT` (all 79 rows reviewed; the status
  field is the only thing outstanding)
- [ ] Promote `modules/cuproptosis.yaml` out of `DRAFT`

### Reviewed annotation rows by gene

| Gene | UniProt | Rows | Review status |
|------|---------|------|---------------|
| FDX1 | P10109 | 25 | COMPLETE |
| LIAS | O43766 | 21 | COMPLETE |
| LIPT1 | Q9Y234 | 25 | COMPLETE |
| LIPT2 | A6NK58 | 14 | COMPLETE |
| DLD | P09622 | 89 | COMPLETE |
| DLAT | P10515 | 45 | COMPLETE |
| PDHA1 | P08559 | 40 | COMPLETE |
| PDHB | P11177 | 33 | COMPLETE |
| GCSH | P23434 | 29 | COMPLETE |
| SLC31A1 | O15431 | 77 | COMPLETE |
| ATOX1 | O00244 | 36 | COMPLETE |
| ATP7A | Q04656 | 116 | COMPLETE |
| ATP7B | P35670 | 62 | COMPLETE |
| MTF1 | Q14872 | 34 | COMPLETE |
| GLS | O94925 | 36 | COMPLETE |
| CDKN2A | P42771 | 79 | DRAFT |
| FDX2 | Q6P4F2 | 32 | COMPLETE |

No pending rows remain in any of the 17 reviews. Totals across the 793 rows: 436
ACCEPT, 120 KEEP_AS_NON_CORE, 101 REMOVE, 81 MODIFY, 23 MARK_AS_OVER_ANNOTATED,
19 TOO_GENERAL, 7 NEW, 6 UNDECIDED.
