---
title: "Stress Granule Assembly Project"
maturity: MATURE
tags: [BIOLOGY_DOMAIN, FLAGSHIP]
species: [human]
last_reviewed: 2026-12-27
genes: [G3BP1, G3BP2, TIA1, TIAL1, CAPRIN1, USP10, TARDBP, FUS, HNRNPA1, HNRNPA2B1, ATXN2, VCP, PABPC1, FMR1, EIF2S1, EIF4G1]
manifest:
  slides:
    - href: STRESS_GRANULES/slides/STRESS_GRANULES-slides.html
index_group: MAMMAL
autolink_exclude: [HSP70]   # family name here, not the Leishmania gene symbol
---

# Stress Granule Assembly Project

**Bottom line:** the candidate cohort is reviewed and the module is built.
Stress granules are membraneless RNA-protein condensates that form when
translation initiation stalls under stress; G3BP1/G3BP2 and TIA1/TIAL1 nucleate
them, and several amyotrophic lateral sclerosis/frontotemporal dementia proteins
(TDP-43, FUS, hnRNPA1/A2B1, ATXN2) partition into them. All 16 human candidates
in the table below now have gene reviews, and
[`cytoplasmic_stress_granule_cycle`](../modules/cytoplasmic_stress_granule_cycle.html)
models the pathway in five ordered parts, from eIF2alpha-dependent initiation
arrest through G3BP-driven condensation, CAPRIN1/USP10 tuning of the NTF2-like
hub and client partitioning, to VCP-dependent disassembly. The convergent
finding across the cohort is that `molecular condensate scaffold activity`
(GO:0140693) is the molecular function the condensate proteins share: it is a
core function in nine of the sixteen reviews (G3BP1, G3BP2, TIA1, CAPRIN1,
TARDBP, FUS, HNRNPA1, HNRNPA2B1, FMR1), and the gap the module records is that
GO has no inhibitor counterpart for it, so USP10's brake on G3BP condensation
can only be stated as a biological process. Existing
stress-granule rows were accepted for TIA1 (8 rows, including `stress granule
assembly`, GO:0034063), TARDBP, ATXN2, and VCP (including `stress granule
disassembly`, GO:0035617); TIAL1 adds `stress granule assembly` as a NEW row.
USP10's three `negative regulation of stress granule assembly` rows were kept as
non-core. The related [CONDENSATES](CONDENSATES.md) project covers how GO should
represent condensates in general.

## Overview

Stress granules are membraneless organelles formed via liquid-liquid phase separation (LLPS) during cellular stress. They sequester stalled translation initiation complexes and are implicated in neurodegenerative diseases including amyotrophic lateral sclerosis and frontotemporal dementia.

## Model Species

- **Primary species:** Homo sapiens (human)
- Major disease relevance (amyotrophic lateral sclerosis, frontotemporal dementia)
- Well-characterized in human cells

## Core Pathway Architecture

### 1. Nucleators and TIA-family assembly factors
G3BP1/G3BP2 are core nucleators; TIA-family RNA-binding proteins also
contribute to stress-granule assembly, with TIAL1's independent scaffolding
requirement still open.

- **G3BP1** - Core nucleator, Ras-GTPase activating SH3 binding protein
- **G3BP2** - G3BP1 paralog
- **TIA1** - T-cell intracellular antigen 1
- **TIAR** (TIAL1) - TIA1-related protein

### 2. RNA-Binding Proteins
Recruited to stress granules:

- **PABPC1** - Poly(A) binding protein
- **CAPRIN1** - G3BP interactor
- **USP10** - G3BP interactor, deubiquitinase
- **FMR1** (FMRP) - Fragile X protein

### 3. Disease-Associated Proteins
Mutated in amyotrophic lateral sclerosis or frontotemporal dementia:

- **TARDBP** (TDP-43) - RNA binding protein
- **FUS** - Fused in sarcoma
- **HNRNPA1/A2B1** - hnRNPs
- **ATXN2** - Ataxin-2

