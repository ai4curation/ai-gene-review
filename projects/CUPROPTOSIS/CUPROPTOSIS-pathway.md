---
title: "Pathway Summary: Cuproptosis (Copper-Dependent Cell Death)"
species: [human]
autolink_exclude: [CTR1, gcvH]
---

# Pathway Summary: Cuproptosis (Copper-Dependent Cell Death)

Companion to the [Cuproptosis project page](../CUPROPTOSIS.md), written after all
17 selected human genes were reviewed. It states the pathway as the reviews
actually curated it, and marks where a mechanistic step is *not* a function of any
gene in the cohort. The ontology and annotation consequences are in
[CUPROPTOSIS-ontology-gaps.md](CUPROPTOSIS-ontology-gaps.md).

## Overview

Cuproptosis is a regulated cell death driven by copper binding directly to the
**lipoyl moieties** of lipoylated tricarboxylic-acid (TCA) cycle enzymes. The
defining study showed "in human cells that copper-dependent, regulated cell death
is distinct from known death mechanisms and is dependent on mitochondrial
respiration", acting "by means of direct binding of copper to lipoylated
components of the tricarboxylic acid (TCA) cycle", which "results in lipoylated
protein aggregation and subsequent iron-sulfur cluster protein loss, which leads
to proteotoxic stress and ultimately cell death" [PMID:35298263; erratum
PMID:36356160]. The earlier identification of FDX1 as the target of the copper
ionophore elesclomol [PMID:31133756] put a mitochondrial ferredoxin upstream of
the death step, and the mechanism was placed among the regulated-cell-death
pathways soon after [PMID:35594843].

The pathway has an unusual shape for GO curation, and this is the recurring theme
of the whole cohort: **almost none of its genes perform cuproptosis.** The
reactive species is copper; the lipoylation enzymes build the moiety copper
attacks; the lipoylated enzymes are the thing attacked. Loss of any of them
confers resistance, which is necessity, not participation. Only the threshold-
setting regulators act *on* the process.

## Pathway architecture

```mermaid
flowchart TD
    subgraph Threshold["Copper handling: sets the death threshold"]
        CTR1["SLC31A1 / CTR1: copper importer<br/>GO:0005375 - raises sensitivity"]
        ATOX["ATOX1: cytosolic Cu-I chaperone<br/>GO:0016531"]
        A7A["ATP7A: P-type Cu-I exporter<br/>GO:0140581 - Menkes"]
        A7B["ATP7B: P-type Cu-I exporter<br/>GO:0140581 - Wilson"]
    end

    subgraph Trigger["Trigger: mitochondrial copper reduction"]
        FDX1N["FDX1: matrix 2Fe-2S ferredoxin<br/>Cu-II to Cu-I; promotes lipoylation"]
        FDX2N["FDX2: paralog, dedicated to ISC/CoQ<br/>does NOT substitute"]
    end

    subgraph Lipoylation["Lipoylation machinery: builds the copper bait"]
        LIPT2N["LIPT2: octanoyl transfer to GCSH<br/>GO:0033819"]
        LIASN["LIAS: lipoyl synthase, radical SAM<br/>GO:0016992"]
        LIPT1N["LIPT1: lipoyl transfer from GCSH to E2<br/>no exact GO MF"]
    end

    subgraph Targets["Lipoylated targets: what copper binds"]
        DLATN["DLAT: PDH E2, lipoyl domain<br/>GO:0004742 - aggregation effector"]
        PDHN["PDHA1 + PDHB: E1 alpha/beta<br/>contribute to GO:0004739"]
        DLDN["DLD: E3, reoxidizes the lipoyl group<br/>GO:0004148"]
        GCSHN["GCSH: lipoylated H-protein<br/>lipoyl carrier"]
    end

    subgraph Execution["Execution: proteotoxic stress"]
        AGG["Cu-I-bound lipoylated DLAT oligomerizes"]
        FES["Fe-S cluster proteins destabilized and lost"]
        DEATH["GO:0160119 cuproptosis"]
    end

    subgraph Regulators["Regulators and specificity controls"]
        MTF1N["MTF1: metal-responsive TF<br/>metallothionein buffering - protective"]
        GLSN["GLS: glutaminase - sensitivity modifier"]
        CDKN2AN["CDKN2A: sensitivity modifier"]
    end

    CTR1 -->|raises labile Cu| FDX1N
    ATOX -->|buffers / delivers Cu| A7A
    ATOX --> A7B
    A7A -->|lowers labile Cu| FDX1N
    A7B -->|lowers labile Cu| FDX1N

    LIPT2N --> GCSHN
    GCSHN --> LIPT1N
    LIASN --> GCSHN
    LIPT1N --> DLATN
    DLDN -.->|E3 of the same complexes| DLATN
    PDHN -.->|same complex| DLATN

    FDX1N -->|required for lipoylation| LIASN
    FDX1N -->|Cu-II to Cu-I| AGG
    DLATN --> AGG
    AGG --> DEATH
    FDX1N -->|Fe-S protein loss| FES
    FES --> DEATH

    MTF1N -->|GO:7770152 negative regulation| DEATH
    GLSN -.->|modifier| DEATH
    CDKN2AN -.->|modifier| DEATH
    FDX2N -.->|no rescue: specificity control| FDX1N

    classDef exec fill:#f8d7da,stroke:#842029
    classDef prot fill:#d1e7dd,stroke:#0f5132
    class AGG,FES,DEATH exec
    class MTF1N,A7A,A7B prot
```

