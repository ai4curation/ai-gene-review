---
title: "Yeast DNA Repair & Chromatin Dynamics"
maturity: IN_PROGRESS
tags: [BIOLOGY_DOMAIN, FLAGSHIP]
species: [yeast]
last_reviewed: '2026-12-31'
genes: [SPT16, POB3, CHD1, SWI1, RAD9, CHK1, DUN1, MRE11, RAD50, XRS2, SAE2, RAD51,
        RAD52, RAD54, RAD3, REV3, MSH2, MSH6, PMS1, RNR1, RNR2, RNR3, RNR4]   # reviews merged; MLH1, RAD55 and RAD57 are still in open PRs
manifest:
  slides:
    - href: YEAST_DNA_REPAIR_CHROMATIN/slides/YEAST_DNA_REPAIR_CHROMATIN-slides.html
      description: Yeast DNA repair and chromatin slides
index_group: YEAST
---

# Yeast DNA Repair & Chromatin Dynamics

**Bottom line:** every arm now has reviews, and the checklist is down to three
genes that sit in open pull requests. Budding yeast repairs DNA through
checkpoint signalling, homologous recombination, mismatch repair and
damage-tolerant polymerases, and every one of these steps has to open and then
restore chromatin. This project reviews the GO annotations of 26 distinct
*S. cerevisiae* genes across those pathways. We picked the set to find where
DNA repair and chromatin handling meet, especially the FACT histone chaperone
and the remodelers. 23 of the 26 now have reviews on `main`, covering 1018
annotation rows: 547 ACCEPT, 191 REMOVE, 132 KEEP_AS_NON_CORE, 66 MODIFY, 36
TOO_GENERAL, 32 MARK_AS_OVER_ANNOTATED, 11 NEW and 3 UNDECIDED, together with
51 core functions and one proposed new term. The remaining three — MLH1, RAD55
and RAD57 — are each in an open PR, so no checklist row is unclaimed.

## Overview

This project reviews *Saccharomyces cerevisiae* genes central to **DNA damage
response**, **homologous recombination**, **mismatch repair**, **damage
tolerance**, and **chromatin remodeling**. The chromatin arm starts with FACT,
CHD1 and SWI/SNF, whose GO rows connect histone chaperone or ATP-dependent
nucleosome-remodeling activities to transcription, DNA replication and DNA
repair; the repair arms then cover checkpoint signalling (RAD9, CHK1, DUN1),
end recognition and resection (MRE11, RAD50, XRS2, SAE2), the recombinase and
its mediators (RAD51, RAD52, RAD54), nucleotide-excision repair and
translesion synthesis (RAD3, REV3), mismatch repair (MSH2, MSH6, PMS1) and
dNTP supply (RNR1 to RNR4).

## Key Research Areas

1. **DNA Damage Recognition & Signaling** - Sensor complexes and checkpoint control
2. **Homologous Recombination (HR)** - `RAD51`/`RAD52` filament formation and strand invasion
3. **Double-Strand Break Repair** - Resection, homology search, recombination
4. **Chromatin Reconfiguration** - Spatial reorganization following DNA damage
5. **FACT Complex & Histone Dynamics** - Histone recycling during replication/repair
6. **Nucleotide Excision Repair & Damage Tolerance** - TFIIH/NER, translesion synthesis and dNTP supply
7. **Mismatch Repair (MMR)** - Replication error correction

## Biological Significance

- **Conservation** - DNA repair mechanisms highly conserved; yeast reveals eukaryotic principles
- **Structural biology** - Cryo-EM revealing molecular mechanisms (FACT-replisome, nucleosome dynamics)
- **Genomic stability** - Central to preventing mutations and cancer
- **Chromatin integrity** - FACT and remodelers disassemble, reposition and reassemble nucleosomes during transcription, replication and repair
- **Disease models** - Defects in yeast homologs found in cancer and hereditary disorders

## Project Goals

- Review genes central to DNA damage response and repair pathways
- Assess GO annotations for DNA repair, chromatin remodeling, and histone dynamics
- Identify genes at the intersection of DNA repair and chromatin handling
- Incorporate emerging structural biology insights (FACT-replisome complexes)
- Create reference for DNA repair and chromatin dynamics research

---

# STATUS

Last updated: 2026-12-31

Each row's marker is the review file's own `status` field, except for the three
genes that have no review on `main` yet and are carried by an open PR.

## Genes to Review

### DNA Damage Sensing & Checkpoints
- Complete: RAD9 - DNA damage checkpoint adaptor (40 rows; proposes a term for negative regulation of DSB processing)
- Complete: `CHK1` - DNA damage checkpoint kinase (18 rows)
- Complete: DUN1 - Effector kinase for RNR induction (29 rows)

### Homologous Recombination - Early Steps
- Complete: `MRE11` - MRN complex (DNA end recognition, resection) (93 rows, the largest in the cohort)
- Complete: RAD50 - MRN complex (DNA end tethering) (68 rows)
- Complete: XRS2 - MRN complex (nuclear localization) (44 rows)
- Draft: SAE2 - `MRE11` cofactor (end processing) (34 rows; one UNDECIDED endonuclease row)

