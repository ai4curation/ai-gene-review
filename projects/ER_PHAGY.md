---
title: "ER-phagy (Selective ER Autophagy) Project"
maturity: IN_PROGRESS
last_reviewed: 2026-12-09
tags: [BIOLOGY_DOMAIN, FLAGSHIP]
species: [human]
genes: [RETREG1, RTN3, SEC62, CCPG1, TEX264, ATL3, CALCOCO1, RETREG2, UBAC2, CDK5RAP3, MAP1LC3B, GABARAP, ULK1, ATG9A, ERN1, EIF2AK3]   # reviewed genes only; full candidate list is in the table below
manifest:
  slides:
    - href: ER_PHAGY/slides/ER_PHAGY-slides.html
      description: AI generated
  artifacts:
    - href: https://claude.ai/artifact/JUWPntJaSWNzA2RferrHAX
      title: Project brief
index_group: MAMMAL
---

# ER-phagy (Selective ER Autophagy) Project

**Bottom line:** the seed arm is delivered. ER-phagy is the selective autophagy
of endoplasmic reticulum, carried out by ER-membrane receptors and soluble or
cytosolic cargo adaptors that bind ATG8-family proteins such as LC3B and
GABARAP. All 16 genes in the candidate table below now have local review
folders: ten are COMPLETE (RETREG1, RTN3, SEC62, ATL3, CALCOCO1, RETREG2,
UBAC2, CDK5RAP3, ERN1 and EIF2AK3), four are DRAFT (CCPG1, TEX264, MAP1LC3B and
GABARAP), and ULK1 and ATG9A still carry their INITIALIZED CONDENSATES
phagophore reviews. The four defining membrane receptors that had no review when
this page was scoped have since been curated for this project: RETREG1/FAM134B,
TEX264, RTN3 and CCPG1. SEC62 keeps its IMP `reticulophagy` (GO:0061709)
annotation as non-core; CALCOCO1, RETREG2 and UBAC2 capture reticulophagy as a
core receptor/adaptor process; CDK5RAP3 captures UFM1-dependent positive
regulation of reticulophagy; and the ATL3 review declined to add reticulophagy
without better evidence. `modules/er_phagy.yaml` is now in place as a DRAFT
CONCRETE module built around the LC3/GABARAP-binding receptor set, and it reuses
the cached UFMylation/CYB5R3 GO-CAM rather than re-modelling it. What remains is
follow-up rather than seed work: promoting the four DRAFT reviews, deciding
whether ULK1 and ATG9A need ER-phagy-aware reviews, and promoting the module out
of DRAFT.

## Overview

ER-phagy is the selective autophagy of endoplasmic reticulum, mediated by receptor and adaptor proteins that link ER membranes to the autophagy machinery. Many receptors were characterized from the mid-2010s into the 2020s, making this a relatively new field with recent discoveries.

The cached GO-CAM model `65f3ae5c00000585` captures one curated human subpath,
in which UFMylation of CYB5R3 promotes reticulophagy and CYB5R3 degradation.
`modules/er_phagy.yaml` takes both of the options this page originally left
open: it is built around the LC3/GABARAP-binding receptor set, and it attaches
that cached model to its UFMylation part through `gocam_associations` instead of
re-modelling the branch.

## Model Species

**Primary: Homo sapiens (human)**
- Most receptors characterized in human cells
- Disease relevance (neurodegeneration, viral infection)

## Core Pathway Architecture

### ER-phagy Receptors and Adaptors
Proteins that bridge ER to autophagosomes via LC3/GABARAP-binding motifs:
- **RETREG1** (FAM134B) - Reticulon-like, sheet ER-phagy
- **RTN3** - Reticulon 3, tubular ER
- **SEC62** - Translocon-associated, recovER-phagy
- **CCPG1** - Cell cycle progression gene 1
- **TEX264** - Three-way junction ER-phagy
- **ATL3** - Atlastin-3, tubular ER
- **CALCOCO1** - Soluble selective-autophagy adaptor for reticulophagy and Golgiphagy
- **RETREG2** - RETREG/FAM134-family ER-phagy receptor
- **UBAC2** - ER-membrane GABARAP-binding ER-phagy receptor
- **CDK5RAP3** - C53, UFM1/ATG8-binding reticulophagy regulator

### Core Autophagy Machinery
- **MAP1LC3B** - LC3B, autophagosome marker
- **GABARAP family** - Alternative ATG8 family members
- **ULK1 complex** - Autophagy initiation
- **ATG9A** - Membrane source

