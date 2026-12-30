---
title: "Contested Functions: a 2025-2026 read-list"
species: [human]
last_reviewed: 2026-10-04
---

# Contested Functions — a 2025-2026 read-list

A survey of literature published between January 2025 and August 2026, looking for
**individual human genes whose molecular function is actively disputed**, and turning each
dispute into a question a GO curator could adjudicate.

This is a companion to the [parent project](../FUNCTION_KNOWLEDGE_GAPS.md), which registers what
biology does not know. Here the problem is the opposite and, for curation, sharper: biology
knows *two incompatible things*, both published, both often already in GOA.

## The contested-function gap

The parent page's taxonomy has three kinds of gap — **biology** (nobody knows), **curation**
(known but unannotated), **ontology** (known but inexpressible). Cases below mostly belong to a
fourth kind:

> **Contested-function gap** — two or more lines of experimental work assign the gene product
> mutually incompatible molecular functions, and no consensus has formed. Neither `UNDECIDED`
> (which implies we could not access the evidence) nor `ACCEPT` (which implies the matter is
> settled) is quite right, and the annotations frequently coexist in GOA with **experimental
> evidence codes on both sides**.

Two properties make these unusually high-value curation targets:

1. **The dispute is already inside GOA.** For TMEM175 the GOA carries `proton channel activity`
   (IDA, three references) *and* `potassium ion leak channel activity` (IDA, two references),
   all positively qualified. For **TMEM65** it carries `calcium:sodium antiporter activity`
   twice — once as `enables`/IDA and once as **`NOT|enables`/IDA** — citing the two conflicting
   2025 papers, so the controversy is encoded literally as a positive and a negative annotation
   of the same term on the same gene. A reviewer does not have to go looking for the problem;
   it is sitting in the annotation set.

   **Read the qualifier, always.** An early draft of this page asserted that GOA carried the
   ion-channel claim for TMEM120A. It does not: the three experimental annotations of
   `monoatomic ion channel activity` are all **`NOT|enables`**. Reading only the term and
   evidence code inverts the meaning of the annotation, and the mistake is invisible unless the
   qualifier field is fetched explicitly.
2. **A downstream literature usually keeps building on the contested claim.** The pattern is
   consistent: a methods-level or biochemical challenge appears in one venue while a large
   disease-biology literature continues to assume the original assignment. NAT10, FTO, NSUN2 and
   TRMT6/TRMT61A are all in this state.

**A caution that applies to every entry below.** A live dispute is *not* a licence to `REMOVE`
an experimental annotation. Per the repo's standing rule, curators who made an IDA read the full
text and we have not. The right output for most of these is a `MODIFY` to a term the evidence
actually supports, a `KEEP_AS_NON_CORE`, or an `ACCEPT` whose `reason` states plainly that the
assignment is contested and names the challenge. The value here is in **writing the dispute
down**, not in picking a winner from an abstract.

## How this list was built

Free-text PubMed searching for "controversy"-type phrasing is close to useless — the API's query
translator silently drops phrase clauses and ANDs everything else, so `"remains controversial"`
returns nothing while a five-term query returns zero rather than an error. The searches that
actually worked were:

- **Title-negative patterns** — `"does not"[Title]`, `"is not required"`, `"dispensable"`,
  restricted to a handful of journals. This is what surfaced the TMEM175, DR6 and AGO1 items.
- **Publication-type filters** — `Comment`, `Published Erratum` — restricted to high-impact
  journals. Highest yield of all; this is how the SULT1B1 Matters Arising exchange was found.
- **Direct probes of proteins suspected of live disputes**, then reading what 2025-2026 added.

**Retraction status was not checked during the survey, and should have been.** That gap surfaced
when reviewing TNFRSF21: the founding claim behind its entry had been retracted in 2024 and the
survey had no step that would have caught it. Checking afterwards, all 104 PMIDs cited on this
page were re-queried for `Retracted Publication` / `Expression of Concern` publication types and
for `RetractionIn` / `ExpressionOfConcernIn` / `ErratumIn` links. **None is retracted.** Three
carry errata, all already handled in the relevant reviews: PMID:35679869 (ErratumIn 35931039),
PMID:41679312 (ErratumIn 42001851), and PMID:36805701 — which has **two**, PMID:37626192 from 2023
and PMID:40890508 from 2025; only the second was known to this survey. A retraction/erratum sweep
belongs in the method from the start, not as an afterthought.

Every PMID below was verified against PubMed by re-fetching title, journal, year and DOI; the
DOIs were extracted from the article's own `ELocationID`/`ArticleIdList`, **not** from the
reference list, which is an easy way to attach a real-looking but wrong DOI to an entry. Current
GO molecular-function annotations were read live from QuickGO. Repo status was checked directly
against `genes/human/`.

What was **not** done: no full texts were read. Confidence ratings reflect journal, assay type,
independence of the labs, and whether the two sides actually engage each other — not a judgment
on the underlying experiments.

## Shortlist

Ranked by curation value = (sharpness of the dispute) × (exposure in GOA) × (absence of an
existing review).

| Gene | The dispute | Already in GOA? | Repo | Conf. |
|---|---|---|---|---|
| TMEM175 | H⁺-selective channel vs K⁺ channel with incidental H⁺ permeability | **Both, IDA each way** | none | High |
| TMEM120A | Mechanosensitive channel (TACAN) vs ER acyl-CoA/lipid-synthesis protein | Channel term is **`NOT`**×3; one stray positive ISS | none | High |
| TMEM65 / SLC8B1 | Which protein *is* the mitochondrial Na⁺/Ca²⁺ exchanger — and is it Na⁺ at all? | **`enables` + `NOT\|enables`, same term, both IDA** | none | High |
| FTO | mRNA m⁶A demethylase vs m⁶Am/snRNA enzyme vs hydroxylase (no demethylation) | Yes, IDA+IMP | none | High |
| NAT10 | mRNA ac4C writer vs 18S rRNA/tRNA only | Yes, IDA | none | High |
| TRMT61A | mRNA m1A methyltransferase vs tRNA-A58 only (mapped sites are inosine) | Yes, IDA | none | High |
| GSDMC | Plasma-membrane pore vs Rab7-vesicle permeabilizer vs nuclear scaffold | Only IBA lipid binding | none | High |
| CASP4 | Binds LPS molecules vs LPS *membranes of positive curvature*; substrate identity | Yes, IDA | none | High |
| MEFV | Indirect Rho/PKN sensing vs direct CDC42 binding by B30.2 | No GTPase binding term | **937 lines, no CDC42** | High |
| SLC45A4 | Neuronal plasma-membrane polyamine vs peroxisomal putrescine transporter | **Both, IDA** (+ legacy sucrose IBA) | none | High |
| ALKBH1 | Genomic 6mA demethylase vs mt-tRNA f5C oxidase (is mammalian 6mA real?) | Yes, `EXP` | none | High |
| NSUN7 | Catalytically inactive pseudoenzyme vs active m5C writer | `methyltransferase activity` IEA | none | High |
| GRID1 | Non-ionotropic scaffold vs acetylcholine receptor vs glutamate/glycine-gated | Yes — and a `GABA receptor activity` IDA | none | High |
| TMEM63B | Mechanosensitive cation channel vs mechanically activated lipid scramblase | **Both, IDA** | none | High |
| ZBP1 | Can the Zα domains actually convert dsRNA to Z-form? Human vs mouse signalling | `Z-RNA immune receptor` ISS | none | High |
| PRSS23 | Serine protease vs serine pseudoprotease | `serine-type endopeptidase` IEA | none | High |
| GPR50 / GPR37 / GPR158 / GPR75 | Contested or absent deorphanizations | Varies; GPR75 IBA-only | none | Med-High |
| ALDH4A1 | Non-catalytic subunit of the MPC complex, or is MPC an MPC1/MPC2 dimer? | No MPC term | **452 lines, no MPC** | Med-High |
| LRRC8A | cGAMP transport is real; is it *core*? (see correction below) | Yes, IDA | none | Med-High |
| SLC7A11 | Lysosomal proton *channel*, or H⁺ leak secondary to antiport? | — | **1443 lines; overstated** | Med |
| PNPLA3 | Own lipase activity vs ABHD5 sequestration vs neomorph | Yes, many EXP/IDA | none | Med |
| MTCH2 / MTCH1 | Insertase vs BAX/BAK pore factor vs CPT1 regulator vs SLC25 carrier | insertase IDA (MTCH1 too) | **341 lines, thin** | Med |

