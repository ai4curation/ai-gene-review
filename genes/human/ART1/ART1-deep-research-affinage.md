---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ART1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P52961
self_evaluation_pairwise: 
faith_pct: 85.71428571428571
n_discoveries: 22
citation_count: 22
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ART1 (human)

## Current model (mechanistic narrative)

ART1/ARTC1 is a GPI-anchored, arginine-specific ecto-ADP-ribosyltransferase, predominantly expressed in cardiac and skeletal muscle, that transfers ADP-ribose from extracellular NAD+ onto arginine residues of cell-surface and extracellular target proteins [PMID:9841866, PMID:30110646]. In muscle tissue it carries out widespread arginine ADP-ribosylation of hundreds of extracellular and surface proteins, including the validated substrate hemopexin, modifying targets linked to signal transduction, transmembrane transport, and muscle function [PMID:30110646]. Muscle-restricted ARTC1 expression is driven by cooperative binding of myogenin to an E-box and MEF-2 to an A/T-rich element in the proximal promoter [PMID:18939989]. The closely related ARTC1-family ectoenzyme ART2 ADP-ribosylates the P2X7 purinoceptor on T cells, activating it to trigger calcium flux, pore formation, phosphatidylserine exposure, and NAD-induced cell death (NICD), a pathway abolished in ART2-deficient T cells [PMID:14563321, PMID:12370300]; in vivo this axis depletes naive T cells during inflammation and depletes P2X7-high regulatory T cells, with Treg depletion promoting antitumor responses [PMID:17579037, PMID:20975043]. On tumor cells, ART1 itself ADP-ribosylates P2X7R+ CD8 T cells to drive their NICD and exclude them from tumors, constituting an immune-evasion mechanism whose genetic or antibody blockade slows tumor growth in a CD8-dependent manner [PMID:35294260]. Enzyme activity and substrate specificity are controlled by GPI-anchor-dependent lipid-raft association, which restricts substrate range and supports auto-ADP-ribosylation, and by metalloprotease-mediated ectodomain shedding of active enzyme from the cell surface [PMID:15657180, PMID:11035085]. A subset of human ARTC1 localizes atypically to the endoplasmic reticulum where it ADP-ribosylates the chaperone GRP78/BiP during ER stress [PMID:25292337], and it modifies VAPB at Arg50 to influence calcium homeostasis, with hARTC3 binding and stabilizing ARTC1 to promote its activity [PMID:37381178].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity, GO:0140096 catalytic activity, acting on a protein, GO:0140098 catalytic activity, acting on RNA
- **localization:** GO:0005886 plasma membrane, GO:0005576 extracellular region, GO:0005783 endoplasmic reticulum
- **pathway (Reactome):** R-HSA-168256 Immune System, R-HSA-392499 Metabolism of proteins, R-HSA-5357801 Programmed Cell Death
- **partners:** P2X7, ARTC3, VAPB, GRP78/HSPA5, ITGA7
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2003 | High | ART2 (ARTC1 family)-catalyzed ADP-ribosylation of P2X7 purinoceptor on T cell surfaces activates the receptor, causing calcium flux, pore formation, phosphatidylserine exposure, shedding of CD62L, cell shrinkage, and propidium iodide uptake, establishing NAD-induced T cell death (NICD) via the ART2-P2X7 axis. | PMID:14563321 | Immunity |
| 2002 | High | Crystal structure of rat ART2.2 (ortholog of ART1 family) determined at 1.7 Å resolution; the active center was identified by a bound nicotinamide analogue revealing induced-fit upon substrate binding, and the NAD+ binding mode was modeled. Two disulfide bridges distant from the active center stabilize the protein. The fold places ART2.2 in a distinct subfamily of ADP-ribosyltransferases. | PMID:12270706 | Journal of molecular biology |
| 2002 | High | ART2.1/ART2.2 double-knockout T cells exhibit dramatically reduced ADP-ribosylation of cell surface proteins and are completely resistant to NAD-induced apoptosis and partially resistant to NAD-mediated suppression of proliferation, demonstrating that the ART2 ectoenzymes are essential for NAD-mediated T cell regulation. | PMID:12370300 | Molecular and cellular biology |
| 1998 | Medium | Mouse Art1 encodes a GPI-anchored ecto-enzyme predominantly expressed in cardiac and skeletal muscle. Recombinant Art1 expressed as an IgG1-Fc fusion exhibits arginine-specific ADP-ribosyltransferase activity in vitro. | PMID:9841866 | The Biochemical journal |
| 2005 | High | ART2.2 activity and substrate specificity depend on its GPI anchor-mediated association with lipid rafts: GPI-anchored ART2.2 showed >10-fold higher activity at limiting NAD concentrations and ADP-ribosylated a restricted set of target proteins compared to transmembrane-anchored ART2.2. Disruption of lipid rafts broadened substrate specificity. Auto-ADP-ribosylation of ART2.2 itself required GPI anchoring and raft association. | PMID:15657180 | Blood |
| 2000 | Medium | ART2.2 is shed from the T cell surface in enzymatically active form upon T cell activation via metalloprotease-mediated cleavage close to its membrane anchor (similar to TNF-alpha converting enzyme/ADAM17 cleavage of CD62L). Shed ART2.2 ADP-ribosylates substrates in vitro, and shedding correlates with reduced ADP-ribosylation capacity of the T cell surface. | PMID:11035085 | Journal of immunology |
| 2007 | High | NAD+ released during acute inflammation in vivo induces ART2- and P2X7-dependent depletion of naive T cells in draining lymph nodes, preferentially targeting naive over recently activated/memory T cells. This effect was absent in ART2-deficient mice, demonstrating ART2's essential role in inflammation-induced T cell homeostasis in vivo. | PMID:17579037 | Journal of immunology |
| 2010 | High | Regulatory T cells (Treg) express high levels of ART2.2 and P2X7; ART2.2-mediated ADP-ribosylation of P2X7 by extracellular NAD+ depletes Tregs in vivo. Selective depletion of Tregs by systemic NAD+ administration promotes antitumor responses in mouse tumor models. An inhibitory ART2.2-specific single-domain antibody protects Tregs from NAD+-induced effects. | PMID:20975043 | The Journal of experimental medicine |
| 2007 | Medium | Single-domain antibodies (VHH) from llama immunized against ART2.2 specifically block ART2.2 enzymatic and cytotoxic activities in vivo within 15 min of intravenous injection, with blockade reversible within 24 h. The blocking was specific for ART2.2 and did not affect the related enzymes ART1 or ART2.1. | PMID:17575259 | FASEB journal |
| 2006 | High | ART2 (rat T cell surface isoform) catalyzes formation of extracellular poly(ADP-ribose) rather than solely mono-ADP-ribosylation; auto-ADP-ribosylation at Arg-185 produces ADP-ribose polymer identified by PR-AMP detection via HPLC and MS/MS. Intestinal intraepithelial lymphocyte ART2 undergoes multimeric auto-ADP-ribosylation more efficiently than peripheral T cell ART2, correlating with greater resistance to NAD-induced cell death. | PMID:16931513 | The Journal of biological chemistry |
| 2007 | Medium | LPS, IFN-gamma, and IFN-beta selectively induce expression of ART2.1 (but not ART2.2) as a GPI-anchored cell surface ectoenzyme in bone marrow-derived macrophages. The catalytic function of induced ART2.1 requires extracellular thiol-reducing cofactors (allosteric disulfide bond regulation). Induction is blocked by inhibitors of NF-κB, PI3K, and JAK-STAT pathways but potentiated by ERK1/2 inhibition. | PMID:17947697 | Journal of immunology |
| 2008 | Medium | ART1 gene expression in skeletal muscle is driven by cooperative binding of myogenin to an E-box and MEF-2 to an A/T-rich element in the proximal promoter (~1.3 kb upstream of TSS). Mutation of either element nearly abolishes promoter inducibility. Gel mobility shift assays confirmed binding of myogenin and MEF-2 restricted to myotubes. | PMID:18939989 | BMC molecular biology |
| 2014 | Medium | Human ARTC1 localizes to the endoplasmic reticulum (ER) — unlike other GPI-anchored ARTC family members — and ADP-ribosylates the ER luminal chaperone GRP78/BiP. ARTC1 is activated during ER stress, resulting in acute ADP-ribosylation of GRP78/BiP coinciding with translational inhibition. | PMID:25292337 | Cellular and molecular life sciences |
| 2018 | High | ARTC1 ADP-ribosylates hundreds of arginine-containing proteins on the cell surface and in the extracellular space of skeletal muscle and heart tissue, as determined by mass spectrometry comparing wild-type and ARTC1-deficient mice. Hemopexin (HPX) was validated as an ARTC1 substrate. Target proteins are associated with signal transduction, transmembrane transport, and muscle function. | PMID:30110646 | Cell reports |
| 2005 | Medium | ARTC1 peptide ligands derived from mutated tumor cell proteins are presented by MHC class II and specifically recognized by tumor-infiltrating CD4+ regulatory T cell clones, which then suppress proliferation and IL-2 secretion of melanoma-reactive T cells. Tumor cells (but not tumor lysate-pulsed B cells) directly activate these Treg clones. | PMID:15728473 | Journal of immunology |
| 2022 | High | ART1 expressed on tumor cell membranes mediates ADP-ribosylation and NICD of P2X7R+ CD8 T cells, reducing their infiltration into non-small cell lung cancer. Genetic or antibody-mediated ART1 inhibition in murine NSCLC and melanoma models slowed tumor growth in a CD8 T cell-dependent manner and increased P2X7R+CD8 T cell tumor infiltration. | PMID:35294260 | Science translational medicine |
| 2013 | Medium | ART1 silencing in mouse CT26 colon carcinoma cells enhances cisplatin-induced apoptosis, correlating with reduced phospho-Akt(Thr308), reduced phospho-IκBα, reduced NF-κB p65 nuclear translocation, decreased Bcl-2 and Bcl-xL expression, and increased Bax expression. | PMID:24335275 | Cellular physiology and biochemistry |
| 2015 | Low | ART1 knockdown or overexpression in CT26 colon carcinoma cells modulates Akt and Erk signaling pathway activity and expression of βIII-tubulin (Tubb3), which acts downstream of both Akt and Erk to influence apoptosis. Inhibiting either Akt or Erk downregulates Tubb3 at protein and mRNA levels, placing Tubb3 as a convergent downstream effector. | PMID:26373733 | Tumour biology |
| 2015 | Low | ART1 overexpression promotes starvation-induced autophagy in CT26 colon carcinoma cells via a pathway involving increased Rac1, NF-κB, PARP-1, LKB1, and p-AMPK and decreased p-P70S6K. ART1 co-immunoprecipitates with integrin α7 in these cells. | PMID:25973293 | American journal of cancer research |
| 2024 | Medium | ARTC1 ADP-ribosylates VAPB at Arg50, and knockdown of hARTC1 impairs intracellular calcium homeostasis. hARTC3 interacts with hARTC1 and stabilizes it, promoting its enzymatic activity. | PMID:37381178 | Journal of molecular cell biology |
| 2023 | Medium | In ARTC1-KO and Artc1/Arh1 double-KO mice, spontaneous tumorigenesis is decreased and multi-organ inflammation with TNF-α upregulation is increased. In xenograft models, tumorigenicity of Arh1-KO MEFs was decreased in Artc1-KO hosts, with increased CD8+ T cell and macrophage tumor infiltration and necroptosis. Artc1-KO male mice exhibit reduced myocardial contractility and enhanced susceptibility to ischemia-reperfusion injury with increased RIP3 protein levels, suggesting ARTC1 suppresses necroptosis in heart. | PMID:36945646 | bioRxiv |
| 2006 | Medium | ART2.1 substrate specificity is altered by the protein's membrane vs. solution environment: detergent solubilization or GPI-anchor cleavage by PI-PLC changes the spectrum of histone proteins ADP-ribosylated. Soluble ART2.1 in serum ADP-ribosylates albumin and transferrin, identified by mass spectrometry. | PMID:16453289 | Journal of cellular biochemistry |

## Citations

- PMID:11035085
- PMID:12270706
- PMID:12370300
- PMID:14563321
- PMID:15657180
- PMID:15728473
- PMID:16453289
- PMID:16931513
- PMID:17575259
- PMID:17579037
- PMID:17947697
- PMID:18939989
- PMID:20975043
- PMID:24335275
- PMID:25292337
- PMID:25973293
- PMID:26373733
- PMID:30110646
- PMID:35294260
- PMID:36945646
- PMID:37381178
- PMID:9841866
