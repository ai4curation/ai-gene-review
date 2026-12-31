# TGFBR3L (H3BV60) curation notes

## Literature search (2026-12-07)

No deep-research provider output was generated for this gene (no provider API
keys in this environment); these notes are the literature synthesis.

Query run against PubMed E-utilities on 2026-12-07: `TGFBR3L[tiab]` returned 11
records. The ones about the protein were fetched into `publications/`:
PMID:33396509 and PMID:34910520 (full text), PMID:35957608, PMID:40090584,
PMID:40988449 and PMID:36952069. PMID:40816206 is only an erratum notice for
PMID:40090584. The others (goose and sheep selection scans, a bovine fetal ovary
expression study, a neuroblastoma SNP association, an Nr5a1 enhancer study) do
not study the protein's function.

## What the protein is

- A single-pass membrane protein: signal peptide, an extracellular region
  carrying one truncated ZP (zona pellucida) domain, a transmembrane helix
  (245-265) and a short cytoplasmic tail (UniProt H3BV60).
- Its only similarity to betaglycan (TGFBR3) is to the C-terminal ZP-C region.
  The PANTHER alignment shows that it has nothing aligning to the betaglycan
  N-terminal region (seed residues 2-598 have no TGFBR3L counterpart in
  `TGFBR3L-phylo.yaml`). That region holds betaglycan's orphan (endoglin-like)
  domain and its glycosaminoglycan attachment sites.
- Expression is restricted to pituitary gonadotropes [source: PMID:33396509 "TGFBR3L is a novel pituitary gland specific protein, located in the membrane of gonadotroph cells in non-neoplastic anterior pituitary gland and in a subset of gonadotroph pituitary tumours"]. Transcription is driven by SF-1
  [source: PMID:35957608 "SF-1 directly regulates Tgfbr3l/TGFBR3L transcription and is required for postnatal expression of the gene in gonadotropes"].
- The first human coding model in public databases lacked the signal peptide.
  The RACE-corrected first exon encodes one, and only that form reached the
  cell surface [source: PMID:34910520 "the human TGFBR3L coding sequence in this vector and in publicly available databases (NCBI NM_001195259) was computationally rather than experimentally determined and lacked a signal peptide"]. UniProt
  now displays the signal-peptide form as isoform 1 and keeps NM_001195259 as
  isoform 2 (VSP_061943).

## Function: inhibin B co-receptor (Brule et al. 2021, PMID:34910520)

- Binding: SPR with the murine TGFBR3L ectodomain [source: PMID:34910520 "TGFBR3L bound inhibin B with high affinity (Kd, 52 nM; Fig. 4I and table S1), but not inhibin A (Fig. 4H and table S1) or TGFβ2"]. Abstract: [source: PMID:34910520 "TGFBR3L binds inhibin B but not other TGFβ family ligands."]
- Cell assays: stable TGFBR3L expression in CHO cells enhanced inhibin B (not
  inhibin A) antagonism of activin A; siRNA knockdown in LbetaT2 gonadotrope-like
  cells [source: PMID:34910520 "significantly attenuated inhibin B’s antagonism of activin A–stimulated reporter activity"].
- Mouse knockout: females had larger litters, more antral follicles and corpora
  lutea, and more eggs ovulated; double knockout with gonadotrope betaglycan gave
  infertility [source: PMID:34910520 "Female Tgfbr3l knockout mice exhibit increased FSH levels, ovarian follicle development, and litter sizes. In contrast, female mice lacking both TGFBR3L and betaglycan are infertile."]. The 2025 follow-up
  shows the double knockout's pregnancies fail at mid-gestation because of excess
  ovarian estradiol [PMID:40988449].
- Mechanism model: inhibin B engages activin type II receptor (ActRII) with the
  TGFBR3L co-receptor, competitively blocking activin signalling, as betaglycan
  does for inhibin A [source: PMID:40090584 "Inhibin A and B are TGFβ proteins that suppress FSH synthesis by competitively binding activin type II receptors in concert with the co-receptors betaglycan (TGFBR3) and TGFBR3L."]

## Assessment of GOA rows

- Plasma membrane (IBA, IEA, two EXP): accepted. Cell-surface biotinylation,
  non-permeabilised immunofluorescence and membranous IHC in human pituitary.
- TGF-beta binding (contributes_to), TGF-beta receptor activity, TGF-beta
  receptor signalling pathway (all IBA from PTN002678643): contradicted. SPR
  shows no TGF-beta2 binding, and TGFBR3L lacks the betaglycan regions aligned to
  its orphan domain. The tree puts TGFBR3L outside the betaglycan clade that the
  seeds span (all seeds are paralogs across the Tetrapoda duplication
  PTN001018431). GO:0005024 additionally sits under transmembrane receptor
  protein serine/threonine kinase activity, which a protein with no kinase domain
  cannot have. REMOVE, with a PAINT source defect.
- Type II TGF-beta receptor binding, glycosaminoglycan binding, cell migration,
  EMT and regulation of TGF-beta receptor signalling (IBA): untested for
  TGFBR3L, inherited from betaglycan paralogs only. MARK_AS_OVER_ANNOTATED.
  The Sjostedt et al. correlation between TGFBR3L and loss of membranous
  E-cadherin in tumours is correlative and not evidence of EMT participation.
- NEW: inhibin complex binding (GO:0034710; inhibin B is the alpha/betaB
  heterodimer), coreceptor activity (GO:0015026; betaglycan carries the same term
  by IDA for the same role, PMID:10746731), negative regulation of activin
  receptor signalling pathway (GO:0032926; IGSF1, also described as an inhibin B
  binding protein in gonadotropes, carries this term). GO:0034710 currently has
  no annotations anywhere in QuickGO; receptors such as ACVR2A and IGSF1 are
  annotated to GO:0034711 inhibin binding (monomer), which does not describe a
  dimeric inhibin ligand precisely.
- Not proposed: GO:0046882 negative regulation of follicle-stimulating hormone
  secretion. In QuickGO it sits on the inhibin subunits themselves and on
  Crhr2/Ucn2, not on co-receptors; and the knockout phenotype is necessity
  evidence for FSH synthesis control rather than evidence that TGFBR3L acts on
  secretion.
