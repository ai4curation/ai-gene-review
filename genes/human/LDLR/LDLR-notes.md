# LDLR review notes

Deep research: the client reported a timeout after 600 s on 2026-10-09, so the review was done
manually from the GOA-cited publications cached in `publications/` and the UniProt record. The
provider in fact finished (run ended 2026-10-09T16:41) and `LDLR-deep-research-falcon.md` was
written afterwards. It was checked against this review on 2026-10-11:

- It agrees on the core annotation: surface recognition and clathrin-mediated endocytosis of
  apoB-100- and apoE-bearing lipoprotein particles, acid-dependent cargo release in the
  endosome via the LA-repeat/beta-propeller closed conformation, and receptor recycling. It
  stresses that the substrate is the apolipoprotein-bearing particle rather than free
  cholesterol, and that LDLR is not an enzyme or a sterol transporter. This matches core
  functions 1 and 2 and the review's rejection of generic transporter terms.
- It confirms the regulatory layer the review annotates: SREBP-2/SCAP transcriptional control,
  PCSK9 binding to EGF-A diverting the receptor to lysosomes (including an intracellular
  trans-Golgi route), and LXR-induced IDOL/MYLIP ubiquitination of the cytosolic tail.
- It adds the Reimund et al. cryo-EM structure of apoB-100-containing LDL bound to LDLR
  (Nature 638, online 2024-12-11; ~5.6 and ~7.9 A), which resolves two interfaces: the LA
  modules contact basic regions of the apoB-100 beta-belt, and the beta-propeller contacts the
  apoB-100 N-terminal domain. This is direct structural support for core function 1; the
  resolution does not support residue-level claims.
- It flags a specificity caveat the review should not overstate: the 2024 Commander/Retriever
  recycling work (Butkovic et al.) used LRP1 and other cargoes, not LDLR, so endosomal
  recycling machinery beyond the FDNPVY/ARH/AP-2 step is not LDLR-specific evidence. The
  review annotates only the adaptor step (GO:0035612), which is unaffected.
- It does not discuss the VSV entry-receptor role (PMID:23589850), reviewed here separately.

## Core biology (with provenance)

