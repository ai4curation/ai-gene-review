---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/PSPN
affinage_run_date: 2026-06-10T06:43:36
uniprot_accession: O60542
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 10
citation_count: 10
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for PSPN (human)

## Current model (mechanistic narrative)

PSPN (persephin) is a secreted GDNF-family neurotrophic ligand that signals through the GPI-anchored co-receptor GFRalpha4 to transactivate the RET receptor tyrosine kinase, promoting neuronal survival and differentiation [PMID:11116144]. Direct binding studies show PSPN displaces labeled PSPN from GFRalpha4-expressing cells, can be cross-linked to GFRalpha4 and RET, and drives RET autophosphorylation, and microinjected GFRA4 confers PSPN-specific survival on sympathetic neurons [PMID:11116144]. PSPN selectivity is intrinsic to the ligand: its finger-2 region lacks the receptor specificity determinants that GDNF uses to activate GFRalpha1/GFRalpha2 complexes [PMID:10652334], and PSPN does not support ciliary ganglion neuron survival served by GDNF and NRTN [PMID:17953664]. Mechanistically, the PSPN/GFRalpha4 complex is distinct from other GFLs in that it activates RET without recruiting it into Triton-insoluble lipid rafts, yet still drives neurite outgrowth and cerebellar granule neuron survival [PMID:15225646]. Downstream signaling proceeds through PI3K and MAPK/p38 to control cellular outcomes, including TGF-beta-dependent induction of midbrain dopaminergic differentiation [PMID:18420832], retinal progenitor proliferation [PMID:18590797], basal forebrain cholinergic neuron survival [PMID:14637114], and RET-MAPK-driven proliferation in oral squamous carcinoma cells via suppression of CDK inhibitors [PMID:24375483]. PSPN is neuroprotective in vivo: Pspn-null mice show markedly larger infarcts after cerebral ischemia, and PSPN regulates glutamate-induced Ca2+ influx and reduces hypoxia/reperfusion death [PMID:12093930]. A PSPN R91C variant found in Hirschsprung disease patients abolishes mature protein secretion and reduces RET activation, with GFRalpha4 expressed in human enteric nervous system progenitors [PMID:21206993].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0048018 receptor ligand activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005576 extracellular region
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1266738 Developmental Biology
- **partners:** GFRA4, RET
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2000 | High | Human GFRalpha4 is the ligand-binding co-receptor for PSPN: unlabeled PSPN displaces 125I-PSPN from GFRalpha4-transfected cells, PSPN can be specifically cross-linked to GFRalpha4 and RET, and PSPN promotes autophosphorylation of RET in GFRalpha4-transfected cells. PSPN (but not other GDNF family ligands) promotes survival of sympathetic neurons microinjected with GFRA4. | PMID:11116144 | The Journal of biological chemistry |
| 2000 | High | Homologue-scanning mutagenesis of GDNF replacing short segments with homologous PSPN sequences identified sites along the second finger of GDNF critical for activating GFRalpha1·RET and GFRalpha2·RET complexes. Introduction of these GDNF regions into PSPN was sufficient for activating GFRalpha1·RET, demonstrating that PSPN lacks receptor specificity determinants for GFRalpha1/GFRalpha2 in its finger-2 region. | PMID:10652334 | The Journal of biological chemistry |
| 2002 | High | Mice lacking Pspn by homologous recombination are hypersensitive to cerebral ischemia (300% increase in infarction volume after MCAO). PSP directly regulates glutamate-induced Ca2+ influx and reduces hypoxia/reperfusion cell death in vitro. Recombinant human PSP administered in vivo before ischemia is neuroprotective in mouse and rat models. | PMID:12093930 | Proceedings of the National Academy of Sciences of the United States of America |
| 2004 | High | Mouse GFRalpha4 is a functional, N-glycosylated, GPI-anchored protein that mediates PSPN-induced phosphorylation of RET but has almost undetectable capacity to recruit RET into lipid rafts (0.1% Triton X-100 insoluble membrane fraction), in contrast to GFRalpha1/GDNF. Despite this, PSPN/GFRalpha4 promotes neurite outgrowth in PC6-3 cells and survival of cerebellar granule neurons. | PMID:15225646 | FEBS letters |
| 2008 | Medium | PSPN, together with endogenous TGF-beta, transiently induces dopaminergic neuron differentiation from mouse midbrain E12 neurospheres. TGF-beta is required for this PSPN-mediated induction; combined TGF-beta/PSPN treatment yields ~20% TH-positive cells less vulnerable to MPP+ toxicity. The underlying TGF-beta/PSPN differentiation signaling involves p38 MAPK and PI3K pathways. | PMID:18420832 | Stem cells (Dayton, Ohio) |
| 2008 | Medium | Exogenous PSPN application to chicken retinospheres (which lack endogenous PSPN but retain GFRalpha4) enhances PI3K signaling, decreases MAPK/ERK signaling, and promotes early retinal progenitor proliferation without affecting differentiation of major retinal cell types. | PMID:18590797 | Neuroscience letters |
| 2011 | Medium | A PSPN variant R91C found in Hirschsprung disease patients abrogates correct expression and secretion of the mature protein in vitro, and reduces RET phosphorylation/activation. GFRalpha4 (the PSPN co-receptor) is expressed in human postnatal gut enteric nervous system progenitors, suggesting PSPN promotes survival of ENS precursor cells during development. | PMID:21206993 | Journal of molecular medicine (Berlin, Germany) |
| 2013 | Medium | PSPN knockdown in oral squamous cell carcinoma (OSCC) cells significantly decreases cellular proliferation, causes G1 cell-cycle arrest, and upregulates CDK inhibitors (p21Cip1, p27Kip1, p15INK4B, p16INK4A), with reduced RET-MAPK signaling, identifying PSPN as a regulator of OSCC cell proliferation via the RET-MAPK pathway. | PMID:24375483 | Molecular carcinogenesis |
| 2003 | Medium | PSPN promotes survival of embryonic basal forebrain cholinergic neurons (BFCN) in vitro with efficacy comparable to NGF. Developing BFCN express RET (the signaling component of the GFL receptor complex) as well as GFRalpha1 and GFRalpha2 co-receptors. | PMID:14637114 | Experimental neurology |
| 2007 | Medium | PSPN does not promote survival of ciliary ganglion (CG) neurons (in contrast to GDNF and NRTN), and NRTN-mediated CG survival is independent of TGF-beta (unlike GDNF which requires TGF-beta-dependent recruitment of GFRalpha1 to the plasma membrane). Receptor-specific neutralizing antibodies confirm GDNF and NRTN signal exclusively through their cognate receptors GFRalpha1 and GFRalpha2, respectively. | PMID:17953664 | Journal of neurochemistry |

## Citations

- PMID:10652334
- PMID:11116144
- PMID:12093930
- PMID:14637114
- PMID:15225646
- PMID:17953664
- PMID:18420832
- PMID:18590797
- PMID:21206993
- PMID:24375483
