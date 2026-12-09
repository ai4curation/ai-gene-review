---
title: "Integrated Stress Response (ISR) Project"
maturity: IN_PROGRESS
tags: [BIOLOGY_DOMAIN, FLAGSHIP]
species: [human]
genes: [EIF2AK1, EIF2AK2, EIF2AK3, EIF2AK4, EIF2S1, DELE1, OMA1, EIF2B1, EIF2B2, EIF2B3, EIF2B4, EIF2B5, PPP1R15A, PPP1R15B, ATF4, ATF3, GCN1, ASNS]
manifest:
  slides:
    - href: INTEGRATED_STRESS_RESPONSE/slides/INTEGRATED_STRESS_RESPONSE-slides.html
      description: AI generated
  artifacts:
    - href: https://claude.ai/artifact/Lfky9QLttPtNhYWCDnYQyx
      title: Project brief
index_group: MAMMAL
---

# Integrated Stress Response (ISR) Project

**Bottom line:** in the integrated stress response, four kinases (HRI, PKR,
PERK and GCN2) each sense a different stress and phosphorylate eIF2α, which
blocks the eIF2B exchange factor, dampens global translation and lets ATF4 be
translated. Eighteen of the nineteen candidate human genes now have reviews —
the hub EIF2S1 (eIF2α), all four kinases, DELE1 and OMA1, all five eIF2B
subunits, both PP1 targeting subunits, ATF4, ATF3, GCN1 and ASNS — covering
1,250 annotation rows between them; thirteen are COMPLETE, four of the eIF2B
subunits are DRAFT and EIF2AK2 (PKR) is still marked INITIALIZED. DDIT3 (CHOP)
is the one candidate with no review. An ISR module exists
(`modules/integrated_stress_response.yaml`, DRAFT) and spans fungi and animals,
with the OMA1-DELE1 route recorded as HRI activation context rather than as a
module part.

We scoped this because the ISR is a drug target (ISRIB), eIF2B mutations cause
vanishing white matter disease, and the DELE1-HRI branch was only described in
2020, so current GO annotation may not reflect it.

## Overview

The Integrated Stress Response (ISR) is a conserved signaling pathway that responds to diverse cellular stresses by phosphorylating eIF2α, leading to global translation attenuation and selective translation of stress-response genes like ATF4. Recent discoveries include the DELE1-HRI mitochondrial stress pathway.

## Model Species

**Primary: Homo sapiens (human)**
- Therapeutic target (ISRIB and related compounds)
- Disease relevance across multiple conditions

## Core Pathway Architecture

### 1. eIF2α Kinases (Stress Sensors)
Four kinases sense different stresses:
- **EIF2AK1** (HRI) - Heme deficiency, mitochondrial stress
- **EIF2AK2** (PKR) - Viral dsRNA
- **EIF2AK3** (PERK) - ER stress
- **EIF2AK4** (GCN2) - Amino acid starvation

### 2. Mitochondrial Stress Signaling (New!)
- **DELE1** - Mitochondrial stress sensor, activates HRI
- **OMA1** - Protease that cleaves DELE1

### 3. Core Pathway
- **EIF2S1** (eIF2α) - Translation initiation factor, phosphorylation target
- **EIF2B1-5** - eIF2B complex, guanine nucleotide exchange factor
- **PPP1R15A** (GADD34) - Phosphatase regulatory subunit, negative feedback
- **PPP1R15B** (CReP) - Constitutive phosphatase

### 4. Transcriptional Response
- **ATF4** - Master ISR transcription factor
- **DDIT3** (CHOP) - Pro-apoptotic TF
- **ATF3** - Stress-responsive TF
- **ASNS** - ATF4 target gene (asparagine synthetase)

## Candidate Genes and Review Coverage

Statuses and row counts are read from each `GENE-ai-review.yaml` on `main`.