## Stage by stage

### 1. Copper handling sets the threshold

Copper entry and export bound the labile pool available to reach mitochondria.
The reviews curate these as ordinary copper-transport biology, not as cell-death
genes:

- **SLC31A1** (CTR1) — `GO:0005375` copper ion transmembrane transporter activity
  as its core function, with `GO:0015677` copper ion import accepted on multiple
  IDA rows; the generic `GO:0035434` copper ion transmembrane transport rows were
  marked `TOO_GENERAL` once import and plasma-membrane transport were asserted.
- **ATOX1** — `GO:0016531` copper chaperone activity (core), delivering Cu(I) to
  the exporters; the older `GO:0016530` metallochaperone activity row was
  `MODIFY`ed to the copper-specific child.
- **ATP7A** / **ATP7B** — both core-annotated `GO:0140581` P-type monovalent
  copper transporter activity. These are the clinically anchored ends of the
  threshold: ATP7B loss causes copper overload (Wilson disease) and ATP7A loss
  causes copper deficiency (Menkes disease).

Nothing in this tier touches the death machinery. Their relevance to cuproptosis
is that they set how much Cu(I) is available, which is an upstream physiology
statement, not a process role.

### 2. FDX1 is the trigger — and the pathway's hardest annotation problem

FDX1 is the strongest genetic dependency in the defining screens and the target
of elesclomol [PMID:31133756]. The review gives it two curated core functions,
both `GO:0009055` electron transfer activity:

1. the classical adrenodoxin shuttle to steroidogenic P450s
   (`GO:0006700` C21-steroid hormone biosynthetic process), and
2. a matrix ferredoxin that binds LIAS and drives de novo protein lipoylation
   (`GO:0009249` protein lipoylation).

Its third documented activity — reducing Cu(II) to Cu(I) — has **no curated core
function and no GO annotation**, because the only matching GO molecular function,
`GO:0008823` cupric reductase (NADH) activity, is defined as
"2 Cu2+ + NADH = 2 Cu+ + H+ + NAD+" and FDX1 is not an NADH-dependent reductase.
See the [ontology-gaps page](CUPROPTOSIS-ontology-gaps.md).

**FDX2** is the control that makes the trigger claim specific: the paralog is the
dedicated ferredoxin for iron-sulfur cluster assembly and ubiquinone biosynthesis
and does not substitute for FDX1 here. Its review removed the P450 electron
transport chain row (`GO:0140647`) that FDX1 legitimately carries, which is
exactly the paralog separation the cohort needed.

### 3. The lipoylation machinery builds the bait

Lipoylation is a three-step pathway on an H-protein intermediate, and the reviews
curate each step at a different level of ontology fit:

