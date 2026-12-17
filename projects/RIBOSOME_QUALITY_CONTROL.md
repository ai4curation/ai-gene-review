---
title: "Ribosome Quality Control (RQC) Project"
maturity: IN_PROGRESS
last_reviewed: 2026-10-30
tags: [BIOLOGY_DOMAIN, FLAGSHIP]
species: [human]
genes: [ZNF598, EDF1, GIGYF2, PELO, HBS1L, ABCE1, NEMF, LTN1, TCF25, ANKZF1, ASCC3, ASCC2, VCP]
manifest:
  slides:
    - href: RIBOSOME_QUALITY_CONTROL/slides/RIBOSOME_QUALITY_CONTROL-slides.html
      description: AI generated
index_group: MAMMAL
---

# Ribosome Quality Control (RQC) Project

**Bottom line:** ribosome quality control detects stalled and colliding
ribosomes, splits them, and destroys the incomplete nascent chain: ZNF598 and
EDF1 sense collisions, PELO-HBS1L and ABCE1 split the ribosome, and the NEMF-LTN1
RQC complex ubiquitinates the chain left on the 60S subunit. All 13 candidate
genes on this page now have complete gene reviews, made during the Proteostasis
batches, whose co-translational QC selection covers RQC, rather than under this
project; the stale "Stub" line has been cleared. Across the
12 RQC genes (VCP excluded) the reviews assess 430 GOA rows: 276 ACCEPT, 95
KEEP_AS_NON_CORE, 20 REMOVE, 18 MARK_AS_OVER_ANNOTATED, 17 MODIFY and 4 NEW.
The 97 rows that use RQC-specific terms, such as `rescue of stalled cytosolic
ribosome` (GO:0072344) and `RQC complex` (GO:1990112), were all accepted or
added; the corrections fall on generic `protein binding` rows and on off-pathway
terms such as DNA replication for ASCC2/ASCC3. The pathway is now modelled in
[`modules/ribosome_quality_control.yaml`](../modules/ribosome_quality_control.yaml),
a concrete human module in six ordered parts, and the six production GO-CAMs in
`gocams/` that cover parts of the pathway have been cross-checked against the
reviews — they agree on nine molecular functions and diverge on three, all
recorded in the module notes. A second human module,
[`modules/ribosome_quality_control_and_stalled_ribosome_rescue.yaml`](../modules/ribosome_quality_control_and_stalled_ribosome_rescue.yaml),
was curated in parallel under
[RGD Pathway Ontology](RGD_PATHWAY_ONTOLOGY.md) and covers the same pathway; the
relationship between the two and the merge that should follow are set out below.

## Overview

Ribosome quality control is a cytosolic surveillance pathway that detects stalled
and collided ribosomes during translation, represses defective messages,
disassembles stalled ribosomes, and targets incomplete nascent chains for
ubiquitin-dependent degradation. The gene-level reviews are now complete for the
human core on this page; the remaining work is to turn those reviewed functions
into a compact RQC module and reconcile them with existing GO-CAM pathway models.

## Model Species

**Primary: Homo sapiens (human)**
- Best characterized in human and mammalian systems
- Links to neurodegenerative disease (ALS, etc.)

## Core Pathway Architecture

### 1. Collision Sensors
Detect ribosome collisions:
- **ZNF598** - Ubiquitinates collided ribosomes (RPS10, RPS20)
- **EDF1** - Collision sensor, recruits GIGYF2
- **GIGYF2** - Recruits 4EHP to repress translation

### 2. Ribosome Splitting
Disassemble stalled ribosomes:
- **PELO** - Dom34 homolog, promotes subunit splitting
- **HBS1L** - GTPase, works with PELO
- **ABCE1** - ATPase that physically separates subunits

### 3. RQC Complex
Handles 60S-nascent chain complexes:
- **NEMF** - Recruits LTN1, stabilizes nascent chain
- **LTN1** - E3 ubiquitin ligase (Listerin)
- **TCF25** - RQC complex component
- **ANKZF1** - Vms1 homolog, releases stalled peptides

### 4. mRNA Decay
Targets problematic mRNAs:
- **No-go decay pathway genes**

### 5. Downstream Quality Control
- **VCP/p97** - Extracts ubiquitinated substrates
- **Proteasome** - Degrades aberrant proteins

## Candidate Genes

| Gene | UniProt | Function |
|------|---------|----------|
| ZNF598 | Q86UK7 | Collision sensor, E3 ligase |
| EDF1 | O60869 | Collision sensor |
| GIGYF2 | Q6Y7W6 | Translation repressor |
| PELO | Q9BRX2 | Ribosome rescue |
| HBS1L | Q9Y450 | GTPase for splitting |
| ABCE1 | P61221 | Ribosome splitting ATPase |
| NEMF | O60524 | RQC complex |
| LTN1 | O94822 | E3 ubiquitin ligase |
| TCF25 | Q9BQ70 | RQC complex |
| ANKZF1 | Q9H8Y5 | Peptide release |
| ASCC3 | Q8N3C0 | Helicase, collision resolution |
| ASCC2 | Q9H1I8 | ASCC complex |
| VCP | P55072 | AAA+ ATPase |

## Key Mechanistic Themes

- EDF1 as collision sensor (2020)
- ASCC complex structure and function
- Structural basis of ribosome splitting
- Links to neurodegeneration

