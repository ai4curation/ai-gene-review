# Rac1 (rat) review notes

## Session 1 (2026-10-28)

- `just fetch-gene rat Rac1` resolved Q6RUV5 (RAC1_RAT, Swiss-Prot; RGD:619755; GeneID 363875),
  as expected. GOA file is keyed to Q6RUV5, 202 annotation rows.
- No deep-research key; wrote `Rac1-deep-research-manual.md` by hand.
- Sequence check: rat, human and mouse RAC1 identical (192/192)
  [file:rat/Rac1/Rac1-bioinformatics/RESULTS.md]. All ISO/ISS rows are therefore sound as
  transfers; decisions turn on the biology of each term.
- PMID:20472934 (Dovas et al. 2010): RhoGDIalpha pulldowns from rat embryo fibroblast lysate
  retain Rac1 ["When Ser-34 was mutated to Asp, there was significantly reduced RhoGDIα binding
  to RhoA (by around 75%) but not Rac1 or Cdc42."]. Used as support for Rho GDI binding.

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
