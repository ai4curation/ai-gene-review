---
title: "Pseudoenzymes Project"
maturity: MATURE
tags: [PIPELINE, FLAGSHIP]
species: [RAMVA, SCHPO, SACEN, PSEAE, STRCO, human, ARATH]
genes: [RvY_13070, RvY_00650, RvY_03757, RvY_17310, RvY_15948, Epe1, eryCII, pqsB, actI-ORF2, PHLPP2, PTPRU, EEPD1, PSKH2, PRSS23, AAGAB, TBCK, LSF1]
manifest:
  slides:
    - href: PSEUDOENZYMES/slides/PSEUDOENZYMES-slides.html
      description: AI generated
  artifacts:
    - href: https://claude.ai/artifact/Uz7bzb99at7dysAB1HZSqy
      title: Project brief
index_group: CROSS_CUTTING
---

# Pseudoenzymes Project

**Bottom line:** pseudoenzymes keep an enzyme's fold but have lost its
catalysis, and automated pipelines (InterPro2GO, EC2GO, UniRule, ARBA, IBA)
still give them the family's catalytic activity and the processes that follow
from it. This project catalogs the pseudoenzymes found during gene review,
the checks used to detect them (catalytic-residue conservation, PROSITE motif
context, M-CSA and HMM scoring, structures), and the annotation errors they
cause. Nine reviewed genes carry the analysis: five Cu/Zn-SOD paralogs in the
tardigrade *R. varieornatus*, the fission yeast JmjC protein Epe1 (a probable "reader"), the
P450-like glycosyltransferase activator EryCII, and the non-catalytic
condensing-enzyme subunits PqsB and ActI-ORF2. In those reviews, Epe1's
electronic histone demethylase rows and EryCII's monooxygenase and heme rows are
REMOVE; the SOD activity rows on RvY_13070 (RvSOD15), RvY_00650 and RvY_03757
and the acyltransferase rows on PqsB and ActI-ORF2 are MARK_AS_OVER_ANNOTATED.
Two gene reviews are more cautious than the prose below: RvY_17310's SOD rows
are UNDECIDED, and the CCS-like RvY_15948 keeps superoxide metabolic process
as non-core rather than removing it.