## Disease Relevance

- ALS/neurodegeneration (C9orf72 repeat expansions cause ribosome stalling)
- NEMF mutations cause neurological disease
- Proteostasis disorders

## Module

[`modules/ribosome_quality_control.yaml`](../modules/ribosome_quality_control.yaml)
(`CONCRETE`, human) models the pathway in six ordered parts: ZNF598/EDF1
collision sensing; the optional GIGYF2-4EHP shutdown of initiation on the
defective message; subunit dissociation, as a `ONE_OR_MORE` variant set over the
ubiquitin-dependent RQT/ASCC route and the A-site-vacancy PELO-HBS1L-ABCE1 route;
NEMF-LTN1-TCF25 nascent-chain ubiquitination with NEMF CAT tailing; ANKZF1
cleavage of the 60S-bound P-site tRNA; and VCP/p97 extraction of the chain. Every
molecular function is the participant's own reviewed core function, so the module
QC function-consistency check reports `CORE_SUPPORTED` throughout. Two reviewed
genes beyond the 13 candidates below are included: EIF4E2, because the GIGYF2 arm
is not a complete repression step without the cap-binding protein it recruits,
and TRIP4, the third subunit of the RQT complex, which carries a role rather than
a function because its review asserts complex membership and ribosome rescue
without a molecular function of its own. ASCC1, the fourth RQT component, is
named but unmodelled: it is reviewed, but both of its core functions are nuclear.
Curation decisions, the GO-CAM cross-check table and the open items are in
[`modules/ribosome_quality_control-notes.md`](../modules/ribosome_quality_control-notes.md).

### Two overlapping modules, and which one is canonical

[`modules/ribosome_quality_control_and_stalled_ribosome_rescue.yaml`](../modules/ribosome_quality_control_and_stalled_ribosome_rescue.yaml)
models the same pathway. It was added on 2026-11-21 under
[RGD Pathway Ontology](RGD_PATHWAY_ONTOLOGY.md), from the stalled-ribosome part
of the RGD translation pathway diagram `PW:0000101`, and merged while the module
above was still in review; it is also `DRAFT`, `CONCRETE` and human, and shares
thirteen participants (ZNF598, ASCC2, ASCC3, TRIP4, PELO, HBS1L, NEMF, LTN1,
TCF25, ANKZF1, VCP, GIGYF2, EIF4E2) and the `GO:0180022`, `GO:1990533` and
`GO:1990112` complex descriptors with it. That is duplication rather than two
complementary views, so:

- **`modules/ribosome_quality_control.yaml` is canonical for human RQC.** Its
  boundary is set by the RQC biology rather than by an RGD pathway split, it is
  the module this project documents, it carries the GO-CAM cross-check and the
  knowledge gaps, it models the collision sensor EDF1 — absent from the other
  module entirely — and it gives ABCE1 a first-class annoton so both
  dissociation routes sit at the same granularity. Extend and cite this one.
- **The RGD-seeded module is retained as the RGD pathway-coverage view**, which
  is what carries `PW:0001671` and `PW:0000549` for that project. It is better in
  two respects that the merge should take from it: it models the VCP cofactors
  UFD1 (`Q92890`) and NPLOC4 (`Q8TAT6`), and it reaches ABCE1 by `module_ref` to
  `translation_elongation_and_termination#abce1_recycling` instead of duplicating
  an annoton, which fits the fact that ABCE1 is not RQC-specific.

The intended end state is to fold those two into the canonical module and reduce
the RGD-seeded one to a `module_ref`. That is a maintainer call across two
projects' slices and is tracked as an open item below rather than done here.

## Project Status

- [x] Review all 13 candidate genes listed here
- [x] Build an RQC module spanning ZNF598/EDF1 collision sensing,
  PELO-HBS1L-ABCE1 splitting and NEMF-LTN1 nascent-chain handling
  ([#3952](https://github.com/ai4curation/ai-gene-review/issues/3952))
- [x] Cross-check the six production GO-CAMs that already model parts of the
  pathway against the curated gene reviews
  ([#3952](https://github.com/ai4curation/ai-gene-review/issues/3952))
- [ ] Generate a module-level deep research report
  (`just module-deep-research-perplexity ribosome-quality-control`)
- [ ] Review PTRH1 so part 5 can carry the non-ubiquitinated peptidyl-tRNA
  release route beside ANKZF1 ([PMID:30244831](https://pubmed.ncbi.nlm.nih.gov/30244831/))
- [ ] Report the three GO-CAM divergences upstream (ABCE1 `GO:0017111` vs
  `GO:0016887`, in four models including `gomodel:65f3ae5c00000257`; ANKZF1
  `GO:0004521` vs `GO:0004549`; and the EDF1/TCF25/VCP coverage gaps)
- [ ] Merge the two overlapping human RQC modules (see above): fold UFD1/NPLOC4
  and the ABCE1 `module_ref` pattern from
  `modules/ribosome_quality_control_and_stalled_ribosome_rescue.yaml` into the
  canonical `modules/ribosome_quality_control.yaml`, then reduce the RGD-seeded
  module to a `module_ref`. Needs a maintainer decision because it spans this
  project's slice and [RGD Pathway Ontology](RGD_PATHWAY_ONTOLOGY.md)'s.
