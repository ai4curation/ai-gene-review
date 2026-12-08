---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ASAP1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9ULH1
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 43
citation_count: 43
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ASAP1 (human)

## Current model (mechanistic narrative)

ASAP1 is a multi-domain scaffold and PIP2-dependent Arf GTPase-activating protein that integrates phospholipid signals, Arf GTPases, and the actomyosin cytoskeleton to control focal adhesion dynamics, invadopodium/podosome formation, dorsal ruffle generation, endocytic recycling, and ciliary receptor trafficking [PMID:9819391, PMID:10725410, PMID:18685082, PMID:22983554]. It was originally purified as a PIP2-dependent GAP acting on Arf1 and Arf5 but not Arf6, with catalysis requiring the PH domain in concert with the Arf GAP domain [PMID:9819391, PMID:11773070, PMID:15212764]. PIP2 binding to the PH domain is not merely a recruitment cue but an allosteric activator: cooperative binding at canonical and atypical sites drives a conformational switch that orients the PH domain to engage Arf·GTP at the membrane and accelerate hydrolysis, restricting the conformational motions of membrane-bound Arf1 to expose its catalytic regions [PMID:10734117, PMID:26365802, PMID:32998886, PMID:37989735]. The N-terminal BAR domain serves dual roles—it autoinhibits GAP activity through intramolecular contacts with the PH/GAP domains, and it independently dimerizes to bend membranes, bind and bundle actin filaments via a lysine-rich cluster (K75/K76/K79), and bind nonmuscle myosin 2A, thereby coupling membrane remodeling to actin organization [PMID:16431365, PMID:19017632, PMID:26893376, PMID:31785555, PMID:32444496, PMID:35143843]. GAP activity and BAR-domain actin/NM2A binding act coordinately to maintain focal adhesions and stress fibers, with Arf5 loss phenocopying ASAP1 depletion [PMID:40194952]. The C-terminal SH3 domain, through a noncanonical acidic binding pocket, mediates interactions with proline-rich partners including FAK, Pyk2, and MICAL1, and Pyk2 phosphorylates ASAP1 to inhibit its GAP activity [PMID:12058076, PMID:12771146, PMID:36674928, PMID:39265663]. ASAP1 is recruited to focal adhesions by CrkL and CD2AP and nucleates a ciliary trafficking complex with Arf4, Rab11, FIP3, and Rabin8 that targets rhodopsin to the cilium [PMID:12522101, PMID:15632162, PMID:18685082, PMID:22983554, PMID:25673879]. In disease contexts, ASAP1 functions as an Arf6 effector promoting NFAT1-driven invasion in uveal melanoma and participates in TGFβ/SMAD and IQGAP1/CDC42 signaling in cancers [PMID:37500798, PMID:36792578, PMID:40742091].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0098772 molecular function regulator activity, GO:0008289 lipid binding, GO:0008092 cytoskeletal protein binding, GO:0060090 molecular adaptor activity, GO:0005198 structural molecule activity
- **localization:** GO:0005856 cytoskeleton, GO:0005886 plasma membrane, GO:0005768 endosome, GO:0005929 cilium, GO:0005815 microtubule organizing center
- **pathway (Reactome):** R-HSA-5653656 Vesicle-mediated transport, R-HSA-1474244 Extracellular matrix organization, R-HSA-162582 Signal Transduction, R-HSA-9609507 Protein localization
- **partners:** FAK, PYK2, CRKL, CD2AP, FIP3, NM2A, MICAL1, ARF1
- **complexes:** ASAP1-FIP3-Rab11 ternary complex, ciliary targeting complex (Arf4-Rab11-Rabin8-rhodopsin)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1998 | High | ASAP1 was purified and cloned as a PIP2-dependent Arf1 GTPase-activating protein (GAP). The PH, zinc finger, and ANK repeat regions together possess PIP2-dependent GAP activity on Arf1 and Arf5 in vitro. ASAP1 associates with the SH3 domains of Src family members and Crk adapter protein in vitro, coprecipitates with Src from cell lysates, and is phosphorylated on tyrosine residues in cells expressing activated Src through the same proline-rich class II Src SH3 binding site. | PMID:9819391 | Molecular and cellular biology |
| 2000 | High | ASAP1 localizes to focal adhesions and cycles with focal adhesion proteins during cell migration. Overexpression of ASAP1 altered focal adhesion morphology and blocked cell spreading and PDGF-induced dorsal ruffle formation; a GAP-inactive mutant had reduced effect on spreading and increased dorsal ruffle formation, demonstrating that GAP activity is required for these cytoskeletal functions. | PMID:10725410 | Proceedings of the National Academy of Sciences of the United States of America |
| 2000 | High | PIP2 activates ASAP1 GAP activity by binding the PH domain, which acts as an allosteric site rather than merely a membrane recruitment signal. The PH domain is necessary for GAP activity even in the absence of phospholipids; PIP2 binding causes a conformational change in the Arf GAP domain. Activation and membrane recruitment can be uncoupled. | PMID:10734117 | The Journal of biological chemistry |
| 2001 | High | ASAP1 (DEF-1) functions as an ARF GAP for ARF1 but not ARF6 in vivo (cell-based ARF GAP assay), unlike ACAP1, ACAP2, and ARFGAP1 which act on both. Enhancement of cell motility by ASAP1 is dependent on GAP activity, whereas inhibition of cell spreading by ASAP1 is GAP-activity independent, indicating two distinct downstream pathways. | PMID:11773070 | The Journal of biological chemistry |
| 2002 | High | ASAP1 binds to focal adhesion kinase (FAK) via an interaction between the C-terminal SH3 domain of ASAP1 and the second proline-rich motif in the C-terminal region of FAK. This interaction contributes to focal adhesion assembly; ASAP1 variants that could not bind FAK or lacked GAP activity showed reduced inhibition of cell spreading and failed to prevent paxillin/FAK organization in focal adhesions. | PMID:12058076 | Molecular biology of the cell |
| 2003 | Medium | CrkL binds ASAP1 via its N-terminal SH3 domain and directs ASAP1 to peripheral focal adhesions. CrkL co-expression recruited endogenous and exogenous ASAP1 to CrkL-induced focal adhesions; an SH2-mutated CrkL that cannot localize to focal adhesions failed to recruit ASAP1. | PMID:12522101 | The Journal of biological chemistry |
| 2003 | High | Pyk2 interacts with ASAP1 through the proline-rich regions of Pyk2 and the SH3 domain of ASAP1. Pyk2 directly phosphorylates ASAP1 on tyrosine residues (Y308 and Y782) in vitro and in cells; this phosphorylation inhibits ASAP1 GAP activity toward Arf1 as measured by fluorimetric GTPase assay. | PMID:12771146 | The Journal of biological chemistry |
| 2004 | High | ASAP1 interacts with the N-terminus (amino acids 2–17) of Arf1 at an interface distinct from other Arf GAPs (AGAP1, ArfGAP1). Specific mutations in Arf1 alpha-helix 3 and switch regions (notably I46D reducing ASAP1-catalyzed hydrolysis ~10,000-fold with isolated effect on kcat) distinguish ASAP1's catalytic interface from other Arf GAPs. | PMID:15212764 | Cellular signalling |
| 2005 | High | ASAP1 regulation by phospholipids requires a direct interaction between its PH and Arf GAP domains; the two domains form a composite substrate-binding site. Saturation kinetics, limited proteolysis, FRET, and fluorescence spectrometry support a two-step model: conformational change upon membrane recruitment followed by a second change upon PIP2 binding. | PMID:16038802 | Cellular signalling |
| 2005 | High | CD2AP (CD2-associated protein) binds ASAP1 through its N-terminal SH3 domains. Sequestration of endogenous ASAP1 to mitochondria via a CD2AP SH3-mito fusion protein inhibited cell spreading and migration in response to fibronectin and caused increased GTP loading on Arf1 and loss of paxillin from adhesions. siRNA knockdown of ASAP1 produced the same phenotypes. | PMID:15632162 | The Journal of biological chemistry |
| 2005 | High | Arf1 mutant I46D selectively abolishes ASAP1-catalyzed GTP hydrolysis (~10,000-fold reduction in kcat) while having minimal effect on AGAP1 (~3-fold). In vivo, [I46D]Arf1 acts as a constitutively active mutant at the cell periphery, disrupting ASAP1 and paxillin localization. | PMID:16332543 | Current biology |
| 2006 | High | ASAP1 contains an N-terminal BAR domain that together with the PH domain dimerizes into an extended structure that binds acidic phospholipid-containing vesicles and bends membranes to form tubular structures. This bending activity is regulated by Arf1·GTP binding to the Arf GAP domain (acting as an Arf effector). ASAP1 colocalizes with EGFR in tubular recycling structures; the BAR domain is necessary for ASAP1 function in EGFR trafficking and cell spreading. | PMID:16431365 | Current biology |
| 2007 | High | ASAP1 uses Arf1-GTP as substrate with kcat ~57 s−1 and Km ~2.2 μM (steady-state). AlF4− stabilizes an Arf1-GDP·ASAP1 transition-state complex. Arg-497 mutation severely affects kcat with minimal effect on Km. Mutations of residues predicted to affect Arf1 affinity (W479, I490, R505, L511, D512) instead primarily affected kcat, supporting a conformational change in the Arf1-GTP·ASAP1 complex during catalysis. | PMID:17112341 | The Biochemical journal |
| 2007 | High | ASAP1 is required for formation of invadopodia and podosomes. The BAR domain, SH3 domain, and Src phosphorylation site of ASAP1 are each required for podosome formation. The Src binding site and GAP activity are dispensable for podosome formation, suggesting ASAP1 functions as a coincidence detector integrating SH3-domain protein interactions, BAR domain scaffolding, and Src phosphorylation. | PMID:17893324 | Molecular and cellular biology |
| 2008 | High | ASAP1 directly binds FIP3 (a Rab11 and Arf6 effector) through its BAR domain as identified by yeast two-hybrid and confirmed by co-immunoprecipitation and in vitro pulldown. FIP3 binding to the BAR domain stimulates ASAP1 GAP activity against Arf1 but not Arf6. ASAP1 forms a ternary complex with Rab11 via FIP3. ASAP1 colocalizes with FIP3 in pericentrosomal recycling endosomes; ASAP1 or FIP3 depletion alters transferrin receptor localization and transferrin trafficking. | PMID:18685082 | Molecular biology of the cell |
| 2008 | High | The BAR domain of ASAP1 autoinhibits GAP activity by intramolecular interaction with the PH and/or Arf GAP domains. The catalytic power of PZA (PH+GAP+Ank) is greater than BAR-PZA; the BAR domain increases Km and decreases kcat. The effect requires the N-terminal loop of the BAR domain and is not due to differential membrane association or membrane curvature changes. | PMID:19017632 | The Journal of biological chemistry |
| 2008 | High | NMR spectroscopy reveals a dynamic interaction between the PH and Arf GAP domains of ASAP1: the domains interact transiently, with the interaction partially occluding the PIP2 binding site in solution. PIP2 binding alters PH domain conformation but has little effect on Arf GAP domain structure. PH domain loop mutations at the GAP-domain interface affect PIP2 binding and both Km and kcat for Arf1 GTP hydrolysis. | PMID:18675341 | Cellular signalling |
| 2011 | Medium | GEFH1 (a RhoA guanine nucleotide exchange factor) binds the BAR domain of ASAP1, colocalizes with ASAP1 in podosomes, inhibits ASAP1 GAP activity, and negatively regulates podosome assembly. GEFH1 overexpression inhibited podosome assembly and a GEFH1 mutant lacking the BAR-binding domain was less effective; GEFH1 siRNA knockdown increased the rate of podosome assembly. | PMID:21352810 | Biochemical and biophysical research communications |
| 2012 | High | ASAP1 is a scaffold for ciliary receptor targeting that brings together Arf4, Rab11, Rab8-GEF Rabin8, and rhodopsin. Ablation of ASAP1 abolishes ciliary targeting of rhodopsin and causes actin-rich periciliary membrane projections with mislocalized rhodopsin. ASAP1 recognizes the FR ciliary targeting signal of rhodopsin; rhodopsin FR-AA mutant fails to interact with Rab8 and cannot cross the periciliary diffusion barrier. | PMID:22983554 | The EMBO journal |
| 2015 | High | Crystal structure of the ASAP1 PH domain was solved in unliganded and dibutyryl-PIP2-bound forms. PIP2 contacts both a canonical site (C site) and an atypical site (A site); PIP2 dependence of vesicle binding and GAP activity is sigmoidal (cooperative), distinct from the hyperbolic binding seen for PLC-δ1 PH domain. Mutations in either the C or A site reduced PIP2-dependent vesicle binding and GAP activity, supporting cooperative binding mechanism for rapid switching. | PMID:26365802 | Structure |
| 2015 | Medium | ASAP1-depleted dendritic cells show impaired matrix degradation and migration. ASAP1 is involved in actin and membrane remodeling associated with podosomes in dendritic cells; genetic variants reducing ASAP1 expression in M. tuberculosis-infected dendritic cells may impair their migration. | PMID:25774636 | Nature genetics |
| 2015 | Medium | FIP3 competes with rhodopsin for binding to ASAP1 and displaces it from the ternary complex with Arf4-GTP and ASAP1. FIP3 promotes Rab11a activity and coordinates ASAP1 and Rab11a interactions with Rabin8, facilitating orderly Rab11-Rabin8-Rab8 cascade assembly for ciliary receptor trafficking. Ablation of FIP3 abolishes ciliary targeting similarly to ASAP1 ablation. | PMID:25673879 | Journal of cell science |
| 2016 | High | The ASAP1 BAR domain together with the PH domain directly binds nonmuscle myosin 2A (NM2A) in vitro. ASAP1 and NM2A co-immunoprecipitate and colocalize in cells. ASAP1 knockdown reduced colocalization of NM2A and F-actin. Knockdown of either ASAP1 or NM2A produced similar defects in focal adhesions, cell migration, spreading, and circular dorsal ruffles. Exogenous NM2A rescued ASAP1-knockdown CDR defects, positioning ASAP1 as a positive regulator of NM2A. | PMID:26893376 | The Journal of biological chemistry |
| 2019 | High | PIP2 controls binding of the N-terminal extension (residues 2–17) of ARF1 to the PH domain of ASAP1 and thereby regulates GAP activity. Deletion of the ARF1 N-terminus ([Δ17]ARF1) makes GAP activity largely PIP2-independent. A peptide of residues 2–17 inhibits GAP activity and binds PIP2-dependently to the PH domain including a 17-amino acid interdomain linker N-terminal to the first β-strand. Mutations in the linker or C-terminal α-helix of the PH domain decrease both ARF1 N-terminal binding and GAP activity, and reduce cellular actin remodeling. | PMID:31591270 | The Journal of biological chemistry |
| 2019 | High | ASAP1 depletion causes defects in actin stress fiber organization. The BAR-PH fragment is sufficient to affect actin; the N-BAR domain of ASAP1 directly binds and bundles actin filaments in vitro, whereas the Arf GAP and C-terminal SH3 domain reduce BAR-PH binding and bundling. Overexpression of ASAP1 enhanced actin remodeling; replacing the ASAP1 BAR domain with the ACAP1 BAR domain abolished actin effects. | PMID:31785555 | iScience |
| 2019 | Low | NMR methyl-geoHARD analysis of the ASAP1 ZA (PH-ArfGAP) domain reveals wide-range conformational dynamics (kex 10²–10⁵ s⁻¹) in the hydrophobic interior, including collective and local motions that may correlate with catalytic function and substrate recognition. | PMID:31293161 | Journal of the American Chemical Society |
| 2019 | Medium | Loss of ASAP1 in mice (gene-trap) impairs adipogenic and osteogenic differentiation of mesenchymal progenitor cells, causing growth retardation and delayed ossification. Mechanistically, FAK/Src and PI3K/AKT signaling is compromised in ASAP1-null MEFs, leading to impaired adipogenic and osteogenic differentiation. | PMID:31246957 | PLoS genetics |
| 2020 | High | Binding of multiple PI(4,5)P2 molecules to the ASAP1 PH domain triggers a functionally relevant allosteric conformational switch and maintains the PH domain in a defined orientation that allows critical contacts with Arf1 at the membrane, as determined by combining NMR, neutron reflectometry, and molecular dynamics simulation. | PMID:32998886 | Science advances |
| 2020 | High | The ASAP1 N-BAR domain directly binds F-actin, homodimerization of ASAP1 aligns F-actin in predominantly unipolar bundles, and ASAP1 stabilizes actin filaments against depolymerization. The N-BAR domain moderately reduces spontaneous G-actin polymerization. Overexpression of ASAP1 BAR-PH tandem induced actin-filled cellular projections; an ASAP1 construct lacking the N-BAR domain failed to induce projections. | PMID:32444496 | The Journal of biological chemistry |
| 2021 | Medium | Knockdown of ASAP1 in THP1-derived macrophages increased efficiency of Mycobacterium tuberculosis H37Ra entry and enhanced F-actin aggregation and vinculin/paxillin-rich puncta formation, identifying ASAP1 as a regulator of Mtb uptake through actin cytoskeleton remodeling. | PMID:34058694 | Tuberculosis |
| 2022 | High | A lysine-rich cluster (K75, K76, K79) in the N-BAR domain of ASAP1 is required for binding and bundling actin filaments. Charge-neutralizing or charge-reversing mutations at these positions reduced BAR-PH binding to F-actin and abrogated actin bundle formation in vitro and cellular actin remodeling in U2OS cells; [K75E, K76E, K79E] full-length ASAP1 did not rescue endogenous ASAP1 knockdown-induced reduction of stress fibers. | PMID:35143843 | The Journal of biological chemistry |
| 2023 | High | Membrane-bound active Arf1 (Myr-Arf1) explores large conformational dynamics with its G domain oscillating between membrane-associated and membrane-distal conformations. Interaction with the ASAP1 PH domain restricts Arf1 G domain motions and locks it in a conformation exposing functionally relevant regions for catalysis. | PMID:37989735 | Nature communications |
| 2023 | High | Crystal structure of the ASAP1 SH3 domain in complex with the MICAL1 proline-rich motif (PRM) revealed a unique binding mode: ASAP1 SH3 contains two negatively charged patches that recognize the 'xPx+Px+' sequence in MICAL1 PRM, yielding sub-μM affinity. This binding pocket (termed SH3AGS) is also found in GRAF and SKAP1 SH3 domains. | PMID:36674928 | International journal of molecular sciences |
| 2023 | Medium | ASAP1 acts as an effector for ARF6 and mediates HGF/IGF-1 signaling to promote nuclear localization and transcriptional activity of NFAT1 in uveal melanoma. HGF and IGF-1 hyperactivate ARF6, which then interacts with ASAP1 to induce NFAT1 nuclear translocation; inhibition of ASAP1 or NFAT impairs cellular invasiveness and reduces metastasis in a xenograft model. | PMID:37500798 | Oncogene |
| 2023 | Medium | ASAP1 activates the IQGAP1/CDC42 pathway by inhibiting ubiquitin-mediated degradation of IQGAP1, thereby enhancing CDC42 activity. Activated CDC42 upregulates the EGFR-MAPK pathway to promote chemotherapy resistance in gastric cancer. | PMID:36792578 | Cell death & disease |
| 2024 | Medium | CUL1 promotes ubiquitination and degradation of ASAP1 via the SCF-FBXW7 complex, suppressing osteoblast proliferation and osteogenesis. CUL1 silencing moderated Dex-induced inhibition of proliferation and osteogenesis by restoring ASAP1 levels. | PMID:39287759 | Hormones |
| 2024 | High | The SH3 domain of ASAP1 binds a 12-residue positively charged peptide from the neuronal scaffold protein 440 kDa ankyrin-B via a noncanonical SH3-ligand binding mode. The crystal structure of ASAP1-SH3 in complex with this gAnkB peptide defined a consensus ASAP1-SH3 binding motif, enabling identification of novel binding partners including Clasp1/2, ALS2, β-Pix, DAPK3, PHIP, and Limk1. | PMID:39265663 | The Journal of biological chemistry |
| 2024 | Medium | MSUT2 regulates tau seed internalization into neurons via adenosine receptor 1 (A1AR)-mediated modulation of ASAP1 activity. Down-regulation or inhibition of A1AR modulates ASAP1 activity, reducing internalization of pathogenic tau seeds and tau pathology in neuron cultures and mouse models. | PMID:38472475 | Acta neuropathologica |
| 2025 | Medium | ASAP1 and ARF1 are necessary for myogenic differentiation in FN-RMS. Loss of ASAP1 or ARF1/ARF5 (GAP substrates) blocks differentiation and prevents MEK-inhibition-induced inactivation of TAZ (WWTR1), a pro-proliferative transcriptional co-activator. Dual knockdown of ASAP1 and WWTR1 rescued MEKi-induced differentiation, placing ASAP1 upstream of TAZ inactivation. | PMID:39495123 | Molecular cancer research |
| 2025 | Medium | MYO1F interacts with ASAP1 through an SH3-domain-dependent interaction (proximity labeling proteomics, structural modeling, mutagenesis), and ASAP1 colocalizes with MYO1F at actin-rich podosomes and phagocytic cups in macrophages and microglia. | PMID:41208482 | Journal of cell science |
| 2025 | Medium | ASAP1 interacts with the SMAD2/3 complex and forms a positive feedback loop with TGFβ signaling, promoting EMT and cell invasiveness in papillary thyroid cancer cells. ASAP1 knockdown reduced p-SMAD2 levels; co-immunoprecipitation confirmed ASAP1-SMAD2/3 interaction. | PMID:40742091 | Cancer medicine |
| 2025 | Medium | Both the Arf GAP domain activity and the BAR domain actin/NM2A-binding activity of ASAP1 are required coordinately to maintain focal adhesions and actin stress fibers; neither domain alone is sufficient. Arf5 (a GAP substrate) loss-of-function phenocopies ASAP1 knockdown on SFs and FAs. | PMID:40194952 | Biology of the cell |
| 2024 | Medium | The PH domain of ASAP1 enhances GAP activity by >7 orders of magnitude by acting as an active catalytic component, not merely a membrane recruitment signal. NMR and MD simulations show the PH domain directly contacts Arf·GTP at the membrane and allosterically drives conformational rearrangements of the GTP binding site to facilitate charge stabilization and accelerate GTP hydrolysis; mathematical modeling indicates this allosteric contribution equals membrane recruitment in importance. | PMID:39763923 | bioRxiv |

## Citations

- PMID:10725410
- PMID:10734117
- PMID:11773070
- PMID:12058076
- PMID:12522101
- PMID:12771146
- PMID:15212764
- PMID:15632162
- PMID:16038802
- PMID:16332543
- PMID:16431365
- PMID:17112341
- PMID:17893324
- PMID:18675341
- PMID:18685082
- PMID:19017632
- PMID:21352810
- PMID:22983554
- PMID:25673879
- PMID:25774636
- PMID:26365802
- PMID:26893376
- PMID:31246957
- PMID:31293161
- PMID:31591270
- PMID:31785555
- PMID:32444496
- PMID:32998886
- PMID:34058694
- PMID:35143843
- PMID:36674928
- PMID:36792578
- PMID:37500798
- PMID:37989735
- PMID:38472475
- PMID:39265663
- PMID:39287759
- PMID:39495123
- PMID:39763923
- PMID:40194952
- PMID:40742091
- PMID:41208482
- PMID:9819391