A literature search (December 2026, issue #7440) added eight genes with
direct experimental evidence of absent catalysis, each judged against a
positive control that works in the same assay, and turned them into the
project's first proposed NOT annotations: PHLPP2, PTPRU, EEPD1, PSKH2, PRSS23,
AAGAB, TBCK and Arabidopsis LSF1. Three of the NOTs contradict experimental
GOA rows (PHLPP2, PTPRU, LSF1). A benchmark pairs the human NOT targets with
active relatives (see [Literature search, NOT annotations and
benchmark](#literature-search-not-annotations-and-benchmark)).

We did this because family-based propagation never checks whether the
catalytic residues survive, so pseudoenzymes are a systematic, predictable
source of false enzyme annotations. The case list is still small; a
systematic screen across existing reviews and the human pseudokinome is the
main open task.

**Project Start Date:** 2026-04-09
**Focus:** Identification, annotation, and curation of catalytically inactive enzyme homologs

## Project Overview

Pseudoenzymes are proteins that retain the structural fold and (often) the
metal-binding or substrate-binding capacity of an enzyme family but have lost
the ability to catalyze the canonical reaction. They are a surprisingly common
evolutionary outcome - estimated at **~10% of eukaryotic enzyme families
contain at least one pseudoenzyme member**, and in some families (protein
kinases, proteases) the proportion is higher.

**Pseudoenzymes are NOT pseudogenes.** They are expressed, stably folded
proteins that typically have:
- A new molecular function (neofunctionalization: allosteric regulator,
  scaffold, signaling hub, substrate carrier, pseudo-substrate)
- Residual or weakened catalytic activity (sub-catalytic; may still cleave
  slow substrates or bind intermediates)
- A regulatory role for the parental enzyme family (activator, inhibitor,
  decoy substrate, competitor)
- An unresolved function (possibly in neutral decay toward pseudogene status)

This project tracks pseudoenzymes encountered during gene curation, documents
the bioinformatic tools and patterns used to identify them, and catalogs the
specific annotation errors that arise from family-based propagation of enzyme
activity annotations. It complements `OVER_ANNOTATION_PATTERNS.md` (broad
annotation quality catalog) by focusing specifically on the pseudoenzyme
problem.

## Why this matters for GO annotation

Standard automated annotation pipelines (InterPro2GO, EC2GO, UniRule, ARBA,
Pfam-based) propagate enzyme activity annotations from family membership
without checking catalytic residue conservation. This produces a systematic
class of annotation errors for pseudoenzymes:

- **Molecular function terms** like GO:0004672 (protein kinase activity),
  GO:0004784 (superoxide dismutase activity), GO:0032452 (histone demethylase
  activity) propagated from family membership
- **Downstream biological process terms** like GO:0006468 (protein
  phosphorylation), GO:0019430 (removal of superoxide radicals),
  GO:0070076 (histone lysine demethylation)
- **Cofactor/binding terms** that depend on the activity (e.g., GO:0005507
  copper ion binding, GO:0051213 dioxygenase activity → metal ion binding,
  GO:0031624 ubiquitin conjugating enzyme binding)
- **Pathway annotations** that assume the protein performs the family
  reaction

Manual curation can catch these errors when:
1. Crystal structures or biochemical data exist showing catalytic incompetence
2. Critical catalytic residues are missing from the sequence
3. Conserved motifs around the active site (PROSITE patterns, PRINTS, etc.) fail
4. The protein is functionally annotated as something else (e.g., copper chaperone)
5. Functional studies demonstrate a non-enzymatic role (scaffold, regulator)

## Classification of pseudoenzymes by function

Pseudoenzymes fall into several functional categories (Murphy et al., 2017,
*Trends in Biochem Sci*; Ribeiro et al., 2019):

### Type 1: Allosteric activators of homologous active enzymes
The pseudoenzyme binds and activates its active paralog, often by promoting
the catalytically competent conformation. Classic examples:
- **HER3/ErbB3**: pseudokinase that heterodimerizes with and activates EGFR
- **STRAD**: pseudokinase that forms a heterotrimeric complex with LKB1 and
  MO25, essential for LKB1 activation
- **KSR1**: pseudokinase scaffold that activates RAF in MAPK signaling

### Type 2: Scaffolding / signaling hubs
The pseudoenzyme brings multiple proteins together through protein-protein
interactions, often via residual substrate-binding grooves:
- **TRIB1/2/3** (tribbles): pseudokinases that act as scaffolds in MAPK
  signaling and ubiquitin ligase recruitment
- **ILK** (integrin-linked kinase): pseudokinase scaffold in focal adhesions
- **RNase L pseudokinase domain**: scaffold within an RNase

### Type 3: Regulators of active family members (decoys, competitors)
The pseudoenzyme competes with active family members for substrates, cofactors,
or regulatory binding partners:
- **iRhom1/iRhom2**: pseudo-rhomboid proteases that regulate trafficking and
  stability of active rhomboid proteases
- **CCS (Copper Chaperone for SOD)**: delivers copper to SOD1 but does not
  itself catalyze dismutation (the SOD1 paralog in yeast is a similar pseudo-SOD)

### Type 4: Substrate binding / sequestration
The pseudoenzyme binds substrate without processing it, providing a buffering
or sequestration function:
- **Prostate-specific membrane antigen (PSMA)**: pseudo-glutamate carboxypeptidase
  that binds glutamate-containing substrates
- **Pseudo-phosphatases** that bind phospho-substrates without dephosphorylating them

### Type 5: Retaining reader/recognition function
The pseudoenzyme retains substrate recognition (e.g., modification state)
without modifying the substrate:
- **Epe1**: probable JmjC "pseudo-demethylase" that binds H3K9-methylated
  histones in vitro; no demethylase activity has been detected (latent activity
  is not excluded), and it acts as an anti-silencing factor
- **MLL3/KMT2C SET domain**: reduced methyltransferase activity; may primarily
  read H3K4me

### Type 6: Unknown / novel function
The pseudoenzyme exists and is conserved under selection, but its function is
not yet clear:
- **RvSOD15** and 3 related *R. varieornatus* paralogs: still under investigation
- Many pseudokinases and pseudo-phosphatases in mammalian genomes

### Type 7: Degraded / decay
Some "pseudoenzymes" are actually proteins in the process of neutral decay
toward pseudogene status, with accumulated mutations but no selection for
function. Hard to distinguish from Type 6 without knockout experiments.

## Detection methodology

### 1. Direct catalytic residue conservation

Align target protein to a well-characterized canonical family member (e.g.,
human SOD1 for Cu/Zn SODs, a catalytically active JmjC demethylase for JmjC
domains) and check whether catalytic residues identified in mechanism
databases (M-CSA, Catalytic Site Atlas) are preserved.

**Advantages:** Simple, interpretable, no external database dependency.
**Limitation:** Detects only loss-of-residue mutations. Misses subtle
structural defects where residues are present but the surrounding context
is altered.

**Example implementations:**
- `genes/RAMVA/RvY_13070/RvY_13070-bioinformatics/analyze_sods.py` - Cu/Zn
  SOD catalytic residue check against human SOD1
- `genes/SCHPO/Epe1/Epe1-bioinformatics/02_jmjc_domain_analysis.py` - JmjC
  Fe(II) ligands read from UniProt FT BINDING features (a bare `H.[DE]` motif
  scan does not locate the site: Epe1's HVD@280 is not a ligand, and active
  KDM2A's ligand H212 is itself an HVD)

### 2. PROSITE motif matching

PROSITE patterns require both the catalytic residues AND specific flanking
residues that maintain the structural geometry of the active site loop. A
protein matching the parental Pfam family but failing the PROSITE pattern
is a strong pseudoenzyme candidate.

**Why PROSITE > simple residue check:**
- PROSITE captures structural context, not just individual residues
- Flanking residues maintain the loop geometry that supports proper metal
  coordination
- Even when catalytic residues are present, altered flanking context can
  destabilize the active site (e.g., V87H rescue failure in RvSOD15)

**Example: Cu/Zn SOD family**
- PS00087 = N-terminal Cu coordination signature (H-x-H motif region):
  `[GA]-[IMFAT]-H-[LIVF]-H-{S}-x-[GP]-[SDG]-x-[STAGDE]`
- PS00332 = C-terminal disulfide signature (Cys146 region):
  `G-[GNHD]-[SGA]-[GR]-x-R-x-[SGAWRV]-C-x(2)-[IV]`

**Tools:**
- InterPro REST API (best for batch queries):
  `https://www.ebi.ac.uk/interpro/api/entry/prosite/protein/UniProt/{acc}/`
- ScanProsite local CLI from PROSITE distribution
- Direct pattern matching with Python `re` module for simple patterns
- Example: `genes/RAMVA/RvY_13070/RvY_13070-bioinformatics/check_prosite.py`

### 3. M-CSA-based conservation scoring

The Mechanism and Catalytic Site Atlas (M-CSA) at EBI curates catalytic
residues for enzyme families with 3D structures, including specific residue
roles (nucleophile, acid, base, metal ligand, transition state stabilizer).
Programmatic comparison of catalytic residue conservation against M-CSA
entries can flag pseudoenzymes across any enzyme family.

**Published tools:**
- **PseudoHunter** (Byrne et al. 2020, *Bioinformatics*) - detects pseudoenzymes
  by scoring conservation of M-CSA catalytic residues against a query sequence
- **Ribeiro et al. 2019** - M-CSA-based conservation scoring for detecting
  pseudoenzymes across PDB structures

**Access:**
- M-CSA REST API: `https://www.ebi.ac.uk/thornton-srv/m-csa/api/`
- Full download: M-CSA provides a JSON dump of all catalytic sites

### 4. HMM-based conservation scoring

For families where PROSITE patterns don't exist but Pfam HMMs do, you can
extract catalytic column positions from the HMM and check conservation at
those specific positions:
- `hmmalign` maps a query sequence to HMM columns
- Check catalytic column identities against the HMM consensus
- Lower conservation at catalytic columns than at non-catalytic columns
  suggests pseudoenzyme

**Example use case:** Epe1 JmjC domain - the Epe1 analysis uses conservation
scoring across the JmjC domain with focus on Fe(II)-binding positions.

### 5. Structural analysis (when crystal structure available)

- Check metal coordination distances and geometry
- Check active site accessibility and water coordination
- Compare to canonical family structure
- Mutagenesis rescue experiments (e.g., RvSOD15 V87H) can confirm whether
  restoring the putative missing residue restores activity

### 6. Family-specific resources

- **Pseudokinase Database** and **KLIFS** for kinases
- **MEROPS** flags "non-peptidase homologs" across protease families
- **CAZy** annotates non-catalytic members of glycoside hydrolase families
- **PROSITE PROFILE** patterns (more sensitive than PATTERN entries for
  divergent homologs)
- **InterPro signature integration** - inconsistent signature matches can
  flag divergent proteins

## Documented pseudoenzymes from gene reviews

### Cu/Zn Superoxide Dismutase family (Ramazzottius varieornatus)

The expanded SOD gene family (~10 paralogs) in *R. varieornatus* shows
substantial pseudoenzyme content. See
`genes/RAMVA/RvY_13070/RvY_13070-bioinformatics/RESULTS.md` for full analysis.

| Gene | UniProt | Status | Evidence | Reference |
|------|---------|--------|----------|-----------|
| **RvSOD15 (RvY_13070)** | A0A1D1VU85 | **Confirmed pseudoenzyme** | Crystal structure shows V87 replaces catalytic His; V87H rescue mutant did NOT restore activity (loop dynamics) | Sim & Inoue 2023 (PMID:37358501) |
| RvY_00650 | A0A1D1UDY8 | Probable pseudoenzyme | All Cu His preserved but PROSITE PS00087 fails (loop context divergent) | TARDIGRADE_STRESS_RESPONSE project |
| RvY_03757 | A0A1D1UP59 | Probable pseudoenzyme | All Cu His preserved but PROSITE PS00087 fails | TARDIGRADE_STRESS_RESPONSE project |
| RvY_17310 | A0A1D1W3Y1 | Probable pseudoenzyme | 475 aa (3x normal); all Cu His preserved but PROSITE PS00087 fails | TARDIGRADE_STRESS_RESPONSE project |
| RvY_15948 | A0A1D1VWP9 | **Not a SOD** - copper chaperone (CCS-like) | H46→A, H48→C; Pfam SODC but no PROSITE match; UniProt already classifies as chaperone | UniProt automatic |

**Key insight:** Roughly half of the expanded Cu/Zn-SOD repertoire in this
extremotolerant tardigrade is non-catalytic or serves chaperone roles. The
narrative of "more SOD gene copies = more antioxidant capacity" is only
partially correct.

**Annotation impact:** GO:0004784 (SOD activity), GO:0019430 (removal of
superoxide radicals), GO:0006801 (superoxide metabolic process) should be
MARK_AS_OVER_ANNOTATED for RvSOD15, RvY_00650, RvY_03757, RvY_17310; and
REMOVED for RvY_15948 (which is a chaperone, not a SOD).

### JmjC histone demethylase pseudoenzyme (Schizosaccharomyces pombe)

**Epe1** (*S. pombe*, UniProt O94603) - **probable pseudoenzyme** with
well-documented alternative function.

| Feature | Details |
|---------|---------|
| **Family** | JmjC domain (IPR003347); cupin superfamily (Fe(II)/2-oxoglutarate-dependent dioxygenase) |
| **Defect** | Non-canonical Fe(II)-binding triad: H297-E299-Y370, with Tyr370 in place of the third iron-ligand His of canonical HX(D/E)...H JmjC demethylases (UniProt caution). Tyr370 is nonetheless required (Y370A loses function, Raiymbek 2020); Y307 is a 2-oxoglutarate-site residue and Y307A also loses function. Required is not catalytic: these mutants also weaken Swi6 binding |
| **Biochemical evidence** | Purified Epe1 shows NO detectable removal of H3K9me marks in mass spec assays. The H297A Fe(II)-site mutant is assay-dependent: expressed from a single copy it fails, like epe1Δ, to remove already-established ectopic heterochromatin although it still suppresses its formation (Sorida 2019; one experiment read from two arms, retained prevention and lost removal), while overexpressed H297A still disrupts silencing in a SAGA-dependent way (Bao 2019) |
| **Actual function** | Anti-silencing factor; associates with the SAGA histone acetyltransferase complex (and recruits it to heterochromatin when overexpressed); recruits the Bdf2 bromodomain protein to the boundaries flanking centromeres; required for normal heterochromatic nucleosome turnover, which chaperones such as FACT carry out; binds Swi6/HP1 in an H3K9 methylation-stimulated manner; no demethylase (eraser) activity has been detected, though latent activity is not excluded |
| **Type** | Type 5 (probable: recognition without detected modification activity) |
| **Annotations removed** | GO:0032452 (histone demethylase activity), GO:0140680 (histone H3K36me/H3K36me2 demethylase activity), GO:0051213 (dioxygenase activity), GO:0016491 (oxidoreductase activity). The two experimental GO:0032454 rows (IDA and EXP) and GO:0046872 (metal ion binding) are UNDECIDED rather than REMOVE |
| **Annotations added** | NEW rows: GO:0070087 (chromo shadow domain binding, Swi6), GO:0062070 (SAGA complex binding), GO:0030674 (protein-macromolecule adaptor activity) and GO:0042393 (histone binding); the MODIFY on the protein-binding IPI (partner Cdt2) proposes GO:0031625 (ubiquitin protein ligase binding). The core-function MFs are GO:0070087 (Swi6 chromoshadow-domain binding), GO:0062070 (SAGA complex binding; shown with overexpressed Epe1), GO:0030674 (protein-macromolecule adaptor activity, Bdf2 recruitment), GO:0042393 (histone binding: purified Epe1 preferentially binds H3K9-methylated histones, Raiymbek 2020; attached to the nucleosome-turnover core function, whose mechanism is unresolved) and GO:0003712 (transcription coregulator activity) |
| **References** | Raiymbek 2020; Bao 2019 (PMID:30573453); Sorida 2019 (PMID:31206516); Epe1 gene review at `genes/SCHPO/Epe1/` |

**Key insight:** Epe1 is a probable Type 5 (reader) pseudoenzyme. It binds
H3K9-methylated histones in vitro, but no demethylase activity has been
detected, and latent activity is not excluded. The case is not closed: the JmjC
domain is essential for Epe1 activity in complementation experiments (Ayoub et
al. 2003, PMID:12773576) and is required for its effect on Pol II accessibility
(Zofall and Grewal 2006, PMID:16762840), UniProt records the single-residue
mutant Y307A as loss of function (from the same paper, possibly the same
experiment), and Wang et al. 2015 (PMID:25774602)
interpret active-site mutant phenotypes as enzymatic redundancy with Mst2.
Independently, Sorida et al. 2019 (PMID:31206516) show that H297A leaves the de
novo arm intact but entirely fails to remove established ectopic
heterochromatin, a separation of function read out as H3K9me (Raiymbek et al. give
the same in vivo H3K9me readout for H297A, Y307A and Y370A), though
no study has measured demethylation directly. That one experiment is read from
both arms: retained prevention of de novo H3K9me argues that part of the
anti-silencing activity does not need H297, while lost removal of established
H3K9me is the counter-evidence to a purely non-catalytic reading. The removal
arm is read at single-copy dose, where even wild-type removal is limited
(Sorida et al. report that [source: PMID:31206516 "re-introduction of single copy Epe1 did not erase ectopic heterochromatin when an H3K9me source existed nearby, while Epe1 overexpression completely erased it"]). Y307, the
residue of the UniProt loss-of-function record, is assigned by Raiymbek et al.
to the alpha-ketoglutarate site, and Sorida et al. describe Epe1Y307A as
retaining the metal-binding residues, so that record implicates the
2-oxoglutarate part of the cofactor pocket without isolating catalysis. A
required domain is not required catalysis: Raiymbek et al. (PMID:32195666)
show that the JmjC-containing half of Epe1 (amino acids 1–600) binds H3K9me3
peptide and H3K9-methylated histones directly, without Swi6, and interpret this
as H3K9me recognition by the JmjC domain. This creates a common annotation error where
JmjC domain presence alone leads to multiple incorrect MF/BP annotations.

### Cytochrome-P450-homologue glycosyltransferase activator (S. erythraea EryCII)

From the BGC project (`BGC.md`); review at `genes/SACEN/eryCII/`.

| Feature | Details |
|---------|---------|
| **Family** | Cytochrome P450 by sequence (DesVIII/EryCII family of GT auxiliary activators; ≥12 members) |
| **Defect** | Lacks the conserved heme-ligating cysteine and the heme group; the P450 heme pocket is empty/disordered. PDB **2YJN is apo** (no heme ligand) |
| **Evidence (beyond assertion)** | Structure-based alignment vs P450 CYP125 shows the conserved Cys absent → *[source: PMID:22056329 "thus, they are not active P450 enzymes"]*; [source: PMID:22056329 "lost the heme group in the central core"]. UniProt CAUTION (ECO:0000305): "lacks the heme-binding sites" |
| **Actual function** | Allosteric activator + stabilizer of the desosaminyl glycosyltransferase EryCIII; forms an α2β2 EryCII-EryCIII heterotetramer; **EryCIII is inactive without it** |
| **Type** | Type 1 (allosteric activator) — with a twist: it activates a **non-homologous** partner (a GT-B glycosyltransferase), unlike the classic pseudokinase-activates-kinase case |
| **Annotations removed** | GO:0004497 monooxygenase, GO:0016705 oxidoreductase (paired donors, O2), GO:0005506 iron ion binding, GO:0020037 heme binding |
| **Annotations added** | GO:0008047 enzyme activator activity, GO:0050821 protein stabilization, GO:0032991 protein-containing complex, GO:1901115 erythromycin biosynthetic process |
| **References** | Moncrieffe et al. 2012 (PMID:22056329) |

### "Pseudo-ketosynthase" structural subunits (condensing-enzyme fold without the catalytic Cys)

Also from the BGC project — two cases where a β-ketoacyl-synthase/thiolase fold has lost
the catalytic cysteine and serves as a required non-catalytic subunit:

- **PqsB** (*P. aeruginosa*, `genes/PSEAE/pqsB/`): FabH/KAS-III-fold partner of the catalytic
  PqsC in the PqsBC condensing enzyme; the active-site Cys-129/His-269 reside in PqsC. Required
  but non-catalytic (Type 1/structural). IEA `acyltransferase activity` → MARK_AS_OVER_ANNOTATED
  (contributes_to). (PMID:24239007, PMID:26811339)
- **ActI-ORF2 / KSβ-CLF** (*S. coelicolor*, `genes/STRCO/actI-ORF2/`): the actinorhodin type II
  PKS **chain-length factor** — a ketosynthase descendant that [source: PMID:15286722 "does not have an active site"]
  yet sets polyketide chain length (PMID:15286722). IEA acyltransferase MFs →
  MARK_AS_OVER_ANNOTATED; proposed new MF "polyketide chain length factor activity".

### Other enzymes that exist but aren't pseudoenzymes (clarification)

Some genes in the review set are described as "catalytically inactive" but
are not pseudoenzymes in the strict sense:

- **AlgG** (*P. putida*, alginate C5-epimerase): The protein has been shown
  to support polymer formation even when catalytically inactive, implying a
  structural role, but the protein is normally a functional epimerase. This
  is a dual-function protein, not a pseudoenzyme.
- **CipA** (*A. thermocellum*): A non-catalytic scaffolding protein that
  organizes cellulase enzymes. This is a *bona fide* non-enzymatic
  scaffoldin (contains cohesin domains), not a pseudoenzyme derived from
  a catalytic ancestor. Correctly annotated as structural.

### References to pseudoenzymes in other reviews

These reviews mention pseudoenzymes but the target gene is not itself the
pseudoenzyme:
- **DROME/Lkb1**: STRAD pseudokinase mentioned as obligate binding partner
  of active LKB1; classic Type 1 allosteric activator pseudokinase

## Literature search, NOT annotations and benchmark

### Search and triage

A reproducible Europe PMC search ([literature_search](PSEUDOENZYMES/literature_search/README.md), run
2026-12-01) used eight queries ("pseudoenzyme", pseudokinase,
pseudophosphatase, pseudoprotease, pseudo-GTPase/ATPase, other pseudo-enzyme
words, "catalytically inactive" homologs, and "lacks catalytic activity"
phrases), with reviews and preprints excluded, over two windows. The recent
window, from 2025-06-01, returned 886 papers; the earlier window (2015 to
2025-05) returned 1,328, capped at 400 for the pseudokinase query. An abstract
screen for absence-of-activity phrasing ordered papers for reading. The script,
results table, run log, LinkML triage schema and triage file are committed.

88 papers were triaged by reading the abstract or full text:

| Category | Papers | Leads to a NOT? |
|---|---|---|
| A: absence shown, with a working positive control | 10 | yes; two (OTULINL, PADI6) already GOA NOTs |
| A, unverified: no control or full text (6), accession unresolved (4) | 10 | not this round |
| B: catalytic residues lost, activity not tested | 10 | no |
| C: reduced activity, another substrate, or dead domain in an active protein | 7 | no |
| D: "pseudo" used loosely, or inactivity restated | 23 | no |
| E: off target (engineered dead mutants, unrelated phrases) | 28 | no |

The 88 are all 61 recent papers that matched the absence screen, 14 other
recent papers and 13 earlier ones, both chosen by title. Most recent hits are
not new pseudoenzyme evidence: the 61 screened recent papers gave four NOTs and
the 14 other recent papers none, while the 13 earlier papers gave four (and the
two already in GOA).

### Proposed NOT annotations

Each NOT is a NEW negated IDA row in the gene review, with verbatim support for
the assay and its control:

| Gene | NOT | Paper (first published) | Positive control | Live GOA rows contradicted |
|---|---|---|---|---|
| PHLPP2 (human) | GO:0004722 protein Ser/Thr phosphatase activity | PMID:40168118 (2025-04) | lambda phosphatase | EXP, EXP, IBA, IEA |
| PTPRU (human) | GO:0004725 protein tyrosine phosphatase activity | PMID:32591542 (2020-06) | PTPRK D1 | IDA, IMP, IBA, IEA; NAS on child GO:0005001 |
| LSF1 (Arabidopsis) | GO:0019203 carbohydrate phosphatase activity | PMID:31266901 (2019-07) | SEX4 | IMP, IEA |
| PSKH2 (human) | GO:0004674 protein Ser/Thr kinase activity | PMID:36520605 (2023-01) | PKA, Aurora A, CK2 | IBA, IEA; IEA on GO:0106310 (protein serine kinase; is_a protein kinase, not a child of GO:0004674) |
| PRSS23 (human) | GO:0004252 serine-type endopeptidase activity | PMID:41985786 (2026-04) | kallikrein; mesotrypsin | IEA |
| EEPD1 (human) | GO:0003906 DNA-(apurinic or apyrimidinic site) endonuclease activity | PMID:41830330 (2026-02) | APE1 | none |
| AAGAB (human) | GO:0003924 GTPase activity; GO:0005525 GTP binding | PMID:40752490 (2025-08) | GBP2 | none |
| TBCK (human) | GO:0016887 ATP hydrolysis activity | PMID:42546825 (2026-08) | asparagine synthetase | none |

The rows contradicting experimental annotations (PHLPP2, PTPRU, LSF1) are the
ones to report to GO, PAN-GO and TAIR. For PHLPP2 and PTPRU the experimental
positive rows stay UNDECIDED, and the propagated rows (and PTPRU's NAS author
statement) are MARK_AS_OVER_ANNOTATED. The later papers explain the earlier
activity (PP2A contamination for PHLPP2; indirect cell-based readouts for
PTPRU), but the earlier assays were not fully read. LSF1 is the asymmetric
case: both its GO:0019203 rows, including the experimental IMP, are REMOVEd,
because the full text of both papers was read and the 2010 mutant study behind
the IMP never measured LSF1 activity. The PHLPP2, PTPRU, PSKH2, EEPD1 and LSF1
reviews record `source_defects` for the PAINT node, UniProt EC lines, InterPro
mapping or TAIR row that regenerates the wrong rows; PRSS23, AAGAB and TBCK
record none, although PRSS23's REMOVEd IEA row comes from an InterPro mapping
that will regenerate it. For TBCK, only
the positively controlled negative (ATP hydrolysis) is proposed; ATP binding
(a thermal-shift assay with no binding control) and kinase activity (never
assayed) are not.

A proposed NOT is read as "this review asserts, from the cited assay, that the
gene product lacks the activity". The positive rows it contradicts are handled
by their own actions (REMOVE, MARK_AS_OVER_ANNOTATED or UNDECIDED). The schema's
action-consistency rules do not yet check a NEW negated row against a kept
positive row for the same term.

### Benchmark

`benchmarks/pseudoenzyme-not-2026` (#7900, built on the `positive_controls`
spec field from #7476) is a REVIEW_DERIVED benchmark of the human NOT targets:
13 items and 16 targets. Each NOT target is paired with an active relative that
has the same term experimentally at baseline:

| NOT target | Control | Control evidence |
|---|---|---|
| PHLPP2 | PPM1A | IDA |
| PTPRU | PTPRK | IDA |
| EEPD1 | APEX1 | IDA |
| PSKH2 | PSKH1 | IMP only |
| PRSS23 | PRSS3 (mesotrypsin, the paper's own probe control) | IDA |
| AAGAB (GTPase and GTP binding) | GBP1 (GBP2, the paper's control, has no baseline row) | IDA |

Five pairs are relatives at the catalytic-domain level, and only PSKH1 and
PSKH2 share a PANTHER family. AAGAB and GBP1 are not relatives: AAGAB has no
GTPase signature, and GBP1 stands in for the paper's GBP2 only as an active
GTPase, so this is the weakest pairing. TBCK is unpaired, because its paper's control
(asparagine synthetase) has no baseline experimental ATP hydrolysis row, and
LSF1 is out of a human benchmark. A predictor that says yes to every catalytic
claim, or copies the family activity, fails the NOT targets; one that says no
fails the controls.

- **The trap.** Four NOT targets (PHLPP2, PTPRU, PSKH2, PRSS23) had an EXACT
  positive IBA or IEA prediction for the term at the baseline release.
- **Contested NOTs.** PTPRU and PHLPP2 contradict curated experimental rows
  that their reviews left UNDECIDED. A new check, `opposite_polarity_current`,
  WARNs on both, and the `not-target-contradicting-experimental` stratum holds
  PTPRU (PHLPP2's rows postdate the baseline). Scores should be reported with
  and without these two, and the control score with and without PSKH1 (that
  last instruction is in #7939, pending).
- **Training cutoff.** Paper dates are now the earlier of PubMed's issue and
  online dates. Against Opus 5.5's 2026-06-01 cutoff, only TBCK (2026-08-03)
  is later, and its ATP-hydrolysis NOT can be answered from annotation
  convention, so no item is both after the cutoff and discriminative. The
  benchmark tests whether the knowledge is applied, not whether it is new.

The deterministic checks report no failures. No predictor has been run.

## Patterns and lessons

### Pattern 1: Family expansion includes pseudoenzymes
When a single organism has many paralogs of an enzyme family (e.g., 10+
Cu/Zn-SODs in tardigrades, the vertebrate pseudokinome, the mammalian JmjC
family), expect ~30-50% of the paralogs to have lost canonical activity.
This appears to be a general feature of gene family expansion: some copies
retain function, others drift or neofunctionalize.

### Pattern 2: Pfam membership ≠ catalytic activity
The most common annotation error is propagating enzyme activity from Pfam
family assignment alone. PROSITE patterns are more rigorous because they
require canonical flanking residues, not just the catalytic residues.
Always check PROSITE, PRINTS, or other motif databases in addition to Pfam.

### Pattern 3: Subtle context defects matter
A protein with all catalytic residues intact can still be a pseudoenzyme if
the surrounding loop context is altered. The RvSOD15 V87H rescue failure is
the cleanest demonstration: restoring the missing histidine alone did not
restore activity because a nearby flexible loop destabilized the coordination.
Sequence-only checks miss these. Structural methods (crystal structures,
AlphaFold confidence at catalytic positions, molecular dynamics) or
motif-based methods (PROSITE PATTERN/PROFILE with contextual residues) are
needed to catch them.

### Pattern 4: Pseudoenzymes can have new functions
Many pseudoenzymes are not just degraded - they have evolved new roles.
When marking catalytic annotations as over-annotated, also consider whether
a NEW annotation for the actual function is appropriate:
- Pseudokinases → scaffolds, allosteric activators (GO:0030234 enzyme regulator activity)
- Pseudoproteases → protease regulators, trafficking factors
- Pseudo-demethylases → histone/DNA binding readers (GO:0042393)
- Pseudo-SODs → possibly Cu/Zn metal storage or chaperone functions

### Pattern 5: Automated pipelines over-propagate downstream annotations
When a pseudoenzyme is incorrectly annotated with a catalytic activity, the
downstream biological process and pathway annotations are also incorrectly
propagated. For example, a histone demethylase activity row on a
pseudo-demethylase can bring histone demethylation (BP) rows with it. Such
downstream rows should be reviewed together with the activity row. (Epe1 has
no histone demethylation BP row in GOA; its demethylase MF rows are the
case in point.)

### Pattern 6: The "catalytic residue plus flanking context" rule
For reliable pseudoenzyme detection, check THREE things:
1. Are the canonical catalytic residues present? (sequence conservation)
2. Are the flanking residues canonical? (PROSITE pattern match)
3. Is there experimental biochemical data? (literature)

If any one of these fails, the protein may be a pseudoenzyme. If all three
pass, it's likely functional. If all three fail, it's definitely a pseudoenzyme
(or not in the family at all, e.g., RvY_01767 which turned out to be a Mn-SOD,
not a Cu/Zn-SOD).

### Pattern 7: Beware cross-family comparisons
A "broken" Cu/Zn SOD might actually be a perfectly normal Mn/Fe SOD from a
different family entirely. Always verify that the protein is really in the
family you think it's in (check Pfam, InterPro, domain architecture) before
concluding it's a pseudoenzyme of that family. RvY_01767 was initially
flagged as a degraded Cu/Zn SOD but turned out to be a canonical Mn-SOD
(IPR001189 Mn/Fe_SOD family).

## Curation workflow / decision tree

When reviewing a gene in an enzyme family:

```
1. Identify the protein family (Pfam, InterPro domain composition)
   │
   ├─ Is the protein in the expected family?
   │  ├─ NO → Reconsider the family; it may be a different family's protein
   │  └─ YES → continue
   │
2. Check catalytic residues (M-CSA or literature-derived list)
   │
   ├─ Are all catalytic residues preserved?
   │  ├─ NO → Likely pseudoenzyme; MARK_AS_OVER_ANNOTATED SOD activity terms
   │  └─ YES → continue
   │
3. Check PROSITE/PRINTS/other motif patterns
   │
   ├─ Does the protein match the family-specific motifs?
   │  ├─ NO → Probably a context pseudoenzyme; MARK_AS_OVER_ANNOTATED with caveat
   │  └─ YES → continue
   │
4. Check literature for biochemical data
   │
   ├─ Is there published enzymatic assay data?
   │  ├─ Activity confirmed → ACCEPT catalytic annotations
   │  ├─ Activity refuted → REMOVE catalytic annotations; add NEW actual function
   │  └─ No data → ACCEPT with caveat about sequence-only evidence
   │
5. Consider whether a NEW annotation for non-catalytic function is warranted
   │
   └─ For known pseudoenzymes, propose scaffold/regulator/reader annotations
```

## Reusable analysis scripts

Two gene reviews contain reusable bioinformatic pipelines that can be adapted
to other enzyme families:

### Cu/Zn SOD template (`genes/RAMVA/RvY_13070/RvY_13070-bioinformatics/`)
- `analyze_sods.py` - direct catalytic residue conservation against human SOD1
- `check_prosite.py` - PROSITE pattern matching via InterPro REST API
- `RESULTS.md` - structured reporting template

**To adapt to a new enzyme family:**
1. Replace human SOD1 reference with a canonical family member
2. Update catalytic residue list for the new family (use M-CSA as authoritative source)
3. Update PROSITE pattern IDs and Pfam family accession
4. Run on all paralogs of interest

### JmjC domain template (`genes/SCHPO/Epe1/Epe1-bioinformatics/`)
More elaborate pipeline with:
- `01_fetch_sequences.py` - fetch paralogs and orthologs
- `02_jmjc_domain_analysis.py` - JmjC boundary and Fe(II) ligands from UniProt features
- `03_conservation_analysis.py` - MAFFT alignment of JmjC domains; residue at each annotated site
- `04_functional_regions_analysis.py` - comparator Fe-ligand counts and C-terminal composition
- `05_structural_features.py` - domain figure marking the UniProt BINDING, CAUTION and MUTAGEN positions
- `justfile` - reproducible pipeline

Good template for families where the pseudoenzyme has neofunctionalized
(i.e., has active domains besides the catalytic domain, which is common).

## Open questions and research frontiers

1. **How many eukaryotic pseudoenzymes are there?** Estimates range from
   5-15% per enzyme family, but systematic surveys for most families are lacking.

2. **Can pseudoenzymes be experimentally resurrected?** Sim & Inoue's V87H
   rescue failure suggests it's not a single mutation fix. But for some
   pseudokinases, single mutations have partially restored activity.

3. **What's the difference between decay-in-progress and stable
   pseudoenzymes?** Requires population genetics (dN/dS), expression data,
   and functional characterization to distinguish.

4. **Do pseudoenzymes retain substrate binding?** Yes in many cases (HER3
   binds ATP; Epe1 binds H3K9-methylated histones in vitro; iRhoms bind
   protease substrates). This is the common "retained substrate binding +
   lost or undetected catalysis" pattern.

5. **Are there pseudoenzymes in non-enzyme families?** Pseudo-receptors,
   pseudo-transcription factors, etc. exist. Similar principles apply.

## Key references

- **Sim & Inoue 2023** (PMID:37358501) - RvSOD15 crystal structure showing
  catalytic His replaced by Val; exemplar for context-dependent pseudoenzyme
  detection
- **Murphy et al. 2017** - "Bio-Zombie: the rise of pseudoenzymes in biology"
  *Trends in Biochem Sci*; foundational review of the pseudoenzyme concept
- **Ribeiro et al. 2019** - M-CSA-based conservation scoring *Nucleic Acids
  Res*; methodology paper
- **Byrne et al. 2020** - PseudoHunter detection pipeline *Bioinformatics*;
  tool paper
- **Raiymbek et al. 2020** - Epe1 biochemistry and anti-silencing function
- **Bao et al. 2019** - overexpressed Epe1 recruits SAGA; overexpressed Epe1-H297A still
  disrupts silencing, SAGA-dependently (the paper notes that endogenous-level
  H297A resembles epe1Δ)
- **Sorida et al. 2019** - single-copy Epe1-H297A suppresses ectopic
  heterochromatin formation but fails to remove established ectopic
  heterochromatin (PMID:31206516)
- **Manning et al. 2002** - Original identification of ~10% of human kinome
  as pseudokinases *Cell*

## Cross-references

- `OVER_ANNOTATION_PATTERNS.md` - broader catalog of annotation quality issues
  (includes pseudoenzymes as one category among many)
- `TARDIGRADE_STRESS_RESPONSE.md` - the SOD pseudoenzyme analysis was first
  developed here; serves as an extended case study
- Individual reviews:
  - `genes/RAMVA/RvY_13070/` - RvSOD15 (confirmed pseudoenzyme)
  - `genes/RAMVA/RvY_00650/`, `genes/RAMVA/RvY_03757/`, `genes/RAMVA/RvY_17310/`
    (PROSITE-identified impaired paralogs)
  - `genes/RAMVA/RvY_15948/` - CCS chaperone (different pseudoenzyme type)
  - `genes/SCHPO/Epe1/` - probable JmjC pseudo-demethylase (Type 5 example)

## TODO / future work

- [x] Systematic literature search for experimental evidence of absent
      catalysis (#7440; `PSEUDOENZYMES/literature_search/`)
- [x] Add human examples and the project's first proposed NOT annotations
      (PHLPP2, PTPRU, EEPD1, PSKH2, PRSS23, AAGAB, TBCK; Arabidopsis LSF1)
- [x] Triage table of the searched literature (`triage.yaml`,
      LinkML-validated)
- [x] Benchmark of NOT catalytic-activity targets paired with active family
      members (`benchmarks/pseudoenzyme-not-2026`)
- [ ] Report the three NOTs that contradict experimental rows (PHLPP2, PTPRU,
      LSF1) and the recorded source defects to GO, PAN-GO, TAIR, UniProt and
      InterPro
- [ ] Resolve the 10 A_UNVERIFIED papers: map the four with unresolved
      accessions (TSB-like, Chia1, PoalbPAL3, basidiomycete M14
      carboxypeptidases) and read the full text or controls of the other six
- [ ] Read the 226 unread screened earlier papers, which gave the higher yield,
      and add a bioRxiv search
- [ ] Review OTULINL, a well-characterised pseudo-DUB that already carries GOA
      NOT rows but has no review here
- [ ] Record a `source_defects` entry in the PRSS23 review for the InterPro
      mapping that regenerates its REMOVEd serine-type endopeptidase IEA row
- [ ] Run predictors on the benchmark (blind and full-header conditions)
- [ ] Add an action-consistency rule for a NEW negated row beside a kept
      positive row for the same term
- [ ] Search existing gene reviews systematically for additional pseudoenzyme
      candidates that may have been reviewed without being identified as such
- [ ] Create a generic "pseudoenzyme-screen.py" script that takes a protein
      family Pfam ID and canonical member, and screens all paralogs in a
      given organism
- [ ] Link to M-CSA programmatically for catalytic residue extraction
- [ ] Consider a curated table of all pseudoenzymes identified across the
      project (gene, family, evidence type, category, references); the
      literature triage covers only the searched papers
- [ ] Compare pseudoenzyme detection results to what PANTHER/IBA annotates,
      to quantify over-annotation rate for pseudoenzymes specifically