- LDLR binds LDL and carries it into cells by endocytosis; complexes must cluster in clathrin-coated
  pits [file:human/LDLR/LDLR-uniprot.txt "Binds low density lipoprotein /LDL, the major
  cholesterol-carrying lipoprotein of plasma, and transports it into cells by endocytosis."]
- Functional surface receptors after cDNA transfection [PMID:6091915 "Transfection of simian COS cells
  with the human LDL receptor cDNA linked to the SV40 early promoter resulted in expression of
  functional cell surface receptors."]
- FH alleles dissect synthesis, transport and binding [PMID:6299582 "The other three mutations
  specify precursors (100, 120, and 170 kd) that undergo a normal 40 kd increase in molecular weight
  and reach the surface, but do not bind LDL normally."]
- Internalization signal FDNPVY is read by AP-2 mu2 (so the clathrin-heavy-chain-binding annotation
  was modified to AP-2 adaptor complex binding) [PMID:12121421 "The endocytic sorting signal on the
  low-density lipoprotein receptor for clathrin-mediated internalization is the sequence FDNPVY in the
  receptor's cytosolic tail."]
- apoE-containing ligands (beta-VLDL) also bind [PMID:2777800 "This mutant receptor could not bind
  LDL, but could bind other ligands for the LDL receptor, beta-migrating very low density
  lipoprotein, and the apolipoprotein E-lipid complex."]
- Endosomal closed conformation and recycling [PMID:26526611 "In the endosomes, it adopts a closed
  conformation important for recycling"]
- Degradation by PCSK9 [PMID:17452316 "As a consequence, the LDLR is rerouted from the endosome to the
  lysosome where it is degraded."] and by IDOL [PMID:19520913 "an E3 ubiquitin ligase that triggers
  ubiquitination of the LDLR on its cytoplasmic domain, thereby targeting it for degradation."]

## Curation decisions worth flagging

- PCSK9-driven regulation terms (negative regulation of receptor recycling, negative regulation of
  LDL particle clearance) annotated to LDLR describe the regulator's role; marked over-annotated on
  LDLR (they are accepted on PCSK9).
- GO:0030299 intestinal cholesterol absorption (IMP, PMID:17142622): the cached full text of this UK
  FH genetics study contains no intestinal data; marked over-annotated rather than removed.
- Brain amyloid-beta / apoE clearance terms from mouse overexpression (PMID:20005821) kept as non-core;
  downstream neuroinflammation terms marked over-annotated.

## Disease alignment

dismech `LDLR-Related_Familial_Hypercholesterolemia` binds the trigger node to GO:0005041 (DECREASED),
matching core function 1 here. Its class-3 node was corrected (2026-10-09) from GO:0050750 (the
ligand-side receptor-binding term) to GO:0030169 low-density lipoprotein particle binding, the
receptor's own binding function.

## 2026-11-18 ORGANELLES Golgi batch 3 (Golgi apparatus rows)

- Rows: GO:0005794 IDA (PMID:17461796) and IEA (GO_REF:0000044; UniProt item ECO:0000269 PMID:17461796). Both stay KEEP_AS_NON_CORE; reasons extended with the check.
- PMID:17461796 is abstract-only in the cache (no PMC copy). The abstract: PCSK9 "sorted to post-ER compartments (i.e. endosomes in cell lines and Golgi apparatus in primary hepatocytes), where it colocalized with the LDLR". Marker and whether the receptor was endogenous cannot be read; kept on curator deference (rule 7).
- Biologically a biosynthetic and PCSK9-routing pool of a type I receptor (processed en route to the surface, PMID:6299582), not the site of LDL binding/uptake. No sub-compartment row.

## 2026-12-29 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

37 `MARK_AS_OVER_ANNOTATED` rows; the 21 `REMOVE`s are all bare `GO:0005515`. The split here was unusually clean
and informative: **the seven rows with no rodent donor are exactly the ones whose reasons argued from term
meaning**, and all seven survived or strengthened; **the 30 rows dismissed as rodent phenotype transfer all have
a real mouse study behind them**, and 22 were raised.

### The reference-level check cut both ways

Three donors looked like **background-strain annotation** — a paper about something else, using Ldlr-/- mice as
the atherosclerosis chassis. QuickGO *by reference* settled each one, and not the way I expected:

| Donor | Subject | Annotations | Verdict |
|---|---|---|---|
| [PMID:24255059] | miR-92a | **31 rows / 6 gene products**, mouse Ldlr with 6 | deliberate pathway curation → **raised** |
| [PMID:25524771] | miR-302a | **14 rows / 3 products**, Ldlr with 2 | deliberate → **raised** |
| [PMID:22927332] | Il27ra | **7 rows / 2 products**, Il27ra 6, **Ldlr exactly 1** | one developmental term on the chassis → **mark stands** |

A curator who annotates six participants of one experiment has read it. A curator who annotates the paper's
subject six times and adds one term to the background strain has done something else. The pattern is the
evidence, not the suspicion.

### Three rows removed because the cited paper does not contain the claim

- **`GO:0061771 response to caloric restriction` (×2) → `REMOVE`.** [PMID:24412220] has **20,095 words of cached
  full text and zero occurrences of "caloric"**; the animals were *"fed normal chow diet ad libitum"* — the
  opposite of restriction. Its only fasting is the overnight fast before a plasma draw (*"plasma cholesterol
  concentrations were drastically altered by both APOE and LDLR genotype"*), which is an assay condition. The
  paper is a genuine LDLR study; this term is not what it shows.
- **`GO:0030299 intestinal cholesterol absorption` → `REMOVE`.** [PMID:17142622] is a UK FH cohort study of
  mutation frequency and coronary risk. In 5,316 cached words, **"intestin" and "absorp" occur zero times**,
  while cholesterol occurs 79 times. An IMP asserts a mutant was assayed for the process; this paper assayed
  none.
- **`GO:0042802 identical protein binding` → `REMOVE`.** [PMID:26526611] studies *"the closed conformation of the
  LDL receptor"*, formed *"by interaction of two modules of the ligand binding domain (LR4-5) and a β-propeller
  motif"* — both parts of one receptor. The SPR used separated fragments, which a curator could read as
  intermolecular; two different fragments of one protein are still not identical proteins. **This is the second
  instance of this exact reading in two days** — PRKN's `GO:0042802` rests the same way on an intramolecular Ubl
  interaction. Worth a corpus sweep of that term.

### The PCSK9 role reversal: right, and confirmed two ways

`negative regulation of receptor recycling` and `negative regulation of LDL particle clearance`, both IDA
[PMID:17452316]. The reason — *"The regulator is PCSK9; LDLR is the regulated cargo"* — survived both checks:

1. **Reference level.** Nine annotations over three entities: `GO:0001920` on LDLR, **on PCSK9, and on
   ComplexPortal:CPX-128, the PCSK9–LDLR complex**. A deliberate three-entity curation, so this is a judgement to
   argue with, not a slip — and the complex legitimately carries it.
2. **Term level.** The non-IEA members of `GO:0010989` are **MYLIP, PCSK9, APOC3 and IL19** — everything that
   *reduces* LDL clearance — with LDLR the only substrate among them. And this review `ACCEPT`s `GO:0034383 LDL
   particle clearance` on three rows. A gene cannot both perform clearance and negatively regulate it.

Marked rather than removed, because the curator got the protease and the complex right in the same pass.

### The ontology check that saved a wrong action

`GO:0006629 lipid metabolic process` (×3) looked like a textbook `TOO_GENERAL`. It is not: I verified in QuickGO,
**with `GO:0008203` as a positive control**, that none of `GO:0006869` lipid transport, `GO:0034383` LDL particle
clearance or `GO:0042632` cholesterol homeostasis has `GO:0006629` among its ancestors. GO places transport and
homeostasis *outside* the metabolic-process branch, so nothing this review asserts entails the term — and
`TOO_GENERAL` requires entailment. Mark stands, but on that structural fact rather than on the original *"LDLR
does not catalyse lipid metabolic reactions"*, which is the molecular-function test applied to an `involved_in`
row.

### Where the original reasons were simply wrong on fact

- **`apical part of cell` (×2).** The reason said apical localisation *"is transferred from orthologs"*. It is
  not: the mouse donor is an **IDA** from [PMID:22848640], whose full text reports *"while only the LDLR was found
  over the apical brush border"* and *"at the basolateral membrane and apical surface (arrowheads) of absorptive
  cells in the ileum"*. The same curator, from the same paper, also recorded `GO:0016323 basolateral plasma
  membrane` — **the curator saw both surfaces and annotated both**. → `KEEP_AS_NON_CORE`.
- **`retinoid metabolic process`.** The reason conceded the uptake and denied the term. [PMID:8798405] is a
  quantitative knockout study across WT, LDLR-/-, apoE-/- and double-null mice that concludes *"the LDLR
  constitutes the major pathway for the clearance of retinyl ester"*.
- **Phospholipid rows (×6).** [PMID:18175806] used LDL-receptor-null hepatocytes and put a number on it:
  *"Strikingly, in the absence of the LDL receptor, PC incorporation into hepatocytes was inhibited by only 30%,
  whereas cholesteryl ether uptake was inhibited by 60-70%."* A measured minor route is the textbook case for
  non-core. (The triglyceride-biosynthesis row is the weakest of the three and is kept with that said: LDLR
  supplies substrate and performs none of the synthesis.)
- **`high-density lipoprotein particle clearance`.** The reason ends *"Not a core LDLR function"* — which is the
  definition of `KEEP_AS_NON_CORE`. The same IGI is `ACCEPT`ed for cholesterol homeostasis on six rows.
- **Amyloid rows (×6) and lysosomal catabolism (×2).** [PMID:20005821] is an LDLR **brain overexpression** study,
  and [PMID:22383525] supplies the cellular mechanism — *"an apolipoprotein E-independent pathway of Aβ uptake and
  degradation by astrocytes"*. LDLR acts in the very cell type whose activation state the other rows measure.
  Degradation is that paper's own endpoint, not an inference from uptake.

### Marks that stand on term meaning (11)

`phagocytosis` (×2 — clathrin uptake of a 4 kDa soluble peptide is not engulfment into a phagosome; full-text
request attached, since the uptake itself is well supported and CLAUDE.md forbids removing an unread IDA),
`molecular adaptor activity` (an adaptor bridges two *other* molecules; `GO:0005041` is accepted on eight rows and
is a core function), `cellular response to low-density lipoprotein particle` (the paper measured the receptor's
own synthesis and processing — binding one's own ligand is not responding to a stimulus), `artery morphogenesis`,
`lipid metabolic process` (×3), the two PCSK9 rows, and `negative regulation of multicellular organismal process`
(ARBA only, fits most of the proteome).

### Outcome

22 `KEEP_AS_NON_CORE`, 11 `MARK_AS_OVER_ANNOTATED`, 4 `REMOVE`; 7 new references, 4 source defects, 2 full-text
requests, 263 quotes verifying, `just validate` ✓ 3 warnings (unchanged from baseline).
