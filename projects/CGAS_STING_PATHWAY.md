---
title: "cGAS-STING Cytosolic DNA Sensing Project"
maturity: MATURE
tags: [BIOLOGY_DOMAIN, FLAGSHIP]
species: [human]
last_reviewed: '2026-12-28'
genes: [CGAS, IFI16, STING1, TBK1, IRF3, IRF7, IFNB1, TREX1, ENPP1, SAMHD1]
manifest:
  slides:
    - href: CGAS_STING_PATHWAY/slides/CGAS_STING_PATHWAY-slides.html
      description: AI generated
  artifacts:
    - href: https://claude.ai/artifact/CHJ3zFu9zViWjXBSaCmQLS
      title: Project brief
index_group: MAMMAL
---

# cGAS-STING Cytosolic DNA Sensing Project

**Bottom line:** cGAS senses DNA in the cytosol and makes the second messenger
2'3'-cGAMP, which activates the ER adaptor STING1; STING1 then recruits TBK1 to
phosphorylate IRF3 and switch on type I interferon. All ten candidate human
genes now have reviews, covering 1,352 existing GO annotations plus 3 proposed
NEW rows: 816 ACCEPT, 249 KEEP_AS_NON_CORE, 97 REMOVE, 96 MODIFY, 45
MARK_AS_OVER_ANNOTATED, 26 UNDECIDED and 23 TOO_GENERAL. Most removals (93 of
97) are generic `protein binding` (GO:0005515) rows. A four-step
[cGAS-STING signaling module](../modules/cgas_sting_signaling.html) spans the
sensor, the STING adaptor, the TBK1-family kinase and the transcriptional
output, with Drosophila variants for the two steps where the fly counterpart
differs (cGLR1 senses dsRNA rather than dsDNA, and the non-homologous NF-kappaB
factor Relish stands in the position IRF3 holds in vertebrates).

We scoped this because the pathway links innate immunity to autoimmune disease
(AGS, SAVI, lupus), cancer immunotherapy and senescence, and many of its
regulators were described after 2020, so existing GO annotation is likely to lag
the literature.

## Overview

The cGAS-STING pathway is a critical innate immune signaling system that detects cytosolic DNA (from pathogens, damaged mitochondria, or genomic instability) and triggers type I interferon responses. Many regulators and disease connections have been discovered 2020+.

## Model Species

**Primary: Homo sapiens (human)**
- Cancer immunotherapy relevance
- Autoimmune disease connections

## Core Pathway Architecture

### 1. DNA Sensing
- **CGAS** (MB21D1) - Cyclic GMP-AMP synthase, DNA sensor
- **IFI16** - Alternative DNA sensor

### 2. Second Messenger
- **cGAMP** - 2'3'-cyclic GMP-AMP (product of cGAS)
- **ENPP1** - Degrades extracellular cGAMP

### 3. Signal Transduction
- **STING1** (TMEM173) - ER-resident adaptor
- **TBK1** - Tank-binding kinase 1
- **IRF3** - Interferon regulatory factor 3
- **NFKB1** - NF-κB pathway

### 4. Negative Regulators
- **TREX1** - Cytosolic exonuclease (prevents self-DNA sensing)
- **SAMHD1** - dNTPase, HIV restriction factor
- **Various ubiquitin regulators**

### 5. Downstream Effectors
- **Type I interferons** - IFNA, IFNB
- **Inflammatory cytokines**

## Candidate Genes

All ten candidates are reviewed. Counts are existing GOA rows (NEW rows are
listed separately below) and are recounted from the review files.

| Gene | UniProt | Role | Rows | Review summary |
|------|---------|------|------|----------------|
| CGAS | Q8N884 | DNA sensor, cGAMP synthase | 198 | 154 ACCEPT, 33 non-core, 6 REMOVE, 3 MODIFY, 2 over-annotated |
| IFI16 | Q16666 | Alternative DNA sensor | 60 | 43 ACCEPT, 12 non-core, 3 over-annotated, 2 UNDECIDED |
| STING1 | Q86WV6 | ER adaptor | 250 | 163 ACCEPT, 33 MODIFY, 25 REMOVE, 15 over-annotated, 13 non-core, 1 UNDECIDED |
| TBK1 | Q9UHD2 | Kinase | 218 | 129 ACCEPT, 87 non-core, 2 over-annotated |
| IRF3 | Q14653 | Effector transcription factor | 190 | 119 ACCEPT, 41 REMOVE, 18 MODIFY, 7 non-core, 4 over-annotated, 1 UNDECIDED |
| IRF7 | Q92985 | Amplification transcription factor | 106 | 40 ACCEPT, 38 non-core, 15 REMOVE, 7 MODIFY, 3 over-annotated, 2 TOO_GENERAL, 1 UNDECIDED |
| IFNB1 | P01574 | Type I interferon output | 91 | 42 ACCEPT, 25 non-core, 15 TOO_GENERAL, 6 MODIFY, 2 REMOVE, 1 over-annotated |
| TREX1 | Q9NSU2 | Cytosolic DNA exonuclease | 56 | 25 ACCEPT, 12 MODIFY, 8 over-annotated, 6 non-core, 3 REMOVE, 2 TOO_GENERAL |
| ENPP1 | P22413 | Extracellular cGAMP hydrolase | 97 | 39 ACCEPT, 21 UNDECIDED, 19 non-core, 12 MODIFY, 6 over-annotated |
| SAMHD1 | Q9Y3Z3 | dNTPase, restriction factor | 86 | 62 ACCEPT, 9 non-core, 5 MODIFY, 5 REMOVE, 4 TOO_GENERAL, 1 over-annotated |

