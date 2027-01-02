---
title: Human Proteostasis Network
maturity: IN_PROGRESS
tags: [BIOLOGY_DOMAIN, FLAGSHIP]
species: [human]
priority: high
scope: Full Proteostasis Consortium workbook and manuscripts; unfolded protein binding is a sub-use case
sidecars:
  priority_genes: PROTEOSTASIS/priority_genes.tsv
  review_batches: PROTEOSTASIS/review_batches.tsv
  review_history: PROTEOSTASIS/review-history.md
  mapping_sets_dir: PROTEOSTASIS/mappings
  tests_dir: PROTEOSTASIS/tests
  reports_dir: PROTEOSTASIS/reports
  upb_genes: UNFOLDED_PROTEIN_BINDING/genes.csv
related_projects:
  - UNFOLDED_PROTEIN_BINDING.md
  - RIBOSOME_QUALITY_CONTROL.md
  - INTEGRATED_STRESS_RESPONSE.md
  - ER_PHAGY.md
external_sources:
  - Human Proteostasis Network Annotation 4.3.11 workbook (release 2026-04-17)
  - Survey of the Human PN MS1 Translation Folding Transport
  - Survey of the Human PN MS2 ALP
  - Survey of the Human PN MS3 UPS
manifest:
  slides:
    - href: PROTEOSTASIS/slides/PROTEOSTASIS-slides.html
      description: AI generated
  artifacts:
    - href: https://claude.ai/artifact/X5CfsBDy2fmRP57wscyizk
      title: Project brief
index_group: MAMMAL
autolink_exclude: [APC, Cul1]
description: How the Proteostasis Consortium's map of human proteostasis genes relates to GO, and what reviewing GO annotations against it found
---

# Human Proteostasis Network and GO

The Proteostasis Consortium has built an expert map of the human genes that
make, fold, move and destroy proteins. The Gene Ontology (GO) describes what
individual gene products do. This page explains how the two fit together: what
the Proteostasis Network (PN) resource is, how we connected it to GO, and what
we learned when we reviewed GO annotations for proteostasis genes with the PN
map alongside.

**In brief**

- The PN resource places 3,123 human genes into 4,000 roles in a five-level
  taxonomy. It is a curated membership list, not a set of GO annotations, and
  it contains no GO identifiers.
- We decided, for each of the 2,029 PN taxonomy nodes, whether it corresponds
  to a GO term (477 do), is only context for one (96), or has no GO
  equivalent (1,456).
- Applying those mappings to every gene in each node and comparing the result
  with current human GO annotations gives 900 gene–term pairs that GO does
  not yet have.
- Reviewing 371 PN genes against the literature showed that those
  candidates must be checked gene by gene: a family-level PN node often
  includes inactive or divergent members. The same reviews found errors in
  existing GO annotations, ontology gaps, and a small number of errors in the
  PN workbook.
- Parts of the PN are ordered stages and causal chains, especially in
  autophagy. That content fits GO-CAM models better than individual GO
  annotations. Existing GO-CAMs for autophagy initiation and ribosome quality
  control line up well with the PN, but core machines such as ER targeting,
  ERAD and the chaperone cycles have no human GO-CAM. Most of these now have a
  pathway module in this repository.

The batch-by-batch review log is kept separately in
[review history](PROTEOSTASIS/review-history.md). The
[completeness audit](PROTEOSTASIS/completeness-audit-2026-12.md) of December 2026
records how much of the PN has been mapped, reviewed and modelled, and what to do next.

## 1. The Proteostasis Network resource

### What the Consortium is trying to do

*Proteostasis* (protein homeostasis) is the balance of protein synthesis,
folding, trafficking, quality control and degradation that keeps the proteome
functional. Its failure is a feature of ageing and of neurodegenerative,
metabolic and many other diseases. The proteostasis network is the set of
cellular machines that maintain it: ribosomes and their quality-control
factors, chaperones, organelle import and quality-control systems, the
ubiquitin–proteasome system and the autophagy–lysosome pathway.

