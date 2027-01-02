# INSRR (insulin receptor-related receptor, IRR; UniProtKB:P14616) — review notes

Provider deep research (`INSRR-deep-research-*.md`) was not available for this review.
These notes replace it: they record the literature read for this review, with inline
provenance, and the PubMed queries run. No file in this folder is provider output.

## Literature search

- PubMed esearch (2026-12-07): `insulin receptor-related receptor alkaline` returned 20
  records (PMIDs 42429174, 42196349, 38132452, 37055497, 36038798, 36012515, 34002209,
  33713705, 32708676, 31615897, 29156593, 28438671, 30695555, 26154399, 26085948,
  25597417, 24121506, 23220417, 22649711, 21641549).
- PubMed esearch: `Preserved pancreatic beta-cell development insulin receptor-related
  receptor` (PMID:11463843); `Testis determination requires insulin receptor family
  function` (PMID:14628051); `insulin receptor-related receptor hybrid insulin receptor`
  (surfaced PMID:15629149).
- Newly cached for this review: PMID:37055497, 28438671, 24121506, 23220417, 33713705,
  22649711, 11463843, 14628051, 15629149 (abstract-only unless stated in the cache).

## What INSRR is

- A member of the insulin receptor (IR) family of receptor tyrosine kinases, with INSR and
  IGF1R. Like them it is made as a single precursor cleaved into alpha and beta chains that
  form a disulfide-linked (alpha-beta)2 receptor: UniProt "Probable tetramer of 2 alpha and
  2 beta chains linked by disulfide bonds".