### 4. Translation Machinery
- **EIF2S1** (eIF2α) - Phosphorylation triggers SG assembly
- **EIF4G1** - Translation initiation factor
- **40S ribosomal subunits**

### 5. Disassembly Factors
- **VCP** (p97) - AAA+ ATPase
- **Chaperones** (HSP70 family)

## Candidate Genes (16)

All 16 are reviewed. The last column gives the part of
[`cytoplasmic_stress_granule_cycle`](../modules/cytoplasmic_stress_granule_cycle.html)
each gene product is modelled in; eleven of the sixteen are module participants.
The five marked "—" are reviewed but deliberately not modelled, because the
module admits a client only where the gene's own review places a function in
`cytoplasmic stress granule` (GO:0010494) or asserts `cytoplasmic stress granule
assembly` (GO:0034063): the condensate scaffold activity reviewed for FUS is
located in the nucleoplasm and HNRNPA2B1's in the nucleoplasm and the cytoplasm,
neither resolving to GO:0010494; TARDBP's carries no location and its
stress-granule cellular-component row is IEA; and FMR1's sits in neuronal
ribonucleoprotein granules with its GO:0034063 row kept non-core. EIF4G1 is out
for a different reason: its eIF4F-disruption route to granule assembly is an
alternative to the eIF2alpha route rather than a step within it. Each is a real stress-granule client in the literature; the module
follows the reviews rather than taking the other side of a question that
HNRNPA1's review has escalated to GO curators (whether GO:0034063 should ever go
to a prion-like-domain client rather than only to the nucleators).

| Gene | UniProt | Function | Module part |
|------|---------|----------|-------------|
| G3BP1 | Q13283 | Core nucleator | 2 — G3BP-driven condensation |
| G3BP2 | Q9UN86 | Core nucleator | 2 — G3BP-driven condensation |
| TIA1 | P31483 | Nucleator | 4 — client partitioning |
| TIAL1 | Q01085 | TIAR | 4 — client partitioning |
| CAPRIN1 | Q14444 | G3BP interactor | 3 — NTF2-like valence tuning |
| USP10 | Q14694 | G3BP regulator | 3 — NTF2-like valence tuning |
| TARDBP | Q13148 | TDP-43 | — |
| FUS | P35637 | Disease gene | — |
| HNRNPA1 | P09651 | RNA binding | 4 — client partitioning |
| HNRNPA2B1 | P22626 | RNA binding | — |
| ATXN2 | Q99700 | Amyotrophic lateral sclerosis modifier | 4 — client partitioning |
| VCP | P55072 | Disassembly | 5 — VCP/p97-driven disassembly |
| PABPC1 | P11940 | Poly(A) binding | 4 — client partitioning |
| FMR1 | Q06787 | FMRP | — |
| EIF2S1 | P05198 | eIF2α | 1 — initiation arrest |
| EIF4G1 | Q04637 | Translation initiation | — |

## Key Recent Discoveries (2020+)

- G3BP1/2 as core nucleators (structural basis)
- Phase separation dynamics
- Stress granule-autophagy crosstalk
- Role in viral infection

## Disease Relevance

- Amyotrophic lateral sclerosis (TDP-43, FUS, ATXN2 mutations)
- Frontotemporal dementia
- Viral infection
- Cancer (stress adaptation)

## The module

[`modules/cytoplasmic_stress_granule_cycle.yaml`](../modules/cytoplasmic_stress_granule_cycle.html)
runs from the event that supplies the condensate's material to the event that
clears it, in five ordered parts:

1. **Initiation arrest** — phospho-eIF2alpha converts eIF2 from a substrate of
   eIF2B into an inhibitor of it (EIF2S1, `guanyl nucleotide exchange factor
   inhibitor activity`, GO:1990624), so initiation stops and free,
   ribosome-stripped mRNA accumulates. That rise, not the phosphorylation, is
   what the next step reads.