NFKB1 appears in the pathway architecture above but was never a candidate of this
project; it is reviewed under the innate-immunity PANTHER PTHR24169 family work
(236 rows), and the STING1 NF-kappaB branch is carried here as context on the
STING1 review and on the module.

### Substantive findings

- **TREX1** carries a DNase-independent second role: the C-terminal region binds
  the oligosaccharyltransferase complex through DDOST and RPN1 and restrains
  hydrolysis of lipid-linked oligosaccharides, so the review records three core
  functions rather than only the 3'-5' exonuclease.
- **SAMHD1** separates three activities into distinct core functions: the
  GTP/dNTP-activated dNTP triphosphohydrolase, a catalysis-independent nuclease
  activator role at stressed replication forks (GO:0170053), and
  phosphorylation-dependent restriction of LINE-1 ORF2p. Two NEW rows were
  proposed: GO:0010526 transposable element silencing (IMP) and GO:0005525 GTP
  binding (IDA).
- **STING1** gained one NEW row, GO:0005546
  phosphatidylinositol-4,5-bisphosphate binding (IDA).
- **ENPP1** is the review with the most unresolved rows (21 UNDECIDED), spanning
  the nucleotide/nuclease activities (phosphodiesterase I, dinucleotide
  phosphatase, cAMP phosphodiesterase, exonuclease, UTP diphosphatase, PAPS) and
  a tail of seven process and location rows. These are UNDECIDED because the
  operative full texts were not recoverable, not because the claims look wrong,
  so they are a full-text access backlog rather than a curation disagreement.
- **TREX1** proposes one new GO term, `mitotic micronucleus`, for the structure
  whose rupture exposes the DNA that TREX1 resects.

## Key Recent Discoveries (2020+)

- STING trafficking and degradation mechanisms
- cGAMP transfer between cells
- STING agonists in cancer therapy
- Mitochondrial DNA sensing in aging
- STING in senescence

## Disease Relevance

- Cancer immunotherapy (STING agonists)
- Autoimmunity (AGS, SAVI, lupus)
- Viral infection
- Aging/senescence

## Module

[`modules/cgas_sting_signaling.yaml`](../modules/cgas_sting_signaling.html) is a
compact four-step signaling module for the axis:

1. **cGAS/cGLR nucleic-acid sensing and cyclic-dinucleotide synthesis** — the
   ligand is a variant set, because vertebrate cGAS binds dsDNA while Drosophila
   cGLR1 binds dsRNA; the synthase activity is shared.
2. **STING activation and ER-to-Golgi trafficking** — grounded on PANTHER
   PTHR34339, with exemplars spanning vertebrates to cnidarians.
3. **TBK1-family kinase recruitment and activation** — human TBK1 plus fly
   IKKepsilon (dTBK1); the shared assertion is activation of innate immune
   response, leaving interferon production to the vertebrate variant.
4. **Innate immune transcriptional output** — a variant set, IRF3 in vertebrates
   and the NF-kappaB factor Relish in Drosophila.

It was grounded in the cached production GO-CAMs gomodel:64c3044100001129
(human cytosolic cGAS-STING), gomodel:5f46c3b700001570 (SPModule TBK1-IRF3) and
gomodel:613aae0000000040 (Drosophila cGAS-Sting). A separate fly-specific module
is at `modules/dmel_cgas_sting_signaling.yaml`.

## Project Status

- [x] Gene folders and reviews for all ten candidates (1,352 existing
      annotations plus 3 NEW rows)
- [x] cGAS-STING signaling module built from the GO-CAM fragments (the module
      itself is still `status: DRAFT`)
- [x] Project slides and pathway diagram refreshed against the finished reviews

### Follow-up, not blocking

- The module models the core sensor-to-output axis only. The negative-regulator
  arm (TREX1, SAMHD1, ENPP1) and the IRF7/IFNB1 amplification loop are reviewed
  but not modelled; whether they belong in this module or in separate ones is an
  open modelling question.
- The 21 ENPP1 UNDECIDED rows need full text and currently carry no
  `full_text_request` entries. Adding them, then working the queue with
  `just full-text-requests`, is the way to resolve these rows; re-reviewing them
  from abstracts is not.
- The STING1 NF-kappaB branch is real but carried as context. If it is modelled,
  it should be a variant of the output step rather than a fifth step.
- `mitotic micronucleus` (proposed on TREX1) is not yet submitted to GO.
