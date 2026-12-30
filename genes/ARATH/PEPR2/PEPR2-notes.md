# PEPR2 (Arabidopsis thaliana, At1g17750, UniProt Q9FZ59) — curation notes

Curated for the plant biosensor immune-receptor cohort (`projects/BIOSENSORS.md`, issue #3964),
which lists PEPR1/PEPR2 among the receptor and signalling genes worth curating because the
engineered chitin split-GFP biosensor borrows this receptor architecture. PEPR2 was the last
Arabidopsis gene on that issue's candidate list without a review; LYK5, LYK4, PEPR1, PBL27, MPK3,
WRKY33 and RPS4 are already in `genes/ARATH/`.

**No provider deep-research file exists for this gene.** `just deep-research-claude-code ARATH
PEPR2` failed in this environment with "Not logged in", exactly as recorded for PEPR1, and no
Perplexity/OpenAI/Falcon credentials were available, so these notes are hand-written from the
cached publications plus the UniProt record. Per `CLAUDE.md` they are *not* named
`-deep-research-*.md`. Generating a provider report later would be useful.

**No `PEPR2-phylo.yaml`.** `just phylo ARATH PEPR2` needs the PANTHER 19.0 sqlite release, which is
not present here (`just fetch-panther-release` was not run; `just check-panther-release` also
reports the pinned release is behind PANTHER 20). No verdict in this review overrules an IBA row,
so the tree extract is not required by the IBA rules — the one IBA row (plasma membrane) is
accepted.

## What the protein is

PEPR2 is a 1088-residue plasma-membrane leucine-rich-repeat receptor kinase (LRR-RK): a 26-residue
signal peptide, a 26-LRR ectodomain (extracellular region 27-739, 18 predicted N-glycosylation
sites), a single transmembrane helix (740-760) and a cytoplasmic Ser/Thr kinase domain (794-1080,
catalytic Asp921 as proton acceptor, ATP-binding 800-808 and 822)
[file:ARATH/PEPR2/PEPR2-uniprot.txt, "TRANSMEM        740..760"]. UniProt records EC 2.7.11.1 with
both the Ser and Thr Rhea reactions and "Single-pass type I membrane protein". PANTHER places it in
PTHR48053, the same family as PEPR1.

It is the second receptor for the **plant elicitor peptides (AtPeps)**, 23-residue peptides matured
from the C-termini of the PROPEP precursors. Peps are *endogenous* damage/danger-associated
molecular patterns (DAMPs, "phytocytokines"), not microbe-derived PAMPs — the same term-choice
problem flagged in the PEPR1 notes applies here (GO has no DAMP-receptor MF term; see
`suggested_questions`).

PEPR2 was identified as a plasma-membrane LRR-RK with 76% amino acid similarity to PEPR1
[PMID:20179141 "we identify a plasma membrane\nLRR receptor kinase, designated PEPR2, that has 76%
amino acid similarity to\nPEPR1"]. Its ligand range is narrower than PEPR1's: PEPR1 binds Pep1-Pep6
and PEPR2 binds only Pep1 and Pep2 [PMID:20179141 "PEPR1 is a receptor for Pep1-6 and that PEPR2 is
a receptor\nfor Pep1 and Pep2"], shown by photoaffinity labelling and binding assays in transgenic
tobacco cells expressing each receptor.

## Core evidence

### Pep perception (receptor activity)

- Binding and gain of function in a heterologous host: "Photoaffinity labeling and binding assays
  using\ntransgenic tobacco (Nicotiana tabacum) cells expressing PEPR1 and PEPR2 clearly\ndemonstrated
  that PEPR1 is a receptor for Pep1-6 and that PEPR2 is a receptor\nfor Pep1 and Pep2"
  [PMID:20179141]. This is the IDA behind the GO:0042277 peptide-binding row, and it supports the
  more informative GO:0001653 peptide receptor activity that PEPR1 already carries by IDA from the
  equivalent experiment.
- Genetics: the single mutants retain Pep sensitivity, the double mutant loses it. "wild type\nplants
  and the pepr1 and pepr2 mutants, affected in PEPR1 and in its homologue\nPEPR2, are sensitive to
  AtPep1, but that the double mutant pepr1/pepr2 is\ncompletely insensitive" [PMID:20200150]. The
  same paper shows the receptors are needed for the earliest membrane event: "AtPep1\ntriggers a
  receptor-dependent transient depolarization through activation of\nplasma membrane anion channels,
  and that this effect is absent in the double\nmutant pepr1/pepr2".
- Partial single-mutant contribution to immunity: "The effects of Pep1 application on
  defense-related gene\ninduction and enhancement of resistance to Pseudomonas syringae pv tomato
  DC3000\nwere partially reduced in single mutants of PEPR1 and PEPR2 and abolished\ncompletely in
  double mutants" [PMID:20179141]. The *single* `pepr2` phenotype is what makes
  GO:0042742 defense response to bacterium attributable to this gene rather than only to the pair.

### A second ligand: CLE14, and a non-immune role

PEPR2 — unlike PEPR1 — is also a receptor for the CLE14 peptide in the phosphate-starvation root
response: "CLV2 and PEPR2 receptors perceive CLE14 and trigger RAM differentiation,\nwith concomitant
downregulation of SHR/SCR and PIN/AUXIN pathway" [PMID:28586647]. The trigger is iron mobilisation
under low Pi: "Low Pi stress induces iron mobilization in the RAM through the\naction of LPR1/LPR2,
causing expression of CLE14 in the proximal meristem\nregion." UniProt curates the interaction
(`CC SUBUNIT`, "Interacts with CLE14", ECO:0000269|PubMed:28586647). Only the abstract is cached, so
the proposed GO:0010082 regulation of root meristem growth row is flagged as resting on the authors'
own summary statement plus the curated UniProt interaction, not on figures I have read.

### Kinase activity and signalling output

Direct demonstration of PEPR2 kinase activity is thinner than for PEPR1. Liu et al. assayed PEPR1 and
extended the conclusion: "In vitro and in vivo studies suggested that PEPR1, and \nlikely PEPR2,
directly phosphorylates BIK1 in response to Pep1 treatment" [PMID:23431184], and the genetic readout
is receptor-level rather than PEPR1-specific: "both ET and Pep1 treatments induced BIK1
phosphorylation in a PEPR-dependent \nmanner". With an intact kinase domain, catalytic Asp921, the two
Rhea reactions and EC 2.7.11.1 on the record, the Ser/Thr kinase rows are sound; the transmembrane
receptor kinase term used in `core_functions` is stated with that caveat in its description.

### Receptor complex

- BAK1: the abstract names PEPR2 directly — "the identification of an additional RLK, PEPR1, and its
  closest\nhomolog, PEPR2 as BAK1-interacting RLKs" [PMID:20018402], curated by UniProt as
  "Interacts with BAK1". The LRR-RK network paper states the general requirement: "Ligand-induced
  activation of BRI1, FLS2 or PEPR1/2 signaling requires physical interaction with the LRR-RK
  co-receptor BRI1-ASSOCIATED KINASE 1 (BAK1)" [PMID:29320478]. A GO:0043235 receptor complex row
  was considered on this basis and rejected: no Arabidopsis LRR-RK co-receptor complex, FLS2-BAK1
  included, carries that term in GOA, so the absence is a convention rather than a gap. The point is
  raised in suggested_questions instead.
- APEX (AT5G63710, Q8W4S5): one of the IntAct partners, and the only one of the ten bare
  protein-binding rows with follow-up. The network paper validated it on full-length receptors in
  plant cells — "PEPR1/2 both associated with APEX in plant cells in the presence or absence of
  Pep2, a peptide ligand for PEPR1/2" — and showed that "APEX interacts with PEPR1/2 in a
  ligand-independent manner and a wild-type APEX dosage is required for appropriate Pep2-indu[ced]"
  responses. The informative content of that result sits on APEX (a regulator of PEPR signalling),
  not on PEPR2's own molecular function, so the row is still removed as uninformative; the finding is
  recorded on the reference and raised in `suggested_questions`.

### The other eight protein-binding rows

Nine of the ten GO:0005515 rows come from the Cell Surface Interactome, an all-by-all screen of
isolated LRR **ectodomains** produced in *Drosophila* S2 cells, deliberately run so that binding is
ligand-independent: "We ensured that the protein concentrations contained in the media were
sufficient to measure interaction in a ligand-independent manner due to the sensitized nature of the
assay" [PMID:30806640]. The authors frame the output as hypothesis generation: "direct physical
interaction with a receptor of known biological function is a valuable predictor of function for
uncharacterized receptors". High-confidence interactions retested at 92%, so these are real contacts;
they simply carry no functional information about PEPR2, which is what the bare-term policy is for.

### Physiological roles beyond the bacterial assay

Recorded here rather than as annotations, because each rests on the `pepr1 pepr2` double mutant and
is already covered by the accepted GO:0042742 or by the non-core response rows:

- Stomatal immunity: "synthetic Arabidopsis Peps (AtPeps) effectively induced\nstomatal closure in
  wild-type but not pepr1 pepr2 mutant leaves" and "The mutant plants\nlacking both PEPR1 and PEPR2
  (pepr1 pepr2) displayed enhanced bacterial growth\nafter being sprayed with Pseudomonas syringae pv
  tomato (Pst) DC3000, but not\nafter pathogen infiltration into leaves" [PMID:29716993].
- Local-to-systemic coupling and hormone-branch co-activation: "co-activation of otherwise
  antagonistic\njasmonate- and salicylate-mediated immune branches as a key output of
  PEPR\nsignalling", and "as well as basal defences against hemibiotrophic\npathogens, systemic
  immunity is reduced in pepr1 pepr2 plants" [PMID:24357608].
- Basal immunity when BAK1 is depleted by a pathogen: "BAK1 depletion is linked to defense activation
  through the\nendogenous PROPEP peptides (Pep epitopes) and their LRR receptor kinases\nPEPR1/PEPR2"
  [PMID:26574534].
- Herbivory: "promoters of both Pep-receptors, PEPR1 and PEPR2, as well as PROPEP3 are\nstrongly
  activated upon herbivore attack", and "pepr1 pepr2 double mutant\nplants, which are insensitive to
  Peps, display a reduced resistance to feeding\nSpodoptera littoralis larvae and a reduced
  accumulation of jasmonic acid upon\nexposure to herbivore oral secretions" [PMID:26034129].

## Ontology notes

- **GO:0042277 peptide binding (IDA) → GO:0001653 peptide receptor activity.** The row's *own*
  reference demonstrates receptor function, not just binding: loss of Pep1 response in `pepr2`, gain
  of Pep1/Pep2 binding in tobacco cells expressing PEPR2. PEPR1 carries GO:0001653 by IDA from the
  equivalent experiment, so this is the term TAIR would plausibly use.
- **GO:0004672 protein kinase activity → GO:0004674.** IPR008271 is the serine/threonine-protein
  kinase active-site signature, so this row's own evidence reaches the Ser/Thr term, which the gene
  already carries.
- **GO:0006952 defense response and GO:0009617 response to bacterium are TOO_GENERAL**, both being
  ancestors of the accepted GO:0042742 defense response to bacterium and imprecise on their own
  (defence against what? response of what kind?). Both are ARBA rows, so MODIFY is not available:
  an association rule's evidence stops at the general term. Matches the PEPR1 review, which marked
  GO:0006952 and GO:0051707 TOO_GENERAL.
- **GO:0009611 response to wounding and GO:0009753 response to jasmonic acid are KEEP_AS_NON_CORE.**
  The IEP rows record exactly what was measured — "Both PEPR1 and PEPR2 were transcriptionally
  induced by\nwounding, treatment with methyl jasmonate, Pep peptides, and
  pathogen-associated\nmolecular patterns" [PMID:20179141] — which is as precise as the evidence
  allows, but transcriptional induction by these stimuli is peripheral to the receptor's core
  function. Same treatment as PEPR1.
- **No DAMP-receptor MF term exists.** GO:0038187 pattern recognition receptor activity and
  GO:0140426 are PAMP-specific by definition; only the signalling-pathway term GO:0002221 explicitly
  covers DAMPs. Carried over from the PEPR1 review as a question for GO.

## Open questions carried into the review

1. Is PEPR2 itself an active protein kinase, and does it phosphorylate BIK1/PBL1 directly?
2. Does PEPR2 bind CLE14 directly, or only as part of a CLV2-containing complex?
3. Should APEX carry a regulatory annotation for PEPR signalling, and should PEPR2 carry a
   receptor-complex component term for the PEPR2-BAK1 and PEPR2-APEX complexes?
4. Does the narrower Pep1/Pep2 ligand range give PEPR2 outputs distinct from PEPR1's, beyond the
   CLE14 root-meristem role that is PEPR2-specific?
