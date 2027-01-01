---
title: "Plant-Encoded Sense & Response Biosensors"
maturity: IN_PROGRESS
tags: [BIOLOGY_DOMAIN]
species: [ARATH]
genes: [FLS2, EFR, CERK1, LYK5, LYK4, PEPR1, PEPR2, BAK1, BIK1, PBL27, RBOHD, MPK3, MPK6,
  WRKY33, NPR1, EDS1, PAD4, RPS2, RPM1, RPS4]
# PKG here is the Populus PP2C-domain cGMP-dependent protein kinase, not the Plasmodium gene
autolink_exclude: [PKG]
sidecars:
  slide_figures:
    - BIOSENSORS/slides/chitin-split-gfp.svg
    - BIOSENSORS/slides/sense-response-coverage.svg
manifest:
  slides:
    - href: BIOSENSORS/slides/BIOSENSORS-slides.html
      description: AI generated
  artifacts:
    - href: https://claude.ai/artifact/22PJuQQ4X8nZJ92sdhs6P7
      title: Project brief
---

# Plant-Encoded Sense & Response Biosensors

**Bottom line:** the SEED SFA at ORNL is building plant-encoded biosensors that detect microbes
through plant immune receptors and report or respond to them. The flagship design is a chitin
sensor that splits GFP across LYK5 and a kinase-dead CERK1, so chitin-induced receptor pairing
reconstitutes fluorescence. This page collects notes on that work and lists about 20 receptor,
signalling and NLR genes worth curating, because an engineered sensor is only as reliable as
our understanding of the receptors and pathway it borrows. All twenty listed Arabidopsis genes
now have reviews in `genes/ARATH/`, covering 828 reviewed annotation rows and 21 proposed new
ones; every gene of the chitin-perception arm the flagship sensor borrows (CERK1, LYK5, LYK4,
PBL27, MPK3, MPK6, WRKY33) is reviewed, though only six of the twenty reviews are signed off as
`COMPLETE` and CERK1's is not among them. The Populus side is not reviewed at all: the symbiosis
receptor PtLecRLK1 has no UniProtKB accession to review against, so no `genes/POPTR/` entry can
be opened for it yet (see [Populus identifier mapping](#populus-identifier-mapping)).

Notes from SEED SFA (Secure Ecosystem Engineering and Design) at ORNL.

## Key Publication

- Yang et al., 2025. BioDesign Research. doi:10.1016/j.bidere.2025.100007
- "Utilizing plant synthetic biology to accelerate plant-microbe interactions research"

## Curation Status

Every Arabidopsis gene listed on this page is reviewed. Accessions and loci below are read from
each review's own `id` and from its cached UniProt record, not from memory; reviewed rows are the
`existing_annotations` entries excluding proposed `NEW` rows. `Maturity` is each review's own
top-level `status`: existence and sign-off are different things, and 14 of the 20 are still
`DRAFT`.

| Gene | UniProt | TAIR locus | Role here | Reviewed rows | Proposed | Maturity |
|------|---------|-----------|-----------|--------------:|---------:|----------|
| FLS2 | Q9FL28 | AT5G46330 | flg22 PRR | 51 | 0 | DRAFT |
| EFR | C0LGT6 | AT5G20480 | elf18 PRR | 23 | 0 | DRAFT |
| CERK1 | A8R7E6 | AT3G21630 | chitin receptor, kinase-active | 50 | 0 | DRAFT |
| LYK5 | O22808 | AT2G33580 | high-affinity chitin co-receptor | 17 | 2 | COMPLETE |
| LYK4 | O64825 | AT2G23770 | chitin co-receptor | 19 | 2 | COMPLETE |
| PEPR1 | Q9SSL9 | AT1G73080 | AtPep damage-signal receptor | 26 | 2 | DRAFT |
| PEPR2 | Q9FZ59 | AT1G17750 | AtPep damage-signal receptor | 26 | 3 | DRAFT |
| BAK1 | Q94F62 | AT4G33430 | shared LRR-RLK co-receptor | 61 | 1 | DRAFT |
| BIK1 | O48814 | AT2G39660 | RLCK to RBOHD | 54 | 0 | DRAFT |
| PBL27 | Q1PDV6 | AT5G18610 | RLCK to the MAPK cascade | 25 | 1 | COMPLETE |
| RBOHD | Q9FIJ0 | AT5G47910 | ROS burst | 28 | 2 | DRAFT |
| MPK3 | Q39023 | AT3G45640 | MAPK | 65 | 0 | COMPLETE |
| MPK6 | Q39026 | AT2G43790 | MAPK | 76 | 0 | COMPLETE |
| WRKY33 | Q8S8P5 | AT2G38470 | defence TF | 40 | 0 | COMPLETE |
| NPR1 | P93002 | AT1G64280 | SA receptor/coactivator | 107 | 0 | DRAFT |
| EDS1 | Q9SU72 | AT3G48090 | TNL signalling | 51 | 1 | DRAFT |
| PAD4 | Q9S745 | AT3G52430 | TNL signalling | 51 | 1 | DRAFT |
| RPS2 | Q42484 | AT4G26090 | CNL, AvrRpt2 | 17 | 2 | DRAFT |
| RPM1 | Q39214 | AT3G07040 | CNL, AvrRpm1/AvrB | 17 | 2 | DRAFT |
| RPS4 | Q9XGM3 | AT5G45250 | TNL, AvrRps4 | 24 | 2 | DRAFT |

Totals: 828 reviewed annotation rows, 21 proposed new ones; 6 reviews `COMPLETE`, 14 `DRAFT`.

### Populus identifier mapping

The project page has called for Populus symbols and accessions since it was scoped. The outcome
of that lookup is mostly negative, and the negative is the useful part.

| Entity | Gene model | UniProt | Status |
|--------|-----------|---------|--------|
| PtLecRLK1, G-type lecRLK mediating *Laccaria bicolor* symbiosis | Potri.T022200 (*P. trichocarpa* v3.1) | none found | blocked |
| PP2C-domain cGMP-dependent protein kinase, the one reported PtLecRLK1 interactor | `Potri.018G084900` in the paper = `POPTR_018G084900` in UniProtKB | A0A2K1WXY2 (unreviewed, 1082 aa) | reviewable |

PtLecRLK1's gene model is given as `Potri.T022200` (v3.1) by Shrestha et al. 2023
(PMID:37048154, doi:10.3390/cells12071082), which also reports the PP2C-domain PKG
`Potri.018G084900` as its only STRING interactor and supports the pairing with BiFC in poplar
protoplasts. UniProtKB
returns nothing for `Potri.T022200`, `POPTR_T022200`, `T022200` or the EnsemblPlants
cross-reference, and the *P. trichocarpa* proteome carries no `POPTR_T*` gene at all — the v3.1
scaffold models are absent from it. NCBI Protein and Nucleotide have no `PtLecRLK1` deposit, and
Ensembl Plants no longer resolves the v3.1 identifier (searches run 2026-12-30). The same query
shape resolves `POPTR_018G084900` to A0A2K1WXY2 immediately, so the PtLecRLK1 miss is a real
absence rather than a malformed query. The two spellings of the interactor are the same v3.1
locus: `Potri.018G084900` is the Phytozome form the paper uses, `POPTR_018G084900` the form that
resolves in UniProtKB. That convention is exactly why it is worth noting that no spelling of
`T022200` resolves anywhere — the miss is not a naming artefact.

Consequence: no POPTR symbol or accession can be asserted for PtLecRLK1 on the evidence to hand,
and none is asserted here. Opening a `genes/POPTR/` review for it needs the current (v4.1) gene
model and its UniProt accession resolved first, which means a Phytozome lookup behind
authentication or the authors' own sequence. The interacting PKG, by contrast, is reviewable
today, and its UniProt protein name (`protein-serine/threonine phosphatase`) says nothing about
the kinase half of the protein — a reviewable discrepancy in itself.

## Overview

Goal: Create plant-encoded biosensors that detect microbial presence and trigger programmable responses.

Two-part system:
1. **Upstream (Sense):** Detect microbial ligands via receptor proteins
2. **Downstream (Response):** Signal transduction leading to gene expression changes

## Receptor Classes (Sensing)

### Pattern Recognition Receptors (PRRs)
- Recognize P/MAMPs (pathogen/microbe-associated molecular patterns)
- Located on plasma membrane

### Receptor-Like Kinases (RLKs)
- Transmembrane proteins with extracellular ligand-binding and intracellular kinase domains
- Subtypes by extracellular domain:
  - **LRR** - Leucine-rich repeat
  - **LysM** - Lysin motif (chitin/peptidoglycan binding)
  - **Lec** - Lectin domain
  - **EGF** - EGF-like domain
  - **Mal** - Malectin domain
  - **SD** - S-domain

## Chitin Perception Pathway (Fungal Detection)

Image from: Mittendorf et al. 2024. New Phytologist. doi:10.1111/nph.20074

**Key insight:** Chitin perception is one of the earliest molecular events in plant response to both beneficial and pathogenic fungal colonization. A specific biosensor for chitin detection has NOT yet been developed - this is an engineering target for SEED.

### Receptor Complex
Upon chitin binding, **CERK1** and **LYK5** form a heterodimer.

| Receptor | Type | Function | Notes |
|----------|------|----------|-------|
| **CERK1** | LysM-RLK | Chitin receptor, kinase-active | Central signaling component |
| **LYK5** | LysM-RLK | High-affinity chitin binding | Kinase-inactive, co-receptor |
| **LYK4** | LysM-RLK | Chitin co-receptor | Redundant with LYK5 |

### Signaling Cascade

```
Chitin binding
     ↓
CERK1-LYK5 heterodimerization
     ↓
Phosphorylation + Ubiquitination
     ↓
  ┌──────────────────┬────────────────────┐
  ↓                  ↓                    ↓
Endocytosis      BIK1 activation    PBL27 activation
of LYK5/LYK4          ↓                    ↓
  ↓              NADPH oxidase       MAPK cascade
Vacuolar              ↓                    ↓
degradation     ROS burst        Transcriptional
                (O₂ → ROS)        reprogramming
```

### Key Signaling Components
| Gene | Function | Notes |
|------|----------|-------|
| **BIK1** | RLCK | Activates NADPH oxidase (RBOHD) |
| **PBL27** | RLCK | Activates MAPK cascade |
| **RBOHD** | NADPH oxidase | Produces ROS burst |
| **MPK3/MPK6** | MAPKs | Defense gene activation |

### Receptor Turnover
- LYK5 (and LYK4) undergo ubiquitination after activation
- Endocytosis removes receptors from membrane
- Vacuolar degradation attenuates signaling
- Important for signal dynamics and preventing over-activation

### Receptor-Like Proteins (RLPs)
- Similar to RLKs but lack intracellular kinase domain
- Require co-receptors for signaling

## Signaling Pathway Components

### Cytoplasmic Kinases
- **RLCKs** - Receptor-like cytoplasmic kinases
- **CDPKs** - Calcium-dependent protein kinases
- **MAPKs** - Mitogen-activated protein kinases

### ROS Production
- **NADPH oxidase** - Generates reactive oxygen species (ROS) burst
- ROS serves as both antimicrobial and signaling molecule

### Intracellular Receptors (NLRs)
- **TNL** - TIR-NBS-LRR proteins
- **CNL** - CC-NBS-LRR proteins
- **hNLRs** - Helper NLRs
- Recognize intracellular effectors from pathogens
- **EDS1-PAD4** complex - downstream of TNLs

## Transcriptional Outputs

### Immunity Pathways
- **PTI** - Pattern-Triggered Immunity responsive genes
- **ETI** - Effector-Triggered Immunity responsive genes
- **Hypersensitive response** - Programmed cell death at infection site

### Phytohormone Signaling
- **Salicylic acid (SA)** pathway
  - NPR1 - key regulator
  - TGA3 transcription factors
  - **PR genes** - Pathogenesis-related proteins
  - **SAR** - Systemic Acquired Resistance

### Mobile Signals
- N-HPA (N-hydroxypipecolic acid)
- MeSA (Methyl salicylate)
- Azelaic acid

## Key Genes/Proteins to Curate

### Receptors
| Gene | Type | Ligand | Notes |
|------|------|--------|-------|
| FLS2 | LRR-RLK | flagellin (flg22) | Bacterial detection |
| EFR | LRR-RLK | EF-Tu (elf18) | Bacterial detection |
| CERK1 | LysM-RLK | chitin | Fungal detection |
| LYK5 | LysM-RLK | chitin | Co-receptor with CERK1 |
| PEPR1/2 | LRR-RLK | AtPep peptides | Damage signals |
| BAK1 | LRR-RLK | multiple | Co-receptor |
| PtLecRLK1 | Lec-RLK | fungal signals | Populus - symbiosis |

### Signaling
| Gene | Function | Notes |
|------|----------|-------|
| BIK1 | RLCK | Central hub downstream of PRRs |
| MPK3/6 | MAPK | Defense gene activation |
| WRKY33 | TF | Defense transcription factor |
| NPR1 | SA receptor/coactivator | Master regulator of SAR |
| EDS1 | Lipase-like | TNL signaling |
| PAD4 | Lipase-like | TNL signaling |

### NLRs
| Gene | Type | Effector recognized | Notes |
|------|------|---------------------|-------|
| RPS2 | CNL | AvrRpt2 | Arabidopsis |
| RPM1 | CNL | AvrRpm1/AvrB | Arabidopsis |
| RPS4 | TNL | AvrRps4 | Arabidopsis |

## SEED Model Systems

### Populus (poplar trees)
- Target for bioenergy
- Model for perennial woody plants
- PtLecRLK1 - receptor for Laccaria bicolor symbiosis; gene model `Potri.T022200`, no UniProtKB
  accession resolvable (see [Populus identifier mapping](#populus-identifier-mapping))
- Its one reported interactor, the PP2C-domain PKG `POPTR_018G084900` (A0A2K1WXY2), is the
  reviewable entry point on the Populus side

### Bacillus velezensis EB14
- Plant growth-promoting bacteria (PGPB)
- Biocontrol agent against Sphaerulina musiva
- Produces antimicrobials: iturin A, subtulene A, fengycin

### Laccaria bicolor
- Ectomycorrhizal fungus
- Beneficial symbiont of Populus
- Small secreted proteins (effectors) regulate colonization

## Biosensor Engineering Strategies

1. **Reporter fusions** - Link defense promoters to fluorescent/luminescent reporters
2. **Synthetic receptors** - Engineer receptor specificity for novel ligands
3. **Orthogonal signaling** - Rewire outputs to custom responses
4. **Tunable systems** - Anti-CRISPR for controllable gene editing
5. **Split-intein biosensors** - Detect protein-protein interactions via reconstitution

## Split-Intein Based Biosensor System

From: Boone et al., 2025. Plant Biotechnology Journal. doi:10.1111/pbi.70523

### Principle
Detects protein dimerization events using split-intein mediated protein reconstitution.

### Components

| Component | Function |
|-----------|----------|
| **N-terminal GFP half** | Reporter fragment 1 |
| **C-terminal GFP half** | Reporter fragment 2 |
| **Split inteins** | Mediate protein splicing when brought together |
| **FKBP12** | Dimerization domain 1 (binds rapamycin) |
| **FRB domain** | Dimerization domain 2 (binds rapamycin) |
| **Rapamycin** | Small molecule inducer of dimerization |

### Mechanism
1. Two fusion proteins expressed:
   - FKBP12 - Intein(N) - GFP(N)
   - FRB - Intein(C) - GFP(C)
2. In absence of rapamycin: proteins separate, no GFP signal
3. Rapamycin addition: FKBP12-FRB dimerize
4. Intein halves brought into proximity → protein splicing
5. Functional GFP reconstituted → fluorescence output

### Key Proteins
| Protein | Source | UniProt | Notes |
|---------|--------|---------|-------|
| FKBP12 | Human | P62942 | FK506/rapamycin binding protein |
| FRB | Human mTOR | P42345 (residues 2015-2114) | FKBP-rapamycin binding domain |
| Split inteins | Various (Npu DnaE, Cfa, etc.) | - | Fast-splicing preferred |

### Applications
- Detect any protein-protein interaction by swapping FKBP12/FRB for proteins of interest
- Monitor receptor dimerization in plant cells
- Validate microbial effector-host protein interactions
- Chemical-inducible gene expression systems

## Chitin Biosensor (Engineered)

From: Boone et al., 2025. Plant Biotechnology Journal. doi:10.1111/pbi.70523

### Design
Applies the split-intein GFP system to detect chitin-induced CERK1-LYK5 heterodimerization.

### Fusion Constructs

| Construct | Components |
|-----------|------------|
| **LYK5 fusion** | LYK5 - Intein(N) - GFP(N-terminal half) |
| **CERK1 fusion** | CERK1^Y428F - Intein(C) - GFP(C-terminal half) |

**Note:** CERK1^Y428F is a kinase-dead mutant - prevents downstream signaling, isolates the dimerization readout.

### Mechanism

```
         LYK5                    CERK1^Y428F
           │                          │
     ┌─────┴─────┐              ┌─────┴─────┐
     │  Intein-N │              │  Intein-C │
     │  GFP-N    │              │  GFP-C    │
     └───────────┘              └───────────┘
           │                          │
           └──────── Chitin ──────────┘
                       ↓
              Heterodimerization
                       ↓
           Intein halves associate
                       ↓
         Protein trans-splicing
                       ↓
            Reconstituted GFP
                       ↓
              FLUORESCENCE
```

### Significance
- First specific biosensor for chitin detection in plants
- Enables real-time monitoring of fungal colonization
- Could distinguish beneficial (mycorrhizal) vs pathogenic fungi by timing/location
- Platform for engineering plant responses to fungal signals

## Plant RNA Vision - RNA Biosensor

From: Liu et al. (2025). Plant Biotechnology Journal. doi:10.1111/pbi.14612
**2025 R&D 100 Finalist**

DOE article: https://www.energy.gov/science/ber/articles/novel-biosensors-offer-vivo-rna-imaging-plants

### Principle
Detects specific RNA transcripts using ribozyme-mediated transcript splicing to reconstitute sfGFP.

### Genetic Design

Two expression cassettes:
```
Cassette 1: [35S]──[sfGFP Fragment 1]──[Ribozyme Fragment 1]──[Guide RNA 1]
Cassette 2: [35S]──[HSP]──[sfGFP Fragment 2]──[Ribozyme Fragment 2]──[Guide RNA 2]
```

### Components

| Component | Function |
|-----------|----------|
| **sfGFP Fragment 1** | N-terminal half of superfolder GFP |
| **sfGFP Fragment 2** | C-terminal half of superfolder GFP |
| **Ribozyme Fragment 1** | Split ribozyme (catalytic RNA) |
| **Ribozyme Fragment 2** | Split ribozyme complement |
| **Guide RNA 1** | Directs to target transcript (5' region) |
| **Guide RNA 2** | Directs to target transcript (3' region) |
| **35S** | Constitutive promoter (CaMV) |
| **HSP** | Heat shock promoter element |

### Mechanism

```
     sfGFP-1 ─ Ribozyme-1 ─ gRNA-1
                    │
                    ↓ (gRNA-1 binds target)
              ┌─────────────────┐
              │ Transcript Target│
              └─────────────────┘
                    ↑ (gRNA-2 binds target)
                    │
     sfGFP-2 ─ Ribozyme-2 ─ gRNA-2

                    ↓
        Guide RNAs bring ribozyme
        halves to same transcript
                    ↓
        Ribozyme assembly & activation
                    ↓
        Trans-splicing of sfGFP fragments
                    ↓
           Spliced sfGFP mRNA
                    ↓
            Translation → GFP
                    ↓
             FLUORESCENCE
```

### Key Features
- **RNA-level detection** - senses transcripts, not proteins
- **Programmable** - guide RNAs can be designed for any target transcript
- **Live imaging** - real-time visualization in living plant cells
- **Non-destructive** - monitor gene expression without killing tissue

### Applications
- Track pathogen-induced transcripts during infection
- Monitor plant defense gene activation
- Visualize hormone signaling responses
- Study RNA localization and dynamics in vivo

## RNA Biosensor Applications Across DOE/DARPA

The SEED RNA biosensor system is being extended to multiple projects:

### 1. DARPA Ag x BTO - Viral Detection in Crops

**Goal:** Early detection of viral infections in U.S. domestic agricultural crops

| Component | Description |
|-----------|-------------|
| Input | Viral RNA + capsid protein |
| Sensor | Genetically encoded biosensor in crop plants |
| Output | Fluorescence detectable by drone w/ hyperspectral camera |

- Remote sensing at field scale
- Early warning before visible symptoms
- Biosecurity application

### 2. DOE Center for Bioenergy Innovation (CBI) - Cell-Type Specificity

**Goal:** Tool for studying cell-type specific gene expression in plants

Design:
- Ribozyme halves + GFP^UV coding sequence
- Homology regions target specific cell-type transcripts
- 1) Complementation of homology arms to target RNA
- 2) Ribozyme splicing & translation → GFP^UV output

Enables single-cell resolution imaging of gene expression in tissues.

### 3. Plant-Microbe Interface (PMI) SFA - Drought Stress Response

**Goal:** Non-destructive measures of plant gene expression responsive to drought stress

Design:
- Agrobacterium-mediated plant transformation
- RNA biosensor construct: [UTR]─[biosensor]─[GFP^UV]
- In-vivo imaging under UV light

**Timing advantage of RNA biosensors:**

```
Time after stress onset (hours)
0     100    200    300    400    500    600    700
│      │      │      │      │      │      │      │
├──────┼──────┴──────┴──────┴──────┴──────┴──────┤ Stress sensed
│      ├────┤                                      Early signal transduction
│      ├──────────┤                                Gene expression changes ← RNA BIOSENSOR DETECTS HERE
│             ├──────────────┤                     Protein translation
│                  ├────────────────┤              Protein modification (PTMs)
│                       ├──────────────────────────┤ Phenotype (stomatal closure, leaf curl)
```

RNA biosensors detect stress ~100-200 hours earlier than visible phenotypes (stomatal closure, cuticle changes, new organs).

## Related Publications

- doi:10.1016/j.bidere.2025.100007 - Yang et al. 2025 - Plant synthetic biology for plant-microbe interactions
- doi:10.1111/pbi.70523 - Boone et al. 2025 - Split-intein biosensor for protein dimerization
- doi:10.1111/nph.20074 - Mittendorf et al. 2024 - Chitin perception pathway (New Phytologist)
- doi:10.1111/pbi.14612 - Liu et al. 2025 - Plant RNA Vision biosensor (R&D 100 Finalist)
- PMID:31285560, doi:10.1038/s41477-019-0469-x - Labbé et al. 2019 - a G-type lecRLK mediates the
  Populus-Laccaria bicolor symbiosis (the PtLecRLK1 paper)
- PMID:37048154, doi:10.3390/cells12071082 - Shrestha et al. 2023 - phosphoproteomics of
  engineered ectomycorrhiza; names the PtLecRLK1 gene model and its PKG interactor
- PMID:34272801, doi:10.1111/pbi.13671 - Qiao et al. 2021 - PtLecRLK1 transferred into switchgrass
- doi:10.1093/hr/uhae232 - Populus-Laccaria effectors
- doi:10.1093/hr/uhad087 - CRISPR/Cas9 gene activation in Populus
- doi:10.1016/j.copbio.2020.10.007 - Plant Biosystems Design Research Roadmap 1.0
- doi:10.1093/plphys/kiad076 - Anti-CRISPR for tunable editing
- doi:10.34133/2022/9863496 - Genetically Encoded Plant-Based Biosensors (GEPBs)

## TODO

- [x] Map genes to UniProt/TAIR IDs — all twenty Arabidopsis genes, in [Curation
  Status](#curation-status)
- [x] Review the GO annotations of the pathway components — 828 existing rows adjudicated and 21
  new terms proposed across the twenty reviews (proposals are not yet submitted upstream)
- [x] Cross-reference with Arabidopsis defense pathway annotations — covered by the per-gene
  reviews; every gene of the chitin arm (CERK1, LYK5, LYK4, PBL27, MPK3, MPK6, WRKY33) is
  reviewed
- [ ] Sign off the 14 reviews still at `status: DRAFT` — CERK1 among them, so the chitin arm is
  reviewed but not yet signed off end to end
- [ ] Identify orthologs in Populus trichocarpa — blocked for PtLecRLK1 (no UniProt accession for
  `Potri.T022200`); needs the v4.1 gene model resolved. The PKG interactor A0A2K1WXY2 is
  reviewable now