| Gene | UniProt | Role | Review status | Annotation rows |
|------|---------|------|---------------|-----------------|
| EIF2AK1 | Q9BQI3 | HRI kinase | COMPLETE | 46 |
| EIF2AK2 | P19525 | PKR kinase | INITIALIZED | 179 |
| EIF2AK3 | Q9NZJ5 | PERK kinase | COMPLETE | 95 |
| EIF2AK4 | Q9P2K8 | GCN2 kinase | COMPLETE | 52 |
| EIF2S1 | P05198 | eIF2α, the Ser51 substrate | COMPLETE | 103 |
| DELE1 | Q14154 | Mitochondrial stress relay to HRI | COMPLETE | 45 |
| OMA1 | Q96E52 | DELE1 protease | COMPLETE | 54 |
| EIF2B1 | Q14232 | eIF2B alpha (regulatory) | DRAFT | 53 |
| EIF2B2 | P49770 | eIF2B beta (regulatory) | DRAFT | 42 |
| EIF2B3 | Q9NR50 | eIF2B gamma | COMPLETE | 34 |
| EIF2B4 | Q9UI10 | eIF2B delta (regulatory) | DRAFT | 53 |
| EIF2B5 | Q13144 | eIF2B epsilon (catalytic) | DRAFT | 58 |
| PPP1R15A | O75807 | GADD34, stress-induced PP1 targeting subunit | COMPLETE | 54 |
| PPP1R15B | Q5SWA1 | CReP, constitutive PP1 targeting subunit | COMPLETE | 30 |
| ATF4 | P18848 | Master ISR transcription factor | COMPLETE | 216 |
| ATF3 | P18847 | Stress-responsive transcription factor | COMPLETE | 80 |
| GCN1 | Q92616 | Ribosome-bound GCN2 activator | COMPLETE | 32 |
| ASNS | P08243 | ATF4 target gene (asparagine synthetase) | COMPLETE | 24 |
| DDIT3 | P35638 | CHOP, pro-apoptotic transcription factor | *no review* | — |

Eighteen reviews, 1,250 annotation rows. The four DRAFT eIF2B subunits each
still carry two to four UNDECIDED rows; EIF2AK2's 179 rows all carry actions
despite the INITIALIZED header, so that status is stale rather than unfinished
work.

## Module

`modules/integrated_stress_response.yaml` (`MODULE:integrated_stress_response`),
status DRAFT, scope ABSTRACT, taxon context `NCBITaxon:33154` Opisthokonta —
deliberately cross-kingdom, so the yeast GCN2-GCN4 arm and the mammalian
ATF4 arm are variants of one effector step rather than separate modules. Four
parts:

1. **eIF2α phosphorylation by a stress-activated kinase** — a variant set over
   HRI, PKR, PERK and GCN2.
2. **eIF2 recycling by eIF2B and its inhibition by phosphorylated eIF2α** — the
   hub, carrying the eIF2 and eIF2B annotons.
3. **ATF4/GCN4 translational induction and transcriptional program** — a variant
   set over the mammalian ATF4 and fungal GCN4 effectors.
4. *(optional)* **PP1-PPP1R15 eIF2α phosphatase** — GADD34 and CReP variants
   plus the PP1 catalytic subunit.

OMA1 and DELE1 are recorded as upstream activation context for the HRI variant,
not as module parts; the OMA1-DELE1 chemistry itself is modelled in
`modules/mitochondrial_upr.yaml`. The PERK arm is likewise not `module_ref`'d
from `er_unfolded_protein_response#perk_arm`, which carries its own eIF2α and
ATF4 annotons and would duplicate parts 2 and 3.

## Key Recent Discoveries (2020+)

- DELE1-HRI pathway for mitochondrial stress (2020)
- ISRIB mechanism of action
- ISR in aging and neurodegeneration
- COVID-19 and ISR activation

## Disease Relevance

- Vanishing white matter disease (EIF2B mutations)
- Neurodegeneration
- Cancer (stress adaptation)
- Metabolic disease

## Project Status

- [x] Gene folders set up and reviews drafted for 18 of 19 candidates
- [x] ISR module built (DRAFT, Opisthokonta)
- [ ] DDIT3 (CHOP) review — the one candidate with no gene folder
- [ ] Promote EIF2B1, EIF2B2, EIF2B4 and EIF2B5 from DRAFT; resolve their
      remaining UNDECIDED rows
- [ ] Re-check EIF2AK2's INITIALIZED header against its fully actioned rows
- [ ] Promote the module past DRAFT once the hub and feedback arms are settled

Curation notes carried forward:

- EIF2AK3 (PERK): the review does not add GO:0140467 *integrated stress
  response signaling*. [PR #3219](https://github.com/ai4curation/ai-gene-review/pull/3219)
  removed that proposed `NEW` row: GO:0140467 is an ancestor of the
  already-accepted GO:0036499 *PERK-mediated unfolded protein response*, and
  the cited 1999 cloning paper (PMID:9930704) does not show ISR signalling.
  With #3219 merged, EIF2AK3 has 95 annotation rows, down from 96.
- The module asserts `GO:0005829` cytosol for both the GADD34 and the CReP
  targeting subunit, grounded on PMID:11381086. The production GO-CAM
  `gomodel:61e0e55600000407/61e0e55600000459` instead places GADD34's molecular
  adaptor activity in `GO:0005783` endoplasmic reticulum, which fits GADD34's
  N-terminal ER-targeting region and the ER-proximal phospho-eIF2α pool — part
  of what distinguishes GADD34 from CReP. Worth settling before the module
  leaves DRAFT: if the compartments really differ, that is an axis of the
  variant set rather than a shared location.