- **LIPT2** — `GO:0033819` lipoyl(octanoyl) transferase activity, accepted on
  IBA, IEA, ISS and TAS rows; octanoyl-GCSH is the entry point.
- **LIAS** — `GO:0016992` lipoate synthase activity with `GO:0051539`
  4Fe-4S cluster binding and `GO:1904047` SAM binding, the radical-SAM sulfur
  insertion step [PMID:36281303].
- **LIPT1** — transfers the finished lipoyl group from GCSH to the E2 subunits.
  The generic `GO:0017118` lipoyltransferase activity rows were marked
  `MARK_AS_OVER_ANNOTATED` (that term covers ligation of *free* lipoate, which the
  human enzyme does not do), and the review proposes a new term,
  *lipoyl-GcvH:protein N-lipoyltransferase activity*, instead.
- **GCSH** — the lipoyl carrier that the machinery loads. Its review adds an IC
  row for `GO:0140104` molecular carrier activity and proposes
  *lipoyl-dependent carrier activity*; a pathogenic-variant study supports its
  moonlighting role beyond glycine cleavage [PMID:36190515].

Loss of any of these confers cuproptosis resistance. The cohort treats that as
a resistance phenotype of removing the substrate, not as participation in death.

### 4. The lipoylated targets are the substrate, not the executioner

- **DLAT** — the PDH E2 subunit, core-annotated `GO:0004742`
  dihydrolipoyllysine-residue acetyltransferase activity on IDA rows. Its
  copper-induced oligomerization is the hallmark readout of cuproptosis, but the
  aggregating protein is the *target* of the chemistry, so the reviews keep
  acetyltransferase activity as its molecular function and do not invent an MF
  for aggregating.
- **PDHA1** / **PDHB** — `contributes_to` `GO:0004739` pyruvate dehydrogenase
  (acetyl-transferring) activity as E1 alpha and beta.
- **DLD** — the shared E3 (`GO:0004148`), reviewed across 89 rows because it
  serves the pyruvate, 2-oxoglutarate, branched-chain and oxoadipate complexes as
  well as the glycine cleavage system.
- **GCSH** — lipoylated H-protein of the glycine cleavage system.

### 5. Execution has no gene of its own

The death step is copper chemistry acting on a protein: Cu(I)-bound lipoylated
DLAT oligomerizes, Fe-S cluster proteins are destabilized and lost, and the
combined proteotoxic stress kills the cell [PMID:35298263]. No gene product in
the cohort catalyses this, which is why the cuproptosis module models it as a
process-level execution node rather than as a new molecular function, and why
`GO:0160119` cuproptosis is not annotated to the lipoylation or TCA genes here.

### 6. Regulators are the one place a cuproptosis term belongs

- **MTF1** is the clear case. It drives metallothionein expression, so removing
  it collapses the copper-buffering system and lets endogenous copper kill the
  cell — shown by loss of function in three independent human systems
  [PMID:42579622, PMID:41420103, PMID:43002217]. Its review therefore proposes
  the cohort's only cuproptosis annotation: a `NEW` IMP row on `GO:7770152`
  negative regulation of cuproptosis, alongside `NEW` rows for `GO:0071280`
  cellular response to copper ion and `GO:0106219` zinc ion sensor activity.
  MTF1 does not execute cuproptosis and is not a substrate of it; it sets the
  sensitivity by controlling the sequestering machinery, which is what a
  regulation term asserts.
- **GLS** and **CDKN2A** are sensitivity modifiers from the screens. Neither
  review proposes a cuproptosis term: a modifier hit alone does not identify a
  regulatory activity directed at the death process, and both genes have
  well-supported primary functions (glutaminase; CDK inhibition and senescence)
  that the screen phenotype does not displace.

## What the reviews cover

All 17 selected genes are reviewed, 793 annotation rows in total.