### Homologous Recombination - Core Machinery
- Complete: `RAD51` - Recombinase (filament formation, strand invasion) (71 rows)
- Complete: RAD52 - RPA-`RAD51` mediator (recombination intermediates) (43 rows)
- Complete: RAD54 - dsDNA translocase (chromatin remodeling for HR) (24 rows)
- In review: RAD55 - `RAD51` cofactor ([#11171](https://github.com/ai4curation/ai-gene-review/pull/11171))
- In review: RAD57 - `RAD51` cofactor ([#11295](https://github.com/ai4curation/ai-gene-review/pull/11295))

### FACT Complex & Chromatin Remodeling at Replication/Repair
- Draft: SPT16 - FACT complex (histone chaperone, H2A/H2B transfer) (65 rows)
- Complete: POB3 - SSRP1 homolog (FACT complex partner) (32 rows)
- In progress: CHD1 - Chromatin remodeler (65 rows; one UNDECIDED H3K4me3-reader row)
- Complete: SWI1 - SWI/SNF complex (chromatin remodeling) (41 rows)

### Nucleotide Excision Repair & Damage Tolerance
- Complete: `RAD3` - TFIIH helicase for nucleotide excision repair (40 rows)
- Complete: REV3 - DNA polymerase ζ catalytic subunit for translesion synthesis (36 rows)

### Mismatch Repair
- Draft: MSH2 - `MutS` homolog (mismatch recognition) (59 rows)
- Complete: MSH6 - `MutS` homolog (mismatch specificity) (38 rows)
- In review: MLH1 - `MutL` homolog (endonuclease licensing) ([#9921](https://github.com/ai4curation/ai-gene-review/pull/9921))
- Complete: PMS1 - MLH1 partner (36 rows)

### General DNA Repair & Checkpoint Recovery
- Complete: RNR1 - Ribonucleotide reductase (dNTP synthesis) (45 rows)
- Complete: RNR2 - Ribonucleotide reductase (damage-inducible) (34 rows)
- Complete: RNR3 - Ribonucleotide reductase (damage-inducible) (17 rows)
- Complete: RNR4 - Ribonucleotide reductase (damage-inducible) (46 rows)

## Progress

- Total checklist rows: 26
- Distinct genes: 26
- Reviews on `main`: 23
- Complete reviews: 19
- Draft reviews: 3 (SPT16, SAE2, MSH2)
- In-progress reviews: 1 (CHD1)
- In open PRs: 3 (MLH1, RAD55, RAD57)
- Unclaimed review rows: 0
- Remaining work: [#3963](https://github.com/ai4curation/ai-gene-review/issues/3963)

## Review actions across the 23 merged reviews

| Action | Rows | Share |
|---|---:|---:|
| ACCEPT | 547 | 53.7% |
| REMOVE | 191 | 18.8% |
| KEEP_AS_NON_CORE | 132 | 13.0% |
| MODIFY | 66 | 6.5% |
| TOO_GENERAL | 36 | 3.5% |
| MARK_AS_OVER_ANNOTATED | 32 | 3.1% |
| NEW | 11 | 1.1% |
| UNDECIDED | 3 | 0.3% |
| **Total** | **1018** | |

The 11 NEW rows are concentrated in the checkpoint and end-processing arms:
SWI1 (nucleosome binding), RAD9 (mitotic G2 DNA damage checkpoint signaling),
`CHK1` (negative regulation of mitotic metaphase/anaphase transition), DUN1
(two: DNA damage response signal transduction resulting in transcription, and
protein kinase binding), `MRE11` (meiotic DSB processing), SAE2 (two: negative
regulation of DNA damage checkpoint, and site of double-strand break), RAD54
(DNA recombinase disassembly), REV3 (4Fe-4S cluster binding) and PMS1
(MutSalpha complex binding). The three UNDECIDED rows are CHD1 histone H3K4me3
reader activity, `MRE11` R-loop processing and SAE2 DNA endonuclease activity.

---

# NOTES

## 2026-12-31

- Status refresh after the repair arms landed. The page had not been updated
  since the chromatin arm, and still reported 4 reviews present and 22 open
  rows; 23 of the 26 genes now have reviews on `main`.
- Checklist markers now follow each review file's own `status` field, so SPT16,
  SAE2 and MSH2 read as Draft and CHD1 as In progress rather than as finished.
- No checklist row is unclaimed: MLH1, RAD55 and RAD57 are the only genes
  without a review on `main`, and each has an open PR.
- Still open after those three merge: raising the four non-COMPLETE reviews to
  COMPLETE (the two UNDECIDED rows on CHD1 and SAE2 are the substantive part),
  and following up the single proposed new term from RAD9.
- The slide deck under `YEAST_DNA_REPAIR_CHROMATIN/slides/` still shows the
  chromatin-only counts (203 rows across 4 genes) and needs regenerating
  against the 1018-row cohort; left out of this status update so the deck and
  its images move in one change of their own.

## 2025-12-30

- Project initialized
- Focus: DNA damage response, homologous recombination, chromatin dynamics during repair
- Selected 28 genes spanning DNA sensing, HR machinery, FACT complex, BER, and MMR
- Emphasis on structural biology insights (FACT-replisome, histone recycling, chromatin reconfiguration)
- Ready to begin gene review workflow