## Worked entries

### TMEM175 — potassium channel or proton channel? *(top pick)*

- **Boundary:** Lysosomal cation channel of the Parkinson's-risk locus; that it conducts K⁺ and
  that it matters for lysosomal pH are not in dispute. What is disputed is the **selectivity that
  defines its molecular function**, and therefore which GO MF term is correct.
- **The dispute, head to head in the same year:**
  - Ren and Mindell labs: *"TMEM175 does not function as a proton-selective ion channel to
    prevent lysosomal over-acidification"* — in lysosomes it predominantly conducts K⁺, and the
    native lysosomal H⁺ leak is ~0.02 fA, [source: PMID:41134537 "strongly arguing against major contributions from an ion channel"] (*J Cell Biol* 2026,
    [DOI](https://doi.org/10.1083/jcb.202501145)).
  - Rauh/Grimm/Thiel: *"Proton-selective conductance and gating of the lysosomal cation channel
    TMEM175"* (PMID:41533442, *PNAS* 2026, [DOI](https://doi.org/10.1073/pnas.2503909123)).
  - The journal itself frames it as open: *"Is the Parkinson's-associated protein TMEM175 a
    proton channel: Yay or nay?"* (PMID:41295951, *J Cell Biol* 2026,
    [DOI](https://doi.org/10.1083/jcb.202511084)).
- **What GO says now:** both, experimentally. `GO:0015252` proton channel activity — IDA from
  PMID:35333573, PMID:35750034, PMID:37390818. `GO:0022841` potassium ion leak channel activity —
  IDA from PMID:26317472, PMID:32228865, plus IBA. `GO:0005267` potassium channel activity — IDA
  from PMID:28723891. UniProt's recommended name is already committed: *"Endosomal/lysosomal
  **proton** channel TMEM175"*.
- **Curator question:** Should the proton-channel IDAs be retained as core, downgraded, or
  qualified — and does the ~0.02 fA native-leak measurement bear on the *molecular function* or
  only on its physiological weight? Note the two are separable: a channel can be genuinely
  H⁺-permeable and still not be the physiological H⁺ leak.
- **Type:** contested-function gap, curation-actionable now.

### TMEM120A — mechanosensitive channel, or an ER lipid enzyme's activator?

- **Boundary:** TMEM120A was named TACAN on the strength of a 2020-2021 claim that it is a
  mechanosensitive ion channel in nociceptors. Independent structural work did not support an
  obvious pore, and the 2025-2026 work assigns it a different compartment and a different job.
- **The dispute:**
  - Lipid-metabolism side: *"TMEM120A maintains adipose tissue lipid homeostasis through ER CoA
    channeling"* — an **ER-resident CoA-binding protein** partnering ACSL1/ACSL3 (PMID:41423633,
    *Nat Commun* 2025, [DOI](https://doi.org/10.1038/s41467-025-67870-7)); and TMEM120A as the
    **GPAT4-activating protein**, acting with CHP1 to drive glycerolipid synthesis
    (PMID:42098142, *Nat Commun* 2026, [DOI](https://doi.org/10.1038/s41467-026-72786-x)).
  - Channel side persists: a 2026 review still lists TMEM120A/TACAN among pain-transducing ion
    channels (PMID:41967766, *Life Sci* 2026,
    [DOI](https://doi.org/10.1016/j.lfs.2026.124391)), and a 2026 methods paper assays TMEM120A
    M207A against the mechanosensitive-channel gating-modifier peptide GsMTx4 (PMID:42184262,
    *J Vis Exp* 2026, [DOI](https://doi.org/10.3791/69348)).
- **What GO says now — and this is the interesting part:** GOA has already sided against the
  channel. `GO:0005216` monoatomic ion channel activity appears three times, every one of them
  **`NOT|enables`**: IMP from PMID:34374645 (*"TMEM120A is a coenzyme A-binding membrane protein
  with structural similarities to ELO..."*, eLife 2021), IDA from PMID:34409941 (*[source: PMID:34409941 "TMEM120A contains a specific coenzyme A-binding site and **might not mediate poking- or stretch-induced channel activities**"]*, eLife 2021) and IDA from PMID:34465718 (Cell Discov
  2021 cryo-EM). `GO:0120225` coenzyme A binding is positively annotated, IDA from
  PMID:34374645.
- **The residual problem:** one positive `enables GO:0005216` **ISS** survives, projected from
  the mouse ortholog (Q8C1E7) via GO_REF:0000024. It directly contradicts the three
  experimental `NOT` annotations on the same term, on the same protein.
- **Curator question:** the sharp, immediately actionable one is whether that stray ISS should
  be removed — an inference from orthology standing against three experimental negatives is
  exactly the pattern the repo's rules say to argue down. Beyond that: is `coenzyme A binding`
  the right MF altitude now that the mechanism looks like acyl-CoA channelling *plus* activation
  of GPAT4, which may need an `enzyme activator activity` term?
- **Type:** curation gap (the stray ISS) sitting on top of a mostly-resolved contested-function
  gap, with an ontology shadow if "activates GPAT4" needs a term. Worth reviewing precisely
  because it shows what a *well-handled* controversy looks like in GOA.

### TMEM65 and SLC8B1 — who is the mitochondrial Na⁺/Ca²⁺ exchanger, and is it sodium?

This is the cleanest three-way conflict found, and GOA encodes it directly.

- **Position A — TMEM65 *is* the exchanger:** *"TMEM65 functions as the mitochondrial Na⁺/Ca²⁺
  exchanger"*; purified, liposome-reconstituted TMEM65 shows mito-NCX activity (PMID:40691517,
  *Nat Cell Biol* 2025, [DOI](https://doi.org/10.1038/s41556-025-01721-x)).
- **Position B — TMEM65 is a required *regulator* of NCLX:** *"TMEM65 regulates and is required
  for NCLX-dependent mitochondrial calcium efflux"* — a binding partner, with NCLX deletion
  ablating the TMEM65 effect (PMID:40200126, *Nat Metab* 2025,
  [DOI](https://doi.org/10.1038/s42255-025-01250-9)).
- **Position C — the counterion is wrong for both:** the NCLX cryo-EM structure reports *"an
  unexpected transport function of NCLX as a H⁺/Ca²⁺ exchanger, rather than as a Na⁺/Ca²⁺
  exchanger as widely believed"* — the canonical Na⁺-binding residues are absent (PMID:40931067,
  *Nature* 2025, [DOI](https://doi.org/10.1038/s41586-025-09491-0)). A second structure agrees
  the Na⁺ sites are missing but concludes broader selectivity (Na⁺/K⁺/Li⁺/H⁺) rather than
  H⁺-specificity (PMID:42431881, *Nat Commun* 2026,
  [DOI](https://doi.org/10.1038/s41467-026-75483-x)).
- **Correction after review (provenance).** The three-way split above is less independent than it
  looks. **PMID:40691517 (Position A) and PMID:40931067 (Position C) share senior authors**
  (Feng L., Tsai M.-F.) — verified against PubMed author lists. They are one internally coherent
  model, not two separate challenges to Position B. Symmetrically, the *Cell Metab* commentary
  questioning Position A (PMID:41061666) is written by the authors of Position B, so it is not a
  neutral referee either. Neither fact decides the science, but reading these as three
  independent lines of evidence — as the first version of this page implicitly did — overstates
  the case against Position B.
- **Correction after review (the two structure papers disagree with each other).** They are not a
  united front for "not sodium": PMID:40931067 reports imposing Na+ or K+ gradients did not
  affect transport (H+-selective), whereas PMID:42431881 finds Na+, K+ and Li+ all serve as
  counterions (non-selective). The second demotes Na+ rather than refuting it. Against both,
  PMID:28130126 mapped distinct Na+- and Li+-selective residues in the NCLX transport site by
  mutagenesis — positive functional evidence the structural "no Na+ sites" argument has to answer.
- **The field has noticed:** *[source: PMID:41061666 "Mitochondrial sodium-calcium exchange — Can TMEM65 do it alone?"]*
  (PMID:41061666, *Cell Metab* 2025, [DOI](https://doi.org/10.1016/j.cmet.2025.09.005)).
- **What GO says now:** the contradiction is recorded verbatim. On **TMEM65**, `GO:0005432`
  calcium:sodium antiporter activity appears **twice**: `enables`/IDA citing PMID:40691517
  (Position A) and **`NOT|enables`/IDA** citing PMID:40200126 (Position B). The same term also
  sits positively on **SLC8B1** with IDA, IMP, IBA and TAS. If Position C holds, the term is
  wrong for both proteins regardless of which of A or B wins.
- **Why this is the most instructive case on the list:** GOA did not paper over the conflict, it
  annotated both sides. A review that simply `ACCEPT`s the positive TMEM65 IDA without engaging
  the co-existing `NOT` would be asserting a resolution the evidence does not have.
- **Curator question:** Which protein carries the transport MF, and is `calcium:sodium
  antiporter activity` the right term or should it be a proton-coupled or
  broad-cation-coupled exchanger term? Reviewing either gene alone will not settle it — this is
  a two-gene review.

### FTO, NAT10, TRMT61A, ALKBH1, NSUN2, NSUN7 — the epitranscriptomic writer/eraser cluster

Six genes with the same structural problem, and they are best reviewed together because the
methodological argument is shared: **the enzyme is real, but the claimed substrate class may be
a mapping artifact**, while a large disease literature continues to build on it.

- **FTO** — a 2025 *Nucleic Acids Res* study finds human FTO *"catalyses hydroxylation of
  N6-methyladenosine without direct formation of a demethylated product"*, unlike ALKBH5/2/3, and
  notes [source: PMID:40874592 "conflicting reports concerning the FTO products"] ([DOI](https://doi.org/10.1093/nar/gkaf813)). A Jaffrey-lab preprint reports FTO depletion does
  not alter mRNA m⁶A stoichiometry by direct nanopore sequencing, with FTO loss instead raising
  snRNA m⁶Am (PMID:41279954, *bioRxiv* 2025 — **preprint**,
  [DOI](https://doi.org/10.1101/2025.10.22.681652)). GOA carries `GO:1990931` mRNA
  N6-methyladenosine dioxygenase activity with IBA, IDA, IEA **and IMP**.
- **NAT10** — the base-resolution methods disagree, and the exchange is on the record:
  *"Detection of ac4C in human mRNA is preserved upon data reassessment"* (PMID:38640896,
  *Mol Cell* 2024, [DOI](https://doi.org/10.1016/j.molcel.2024.03.018)), responding to
  disagreement between RedaC:T-seq (PMID:35679869,
  [DOI](https://doi.org/10.1016/j.molcel.2022.05.016)) and ac4C-seq (PMID:33772246,
  [DOI](https://doi.org/10.1038/s41596-021-00501-9)). GOA carries **`GO:0106162` mRNA cytidine
  N-acetyltransferase activity with IDA** alongside `GO:1990883` 18S rRNA (EXP) and `GO:0051392`
  tRNA (IBA). The 2025-2026 disease literature does not engage the dispute at all (e.g.
  PMID:42592486, PMID:42315153).
- **TRMT61A** — *"Validation of the mRNA epitranscriptome: SCARPET reveals that mapped m1A sites
  are inosine"*, concluding mRNA m1A [source: PMID:42337368 "is extremely rare"] (*EMBO Rep* 2026,
  [DOI](https://doi.org/10.1038/s44319-026-00840-2)), against a stream of TRMT6/TRMT61A mRNA-m1A
  cancer papers (PMID:42003777, PMID:41103012). GOA carries `GO:0061953` mRNA
  (adenine-N1-)-methyltransferase activity with **IDA**.
  **Correction after review:** this entry originally implied a cleaner refutation than exists.
  SCARPET *narrows* rather than abolishes — it targets the newly mapped sites from the evolved-RT
  map, cites the 2017 base-resolution studies approvingly, and **positively confirms** mRNA m1A at
  PRUNE1 A58 and MALAT1 A7945. It also never mentions TRMT6 or TRMT61A, so attributing the
  surviving sites to this complex is an inference. And the two IDA papers GOA cites
  (PMID:29072297, PMID:29107537) are themselves the sceptical studies that cut the antibody maps
  down to a handful of sites — so the GOA annotation was never the maximalist claim this page
  first implied it was.
- **ALKBH1** — its `GO:0141131` DNA N6-methyladenine demethylase activity has an **EXP** code,
  but a 2025 *Nat Genet* survey concludes robust 6mA occurs only in AMT1-encoding unicellular
  lineages and attributes mammalian reports to [source: PMID:41254163 "methodological artifacts"] ([DOI](https://doi.org/10.1038/s41588-025-02409-6)). The same question undercuts **YTHDF3** as a
  DNA-6mA reader (PMID:40715766, *EMBO J* 2025,
  [DOI](https://doi.org/10.1038/s44318-025-00512-2)).
- **NSUN2** — `GO:0062152` mRNA (cytidine-5-)-methyltransferase activity carries EXP, IBA, IDA
  and IEA, while a 2026 review is titled *"m5C Methylation of mRNA: Still More Questions Than
  Answers"* (PMID:42587746, [DOI](https://doi.org/10.3390/cells15151336)).
- **NSUN7** — the inverse case, and the cleanest: *"NSUN7 is a catalytically inactive RNA m5C
  methyltransferase essential for sperm flagellum assembly"* — no SAM binding (motif IV
  Asp→Leu), and knockout does not change RNA m5C (PMID:41381527, *Nat Commun* 2025,
  [DOI](https://doi.org/10.1038/s41467-025-67233-2)); corroborated structurally (PMID:40545153)
  and functionally as an RNA-binding destabilizer (PMID:40032361). GOA carries only
  `GO:0008168` methyltransferase activity, **IEA** — an unsupported electronic inference of
  exactly the kind the repo's rules permit arguing against.

**Curator question for the cluster:** where the writer/eraser activity on rRNA or tRNA is
solid but the mRNA claim rests on a contested mapping method, is the right action `MODIFY` to
the well-supported substrate, or `ACCEPT` with the dispute recorded? A shared position across
the six would be more valuable than six independent calls.

### GSDMC — three incompatible molecular functions, none of them in GOA

- **Position A — intracellular vesicle permeabilization, not pyroptosis:** cathepsin-S-cleaved
  GSDMC targets **Rab7⁺ vesicles rather than the plasma membrane**; epithelial cell death "is not
  the main consequence", and inserting a single amino acid into its lipid-binding motif to match
  the other gasdermins is what makes it oligomerize and kill (PMID:40701157, *Immunity* 2025,
  [DOI](https://doi.org/10.1016/j.immuni.2025.06.018)).
- **Position B — nuclear chromatin scaffold:** GSDMC translocates to the nucleus via
  IPO7-KPNB1-NUP93 and [source: PMID:42176271 "functions as a scaffold molecule, recruiting NAT10 to mediate histone H3 acetylation and recruiting BAZ1B/SMARCA5 to modulate chromatin remodeling"] (*Cell Rep* 2026, [DOI](https://doi.org/10.1016/j.celrep.2026.117427)).
- **Position C — classical pyroptotic executioner:** granzyme-B-cleaved GSDMC executes
  pyroptosis in melanoma cells, shown via a compound (DdBIC) acting through the nuclear receptor
  Nur77 (PMID:41407678, *Signal Transduct Target Ther* 2025,
  [DOI](https://doi.org/10.1038/s41392-025-02528-w)). Note this is pharmacologically induced
  cleavage, so it establishes that GSDMC *can* form a lytic pore, not that this is its
  physiological role — which is precisely what Position A denies.
- **The field has named the problem:** *"Cutting the Gordian knot: Untangling gasdermin C from
  pyroptosis"* (PMID:41092892, *Immunity* 2025,
  [DOI](https://doi.org/10.1016/j.immuni.2025.09.015)).
- **What GO says now:** essentially nothing — only IBA-propagated phospholipid-binding terms
  (`GO:0001786`, `GO:0005546`, `GO:0070273`) inherited from the gasdermin family. This is
  therefore a **curation gap layered on a contested-function gap**: the family-level IBA asserts
  the pore-forming lipid-binding paradigm that Position A specifically argues GSDMC does not
  follow.

### MEFV — the highest-value *update* to an existing review

- **Boundary:** Pyrin, the FMF gene. The repo review (`genes/human/MEFV/`, 937 lines, no PENDING
  annotations) is built on the canonical model: RhoA inactivation → loss of PKN1/2
  phosphorylation → 14-3-3 release → inflammasome assembly.
- **What changed:** three simultaneous *Sci Immunol* papers (2026) plus a commentary identify
  **CDC42 as a direct ligand of the pyrin B30.2/SPRY domain**, i.e. [source: PMID:42566498 "dual regulation of pyrin by two RHO family GTPases"] — a molecular function (small-GTPase binding) the canonical model does
  not contain (PMID:42566498, [DOI](https://doi.org/10.1126/sciimmunol.aea0515); PMID:42566497;
  PMID:42566500, [DOI](https://doi.org/10.1126/sciimmunol.aea0705), a genotype-first screen of
  265 MEFV variants finding classical FMF variants bind CDC42 tightly while certain non-FMF
  variants hyperactivate pyrin CDC42-independently; commentary PMID:42566502).
- **Verified repo status:** `grep -ic CDC42` returns **0**; RhoA/PKN appear 9 times. The review
  is not wrong, it is superseded in part.
- **Curator question:** does MEFV acquire a small-GTPase-binding MF, and does the
  CDC42-independent hyperactivation of some variants imply more than one activation route?

### PRSS23 — a clean IEA-versus-experiment case

- **The finding:** PRSS23 is secreted as a processed, glycosylated protease-homology domain that
  retains the catalytic triad but **lacks the canonical Ile16-Asp194 zymogen activation switch**.
  No serine hydrolase activity was detectable by activity-based probe labelling of conditioned
  media or by chromogenic substrate assay, and the pro-tumorigenic phenotype survived mutation of
  the putative catalytic serine. The authors propose reclassification as a **serine
  pseudoprotease** (PMID:41985786, *J Biol Chem* 2026,
  [DOI](https://doi.org/10.1016/j.jbc.2026.111450)).
- **What GO says now:** `GO:0004252` serine-type endopeptidase activity, **IEA only**, from
  InterPro IPR001254/IPR018114 — a fold-based electronic inference with no experimental support,
  now contradicted by direct assay. This is squarely within the repo's stated grounds for
  `REMOVE`: an electronic inference that can be argued against on biological grounds.
- Related pseudoenzyme case: **CA8**, whose `GO:0004089` carbonate dehydratase activity rests on
  IEA plus a 1996 **TAS** (PMID:8977131), while the protein lacks a catalytic histidine and the
  HGNC name is already "carbonic anhydrase 8 (**inactive**)" (review: PMID:42268453,
  [DOI](https://doi.org/10.1007/s11033-026-12124-y)). Lower novelty, but a tidy over-annotation
  fix.

### SLC7A11 — a correction our own review needs

Not a literature controversy so much as an internal inconsistency the controversy exposes.

- The repo review (1443 lines, no PENDING) states in its `description` that SLC7A11 has
  *"novel lysosomal proton channel activity"* (line 17) and repeats it at line 152.
- The verbatim `supporting_text` it quotes from the same source says something materially
  weaker: SLC7A11 *[source: PMID:40280132 "mediates a slow lysosomal H+ leak **through downward flux of cystine and glutamate**"]* (PMID:40280132, *Cell* 2025, [DOI](https://doi.org/10.1016/j.cell.2025.04.004)).
  That is antiport-coupled H⁺ movement, not channel activity.
- The distinction matters more now that PMID:41134537 argues the native lysosomal H⁺ leak is
  ~0.02 fA and unlikely to be channel-mediated at all.
- **Action:** tighten the `description` to match the quoted evidence. Cheap, and it removes a
  claim the repo is currently asserting more strongly than its own citation does.

## Second tier — verified, worth reading, lower priority

- **CASP4** — four 2026 papers give incompatible pictures of ligand engagement and substrate.
  Broz lab: caspase-4 *"binds to LPS membranes with positive curvature"* rather than individual
  LPS molecules, requiring GBP1-deformed geometry (PMID:41702406, *Immunity* 2026,
  [DOI](https://doi.org/10.1016/j.immuni.2025.12.017)); a *PNAS* study finds no single
  stoichiometry (PMID:42546204); a *PLoS Pathog* study reports CASP4/5 directly cleave
  CASP3/CASP7 and that most GSDMD cleavage in non-canonical signalling is CASP1-mediated
  (PMID:42044191, [DOI](https://doi.org/10.1371/journal.ppat.1014178)). GOA carries
  `GO:0001530` lipopolysaccharide binding (IDA).
- **ZBP1** — a biophysics preprint argues the long-assumed A→Z RNA conversion by Zα1/Zα2 "was
  never experimentally validated and does not occur" for unmodified RNA (PMID:42079158,
  *bioRxiv* — **preprint**); separately, human ZBP1 signals via RIPK1 RIPK3-independently,
  unlike mouse, with the authors warning against transferring mouse annotations (PMID:42436309,
  *EMBO Rep* 2026, [DOI](https://doi.org/10.1038/s44319-026-00866-6)). GOA carries
  `GO:7770073` left-handed Z-RNA immune receptor activity as **ISS**.
- **GRID1 (GluD1)** — *"GluD1 is localized at cholinergic synapses and is an acetylcholine
  receptor"* (PMID:42270762, *Mol Psychiatry* 2026,
  [DOI](https://doi.org/10.1038/s41380-026-03675-4)) against a review asserting GluD1's [source: PMID:41345253 "lack of classical ion channel activity"] and recasting it as a non-ionotropic scaffold (PMID:41345253,
  [DOI](https://doi.org/10.1038/s41401-025-01696-3)). GOA is already incoherent here, carrying
  `GO:0016917` **GABA receptor activity** (IDA), `GO:0004971` AMPA glutamate receptor activity
  (IBA) and `GO:0099530` GPCR activity in one MF set.
- **TMEM63B** — mechanosensitive channel vs mechanically activated lipid scramblase
  (PMID:41617699, *Nat Commun* 2026, [DOI](https://doi.org/10.1038/s41467-026-68919-x);
  PMID:42573579, *J Gen Physiol* 2026, describing a channel-to-scramblase switch in pathogenic
  variants, [DOI](https://doi.org/10.1085/jgp.202614003)). GOA already carries both
  `GO:0140135` and `GO:0017128` with IDA. A dual-function protein is a legitimate outcome here —
  the curation question is whether both are core.
- **SLC45A4** — plasma-membrane neuronal polyamine transporter (PMID:40836097, *Nature* 2025,
  [DOI](https://doi.org/10.1038/s41586-025-09326-y)) vs peroxisomal putrescine transporter
  feeding GABA synthesis (PMID:41266324, *Nat Commun* 2025,
  [DOI](https://doi.org/10.1038/s41467-025-62721-x)). Both are in GOA with IDA. Separately, the
  legacy family-level `GO:0008506` **sucrose:proton symporter activity** (IBA, ISS) is supported
  by neither paper and looks like a clean over-propagation.
- **ALDH4A1** — claimed as a non-catalytic structural component of the mitochondrial pyruvate
  carrier (PMID:40355545, *Nat Cell Biol* 2025,
  [DOI](https://doi.org/10.1038/s41556-025-01651-8)), while three 2025 cryo-EM structures resolve
  MPC as an MPC1/MPC2 heterodimer only (PMID:40101766, *Nature* 2025,
  [DOI](https://doi.org/10.1038/s41586-025-08873-8); PMID:40044865; PMID:40691140). The repo's
  452-line ALDH4A1 review has **zero** mentions of MPC or pyruvate — verified.
- **LRRC8A** — **Correction after review: this entry was wrong, and the review found it by reading
  the full text.** The row above originally asked whether cGAMP transport was "physiological or an
  overexpression artifact". PMID:41419196 makes no artifact claim. At endogenous expression it
  states *[source: PMID:41419196 "We conclude that VRAC is the dominant PM cGAMP transporter of MC38 cells"]* and
  *[source: PMID:41419196 "MC38 cells produce cGAMP endogenously and use VRAC as the dominant cGAMP transporter"]*. What
  it refutes is the **requirement**: tumour growth and the cGAMP-mediated antitumour response were
  independent of VRAC, and the authors bound their own claim to *"at least in our model"*, also
  reporting that B16-F10 cells barely use VRAC.
  So the real question is not whether the MF is genuine but whether it is **core**: it is one
  permeant among many for a large-pore channel, it is a property of particular LRRC8A-containing
  heteromers (LRRC8C/E promote it, LRRC8D suppresses it), and its in vivo weight varies by cell
  type and stimulus. A knockout showing a response *proceeds without* a protein does not show the
  protein cannot transport the substrate — conflating those two is the error this entry made.
  (PMID:41419196, *J Biol Chem* 2026, [DOI](https://doi.org/10.1016/j.jbc.2025.111060);
  PMID:41371222, *Mol Cell* 2025.) GOA carries `GO:0140360` with IDA.
- **PNPLA3** — loss-of-function vs gain-of-function vs neomorph, with a dedicated editorial about
  the conflict (PMID:39892821, *J Hepatol* 2025; PMID:39550037; PMID:41046517, *Cell Rep* 2025,
  [DOI](https://doi.org/10.1016/j.celrep.2025.116371)). GOA carries a large and partly
  contradictory set of lipase and acyltransferase MF terms with EXP/IDA codes.
- **MTCH2 / MTCH1** — the repo's 341-line MTCH2 review (status `INITIALIZED`) commits fully to
  the insertase model and predates: the 2026 cryo-EM family structure (PMID:42308315, *Sci Adv*,
  [DOI](https://doi.org/10.1126/sciadv.aeh2957)), a BAX/BAK apoptotic-pore role (PMID:42056306,
  *Nat Struct Mol Biol* 2026, [DOI](https://doi.org/10.1038/s41594-026-01805-8)), a CPT1
  regulatory role (PMID:41044057, *Nat Commun* 2025,
  [DOI](https://doi.org/10.1038/s41467-025-63880-7)), and the awkward observation that **MTCH1,
  not MTCH2**, rescues the yeast MIM complex (PMID:40704594, *J Cell Sci* 2025,
  [DOI](https://doi.org/10.1242/jcs.263736)).
- **Contested and absent deorphanizations.** **GPR50**: L-LEN proposed as endogenous ligand
  (PMID:41495223, *Nat Chem Biol* 2026, [DOI](https://doi.org/10.1038/s41589-025-02098-6)) while
  a cryo-EM structure the following month reports the receptor ligand-free and states
  [source: PMID:41666959 "endogenous agonists have not been characterized"] (*Mol Cells* 2026,
  [DOI](https://doi.org/10.1016/j.mocell.2026.100331)). **GPR37**: prosaposin, protectin D1 and
  now osteocalcin all asserted concurrently (PMID:41679312; PMID:42649016; PMID:42144155); GOA
  carries `GO:0036505` prosaposin receptor activity with IDA. **GPR158**: osteocalcin receptor vs
  metabotropic glycine receptor vs ligand-independent RGS7 anchor; GOA carries `GO:0160079`
  G protein-coupled glycine receptor activity with IDA. **GPR75**: GOA asserts `GO:0016493` C-C
  chemokine receptor activity on IBA/IEA/ISS alone, while a 2026 cryo-EM structure reports a
  collapsed extracellular domain with **no orthosteric pocket** and IUPHAR still lists it as an
  orphan (PMID:41545757, *Acta Pharmacol Sin* 2026,
  [DOI](https://doi.org/10.1038/s41401-025-01720-6)).
- **TNFRSF21 (DR6)** — *"Death receptor 6 does not regulate axon degeneration and Schwann cell
  injury responses during Wallerian degeneration"* (PMID:41891813, *eLife* 2026,
  [DOI](https://doi.org/10.7554/eLife.108389)). GOA carries only `protein binding` as MF, so the
  exposure is in BP rather than MF.
  **Correction after review: this is less of a live controversy than the entry implied, because
  the founding claim was already withdrawn.** The 2009 *Nature* paper that proposed APP as the DR6
  ligand triggering axon pruning and neuron death (PMID:19225519) is flagged in PubMed as a
  **Retracted Publication**, retracted in January 2024 (notice PMID:38110576) — verified directly.
  The 2026 paper is therefore clearing residue rather than opening a dispute. Reviewing the gene
  found the practical exposure to be near zero anyway: **no GO annotation on human TNFRSF21 or on
  mouse Tnfrsf21 cites the retracted paper**, and GO has no axon-degeneration or axon-pruning term
  for the gene to carry. Note also that the refutation's scope is narrow — injury-induced
  Wallerian degeneration in peripheral nerve — and does not test developmental CNS pruning,
  trophic-deprivation degeneration, or the immune and oligodendrocyte roles.
- **MICU1/2/3** — claimed to form Ca²⁺-dependent metabolons with FADH₂-linked dehydrogenases
  *independently of MCU*, displacing the textbook matrix-Ca²⁺ model (PMID:42129466, *Nat Metab*
  2026, [DOI](https://doi.org/10.1038/s42255-026-01513-z)). No published rebuttal yet.
- **CLYBL** — physiological function reassigned from itaconate catabolism to malyl-CoA metabolite
  repair (PMID:40108300, *Nat Chem Biol* 2025,
  [DOI](https://doi.org/10.1038/s41589-025-01857-9)). A clean `MODIFY`-shaped question.
- **P2RX7** — *"The neuronal P2X7R controversy: Revisiting evidence, methods, and unresolved
  questions"* (PMID:41672132, *Neuropharmacology* 2026,
  [DOI](https://doi.org/10.1016/j.neuropharm.2026.110876)). The dispute is about cell-type
  expression, so it bears on CC/BP rather than MF.
- **SULT1B1** — a textbook Matters Arising exchange: *"Mass spectrometry and enzyme assays refute
  histone tyrosine sulfation"* (PMID:40890505, *Nat Chem Biol* 2025,
  [DOI](https://doi.org/10.1038/s41589-025-01994-1)), the authors' reply (PMID:40890506), and an
  Author Correction to the 2023 original (PMID:40890508; original PMID:36805701) — while a 2026
  *Cancer Res* paper claims a **different** enzyme, GAL3ST1, writes the same disputed mark
  (PMID:41686426, [DOI](https://doi.org/10.1158/0008-5472.CAN-25-2452)). **Included as a
  negative control rather than a target:** GO never took the bait — SULT1B1 carries only aryl
  sulfotransferase terms, no histone sulfotransferase activity. Useful as a worked example of
  the system behaving correctly.

## Systematic defects found while reviewing

Three findings from this batch are not about one gene. They are mechanical faults that
mis-annotate whole sets of proteins, and they are worth fixing upstream rather than gene by gene.

### InterPro2GO maps "calcium permeable" to "calcium activated"

**InterPro IPR045122** is named *"Calcium **permeable** stress-gated cation channel 1-like"*.
InterPro2GO maps it to **`GO:0005227` calcium-**activated** cation channel activity**, whose
definition requires a channel "that opens when a calcium cation has been bound by the channel
complex or one of its constituent parts".

Permeable-to-calcium and gated-by-calcium are opposite directions of causation. TMEM63/OSCA
channels are stretch- and osmolarity-gated and merely Ca²⁺-permeable, so the term is wrong for
every one of them. The signature matches **23,725 proteins** across species; in human it lands on
**TMEM63A, TMEM63B and TMEM63C**. (The other human proteins carrying this term by InterPro IEA —
KCNN1-4 — are genuine SK channels, so the term itself is fine; only this mapping is wrong.)
Verified live against the InterPro and QuickGO APIs.

### InterPro2GO gives ZBP1 a deaminase activity it has no domain for

**InterPro IPR042371** is the generic **"Z-binding domain"** entry, and it carries both
`GO:0003723` RNA binding *and* `GO:0003726` **double-stranded RNA adenosine deaminase activity**.
The deaminase activity belongs to ADAR1, which shares the Zα domain. ZBP1 has a Zα domain and no
deaminase domain, so it inherits an enzymatic activity it cannot perform.

### InterPro2GO gives every RIG-I-like receptor a DNA-binding activity

**InterPro IPR006935** is "Helicase/UvrB, N-terminal", and it maps to `GO:0003677` **DNA
binding**, `GO:0005524` ATP binding and `GO:0016787` hydrolase activity. The family is dominated
by DNA-acting enzymes — UvrB, type III restriction endonucleases — but the same N-terminal fold is
present in the RNA-sensing RIG-I-like receptors, so **IFIH1 (MDA5), a cytosolic double-stranded
*RNA* sensor, carries a DNA-binding annotation**. MDA5 has no reported direct DNA binding, and
activation by DNA viruses is accepted to be indirect via RNA. The signature matches **73,506
proteins**. Verified against the InterPro API.

### A permeation property written into a gating term, twice more

Two further cases, same mistake, found independently in different families — a property of what a
channel *conducts* recorded as a statement about what *opens* it:

- **TMEM63B** carries `GO:0005227` calcium-**activated** cation channel activity, but TMEM63
  channels are stretch- and osmolarity-gated and merely Ca²⁺-permeable. This is the InterPro
  IPR045122 mapping above, and the seeding mouse IDA is itself titled for an
  "Osmosensitive Ca(2+)-**Permeable** Channel".
- **TMC1** carries `GO:0005245` **voltage**-gated calcium channel activity (IBA + IEA). Traced to
  mouse Tmc1 via PMID:23871232 — "TMC1 and TMC2 are components of the mechanotransduction channel
  in hair cells", *Neuron* 2013, verified — which measured calcium permeability and single-channel
  conductance of a **mechanically** gated channel and makes no voltage-gating claim.

### The shape these three share

All three are the same failure, and it is worth naming because a per-gene fix will not stop it:
**a domain-level signature carries an activity that belongs to only some of the proteins bearing
that domain.** A Zα domain does not make you a deaminase; a helicase N-terminal fold does not make
you DNA-binding; being calcium-*permeable* does not make you calcium-*activated*. The mapping is
made once at the family level and then inherited by every member, including the ones for which it
is false. Three were found in a sample of ~55 genes, which suggests the rate is not negligible.

### A frameshifted ORF's activity annotated onto the parent protein

**ALKBH1** carries `GO:0042056` chemoattractant activity and `GO:0050918` positive chemotaxis —
incoherent for a matrix-targeted mitochondrial 2-oxoglutarate dioxygenase with no signal peptide.
The IEA derives from mouse ALKBH1 via PMID:16860792, whose own abstract explains the problem:
*[source: PMID:16860792 "The Nrp gene is encoded as a forward frameshift to the hypothetical alkylated DNA repair protein AlkB."]* NRP is a secreted, SDF-1-like factor translated from a **different reading frame of the
same locus**. Its chemoattractant activity was annotated onto the dioxygenase. The mouse
annotation likely warrants MGI's attention as well.

### The ontology cannot express protein nitration at all

GLOD4 is reported to catalyse selective peroxynitrite-mediated protein tyrosine nitration
(PMID:41628334, *PNAS* 2026). **GO has no term for protein nitration, in any aspect** — verified:
QuickGO searches for "protein nitration", "tyrosine nitration" and "nitrase" return nothing
relevant. The near misses are all wrong in a way that matters:

- `GO:0017014` protein **nitrosylation** is S-nitrosylation by NO, and the paper specifically
  excludes NO and NO-derived oxidants as cosubstrates.
- `GO:0072541` peroxynitrite reductase and `GO:0062213` peroxynitrite isomerase denote
  **detoxification** of peroxynitrite to nitrite/nitrate — using either would invert the biology,
  turning an enzyme that installs a modification into one that removes the oxidant.
- `GO:0018212` peptidyl-tyrosine modification is obsolete.

So the only truthful annotation available is the near-vacuous `GO:0140096` catalytic activity,
acting on a protein. This is a clean ontology gap rather than a curation failure, and it is the
mirror image of the FTO m6Am problem noted above: where GO lacks a term, a real activity gets
recorded worse than a contested one that happens to have precise vocabulary.

### UniProt cites a review as function evidence for PEX39

The FUNCTION block on **Q5I0X4 (PEX39)** cites two references: PMID:40739340, the primary
*Nat Cell Biol* 2025 paper, and **PMID:37160800** — which is "Peroxisomes: novel findings and
future directions", a *Histochem Cell Biol* 2023 review/meeting article that predates the
deorphanization and is not primary evidence for anything about PEX39's function. Verified against
the UniProt REST API and PubMed. Minor, but it is the kind of citation that later propagates as
though it were independent support.

### Paraphrase presented as quotation, repo-wide, in an unvalidated field

Found while updating MTCH2: five of its `supporting_text` entries attributed to a deep-research
file began "Falcon synthesis supports..." and appear **nowhere in that file**. They are the
reviewer's own summary narration sitting in a field that, by schema, means a verbatim quote.

They survived because **the reference validator checks `supporting_text` only for `PMID:`
references.** Quotes attributed to `file:` references — deep-research reports, UniProt records,
GOA tables — have never been checked at all.

A repo-wide scan (`scripts/check_file_supporting_text.py`, output in
`reports/file_supporting_text_mismatches.json`) checked **59,253** `file:` supporting_text entries.
No cited `file:` path failed to resolve, and none that resolved failed to open.

This total is a **dated snapshot and will drift every time `main` is merged in** — earlier runs over
smaller corpora reported 55,433 and 59,154. The denominator is the unstable part; re-running after
the most recent sync moved it by 99 entries and changed the mismatch list not at all, so the 99
`file:` quotes `main` brought with it are all clean. Quote the narration subset below rather than
this figure if you want the number that means something.
Raw mismatch counts overstate the problem and should not be quoted as a fabrication count: UniProt
`.txt` records carry two-letter line-prefix codes that break substring matching (stripped in the
script), and genuine benign cases remain — smart quotes, ellipses, quotes stitched across
non-contiguous lines.

The unambiguous subset is the one worth acting on: **970 entries whose "quote" begins with a
narration word** such as *"Falcon report summarizes..."* or *"Falcon deep research supports..."*.
These cannot be verbatim source text by construction. Spot-checked: the ARATH/BAK1 deep-research
file contains no occurrence of "Falcon" anywhere in its prose — its only match is its own
`provider: falcon` frontmatter line — yet BAK1's review carries **52** `supporting_text` entries
opening with "Falcon report summarizes", and 74 such rows appear across the whole report. (A plain
`grep` of that file counts 53; the extra hit is a `findings[].statement`, not a `supporting_text`,
and the scan only looks at the latter.)

(An earlier version of this paragraph used ARATH/ABI1 as the example. That example went stale in the
`main` merge: ABI1's review no longer has any such entry and it no longer appears in the report at
all — it is one of the reviews already corrected on `main`, which is part of why the subset fell from
1,042 to 970. The old wording was also loose, claiming "zero occurrences of the string Falcon" when
three case-insensitive matches were present in provider metadata and artifact paths.)

Two things follow. First, extending the reference validator to cover `file:` references would stop
this recurring — it is the same check that already works for PMIDs. Second, the existing entries
need either requoting or demotion to a non-quote field; they are not necessarily *wrong* as
summaries, but they are not quotations and should not be readable as evidence that a source said
something in those words.

### A confirmed broken citation in GOA, live now

**NLRP3** carries `GO:0060090` molecular adaptor activity and `GO:0030674`
protein-macromolecule adaptor activity as **IDA from PMID:1189953**. That PMID resolves to
*"[Profanities and the profane person]"*, Acta Psiquiatr Psicol Am Lat, **1975**. The intended
reference is plainly **PMID:31189953** — "Structural mechanism for NEK7-licensed activation of
NLRP3 inflammasome", *Nature* 2019 — a digit-dropped identifier. Other NLRP3 annotations from that
same paper (`GO:0051604`, `GO:0140608`) use the correct ID, so the error is isolated to these two
rows. Confirmed against both the cached GOA file and a live QuickGO query, so it is present in the
current data rather than a stale local copy.

Unlike the two below, this one is not a judgement call: a well-formed identifier that resolves to
the wrong paper is exactly the failure mode the project's own reference-review guidance exists to
catch, and it is invisible to any check that only asks whether a PMID resolves.

### Two suspected data errors, flagged not acted on

- **ZBP1** `GO:0005515` IPI from PMID:19590578 lists **Q13601** in `WITH/FROM`. Q13601 is **KRR1**,
  a small-subunit processome component; RIPK1 is Q13546. Looks like a transposed accession in the
  source interaction data.
- **GRID1** `GO:0005515` has exactly two IPI rows and **both** name **P68871, haemoglobin subunit
  beta** — a standard affinity-purification contaminant, not a postsynaptic partner.

## Checked and set aside

Recorded so the same ground is not re-covered.

- **AGO1 / AGO1x readthrough** — reviewed; **changed no annotation**, and that is the finding.
  None of the AGO1x papers appears in AGO1's GOA, and UniProt has no isoform record for AGO1x, so
  there was nothing to adjudicate. Worth recording that the challenge is narrower than its title
  suggests: PMID:40500330 (*EMBO J* 2025) is a Letter attacking the **dual-luciferase
  quantification** in PMID:31330067/PMID:38499809, and does not address the ribosome-profiling,
  mass-spectrometry or proteoform-antibody evidence in the same 2019 paper. Nor is AGO1x a
  single-group claim — PMID:32812257 (*EMBO J* 2020, Zavolan lab) reports it independently with a
  different function. Defensible reading: the ~20% readthrough figure is very likely wrong; the
  proteoform's existence at lower levels is open.
- **PHGDH moonlighting** — recorded, core function untouched. Note for anyone tempted to use the
  correction (PMID:41838922) as evidence of trouble: it changes a reviewer's name from "Andrew
  Piper" to "Andrew Pieper" and nothing else. The real caveats stand without it — one lab, two
  mutually-independent mechanisms within a year, no replication, and a DNA-binding element that is
  AlphaFold-predicted rather than solved and sits *inside* the NAD(H)-binding Rossmann fold, so
  the deletion used to test it could perturb cofactor binding instead.
- **APLP1 as an alpha-synuclein receptor** — recorded, no receptor MF added. The in vivo rescue is
  an *Aplp1/Lag3 double* knockout, so APLP1 is never isolated, and the supporting papers share
  senior authorship. Also worth stating precisely: PMID:34309222, the LAG3 refutation, **does not
  mention APLP1 anywhere** (zero occurrences in cached full text), so it is evidence against LAG3
  only. Ontology gap found: GO has `GO:0001540` amyloid-beta binding but **no alpha-synuclein
  binding term**.
- **AARS1 lactyltransferase** — no published rebuttal found in the window, and the repo's
  1860-line review already qualifies the activity to elevated-lactate, substrate-specific
  contexts rather than dominant basal global lactylation. Handled well already.
- **AAGAB** — the 2025 *Structure* paper formally classifying its N-terminus as a class I
  pseudoGTPase (PMID:40752490, [DOI](https://doi.org/10.1016/j.str.2025.07.009)) is an
  incremental citation for an 892-line review that already describes the pseudoGTPase domain and
  the σ-subunit interface. Not a re-review.
- **AIFM2/FSP1, GPX4, ACSL4, IFI16, MAP3K20** — substantive repo reviews exist and the 2025-2026
  literature is complementary rather than conflicting.
- **Irisin/FNDC5** — 2025-2026 output is clinical/biomarker meta-analysis, not molecular function.
- **PTBP1** — the glia-to-neuron reprogramming replication failure is live, but what is disputed
  is a cellular reprogramming role, not the splicing-repressor MF.
- **mPTP identity (ATP5F1A / SLC25A4)** — still unresolved (PMID:42584469, *J Gen Physiol* 2026,
  [DOI](https://doi.org/10.1085/jgp.202614066)), but both genes already have large reviews and
  the dispute is about a supramolecular pore rather than either gene's MF.
- **JMJD6, CGAS, POLR2A condensates, SAMHD1, TSPO, TMEM106B** — real mechanistic uncertainty,
  but no in-window head-to-head paper; the conflict is with standing literature, which makes
  them weaker curation targets right now.

## Suggested first picks

If three genes are to be reviewed from this list:

1. **TMEM175** — sharpest dispute, both sides in GOA with IDA, a journal commentary framing it as
   open, no existing review. The single best test of whether our review format can represent a
   live controversy honestly.
2. **TMEM65 + SLC8B1 together** — forces a two-gene review and a decision about a transport MF
   that GOA currently duplicates across two proteins.
3. **MEFV** — highest-value update to work already done; a 937-line review with a documented,
   verified hole (no CDC42) that three simultaneous 2026 papers fill.

`NSUN7` and `PRSS23` are the cheapest wins if a quick demonstration is wanted: both are
pseudoenzyme reclassifications where the contested GO annotation is IEA-only.

## Provenance and caveats

Three separate verification failures were caught while assembling this page. They are recorded
because each is a reusable trap, not because they are interesting individually.

- **Titles.** All 90+ PMIDs cited were re-fetched from PubMed and checked for title/journal/year
  agreement. Four claims from the underlying survey were corrected during that check: two
  publication years, and two papers whose content had been paraphrased into something the title
  did not say (one of which, PMID:41407678, turned out on reading the abstract to support the
  claim after all — but via pharmacological induction, which changes what it licenses).
- **DOIs.** DOIs were taken from each article's own `ELocationID`/`ArticleIdList`. An earlier
  pass that read the last DOI anywhere in the PubMed XML produced **nine wrong DOIs out of
  twenty**, every one a plausible-looking journal DOI harvested from the reference list. A
  well-formed identifier is not a verified one.
- **GO qualifiers.** Fetching `goId` + `goEvidence` without `qualifier` inverted the meaning of
  the TMEM120A annotations and would have put a flatly false claim on this page. Any tooling
  that summarises GOA for review purposes must carry the qualifier through; `NOT|enables` with
  an IDA is a *stronger* statement than no annotation at all, and it is the single most
  informative thing GOA can say about a contested function.
- GO annotation states are a snapshot read from QuickGO during this survey and will drift.
- Preprints are flagged inline. PMIDs 41279954, 42079158 and 42539190 are bioRxiv.
- No full texts were read. Every entry states a *question*, not a verdict.