- It was long an orphan receptor: [PMID:21641549 "none of the known IR or IGF-IR ligands
  can activate IRR"]; insulin activates IR strongly and IGF-IR weakly [PMID:21641549
  "Whereas insulin produced a strong autophosphorylation response in IR and a weaker one in
  IGF-IR (Figure 3A, central and right sections), but not in IRR"].
- It is activated by mildly alkaline extracellular pH [PMID:21641549 "an orphan receptor
  tyrosine kinase of the insulin receptor family, can be activated by alkaline media both
  in vitro and in vivo at pH >7.9"]. The activation is specific, dose-dependent, reversible
  and positively cooperative, and is set by the L1F ectodomain [PMID:21641549 "The pH
  sensitivity of IRR is primarily defined by its L1F extracellular domains"]. A tyrosine
  double mutant of the activation loop (UniProt MUTAGEN 1145-1146 YY->FF) abolishes the
  alkali-induced phosphorylation [PMID:21641549 "No tyrosine phosphorylation of the mutant
  was observed upon alkali treatment"].
- Mechanism: L1C and L2 regions plus five IRR-specific residues contribute [PMID:24121506
  "IRR activation is not based on a single residue deprotonation in the IRR ectodomain but
  rather involves synergistic conformational changes at multiple points"]. Cryo-EM of the
  human IRR ectodomain at pH 7 and pH 9 [PMID:37055497 "upon pH increase, electrostatic
  repulsion of the pH-sensitive motifs of IRR disrupts its autoinhibited state and promotes
  a scissor-like rotation between two protomers, leading to a T-shaped active
  conformation"].

## Where it acts and what it does in vivo

- Expression is restricted: kidney beta-intercalated cells, gastric enterochromaffin-like
  cells, pancreatic islet cells, and some neurons that co-express TrkA [PMID:21641549
  "Largest concentrations of IRR are found in the kidney where it is restricted to B type
  intercalated tubular cells (β-IC)"].
- Physiology: Insrr-null mice fail to excrete a bicarbonate load promptly and develop a
  more severe metabolic alkalosis, with lower pendrin and V-ATPase B1 abundance
  [PMID:21641549 "IRR disruption impaired renal adaptation to alkali loading since IRR−/−
  mice developed metabolic alkalosis in response to this challenge"]; [PMID:22649711
  "Higher concentrations of bicarbonate and CO(2)were found in the blood ofinsrr knockout
  mice in response to metabolic alkalosis"]. Review: PMID:23220417.
- Signalling: alkali-activated IRR phosphorylates IRS-1; AKT phosphorylation was seen with
  overexpressed IRR in CHO cells but ERK1/2 was not changed [PMID:21641549 "no change of
  ERK 1,2 basal phosphorylation level in each of three cell lines was detected in response
  to alkaline stimulation"]. With endogenous IRR in MIN6 beta cells, alkali induced
  linsitinib-sensitive IRS-1 phosphorylation and actin remodelling but no AKT
  phosphorylation [PMID:28438671 "However, in contrast with insulin stimulation, no protein
  kinase B (Akt/PKB) phosphorylation was detected as a result of alkali treatment"].
- A yeast two-hybrid study found no binding of the IRR intracellular domain to IR/IGF1R
  partners [PMID:15629149 "Using the intracellular part of the IRR we found no association
  with any of the tested signaling molecules"]. This conflicts with the IRS-1
  phosphorylation data; the IRR juxtamembrane region carries an NPEY motif (residues
  957-960 of P14616, read from the UniProt sequence), the IRS/PTB-docking motif of INSR,
  while the C-terminal tail has no YxxM motif (the INSR p85-binding motif type).
- Glucose homeostasis and beta-cell function are normal without IRR [PMID:11463843
  "islet morphology, beta-cell mass, and secretory function are not affected in
  IRR-deficient mice"]. The same paper notes heterodimer formation with IR or IGF-1R
  [PMID:11463843 "it has been shown to engage in heterodimer formation with insulin or
  IGF-1 receptors"].
- Redundant developmental role: Ir/Igf1r/Irr triple mutant XY mice show sex reversal
  [PMID:14628051 "XY mice that are mutant for all three receptors develop ovaries and show
  a completely female phenotype"]. This is a redundancy finding about the family; it is
  recorded as a question, not an annotation.

## Phylogeny and PAINT

- PANTHER 19.0 places INSRR (PTHR24416:SF338) below the IR-clade node PTN000699611
  (Bilateria) and as sister to tetrapod IGF1R at PTN002400529 (duplication after
  Euteleostomi, before Tetrapoda). The INSRR clade node is PTN008618303 (Tetrapoda, 18
  leaves), consistent with [PMID:23220417 "IRR is highly conserved since its divergence from
  the insulin and insulin-like growth factor receptors in amphibia"].
- PAINT IRDs at PTN008618303 already block GO:0042593, GO:0043410, GO:0051897 (from
  PTN000699611) and GO:0046328, GO:0048009 (from PTN002814784). None of these terms is on
  the INSRR GOA file (the IRDs are working), so no existing row carries a
  `propagation_review.paint_losses` entry (the validator matches the loss term to the row
  term). Judgement of each loss is recorded in the PTHR24416 family review node
  assessments.
- Not blocked: GO:0005009 insulin receptor activity and GO:0008286 insulin receptor
  signaling pathway still descend from PTN000699611 to INSRR. INSRR is not activated by
  insulin, so these IBAs are removed here and an IRD at PTN008618303 is proposed in the
  family review. GO:0005899 (a structurally defined disulfide-linked heterotetramer) and
  GO:0005886 are kept; GO:0030424 axon is marked over-annotated for INSRR (no axonal data).

## Interaction rows

- HSP90AB1 (PMID:22939624, 33961781, 35384245), MEOX2 (PMID:32296183, HuRI Y2H) and INSR
  (PMID:33961781, 35384245) protein-binding IPIs: bare GO:0005515, removed per policy. The
  INSR association is consistent with IR/IRR hybrid receptors, which GO:0005899 already
  covers.
- GO:0043235 signaling receptor complex IDA (PMID:23382219): the paper is a PX-FERM
  sorting-nexin cargo screen; INSRR is not named in the cached text (screen data are in
  the supplement). The term is true (INSRR is a receptor heterotetramer) but entailed by
  GO:0005899.

## 2027-01-02: GO:0004672 aligned with the sibling reviews, and a stale node reference fixed

Two corrections, both raised in review of the family batch:

- **`GO:0004672` protein kinase activity is now `MODIFY` → `GO:0004713`, not `TOO_GENERAL`.**
  The row's earlier `reason` said "the InterPro evidence of this row stops at a generic
  kinase domain". That is not what the row carries: its supporting entities are
  IPR001245 *and* IPR008266, and IPR008266 is the tyrosine-protein kinase active site
  [source: file:human/INSRR/INSRR-uniprot.txt "IPR008266; Tyr_kinase_AS."]. So the row's own
  evidence does resolve tyrosine specificity, which is the bar the 2026-11-14 ruling
  sets for `MODIFY`. The same signature pair is MODIFYed to `GO:0004713` in the human
  INSR, human IGF1R, mouse Insr and DROME InR reviews; INSRR was the only one reading it
  the other way, and the inconsistency was within a single PR.
- **The `GO:0005009` reason cited the wrong PAINT node.** It said the family review
  proposes an IRD for `GO:0005009` at the INSRR node PTN008618303. The final assessment
  in `interpro/panther/PTHR24416/PTHR24416-review.yaml` instead requests `ADD_IRD` at
  PTN002814784, the Euteleostomi node holding IGF1R as well as INSRR and no INSR,
  "because the loss covers both subfamilies". The first-draft INSRR-only proposal was
  superseded there. The `GO:0008286` reference to PTN008618303 elsewhere in this review
  is correct and is unchanged — that IRD really does sit on the INSRR branch only.