2. **G3BP-driven condensation** — G3BP1 and G3BP2 as alternative realizers of
   one required scaffold activity, since either alone restores granules in cells
   lacking both.
3. **NTF2-like valence tuning** — CAPRIN1 and USP10 bind the same G3BP surface
   mutually exclusively, CAPRIN1 lowering and USP10 raising the threshold for
   condensation.
4. **Client partitioning** — TIA1, TIAL1, the ATXN2-PABPC1 arm and hnRNPA1,
   modelled by distinct routes rather than as one bulk recruitment step.
5. **VCP/p97-driven disassembly** — ATP-driven clearance; granules VCP cannot
   clear persist after the stress and accumulate defective ribosomal products.

The module boundary excludes the four eIF2alpha kinases and the integrated
stress response that transduces them (upstream, see
[INTEGRATED_STRESS_RESPONSE](INTEGRATED_STRESS_RESPONSE.md)) and autophagic
granule elimination, selective translation and pathological fibrillisation
(downstream). It records three open biological questions: what nucleates the
G3BP-independent granules that still form under heat shock and osmotic stress,
what VCP grips at the granule, and whether USP10's brake needs its
deubiquitinase activity.

## Feedback to GO

- **Proposed term: `molecular condensate scaffold inhibitor activity`** (module
  `proposed_new_terms`, parent `GO:0140678` molecular function inhibitor
  activity). GO has exactly one molecular function for condensate formation,
  GO:0140693, and no inhibitor counterpart, although the inhibitor pattern is
  standard elsewhere in the branch. The consequence is visible in part 3, where
  the two opposing regulators of one binding surface cannot be stated at the
  same level: CAPRIN1's contribution is GO:0140693, USP10's is expressible only
  as the process GO:0062030, so its annoton carries a descriptor with no
  identifier.
- **Convention query raised from the HNRNPA1 review:** GO gives GO:0034063 to
  the nucleators (G3BP1/2, TIA1, UBAP2L, ATXN2) and to none of the
  prion-like-domain clients (hnRNPA1, hnRNPA2/B1, FUS, TDP-43), which are
  annotated to GO:0140693 instead. Whether that is the intended convention was
  escalated to GO curators; the module follows the reviews pending an answer.
- **GO-CAM coverage gaps:** only one production GO-CAM in the local cache models
  an activity on GO:0034063 (gomodel:64e7eefa00000034, a cargo-delivery model
  that carries the G3BP1 nucleation node). No model carries G3BP2, CAPRIN1 or
  USP10 at the NTF2-like hub, TIA1 or TIAR, the ataxin-2-PABPC1 arm, or VCP on
  GO:0035617.

## Project Status

- Complete: all 16 candidate genes reviewed — TIA1, TIAL1, USP10, TARDBP,
  HNRNPA2B1, ATXN2 and VCP were already reviewed for other projects, and G3BP1,
  G3BP2, CAPRIN1, FUS, HNRNPA1, PABPC1, FMR1, EIF2S1 and EIF4G1 have merged
  since the previous 2026-10-05 stamp
  ([#3953](https://github.com/ai4curation/ai-gene-review/issues/3953))
- Complete: the stress-granule module, centred on G3BP1/G3BP2 nucleation and
  VCP-dependent disassembly, is built and in `main`
- Future work: add **UBAP2L** (Q14157), the third core regulator of the
  NTF2-like hub alongside CAPRIN1 and USP10 and the gene in which the de novo
  variants of PMID:35977029 define a neurodevelopmental disorder. It is not in
  the 16-gene candidate table, has no review here, and part 3 of the module
  should gain a second positive regulator once it does
- Future work: the module's "curation state" note still describes G3BP1 and
  EIF4G1 as unreviewed, which was true when it was written and is not now; that
  paragraph and the G3BP1 annoton's review grounding want a refresh in a module
  PR
- Future work: model the eIF4F-disruption route to granule assembly as a second
  variant of module part 1, and the G3BP-independent heat-shock and
  osmotic-stress route if its mechanism is established
