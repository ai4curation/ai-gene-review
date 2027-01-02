# BTC (betacellulin) curation notes

UniProt: P35070 (BTC_HUMAN), "Probetacellulin". HGNC:1121. 178 aa precursor.
Part of the LIGANDS_IN_SIGNALING project (batch 8, EGFR-ligand group alongside TGFA, HBEGF, AREG, EPGN).

## PubMed queries run (2026-12-18)
- `betacellulin ADAM10 ectodomain shedding` → PMID:15507448 (Sanderson 2005), among 9 hits.
- `betacellulin knockout mouse pancreas phenotype` → PMID:32335999.
Plus review of all cached publications in the gene folder.

## What BTC is
- A member of the EGF family of growth factors, cloned from human MCF-7 as a 178-aa precursor
  [source: PMID:8439318 "Betacellulin (BTC) is a novel growth factor purified from the conditioned media of mouse pancreatic beta tumor cells and has been found to be a new member of the epidermal growth factor (EGF) family."].
- Made as a single-pass type I transmembrane precursor (proBTC, Cell membrane) whose extracellular
  EGF-like domain is released by proteolytic ectodomain shedding as the soluble mature growth factor
  (Betacellulin, chain 32-111 / EGF unit 62-111; Secreted, extracellular space)
  [source: file:human/BTC/BTC-uniprot.txt "SUBCELLULAR LOCATION: [Betacellulin]: Secreted, extracellular space."]
  [source: file:human/BTC/BTC-uniprot.txt "SUBCELLULAR LOCATION: [Probetacellulin]: Cell membrane; Single-pass"].
- Shedding of proBTC is mediated principally by ADAM10 (not ADAM17), both constitutively and on
  calcium influx, releasing soluble mature growth factor
  [source: PMID:15507448 "overexpression of WT ADAM10 enhanced constitutive and activated shedding of pro-BTC, whereas overexpression of catalytically inactive ADAM10 reduced shedding"]
  [source: PMID:15507448 "expressed as transmembrane precursors and undergo proteolytic ectodomain shedding to release a soluble mature growth factor"].
  (The task brief names ADAM10 as the sheddase; this matches.)

## Receptor specificity: dual EGFR / ERBB4 ligand
- BTC's primary receptor is EGFR; recombinant BTC and EGF compete for the same A431 binding sites
  with equivalent affinity (Kd ~0.5 nM on Balb/c 3T3), and BTC is an equipotent mitogen
  [source: PMID:8144591 "These results suggest that the primary receptor for BTC is EGFR."]
  [source: PMID:8144591 "BTC and EGF antagonized each other with similar dose dependence for binding to A431 cells, indicating that these factors bind the same receptor molecules with equivalent avidity."].
- BTC also directly activates ERBB4 (HER4): in Ba/F3 cells expressing single erbB receptors, BTC
  stimulated both EGFR and erbB-4 tyrosine phosphorylation, with a receptor-activation pattern
  distinct from EGF and neuregulin-beta
  [source: PMID:8570211 "In the cell lines expressing a single erbB family receptor, betacellulin not only stimulated EGFR tyrosine phosphorylation, but it activated erbB-4 as well."]
  [source: PMID:8570211 "These data identify a novel receptor for betacellulin"].
- UniProt summarises the dual specificity
  [source: file:human/BTC/BTC-uniprot.txt "Growth factor that binds to EGFR, ERBB4 and other EGF receptor family members."]
  [source: file:human/BTC/BTC-uniprot.txt "Monomer. Interacts with EGFR and ERBB4."].