The Proteostasis Consortium's goal is to **define this network operationally**:
to list its components and say what role each plays, so that the network can
be studied as a system, for example by asking which parts change in a disease
or tissue. Before this work the network was described loosely, and different
groups counted anywhere from about 2,000 components upward.

### What they produced

- **The PN annotation workbook** (we use release 4.3.11, dated 2026-04-17). One
  row per gene per role: 4,000 rows for 3,123 genes. Most genes (2,482) have a
  single role; 323 appear in more than one branch.
- **Three survey manuscripts**, one per part of the network:
  MS1, translation, folding and organelle-specific systems
  ([bioRxiv 2022.08.30.505920](https://www.biorxiv.org/content/10.1101/2022.08.30.505920));
  MS2, the autophagy–lysosome pathway (ALP);
  MS3, the ubiquitin–proteasome system (UPS).

### How they built it

The authors started from candidate lists drawn from GO, Reactome, KEGG, UniProt
and InterPro, then reviewed them by hand and placed each gene in their own
taxonomy. So GO was an *input* to the PN, not its output format, and the papers
describe the PN taxonomy as a complement to vocabularies such as GO.

Each row carries a path through five levels:

| Level | Distinct labels | What it usually describes | Example |
|-------|------:|---------------------------|---------|
| Branch | 9 | Compartment or major system | `Cytonuclear proteostasis`, `Autophagy-Lysosome Pathway` |
| Class | 33 | Role in proteostasis (in ALP, a stage of autophagy) | `Chaperone`, `E3 ubiquitin and UBL ligases` |
| Group | 277 | A system, complex or pathway module | `HSP70 system`, `TRAP complex component` |
| Type | 676 | A more specific role, family or complex membership | `HSP70 nucleotide exchange factor` |
| Subtype | 536 | A structural family or domain class | `BAG domain family`, `KCTD type` |

The counts are distinct labels. The same label can sit under several
parents (`Chaperone` appears in five branches, for example), so the taxonomy
has more nodes, 2,029, than it has labels; the GO mapping below is made per
node.

A complete path reads, for example,
`Cytonuclear proteostasis → Chaperone → HSP70 system → HSP70 nucleotide exchange factor → BAG domain family`
for BAG1.

The supporting evidence differs by branch:

| Branch | Rows | Evidence in the workbook |
|--------|-----:|--------------------------|
| Autophagy–lysosome pathway | 1,048 | Free-text notes on 1,004 rows and literature references on 1,002 |
| Ubiquitin–proteasome system | 1,693 | Signature domains on 1,416 rows, auxiliary domains on 994, literature references on 1,335 |
| The other seven branches | 1,259 | Membership only: no row-level references or domains, and a note on a single row |

These workbook figures come from the `workbook` command of
[pn_review_action_counts.py](PROTEOSTASIS/scripts/pn_review_action_counts.py).

## 2. Why the PN cannot simply be loaded into GO

A GO annotation states that a particular gene product has a particular
function, location or role in a process, backed by evidence for that gene. A
PN row states that a gene belongs to a part of the proteostasis system. These
are different kinds of claim:

- **Levels mix different kinds of thing.** A branch is closer to a location, a
  class to a function, and a subtype to a protein family or domain. GO keeps
  molecular function, biological process and cellular component apart, and
  has no place for "family membership".
- **Inclusion is often by family or domain.** In the UPS branch especially,
  genes are included because they have a RING, BTB or WD40 domain. GO requires
  evidence that the gene product does the thing, and many family members do
  not.
- **Regulators and participants sit together.** A PN node can hold both the
  enzyme that performs a step and proteins that regulate it. GO distinguishes
  "involved in X" from "regulation of X".
- **Many nodes describe the proteostasis system itself**, such as staging
  labels like `Autophagophore initiation and elongation`, which are useful for
  systems analysis but are not statements GO makes about genes.

So the PN is valuable to GO as a **map of where to look** and as a **cross-check**,
not as a source of annotations to import wholesale.

## 3. How we connected the PN to GO

We worked in three steps, keeping the PN's own taxonomy intact.

**Step 1: map each PN node to GO.** For every one of the 2,029 nodes in the
release, a curator recorded one of three outcomes:

| Outcome | Nodes | Meaning |
|---------|------:|---------|
| Mapped | 477 | The node corresponds to a GO term that can be suggested for its genes |
| Context only | 96 | Related to a GO term, but too broad to suggest that term for each gene |
| No mapping | 1,456 | The node is a family, domain or systems label with no GO counterpart |

Most nodes have no mapping, by design: they carry information GO does not try
to represent. The mappings are in the per-branch files linked under
[Resources](#resources).

**Step 2: project the mappings onto genes and compare with GO.** Each mapped
term was proposed for every gene under its node, and the result was compared
with the current human GO annotations (GOA):

| Comparison with GOA | Gene–term pairs |
|---------------------|----------------:|
| Already annotated with that exact term | 1,928 |
| Already annotated with a more specific term | 551 |
| More specific than the gene's current annotation | 282 |
| GO has a related "regulation of" annotation | 30 |
| Not in GO | 588 |
| No GO annotations available for the gene | 33 |

About 73% of the projected pairs are already in GO, which is a useful sign
that the PN and GO broadly agree. The 900 pairs that are more specific than GO,
regulation-related or not in GO are *candidates* for review, not annotations.

**Step 3: review genes against the literature, with the PN alongside.** For 371
PN genes, chosen branch by branch (chaperones, co-translational quality
control, ER proteostasis, cullin–RING ubiquitin ligases, selective autophagy
receptors), every existing GO annotation was reviewed against the published
evidence following GO curation guidelines. Each PN candidate term was added
only when the gene's own evidence supported it. Finally, each gene's PN row,
the node mapping, the projected terms and the GO review were compared side by
side to find disagreements ([gene-by-gene cross-check](PROTEOSTASIS/phase1-review.md)).

## 4. What we found

### 4.1 The PN and GO mostly agree

Well-characterised genes sit where both resources expect them. The small heat
shock proteins CRYAA and CRYAB, the TRAP translocon subunits SSR1 and SSR2,
the ribosome-collision factor EDF1, the CUL3 adaptor KCTD11 and the ERAD
factor BCAP31 are examples where the PN placement, the GO annotations and the
literature tell the same story. All 33 human genes in the
[unfolded protein binding](UNFOLDED_PROTEIN_BINDING.md) set are in the PN.

### 4.2 Family-level PN nodes over-reach when applied to every member

The most common disagreement was structural. When a PN family or group node
is mapped to a molecular function, projecting that function onto every member
reaches inactive, divergent or accessory proteins. The reviews usually made
the right call for the individual gene; the fix belongs in how the node is
mapped.

| PN node | GO term mapped to the node | Members it should not reach | How the mapping handles them |
|---------|----------------------------|-----------------------------|-----------------------------------|
| Protein disulfide isomerases (ER) | `GO:0003756` protein disulfide isomerase activity | non-catalytic ERP27 and ERP29 (both carry a curated NOT annotation); the reductases TXNDC11, TXNDC16 and DNAJC10; the oxidases ERO1A/B | all excluded, with AGR3, TXNDC12, CASQ1 and CASQ2 |
| small HSP (cytonuclear) | `GO:0044183` protein folding chaperone | HSPB3, HSPB7, HSPB8, HSPB9, which hold unfolded proteins but do not refold them | the node is now context only, so it no longer projects to genes |
| J-domain containing HSP70 cochaperone | `GO:0030544` Hsp70 protein binding | DNAJB13 (radial spoke), DNAJC11 (MICOS), DNAJC14 and others with no HSP70 evidence | DNAJB13, DNAJC14, DNAJC11 and DNAJC27 excluded, each on its own branch's node |
| Peptidyl-prolyl isomerases (cytonuclear) | `GO:0003755` peptidyl-prolyl cis-trans isomerase activity | catalytically dead CWC27, AIP and AIPL1 | all three excluded |
| N-glycosylation system | `GO:0006487` protein N-linked glycosylation | glycan-trimming enzymes (MAN1B1, EDEM1–3) and glycan-reading lectins (CANX, CALR, LMAN1/2) | both excluded, through the `Lectin chaperone` and `N-glycan processing` child nodes |
| Cul1–Cul5 substrate receptor and adaptor nodes | `GO:1990756` ubiquitin-like ligase-substrate adaptor activity | domain-only members (ABTB3, AHR, ARNT, ANKFY1) and the APC/C inhibitors FBXO5/EMI1 and FBXO43/EMI2 | all excluded: the APC/C inhibitors through the ZBR-type ZnF F-box subtype, AHR and ARNT through their complex type, and ABTB3, ANKFY1 and KCTD18 by gene |
| Transmembrane protein import (ER) | was `GO:0044743` protein transmembrane import into intracellular organelle | all EMC subunits, which insert membrane proteins rather than import soluble ones | the node now maps to `GO:0045048` protein insertion into ER membrane |

Exceptions are recorded per node as `excluded_subjects` in the
[mapping files](#resources); 52 nodes carry them. A related case is the
`Ribosome-associated QC` group, which would have projected `GO:0006515`
protein quality control for misfolded or incompletely synthesized proteins
onto negative regulators such as OTUD3 and USP21; it is now marked context
only, so it no longer projects to genes.

A PN suggestion was also sometimes *less* precise than what GO already had:
TOMM20 already had the route-specific mitochondrial import term, HSPA8's
chaperone-mediated autophagy annotation is better supported than the suggested
aggrephagy, and the evidence for RAB7A favours autolysosome maturation over the
fusion step.

**Rule of thumb:** a PN-derived molecular function is reliable for the
canonical, catalytic members of a node and needs checking for everyone else. A
quick safeguard is to look for an existing NOT annotation before applying a
family function.

### 4.3 Problems found in existing GO annotations

Across the 371 genes, 15,366 existing GO annotations were reviewed (counted on
2026-12-31).

- 2,961 (19%) were the uninformative term *protein binding*. Of these, 1,109
  were recommended for removal and 791 marked as over-annotations, in favour of
  a specific function; 879 were kept as peripheral, 165 replaced with a
  specific term, 9 left undecided and 8 accepted.
- Of the other 12,405, 11,037 were confirmed (6,933 as core functions, 4,104
  as valid but peripheral). About one in ten, 1,187, needed change: 635 were
  judged over-annotations, 467 were replaced with a more accurate term, and 85
  were recommended for removal. 129 were left undecided and 52 marked too
  general.
- 140 annotations were proposed as new.

These counts come from
the `actions` command of
[pn_review_action_counts.py](PROTEOSTASIS/scripts/pn_review_action_counts.py). The
recurring patterns:

- **Adaptor annotated as enzyme.** F-box proteins in SCF ubiquitin ligases
  recruit substrates; the catalytic RING is in RBX1. Many carried "ubiquitin
  protein ligase activity", which was corrected to *ubiquitin-like
  ligase-substrate adaptor activity* (`GO:1990756`). Similar corrections were
  made for RING-less TRIM proteins and pyrin (MEFV).
- **Pseudoenzymes given the family activity.** UBAC2 is an inactive rhomboid
  but had inherited serine endopeptidase activity by phylogenetic propagation.
- **Implausible locations from automated pipelines.** For example,
  mitochondrial intermembrane space on the cytosolic autophagy receptor NBR1.
- **Pathway bleed-through.** The ERAD ubiquitin ligases RNF5 and RNF185 carried
  "transmembrane transport" and "ER mannose trimming" from the pathways they
  act in, not from what they do.
- **Generic "protein binding".** Autophagy receptors carry many uninformative
  protein-binding annotations (70 on SQSTM1, 33 on OPTN, 14 on NBR1); the
  informative function is *autophagy cargo adaptor activity* (`GO:0160247`).

Some problems trace to a specific upstream record and are recorded as reports
to the responsible resource. The table lists the four wrong-gene cases, at the
confidence shown: a confirmed case asks for the row to be fixed, a probable one
asks the resource to check it. Five more reviews report other kinds of
upstream error, all as probable or suspected: a wrong term (GIGYF1) and a wrong
evidence code (SRPRB) in Complex Portal, wrong qualifiers on IBA rows (RUBCN,
UVRAG), and one other UniProt issue (GBA1).

| Gene | Annotation | Problem | Resource | Confidence |
|------|-----------|---------|----------|------------|
| VTI1A | voluntary musculoskeletal movement | The cited paper identifies a VAMP1 mutation and does not mention VTI1A | UniProt | confirmed |
| ERLIN2 | plasma membrane | Inherited from a disease fusion protein (ERLIN2–FGFR1) rather than native ERLIN2 | Reactome | confirmed |
| FKBP4 | mitochondrion | The cited paper may concern FKBP5 (FKBP51) rather than FKBP4 | UniProt | probable |
| COP1 | Golgi membrane | Transferred from a rat record whose evidence may concern the COPI coat, a name clash | RGD | probable |

### 4.4 Gaps in the Gene Ontology

Some PN nodes describe real biology for which GO has no term. These were
recorded as proposals for new terms rather than forced into a broad existing
one:

- **autophagic lysosome reformation**, the regeneration of lysosomes from
  autolysosomes (proposed in the reviews of PIP5K1B, SPG11, ZFYVE26 and
  AP5M1);
- **ATG8-family protein deubiquitination** (UCHL1, USP10);
- **lysosomal proton channel inhibitor activity** (LAMP1, acting on TMEM175);
- **holdase chaperone activity**, binding unfolded proteins to prevent
  aggregation without refolding them (small HSPs), a function GO currently
  cannot express after its older term was retired.

The exercise also showed the reverse: several apparently missing terms already
exist, such as *mitochondrion autophagosome adaptor activity* (`GO:0140580`),
*autophagy cargo adaptor activity* (`GO:0160247`) and *lysophagy*
(`GO:0062093`). Checking the ontology carefully before proposing a term matters.

### 4.5 Issues in the PN workbook

A few points to feed back to the PN authors:

- **RUBCNL (PACER)**: the row's note says it inhibits Vps34 activity, apparently
  copied from the Rubicon (RUBCN) row; PACER is a positive regulator.
- **AATF** is placed in the pre-60S (large subunit) complex, but the evidence
  places it in the small-subunit processome.
- **ABCF2** is keyed to an unreviewed accession (A0A090N7X1) rather than the
  reviewed entry Q9UG63.
- **Domain-only inclusions**, such as HSPA12A/B as HSP70-system members, or AHR
  and ARNT as cullin adaptors, would benefit from a flag saying the placement
  rests on domain similarity rather than demonstrated function.
- Outside the ALP branch, rows tend to cite family-level reviews; gene-specific
  papers would make rows easier to reuse.

## 5. Ordered stages: a better fit for GO-CAM

The PN taxonomy is mostly a classification, but parts of it encode order and
causation, which standard GO annotations cannot express.

**Order.** The workbook's README states that classes in the autophagy–lysosome
branch follow the temporal progression of autophagy, and the rows are listed
in that order:

`Pre-initiation autophagy signaling` → `Autophagophore initiation and elongation`
→ `Autophagy substrate selection` → `Autophagosome closure, maturation and
lysosome fusion` → `Lysosomal catabolism` → `Autophagic lysosome reformation`

(Autophagy gene expression, microautophagy and chaperone-mediated autophagy
follow as separate programmes, not further stages.) Other branches show the
same kind of order without stating it: cytosolic translation runs initiation →
elongation → termination → nascent-chain handling → ribosome-associated quality
control; the ubiquitin–proteasome classes run E1 → E2 → E3 → deubiquitinases →
proteasome → VCP; ER protein transport lists targeting (SRP and its receptor)
before translocation and signal-peptide cleavage. Elsewhere the order is only
grouping (stress-response regulators by stress type, chaperones by family), and
the order is a presentation choice rather than a defined data field. The
sequence lives at the Class and Group levels; leaf Types and Subtypes within a
group are mostly listed by structure or family, not by time.

**Causation.** Several autophagy groups come in pairs such as `mTORC1 pathway,
upstream` / `mTORC1 pathway, direct` and `ULK1 pathway, upstream` / `ULK1
pathway, direct`. In the signalling groups this separates the components of
a machine from the proteins that regulate it. (One group uses "upstream" in a
second sense; see the autophagosome assembly model below.)

**What this means for GO.** A GO annotation can say a gene is involved in
autophagosome assembly. It cannot say that one step precedes another, or that
one activity regulates another. A GO-CAM model can: it links individual gene
activities with causal relations such as *provides input for* and *directly
positively regulates*, inside a process and a location. The ordered, causal
parts of the PN (autophagy stages and their signalling, translation and
ribosome quality control, the ubiquitin cascade, ER targeting, translocation
and ERAD) are therefore better targets for GO-CAM models than for individual
annotations. Family and domain buckets fit neither and belong in the PN.

### Three GO-CAMs that line up with the PN

**mTORC1 switching off ULK1**
(model `646ff70100002557`).
This model runs Ragulator (LAMTOR1) → the Rag GTPases (RRAGA, RRAGC) → RHEB →
mTORC1 (MTOR, RPTOR), which then directly inhibits ULK1. The PN places the
Ragulator and Rag proteins in `mTORC1 pathway, upstream`, RHEB, RPTOR and MTOR
in `mTORC1 pathway, direct`, and ULK1 in the next class,
`Autophagophore initiation and elongation`. The PN's upstream/direct split and
its class boundary fall exactly where the model's causal chain says they
should.

**Autophagosome assembly**
(model `6446bfcb00001774`).
All 27 genes in this model are in the PN, almost all under
`Autophagophore initiation and elongation`. The model's causal order (the ULK1
complex activates the class III PI3K complex, ATG7 feeds the ATG12 and ATG8
conjugation steps, ATG5–ATG16L1 lipidates LC3/GABARAP, WIPI1 activates the
ATG2 lipid transfer proteins) follows the order of the PN's groups:
`ULK1 pathway` → `Class 3 PI3K complex 1` → `ATG8 homolog processing` →
`Regulation of autophagophore membrane composition`. One point differs. The PN
calls ATG7 and ATG10 `ATG8 homolog processing, upstream` and ATG3, ATG5 and
ATG16L1 `direct`, but in the model all five are enzymes in the same
conjugation cascade. Here "upstream" means "earlier in the cascade", while in
the mTORC1 groups it means "a regulator". The two senses are worth separating
in the workbook.

**Ribosome-associated quality control** (about ten human models). Here the
PN has a single flat group, `Ribosome-associated QC`, and GO-CAM supplies the
order. ZNF598 senses collided ribosomes and ubiquitinates uS10; the ASCC2–ASCC3
complex splits the ribosome; NEMF and LTN1 tag the stalled nascent chain for
degradation; ANKZF1 releases the tRNA. Further models cover GCN1–RNF14–RNF25,
GIGYF2–EIF4E2, PELO–HBS1L and UFMylation of RPL26. All 13 of the PN genes in this
group that we checked are modelled, so the models could give the PN a finer, ordered
breakdown.

### Concrete gaps

Several of the most central PN machines, each a well-ordered pathway, have no
human GO-CAM at all. Where a gene appears in a human model, it is in one about
other biology. Most of the machines do have a module in this repository, which
lists the steps and their proteins and could serve as an outline for a model:

| PN machinery | Human GO-CAM | Module here | Note |
|--------------|--------------|-------------|------|
| SRP targeting and SEC61 translocation (17 genes) | none | [er_cotranslational_translocation](../modules/er_cotranslational_translocation.html) | |
| Signal peptidase (5) | none | fly only: [dmel_signal_peptidase_complex](../modules/dmel_signal_peptidase_complex.html) | |
| Tail-anchored insertion by GET (7) and membrane insertion by EMC (7) | none | GET: [tail_anchored_protein_insertion](../modules/tail_anchored_protein_insertion.html); EMC: fly only, [dmel_er_membrane_protein_complex](../modules/dmel_er_membrane_protein_complex.html) | GET3 only in a viral MHC-I model |
| N-glycosylation by OST (7) and the calnexin/calreticulin cycle (6) | none | [oligosaccharyltransferase_complex](../modules/oligosaccharyltransferase_complex.html), [er_oxidative_protein_folding](../modules/er_oxidative_protein_folding.html) | CALR and PDIA3 only in MHC-I peptide loading; a fly model of ER N-glycan trimming exists |
| ERAD: HRD1–SEL1L complex, derlins, mannose trimming (14) | none | [er_associated_degradation](../modules/er_associated_degradation.html) | SYVN1 and AMFR only in unrelated signalling models; UBE2J1 only in a model of RNF26 ubiquitinating SQSTM1 at the ER |
| Proteasome assembly (8) | none | [proteasome_26s](../modules/proteasome_26s.html) | a fission yeast model exists |
| CCT/TRiC chaperonin folding (8) | none | [cct_chaperonin_folding](../modules/cct_chaperonin_folding.html) | a fission yeast post-chaperonin tubulin folding model exists |
| HSP70 and HSP90 chaperone cycles (15) | none | [hsp70_chaperone_cycle](../modules/hsp70_chaperone_cycle.html), [hsp90_chaperone_cycle](../modules/hsp90_chaperone_cycle.html) | HSPA8, HSPA1A, HSPBP1 and STUB1 appear, but only in chaperone-mediated autophagy, immune-signalling or ubiquitination models |
| Mitochondrial import through TOM/TIM23 (9) | none | [mitochondrial_protein_import](../modules/mitochondrial_protein_import.html) | fly and fission yeast models exist |
| Autophagic lysosome reformation (7) | none | [autophagic_lysosome_reformation](../modules/autophagic_lysosome_reformation.html) | GO also lacks the process term (section 4.4) |

The ER entries form one continuous pathway (targeting → translocation →
signal-peptide cleavage → glycosylation → calnexin folding → ERAD), and the PN
already lists its parts in roughly that order. It is the clearest candidate for
new GO-CAM models, and the fly and yeast models above could serve as starting
templates for three of the gaps. Model alignments come from
[pn_gocam_alignment.py](PROTEOSTASIS/scripts/pn_gocam_alignment.py). Its
`gaps` command lists which genes in each set appear in any human GO-CAM;
whether a set's own pathway is modelled ("none" above) is a judgement made from
the titles of those models. The fly and fission yeast models in the notes were
found separately, by searching model titles in `gocams/index.tsv`.

## 6. Recommendation: a GO-ready companion layer for each PN release

The PN should keep its own taxonomy; it captures system-level organisation that
GO should not flatten. What would make it directly usable by GO curators is a
companion table, one line per PN row, recording what GO can do with it:

| Field | Values |
|-------|--------|
| GO status | direct annotation · annotation after gene review · ontology gap · PN context only · family or domain only · not GO-relevant |
| Candidate GO term | when one exists |
| Relation to the PN node | exact · narrower · broader · contextual · none |
| Evidence basis | primary paper · review article · domain architecture · orthology · database seed |
| Directness | direct gene evidence · family inference · pathway context · regulator · hypothesis |
| Exceptions | genes in the node that must not receive the term |

With that layer, each PN release yields four products: candidate GO
annotations, an exceptions list, ontology-gap proposals, and feedback to the
PN authors. Applied as a policy:

| Kind of PN row | What GO should do |
|----------------|-------------------|
| Complex membership, enzyme or process role with gene-level evidence | Annotate, checking each gene if the term is propagated |
| Family or domain bucket with known divergent members | Keep in the PN; list exceptions before any GO projection |
| Regulator or pathway-stage placement | Queue for gene review; do not annotate automatically |
| Ordered stage or signalling sequence | Model as a GO-CAM, with evidence for each activity and link |
| System context with no GO meaning | Keep in the PN only |
| Real biology with no GO term | Propose a new GO term |

## 7. Open work

- Review the remaining candidate gene–term pairs, using the list of unusual
  propagations as a block list.
- Exclude FBXL21P from the `Cul1 substrate receptor` node. The node still gives it
  `GO:1990756`, which its own review marks as an over-annotation.
- Submit the ontology proposals in section 4.4 and the workbook points in 4.5.
- Build GO-CAM models for the ER pathway (targeting through ERAD), using the PN's
  ordered groups as an outline.
- Ask the PN authors to separate the two meanings of "upstream" (earlier step
  versus regulator).
- Review the genes that are central to their pathways and still have no review.
  The [audit](PROTEOSTASIS/completeness-audit-2026-12.md) lists them.
- Generalise the fly modules for EMC and signal peptidase to human.
- Send the errors found while reviewing 26 GO-CAM models to the model owners.

## Resources

- [PN tree browser](PROTEOSTASIS/pn.html): explore the PN taxonomy, the GO
  mapping for each node, and the genes and projected terms under it.
- [Gene-by-gene cross-check](PROTEOSTASIS/phase1-review.md) of PN rows, mappings
  and GO reviews, with a [digest of recommended edits](PROTEOSTASIS/reports/phase1_dossiers/_recommended_edits.md).
- [Review history](PROTEOSTASIS/review-history.md) and the reviewed gene list,
  [review_batches.tsv](PROTEOSTASIS/review_batches.tsv).
- Mapping files, one per branch:
  [ALP](PROTEOSTASIS/mappings/autophagy_lysosome_pathway.yaml) ·
  [chaperones](PROTEOSTASIS/mappings/chaperone_systems.yaml) ·
  [ER](PROTEOSTASIS/mappings/er_proteostasis.yaml) ·
  [extracellular](PROTEOSTASIS/mappings/extracellular_proteostasis.yaml) ·
  [mitochondrial](PROTEOSTASIS/mappings/mitochondrial_proteostasis.yaml) ·
  [nuclear](PROTEOSTASIS/mappings/nuclear_proteostasis.yaml) ·
  [PN regulation](PROTEOSTASIS/mappings/pn_regulation.yaml) ·
  [translation](PROTEOSTASIS/mappings/translation.yaml) ·
  [UPS](PROTEOSTASIS/mappings/ubiquitin_proteasome_system.yaml);
  also as a [workbook](PROTEOSTASIS/reports/pn_mappings/pn_mappings.xlsx).
- Reports: [projected candidate additions](PROTEOSTASIS/reports/pn_projection/pn_projected_candidate_additions.tsv) ·
  [mapping scrutiny](PROTEOSTASIS/reports/pn_mapping_audit/current_mapping_scrutiny.tsv) ·
  [unusual propagations](PROTEOSTASIS/reports/pn_mapping_audit/unusual_propagations.tsv).
- Related projects: [Unfolded Protein Binding](UNFOLDED_PROTEIN_BINDING.md) ·
  [Ribosome Quality Control](RIBOSOME_QUALITY_CONTROL.md) ·
  [Integrated Stress Response](INTEGRATED_STRESS_RESPONSE.md) ·
  [ER-phagy](ER_PHAGY.md)
