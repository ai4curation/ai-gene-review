# PEPR1 (Arabidopsis thaliana, At1g73080, UniProt Q9SSL9) — curation notes

Curated for the plant biosensor immune-receptor cohort (`projects/BIOSENSORS.md`, issue #3964),
which lists PEPR1/PEPR2 among the receptor and signalling genes worth curating because the
engineered chitin split-GFP biosensor borrows this receptor architecture.

**No provider deep-research file exists for this gene.** `just deep-research-claude-code ARATH PEPR1`
failed in this environment (the deep-research client reported the provider was not logged in), and no
Perplexity/OpenAI/Falcon credentials were available, so these notes are hand-written from the cached
publications plus PubMed. Per `CLAUDE.md` they are *not* named `-deep-research-*.md`. Generating a
provider report later would be useful.

## What the protein is

PEPR1 is a 1123-residue plasma-membrane leucine-rich-repeat receptor kinase (LRR-RK) with a
28-residue signal peptide, a 28-LRR ectodomain (residues 29-769), a single transmembrane helix
(770-790) and a cytoplasmic Ser/Thr kinase domain (827-1115; catalytic Asp954 as proton acceptor,
ATP-binding 833-841/855) [UniProtKB:Q9SSL9]. UniProt records EC 2.7.11.1 with both the Ser and Thr
Rhea reactions, N-glycosylation, and "Single-pass type I membrane protein". PANTHER places it in
PTHR48053.

It is the receptor for the **plant elicitor peptides (AtPep1-AtPep8)**, 23-residue peptides matured
from the C-termini of the PROPEP1-PROPEP8 precursors. Peps are *endogenous* damage/danger-associated
molecular patterns (DAMPs, "phytocytokines"), not microbe-derived PAMPs — this is the key difference
from FLS2/EFR and it matters for term choice (see "Ontology notes" below).

## Core evidence

### Pep perception (receptor activity)

- PEPR1 was isolated as the AtPep1 binding protein: a radiolabelled AtPep1 analogue bound
  suspension cells with Kd 0.25 nM, a photoaffinity analogue labelled a ~170 kDa membrane protein,
  and tryptic peptides identified At1g73080
  [source: PMID:16785433 "An (125)I-labeled AtPep1 analog interacted with suspension-cultured Arabidopsis with a K(d) of 0.25 nM, and an (125)I-labeled azido-Cys-AtPep1 photoaffinity analog specifically labeled a membrane-associated protein of approximately 170 kDa"]. Receptor identity was confirmed
  by loss of function in two SALK insertion mutants and gain of function (alkalinisation response to
  AtPep1) in transgenic tobacco cells expressing the At1g73080 transgene.
- Ligand range: PEPR1 is a receptor for Pep1-Pep6, whereas PEPR2 is a receptor only for Pep1 and
  Pep2 [source: PMID:20179141 "Photoaffinity labeling and binding assays using transgenic tobacco (Nicotiana tabacum) cells expressing PEPR1 and PEPR2 clearly demonstrated that PEPR1 is a receptor for Pep1-6 and that PEPR2 is a receptor for Pep1 and Pep2"]. PEPR1 is therefore the
  broader-specificity of the two receptors.
- Structure: the crystal structure of the PEPR1 LRR ectodomain with AtPep1 (PDB 5GR8) shows AtPep1
  fully extended along the inner surface of the LRR superhelix, with Asn23 of AtPep1 making
  extensive contacts; AtPep1 induces PEPR1(LRR)-BAK1(LRR) heterodimerisation in vitro
  [source: PMID:25475059 "The structure reveals that AtPep1 adopts a fully extended conformation and binds to the inner surface of the superhelical PEPR1LRR"].
- Genetics: single `pepr1` and `pepr2` mutants retain AtPep1 sensitivity but the `pepr1 pepr2`
  double mutant is completely insensitive, including for AtPep2 and AtPep3
  [source: PMID:20200150 "wild type plants and the pepr1 and pepr2 mutants, affected in PEPR1 and in its homologue PEPR2, are sensitive to AtPep1, but that the double mutant pepr1/pepr2 is completely insensitive"]. Pep perception triggers receptor-dependent plasma-membrane anion-channel activation
  and depolarisation.

### Kinase activity and immediate substrates

- PEPR1 interacts specifically with the receptor-like cytoplasmic kinases BIK1 and PBL1 and
  phosphorylates BIK1 in response to Pep1
  [source: PMID:23431184 "PEPR1 specifically interacts with receptor-like cytoplasmic kinases botrytis-induced kinase 1 (BIK1) and PBS1-like 1 (PBL1) to mediate Pep1-induced defenses"].
  The same paper places PEPRs/BIK1 in ethylene-amplified immunity: "ET-induced expression of
  defense genes and resistance to Botrytis cinerea were compromised in pepr1/pepr2 and bik1
  mutants".
- The isolated cytoplasmic domain autophosphorylates on Thr and strongly on Tyr; Tyr995 is the
  major in-vitro Tyr autophosphorylation site, and PEPR1(Y995F)/PEPR1(Y995D) transgenics in the
  `pepr1/2` background lose Pep1-induced root-growth inhibition and Pep1-induced PROPEP1/MPK3/
  WRKY33/RBOHD expression [PMID:40431080]. So the receptor's own kinase activity is required for
  output, and the "Ser/Thr kinase" label understates an experimentally dual-specificity kinase.
- Co-receptor: PEPR1 associates with BAK1/SERK3 [PMID:20018402; PMID:25475059]. BAK1 C-terminal
  tail phosphorylation is required for Pep1-induced PEPR1 internalisation and immune signalling,
  and the two receptors are endocytosed together [source: PMID:41345823 "the ligand-induced PEPR1 endocytosis depends on its kinase activity and requires BAK1 C-terminal tail phosphorylation"].

### Downstream and physiological outputs

- Ca2+/cGMP branch: Peps activate inward Ca2+-permeable channels in mesophyll cells in a
  PEPR1- and CNGC2-dependent manner [PMID:21088220]. Pep-induced cGMP generation and downstream
  signalling are lost when the *predicted* PEPR guanylyl cyclase active site is mutated
  [source: PMID:23150556 "Pep application causes in vivo cGMP generation and downstream signaling that is lost when the predicted PEPR receptor guanylyl cyclase (GC) active site is mutated"].
- Immunity to bacteria: Pep1-induced defense gene induction and enhanced resistance to
  *Pseudomonas syringae* pv. tomato DC3000 were **partially reduced in single `pepr1` and `pepr2`
  mutants and abolished in the double mutant** [PMID:20179141]. Peps/PEPRs also act in stomatal
  immunity: `pepr1 pepr2` plants supported more bacterial growth after spraying but not after
  infiltration [PMID:29716993].
- Local-to-systemic coupling: `pepr1 pepr2` plants have reduced basal defence against
  hemibiotrophs and reduced systemic immunity; Pep2 treatment co-activates the normally
  antagonistic jasmonate and salicylate branches [PMID:24357608].
- Backup for MAMP signalling: when BAK1 is depleted (as pathogens cause), the PEPR pathway becomes
  necessary for basal resistance, including to *Colletotrichum higginsianum*
  [source: PMID:26574534 "the PEPR pathway ensures basal resistance when MAMP-triggered defenses are compromised by BAK1 depletion"]. Note this is also the clearest demonstration that PEPR function
  is partly BAK1-independent.
- Amplification of PAMP-triggered immunity: a fungal NLP pattern (SsNLP1 from *Sclerotinia
  sclerotiorum*) induces PEPR expression, and SsNLP1-triggered ROS, defense-gene activation and
  resistance are enhanced in PEPR1-overexpressors and reduced in `pepr1 pepr2`
  [PMID:42352991]. PEPR1 is the phytocytokine amplifier, not the NLP receptor.
- Wounding/herbivory and JA: PEPR1 and PEPR2 are transcriptionally induced by wounding, methyl
  jasmonate, Peps and PAMPs [PMID:20179141]; the PEPR1 and PEPR2 promoters are activated by
  herbivore attack, and `pepr1 pepr2` plants show reduced resistance to *Spodoptera littoralis*
  and reduced JA accumulation after exposure to oral secretions [PMID:26034129].
- Trafficking: fluorescent bioactive Pep1 decorates the plasma membrane in a receptor-dependent
  manner and co-internalises with PEPRs; signalling requires clathrin [PMID:27651494].

## The guanylate cyclase annotation is disputed — the main judgement in this review

GOA carries `GO:0004383` guanylate cyclase activity on PEPR1 by **IDA** from PMID:21088220
(TAIR), plus an automatic `GO:0006182` cGMP biosynthetic process row inferred from it
(GO_REF:0000108). The underlying claim is the "moonlighting GC centre nested in the kinase
domain" model of the Gehring/Irving group [PMID:29355445].

The claim was challenged in the same journal, with numbers:

- Ashton, "Guanylyl cyclase activity in plants?" [PMID:21527716] computes from the reported
  specific activity that "Each molecule of this putative recombinant GC synthesizes one cGMP
  molecule every 10 d", against "recombinant and native human GC molecules synthesize 10³–10⁴
  cGMP molecules per second, 10⁹- to 10¹⁰-fold faster"; notes the activity is consistent with
  "0.0001% contaminating bacterial GC"; that "it is unlikely that the recombinant AtPepR1-GC will
  fold in the same way as it does in the intact AtPepR1 molecule"; and concludes "it is not clear
  that the AtPepR1-GC fragment has intrinsic GC activity, and even if it does it is likely to be
  insufficient to have a regulatory role".
- The assay was on an isolated recombinant "GC centre" fragment, not on intact PEPR1, and the
  PEPR1 structures and signatures available are a canonical LRR ectodomain plus a canonical Ser/Thr
  kinase domain [UniProtKB:Q9SSL9; PMID:25475059] — no nucleotidyl-cyclase fold is recorded.
- The in-planta support is real but indirect: mutating the *predicted* GC active site abolishes
  Pep-induced cGMP and signalling [PMID:23150556]. Because the predicted centre lies inside the
  kinase domain, such a mutation is also expected to perturb kinase function, so the experiment
  does not separate the two activities. The same group's own later framing concedes the activity
  is "comparatively low" and argues it works only because it is "highly localized"
  [PMID:29355445].

Reading: there is a measured in-vitro activity whose physiological relevance is not established,
which is `MARK_AS_OVER_ANNOTATED` under the promiscuous-activity tiers in
`projects/ENZYME_SPECIFICITY.md` — not `REMOVE` (plants have no identified canonical GC that would
make this a mis-assigned reaction) and not `ACCEPT`. The derived `GO:0006182` row is treated the
same way for consistency. The honest experiment that would settle it is a cyclase assay on
full-length PEPR1 plus a kinase-dead/cyclase-dead separation; this is recorded as a knowledge gap
and a suggested experiment.

## Plasmodesma annotation

`GO:0009506` plasmodesma is an HDA row from the plasmodesmal proteome [PMID:21533090]. That
fraction cannot separate a plasmodesma-resident protein from an abundant plasma-membrane receptor
kinase, because "The pore is lined by plasma membrane (PM) that is continuous between adjacent
cells", and the PD-proteome "still has a significant number (35%) of putative cytoplasmic
contaminants". The authors did image a set of candidates, and that imaging is *not* evidence
against the annotation: "Genes for six RLKs and the β1-3 glucanase were cloned and expressed",
and of those, "Of the six RLKs, three showed uniform labelling of the PM" while "a punctate
pattern of fluorescence, often combined with PM labelling, was identified for three of the RLKs:
At1gG56145, At4g21380, and At5g24010" — so half the receptor-like kinases tested did target
plasmodesmata, and the authors read that as plasmodesmal membranes being rich in receptor-like
functions. The "From 15 candidates we identified three receptor-like kinases, a tetraspanin and a
protein of unknown function as novel potential plasmodesmal proteins" abstract sentence counts the
six RLKs plus the glucanase plus "A random selection of eight candidates", so fifteen is not the
RLK denominator. What the row lacks is evidence about PEPR1 itself, which was never imaged. Marked
over-annotated on that ground plus the two fraction caveats, with the real location (plasma
membrane) kept from four independent rows.

## Ontology notes

- GO has **no DAMP-receptor molecular function term**. `GO:0038187` pattern recognition receptor
  activity is defined as "Combining with a pathogen-associated molecular pattern (PAMP)", so it
  does not fit a receptor for an endogenous peptide, and `GO:0140426`
  pathogen-associated molecular pattern receptor signaling pathway (used for FLS2, EFR, RLP23) is
  likewise PAMP-specific. `GO:0001653` peptide receptor activity, already annotated by IDA, is the
  correct and informative MF.
- For the pathway, `GO:0002221` pattern recognition receptor signaling pathway is the right term:
  its definition explicitly covers DAMPs ("or damage-associated molecular pattern (DAMPs),
  endogenous molecules released from damaged cells"). Oddly, its cell-surface child `GO:0002752`
  **narrows** the definition back to PAMPs only ("PRRs bind pathogen-associated molecular pattern
  (PAMPs), structures conserved among microbial species"), which looks like a definitional
  inconsistency between parent and child; raised as a suggested question rather than used here.
- Comparator check for the proposed rows (QuickGO, taxon 3702, exact term usage — verified
  non-empty, so the negatives below are real):
  - `GO:0002221` has 50 Arabidopsis annotations including **BIK1 (IMP, IBA) and PBL1 (IBA)** —
    PEPR1's own direct substrates — but not PEPR1.
  - `GO:0002752` has CERK1 (IDA, IBA) and LYK3 (IBA); `GO:0140426` has FLS2, EFR, RLP23, RLP42 etc.
  - `GO:0042742` defense response to bacterium is annotated to **PEPR2 by IMP from PMID:20179141**,
    the very paper that reports the same partial loss of DC3000 resistance in the `pepr1` single
    mutant. PEPR1 is missing it. This asymmetry is a curation gap rather than a convention: the
    receptor performs the perception step that initiates the defense response, and its paralog
    carries the term on identical evidence.
  - PEPR2 also carries `GO:0042277` peptide binding (IDA, PMID:20179141) where PEPR1 does not, but
    PEPR1's `GO:0001653` peptide receptor activity (IDA) is the more informative statement of the
    same fact, so no `NEW` row is proposed for it (it would also be redundant with what is carried).

## Annotations GOA does not have and this review does *not* propose

- `GO:0090332` stomatal closure, `GO:0048364` root development, root-hair terms: Pep application
  does these things [PMID:29716993; PMID:33131060; PMID:38425796] but almost all of the published
  genetics is the `pepr1 pepr2` double mutant, so the effects are not isolated to PEPR1, and they
  are downstream physiological consequences of receptor signalling rather than work PEPR1 performs.
- Abiotic-stress terms: AtPep3 improves salinity-stress tolerance and the effect is PEPR-dependent
  [PMID:29760074], and Peps act in ethylene-amplified immunity [PMID:23431187], but these are
  ligand-application and double-mutant results that place the *pathway*, not PEPR1 individually, in
  those processes.
- `GO:0050832` defense response to fungus: `pepr1 pepr2` is compromised for *Botrytis*
  [PMID:23431184] and *Colletotrichum* [PMID:26574534] and `pepr1 pepr2` reduces SsNLP1-triggered
  resistance to *Sclerotinia* [PMID:42352991], but again these are double-mutant phenotypes.
  Worth adding if single-mutant data appear; recorded as a question.
- `GO:0004675` transmembrane receptor protein serine/threonine kinase activity is the most accurate
  MF for the receptor as a whole and is used in `core_functions`, but it is a descendant of the
  `GO:0004674` row GOA already carries, so proposing it as a `NEW` annotation would be redundancy
  rather than added coverage.

## Open questions

- Does intact PEPR1 have guanylyl cyclase activity at a rate that could matter, and can the
  cyclase and kinase activities be separated genetically?
- Tyr995 autophosphorylation is required in vivo [PMID:40431080]; PEPR1 is annotated as a Ser/Thr
  kinase only. Is the dual specificity physiological, and should PEPR1 carry a tyrosine-kinase
  term?
- PEPR1 binds Pep1-Pep6 while PEPR2 binds only Pep1/Pep2 [PMID:20179141]. What does the extra
  ligand range buy the plant, and are there Pep3-Pep6-specific, PEPR1-only outputs?
- PEPR1 was recovered in the plasmodesmal proteome [PMID:21533090]. Is there any
  plasmodesma-specific pool, and does Pep signalling move between cells?