### ER Stress Connection
- **ERN1** - ER stress sensor
- **EIF2AK3** (PERK) - ER stress kinase

## Candidate Genes (16)

Review `status` is read from each `genes/human/<GENE>/<GENE>-ai-review.yaml`.

| Gene | UniProt | Function | Review |
|------|---------|----------|--------|
| RETREG1 | Q9H6L5 | ER-phagy receptor (sheets) | COMPLETE |
| RTN3 | O95197 | ER-phagy receptor (tubules) | COMPLETE |
| SEC62 | Q99442 | RecovER-phagy receptor | COMPLETE |
| CCPG1 | Q9ULG6 | ER-phagy receptor | DRAFT |
| TEX264 | Q9Y6I9 | ER-phagy receptor | DRAFT |
| ATL3 | Q6DD88 | ER-phagy receptor | COMPLETE |
| CALCOCO1 | Q9P1Z2 | Soluble ER/Golgi-phagy adaptor | COMPLETE |
| RETREG2 | Q8NC44 | ER-phagy receptor | COMPLETE |
| UBAC2 | Q8NBM4 | ER-phagy receptor | COMPLETE |
| CDK5RAP3 | Q96JB5 | UFM1-dependent reticulophagy adaptor/regulator | COMPLETE |
| MAP1LC3B | Q9GZQ8 | Autophagosome protein | DRAFT |
| GABARAP | O95166 | ATG8 family | DRAFT |
| ULK1 | O75385 | Autophagy kinase | INITIALIZED (CONDENSATES) |
| ATG9A | Q7Z3C6 | Membrane trafficking | INITIALIZED (CONDENSATES) |
| ERN1 | O75460 | ER stress sensor | COMPLETE |
| EIF2AK3 | Q9NZJ5 | PERK, ER stress kinase | COMPLETE |

## Key Recent Discoveries (2019+)

- TEX264 as ER-phagy receptor (2019-2020)
- ATL3 in tubular ER-phagy
- CALCOCO1 as a soluble ER/Golgi-phagy adaptor
- UFM1-dependent C53/CDK5RAP3 reticulophagy
- Structural basis of receptor-LC3 interactions
- ER-phagy in viral infection

## Disease Relevance

- Hereditary sensory neuropathy (RETREG1/FAM134B mutations)
- ER storage diseases
- Viral infection (Zika, Dengue exploit ER-phagy)

## Module

`modules/er_phagy.yaml` (`MODULE:er_phagy`, DRAFT, CONCRETE) models the
selection of an ER subdomain for autophagic degradation in four parts:

1. **ER-phagy receptor selection of the cargo subdomain** — the receptors and
   the soluble adaptor as one `ONE_OR_MORE` variant set, because they are not
   interchangeable alternatives for a single step.
2. **RHD-driven ER membrane bending and fragmentation** (optional) — the
   reticulon-homology-domain route only.
3. **Atg8-family docking site for ER-phagy receptors** — the shared LC3/GABARAP
   docking step that every receptor engages.
4. **ER-resident UFMylation promotes ER-phagy** (optional) — UFL1/DDRGK1/CDK5RAP3,
   associated with the cached GO-CAM `65f3ae5c00000585` rather than re-modelled.

Phagophore biogenesis (ULK1 initiation, PI3KC3-C1, ATG9A, ATG2/WIPI, the
ATG7/ATG3/ATG16L1 cascade), autophagosome-lysosome fusion and phagophore-ER
lipid supply are deliberately outside the module boundary.

## Project Status

- [x] Cross-project reviews checked for SEC62, ATL3, CALCOCO1, RETREG2, UBAC2,
  CDK5RAP3, MAP1LC3B, GABARAP, ULK1, ATG9A, ERN1 and EIF2AK3
- [x] Fetch and review RETREG1, RTN3, CCPG1 and TEX264
  ([#3957](https://github.com/ai4curation/ai-gene-review/issues/3957))
- [x] Build an ER-phagy module around LC3/GABARAP-binding ER-phagy receptors and adaptors

### Follow-up

- [ ] Promote the DRAFT reviews (CCPG1, TEX264, MAP1LC3B, GABARAP) to COMPLETE
- [ ] Decide whether ULK1 and ATG9A need ER-phagy-aware reviews, or stay as the
  phagophore-biogenesis genes they were reviewed as for CONDENSATES
- [ ] Promote `modules/er_phagy.yaml` out of DRAFT once the receptor reviews are
  COMPLETE, and resolve its recorded knowledge gaps