| Gene | UniProt | Tier | Rows | Curated core molecular function |
|------|---------|------|------|---------------------------------|
| FDX1 | P10109 | trigger | 25 | `GO:0009055` electron transfer activity (two contexts) |
| FDX2 | Q6P4F2 | specificity control | 32 | `GO:0009055` electron transfer activity |
| LIPT2 | A6NK58 | lipoylation | 14 | `GO:0033819` lipoyl(octanoyl) transferase activity |
| LIAS | O43766 | lipoylation | 21 | `GO:0016992` lipoate synthase activity |
| LIPT1 | Q9Y234 | lipoylation | 25 | proposed *lipoyl-GcvH:protein N-lipoyltransferase activity* |
| DLD | P09622 | lipoylated complexes (E3) | 89 | `GO:0004148` dihydrolipoyl dehydrogenase (NADH) activity |
| DLAT | P10515 | target / effector | 45 | `GO:0004742` dihydrolipoyllysine-residue acetyltransferase activity |
| PDHA1 | P08559 | target | 40 | contributes to `GO:0004739` pyruvate dehydrogenase (acetyl-transferring) activity |
| PDHB | P11177 | target | 33 | contributes to `GO:0004739` pyruvate dehydrogenase (acetyl-transferring) activity |
| GCSH | P23434 | target / lipoyl carrier | 29 | `GO:0140104` molecular carrier activity; proposed *lipoyl-dependent carrier activity* |
| SLC31A1 | O15431 | copper handling | 77 | `GO:0005375` copper ion transmembrane transporter activity |
| ATOX1 | O00244 | copper handling | 36 | `GO:0016531` copper chaperone activity |
| ATP7A | Q04656 | copper handling | 116 | `GO:0140581` P-type monovalent copper transporter activity |
| ATP7B | P35670 | copper handling | 62 | `GO:0140581` P-type monovalent copper transporter activity |
| MTF1 | Q14872 | regulator | 34 | `GO:0001228` DNA-binding transcription activator activity, RNA polymerase II-specific; `GO:0106219` zinc ion sensor activity |
| GLS | O94925 | modifier | 36 | `GO:0004359` glutaminase activity |
| CDKN2A | P42771 | modifier | 79 | `GO:0004861` cyclin-dependent protein serine/threonine kinase inhibitor activity |

Action totals across those rows: 436 ACCEPT, 120 KEEP_AS_NON_CORE, 101 REMOVE,
81 MODIFY, 23 MARK_AS_OVER_ANNOTATED, 19 TOO_GENERAL, 7 NEW, 6 UNDECIDED. The
REMOVE count is dominated by bare `GO:0005515` protein binding rows and by
ATP7A's over-propagated electronic annotations, not by contested cuproptosis
claims.

## Therapeutic framing

Copper ionophores (elesclomol, disulfiram-copper) exploit the pathway by raising
mitochondrial Cu(I) in cells that depend on mitochondrial respiration and carry
high lipoylation; chelators block it. That makes FDX1 level and lipoylation status
the natural susceptibility markers, and it makes the copper-handling tier
(SLC31A1 up, ATP7A/ATP7B down) a predictor of sensitivity rather than a set of
death genes. The reviews keep that distinction: ionophore-sensitivity data informs
the project narrative but was not used to annotate death processes to transporters.

## References

- Tsvetkov P et al. (2022) *Science* — definition of cuproptosis [PMID:35298263;
  erratum PMID:36356160]
- Tsvetkov P et al. (2019) *Nat Chem Biol* — FDX1 as the elesclomol target
  [PMID:31133756]
- Cobine PA, Brady DC (2022) *Mol Cell* — mechanism review [PMID:35594843]
- Tang D, Chen X, Kroemer G (2022) *Cell Res* — "Cuproptosis: a copper-triggered
  modality of mitochondrial cell death", the second xref on the `GO:0160119`
  definition [PMID:35354936]
- Warui DM et al. (2022) *ACS Bio Med Chem Au* — human lipoyl synthase catalytic
  activity in the presence of NFU1 [PMID:36281303]
- Pathogenic GCSH variants and the moonlighting H-protein [PMID:36190515]
- MTF1 as a cuproptosis buffer: [PMID:42579622], [PMID:41420103],
  [PMID:43002217]
