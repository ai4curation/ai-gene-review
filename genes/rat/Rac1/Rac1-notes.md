# Rac1 (rat) review notes

## Session 1 (2026-10-28)

- `just fetch-gene rat Rac1` resolved Q6RUV5 (RAC1_RAT, Swiss-Prot; RGD:619755; GeneID 363875),
  as expected. GOA file is keyed to Q6RUV5, 202 annotation rows.
- No deep-research key; wrote `Rac1-deep-research-manual.md` by hand.
- Sequence check: rat, human and mouse RAC1 identical (192/192)
  [file:rat/Rac1/Rac1-bioinformatics/RESULTS.md]. All ISO/ISS rows are therefore sound as
  transfers; decisions turn on the biology of each term.
- PMID:20472934 (Dovas et al. 2010): RhoGDIalpha pulldowns from rat embryo fibroblast lysate
  retain Rac1 [source: PMID:20472934 "When Ser-34 was mutated to Asp, there was significantly reduced RhoGDIα binding to RhoA (by around 75%) but not Rac1 or Cdc42."]. Used as support for Rho GDI binding.

### Decisions

- Core MF: GO:0003925 G protein activity (switch). GTPase activity rows (EXP, IDA, IBA, IEA,
  ISO) MODIFIED to G protein activity, which is_a GTPase activity (checked with OAK). GTP
  binding kept.
- Bare protein binding (4 rows) REMOVED per policy; the Arhgdia row (Q5XI73) MODIFIED to Rho
  GDP-dissociation inhibitor binding instead.
- GABA-ergic synapse IMP row (SynGO, PMID:25284783): a mutant phenotype cannot establish a
  location; same action as the IDA/EXP rows, with a WRONG_EVIDENCE_CODE CHECK source defect.
- PMID:20696765 abstract/title say human glioma cells; RGD/UniProt annotate rat. Protein is
  identical, claims are true for Rac1, but the taxon of the experiment should be checked; raised
  as a suggested question rather than as a defect because the full text is not available.
- The MGI differentiation assignment retains the upstream dopaminergic precursor phenotype. The agrin/MuSK observation describes a separate muscle context. See the donor evidence below.

- No NEW rows proposed: the core terms are already present in GOA.

## 2026-12-20 · Mouse donor experiments

MGI's small-GTPase IDAs on mouse Rac1 (P63001) include TIAM1-dependent activation and FRMD7-mediated release from RhoGDI. The latter study reports that FRMD7 “specifically initiates Rac1 signaling in mouse neuroblastoma cell line (neuro-2a)”. The Rac-family rows include experiments on agrin/MuSK signaling in muscle and Wnt5a in ventral midbrain precursors. In the latter, “Rac1 inhibitors blocked the Wnt5a-induced DA neuron differentiation of ventral midbrain (VM) precursor cultures”. That result supports retaining the donor's differentiation phenotype as a context-specific process on rat Rac1. [Mouse donor annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=P63001&goId=GO%3A0016601%2CGO%3A0007264&goUsage=exact) · [TIAM1](https://pubmed.ncbi.nlm.nih.gov/12525493/) · [FRMD7](https://pubmed.ncbi.nlm.nih.gov/23967341/) · [Agrin study](https://pubmed.ncbi.nlm.nih.gov/14622576/) · [Wnt5a study](https://pubmed.ncbi.nlm.nih.gov/18953410/)

## Mouse evidence for the rat GO:0007264 transfer

The rat ISO names MGI:MGI:97845. Its 2003-11-12 date matches the mouse IDA citing Baumeister et al. Tiam1 activated Rac in COS cells [source: PMID:12525493 "As shown in Fig. 3A, overexpression of FL wild type Tiam-1 in COS cells caused a substantial increase in the amount of activated Rac that can be precipitated by GST-PBD from lysates of serum-starved cells."]. The authors perturbed Tiam1 in a separate transcriptional reporter assay [PMID:12525493; quoted from the paper, not in our copy: SRF activation in serum-starved NIH 3T3 cells was monitored using a luciferase assay as described under Experimental Procedures. The cells were transfected with full-length wild type and PH-mutated Tiam-1 constructs as indicated. Only wild type Tiam-1 led to significant SRF activation.].

MGI subsequently used Pu et al. for the same mouse term. The regulator and switch were assayed in a neuronal cell line [source: PMID:23967341 "Here, we demonstrate that the full length of the mouse FRMD7, rather than the N-terminus or the C-terminus alone, directly interacts with RhoGDIα and specifically initiates Rac1 signaling in mouse neuroblastoma cell line (neuro-2a)."]. Figure 4 identifies the morphological readout in fibroblasts [source: PMID:23967341 "NIH3T3 cells transfected with the mouse full-length FRMD7 displayed some lamellipodia and ruffles, consistent with Rac1 activation."]. These observations complement the existing lamellipodium and ruffle assembly annotations.

Rat vascular smooth muscle provides independent evidence for the lamellipodium response [source: PMID:12105187 "Rat VSM cells were plated for 3h on collagen-coated silicone membranes in the equibiaxial stretch device."]. Active Rac sustained lamellipodia under stretch [source: PMID:12105187 "Quantification showed that equibiaxial stretch significantly decreased lamellipodia in Tiam-1–expressing cells, whereas V12Rac-expressing cells were not affected (Fig. 3 I)."].