- ERBB4 homodimer activation by BTC underlies the GO:0038138 (ERBB4-ERBB4 signaling) IDA annotation
  (original_reference_id PMID:9168114, the NRG2 cloning paper, in whose full text BTC was assayed as
  a comparator ErbB4 ligand; the abstract foregrounds NRG2 and does not name BTC, so these
  experimental MGI rows are accepted on the curator's full-text reading, not overruled).

## Functional roles
- Potent mitogen; stimulates proliferation of fibroblasts, retinal pigment epithelial cells and
  vascular smooth muscle cells
  [source: file:human/BTC/BTC-uniprot.txt "Potent mitogen for retinal pigment epithelial cells and vascular smooth muscle cells."].
- In pancreatic development BTC, acting through EGFR, promotes beta-cell differentiation; the effect
  is lost in EGF-R(-/-) explants
  [source: PMID:12399441 "beta-Cell development was augmented by BTC"]
  [source: PMID:12399441 "The effect of BTC was abolished in the EGF-R (-/-) mice."]
  [source: PMID:12399441 "BTC, acting through EGF-R/erbB-1, is important for the differentiation of beta-cells."].
  Predominantly expressed in pancreas and small intestine
  [source: file:human/BTC/BTC-uniprot.txt "Predominantly expressed in pancreas and small intestine."].

## Annotation review decisions (LIGANDS_IN_SIGNALING decision 4)
- **Core molecular functions (two):**
  - growth factor activity (GO:0008083) — the mitogenic EGFR-family ligand activity.
  - transmembrane receptor protein tyrosine kinase activator activity (GO:0030297) — captures the
    dual EGFR/ERBB4 activation (IDA, PMID:9168114 and PMID:12399441).
  - BTC binds and activates both EGFR and ERBB4, so it warrants both cores (per task brief).
- **Receptor-binding MF rows → MODIFY to GO:0048018 receptor ligand activity** (decision 4):
  GO:0005154 EGFR binding (IBA, IEA). The specific child growth factor activity sits on its own rows
  and in the core; the IBA gets a propagation_review (TERM_SCOPING_PROBLEM / SUPPORTS_TRANSFER) on
  node PANTHER:PTN000077690, the EGF-family ligand node shared with TGFA/EPGN.
- **Bare protein-binding IPI rows (GO:0005515) → REMOVE** per the protein-binding policy. The partners
  are intracellular / keratin / co-chaperone high-throughput Y2H and far-western hits, NOT receptors:
  S100A4 (P26447; a secreted metastasis protein, not a receptor), GMPPA (Q96IJ6), KRT31 (Q15323),
  KPRP (Q5T749), KRTAP1-3 (Q8IUG1), SGTA (O43765), SGTB (Q96EQ0). None identifies a specific molecular
  function for BTC. Removal does not deny the interaction was detected.
- **Locations:** extracellular region (GO:0005576, mature secreted chain) ACCEPT on all IBA/IDA/IEA/TAS
  rows; plasma membrane (GO:0005886, the type I membrane pro-form) ACCEPT; clathrin-coated endocytic
  vesicle membrane (GO:0030669, Reactome TAS, ligand co-internalised with EGFR during receptor
  downregulation) KEEP_AS_NON_CORE (real but peripheral co-trafficking location).
- **Downstream/pleiotropic BP terms** from Ensembl rat-ortholog IEA transfer are KEEP_AS_NON_CORE, not
  overruled: positive regulation of urine volume (GO:0035810), positive regulation of cell
  differentiation (GO:0045597), positive regulation of mitotic nuclear division (GO:0045840, also IBA),
  positive regulation of fibroblast proliferation (GO:0048146). positive regulation of cell population
  proliferation (GO:0008284, IBA) is the core mitogenic outcome (directly_involved_in). ERBB2-EGFR
  signaling pathway (GO:0038134, IEA) ACCEPT (EGFR heterodimerises with ERBB2 downstream of BTC).

## Phylogeny
BTC is in PANTHER PTHR10740 (TGF-alpha / EGF-family ligands), subfamily SF3 (PROBETACELLULIN). No IBA
row was REMOVEd or MARK_AS_OVER_ANNOTATED (the EGFR-binding IBA is MODIFYed, which decision 4 treats as
a term-scoping fix with SUPPORTS_TRANSFER, not an overrule), so `just phylo` was not required.
