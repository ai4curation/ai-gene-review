---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATAT1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q5SQI0
self_evaluation_pairwise: win
faith_pct: 85.71428571428571
n_discoveries: 17
citation_count: 17
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATAT1 (human)

## Current model (mechanistic narrative)

ATAT1 (MEC-17) is the principal alpha-tubulin acetyltransferase, an enzyme related to the Gcn5 family that exclusively acetylates lysine 40 on alpha-tubulin and is required for tubulin acetylation across organisms from C. elegans to mammals [PMID:20829795]. Its catalytic activity is needed to specify correct microtubule protofilament number and organization, but ATAT1 also carries acetylation-independent structural functions, since enzymatically inactive protein preserves touch sensitivity, axon outgrowth, and axon integrity [PMID:22658602, PMID:24373971]. Acetylation of the microtubule lattice by ATAT1 establishes a track that supports intracellular and bidirectional axonal vesicular transport, and ATAT1 is itself carried along axons on the cytosolic face of neuronal vesicles, making such transport the dominant source of axonal tubulin acetylation [PMID:31897425]. ATAT1 activity is dispensable for resting acetylation but indispensable for tubulin hyperacetylation in response to osmotic and oxidative stress, and ATAT1-null mice show impaired neuronal migration during brain development with enlarged lateral ventricles [PMID:30953095]. Its acetyltransferase activity is directly inhibited by PAK1-mediated phosphorylation and is enhanced by p27Kip1 binding and stabilization, the latter promoting perinuclear autophagosome trafficking and autophagy flux [PMID:33066011, PMID:33986251]. Downstream of its enzymatic role, ATAT1-dependent acetylation governs cytoskeletal and trafficking programs: it controls cortactin acetylation and MT1-MMP trafficking during invasive migration [PMID:22902175], releases GEF-H1 at the B-cell immune synapse to drive actin foci and lysosome positioning for antigen extraction in response to substrate stiffness [PMID:40689828], and shapes erythrophagocytosis by microglia and macrophages [PMID:37862210]. Within the microtubule lumen, ATAT1 distribution is modulated by the luminal protein JPT2 [PMID:41468432]. Beyond these characterized roles, several reported subcellular localizations of ATAT1 lack defined functional consequences in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity, GO:0140096 catalytic activity, acting on a protein
- **localization:** GO:0005929 cilium, GO:0005794 Golgi apparatus, GO:0005634 nucleus, GO:0005856 cytoskeleton, GO:0031410 cytoplasmic vesicle
- **pathway (Reactome):** R-HSA-1266738 Developmental Biology, R-HSA-168256 Immune System, R-HSA-9612973 Autophagy, R-HSA-5653656 Vesicle-mediated transport
- **partners:** PAK1, CDKN1B, CTTN, JPT2
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2010 | High | MEC-17 (ATAT1 ortholog) is an alpha-tubulin acetyltransferase that exclusively acetylates K40 of alpha-tubulin in vitro; related to Gcn5 histone acetyltransferases. In C. elegans, MEC-17 and its paralogue W06B11.1 are redundantly required for acetylation of MEC-12 alpha-tubulin. Disruption of the Tetrahymena MEC-17 gene phenocopies the K40R alpha-tubulin mutation and makes microtubules more labile. | PMID:20829795 | Nature |
| 2012 | High | The enzymatic acetyltransferase activity of MEC-17 (ATAT1) is required for the production of 15-protofilament microtubules in touch receptor neurons and for correct MT number and organization, but enzymatically inactive MEC-17 is sufficient for touch sensitivity and proper axonal process outgrowth. This reveals both enzymatic and non-enzymatic functions of ATAT1. | PMID:22658602 | Current biology : CB |
| 2012 | Medium | ATAT1 binds cortactin and regulates its acetylation levels; ATAT1 colocalizes with cortactin at the adherent surface of MDA-MB-231 cells and is required for 2D migration and invasive migration in collagen matrix. ATAT1 and HDAC6 balance acetylation of both alpha-tubulin and cortactin to regulate MT1-MMP trafficking. | PMID:22902175 | European journal of cell biology |
| 2013 | High | Loss of MEC-17 (ATAT1) in C. elegans leads to microtubule instability, reduction in mitochondrial number, and disrupted axonal transport with altered distribution of mitochondria and synaptic components. Notably, MEC-17-mediated axonal degeneration occurs independently of its acetyltransferase domain, demonstrating a non-enzymatic structural role in preserving axon integrity. | PMID:24373971 | Cell reports |
| 2014 | Medium | ATAT1 (Mec-17) accumulates upon cellular quiescence and is required for upregulation of myosin IIB (Myh10) expression, which in turn overcomes myosin IIA (Myh9) inhibition and initiates primary ciliogenesis. Pharmacological stimulation of microtubule acetylation also induces Myh10 expression and cilium formation, placing ATAT1 upstream of a Myh10-Myh9 axis in ciliogenesis. | PMID:25494100 | PloS one |
| 2015 | Medium | ATAT1 localizes to motile cilia of multiciliated cells (trachea, brain third ventricle, oviduct), primary cilia of renal medullary collecting duct, inner and outer segments of retinal photoreceptors, and the Golgi apparatus of spermatocytes and spermatids in rat tissues. | PMID:26700226 | Medical molecular morphology |
| 2016 | Low | ATAT1 is localized to the Golgi apparatus of endocrine cells in the normal rat anterior pituitary; adrenalectomy increases ATAT1 expression and alpha-tubulin acetylation in corticotrophs, consistent with a role of ATAT1-mediated acetylation in intracellular transport of secretory granules. | PMID:27314403 | Cell and tissue research |
| 2017 | Medium | ATAT1 knockdown reduces alpha-tubulin acetylation and impairs dexamethasone-induced nuclear translocation of glucocorticoid receptor (GR) in AtT20 corticotroph cells; ATAT1 overexpression increases acetylation and enhances GR nuclear translocation. CRH increases Atat1 expression and dexamethasone decreases it. Acetylated microtubules thus serve as a track for GR nuclear transport. | PMID:28687926 | Cell and tissue research |
| 2018 | Low | ATAT1 dynamically changes its subcellular localization through the cell cycle in human fibroblasts: it localizes to centrioles, nuclei, and basal bodies during interphase; clusters in nuclei during G1-G2; colocalizes with chromatids and spindle poles in telophase; and migrates to the daughter nucleus, new centrioles, and midbody at cytokinesis. | PMID:29869029 | Medical molecular morphology |
| 2019 | High | ATAT1 is transported at the cytosolic face of neuronal vesicles moving along axons; loss of ATAT1 impairs axonal transport in vivo, and cell-free motility assays confirm that alpha-tubulin acetylation is required for proper bidirectional vesicular transport. Axonal transport of ATAT1-enriched vesicles is the predominant driver of alpha-tubulin acetylation in axons. | PMID:31897425 | Science advances |
| 2019 | High | ATAT1 knockout mice develop enlarged lateral ventricles due to hypoplasia of the septum and striatum caused by impaired neuronal migration during brain development. ATAT1 is indispensable for tubulin hyperacetylation in response to osmotic (high salt, high glucose) and oxidative (H2O2) stress in embryonic fibroblasts. Mild defects in cell proliferation and primary cilium formation are also observed. | PMID:30953095 | Cellular and molecular life sciences : CMLS |
| 2020 | High | PAK1 directly phosphorylates the alpha-tubulin acetyltransferase MEC-17 (ATAT1) and inhibits its activity. Lack of PAK1 activity results in hyperacetylated microtubules and loss of MT network integrity during proplatelet formation in megakaryocytes. | PMID:33066011 | International journal of molecular sciences |
| 2021 | Medium | p27Kip1 promotes microtubule acetylation by binding to and stabilizing ATAT1 in glucose-deprived cells. ATAT1 knockdown in p27+/+ MEFs phenocopies p27 loss: autophagosomes are randomly distributed and autophagy flux is impaired, demonstrating that p27 promotes autophagosome trafficking to the perinuclear area via ATAT1-dependent microtubule acetylation. | PMID:33986251 | Cell death & disease |
| 2024 | Medium | ATAT1 disruption in MDA-MB-231 cells inhibits RhoA expression via an indirect mechanism: loss of microtubule acetylation causes overexpression of cathepsin L (CTSL), which cleaves C/EBPβ in the nucleus to a 27-kDa N-terminally truncated fragment (C/EBPβp27) that competitively inhibits full-length C/EBPβ at the RHOA promoter, suppressing RHOA transcription. CTSL inhibitor restores RhoA expression and reduces invasiveness. | PMID:38835115 | BMB reports |
| 2024 | Medium | ATAT1 deficiency reduces alpha-tubulin acetylation and enhances erythrophagocytosis by microglia/macrophages in vitro (BV2, RAW264.7) and in vivo (ATAT1 KO mice after intracerebral hemorrhage), leading to accelerated hematoma absorption, reduced neuronal apoptosis, and decreased pro-inflammatory cytokines. | PMID:37862210 | Neural regeneration research |
| 2025 | High | In B cells activated on stiff substrates, mechanotransduction triggers translocation of ATAT1 from the nucleus to the cytoplasm, leading to increased alpha-tubulin acetylation. This modification releases GEF-H1 at the immune synapse to promote actin foci formation essential for antigen extraction, and enables lysosome stabilization and positioning at the synapse center for antigen processing. ATAT1-silenced B cells fail to concentrate actin foci and lysosomes at the synapse, impairing antigen extraction and presentation to T cells. | PMID:40689828 | The Journal of cell biology |
| 2025 | Medium | JPT2, a conserved microtubule-binding protein that localizes within the microtubule lumen, modulates the distribution of ATAT1 (MEC17) within the lumen and contributes to luminal homeostasis. JPT2's luminal accessibility is reduced by Paclitaxel treatment. | PMID:41468432 | Proceedings of the National Academy of Sciences of the United States of America |

## Citations

- PMID:20829795
- PMID:22658602
- PMID:22902175
- PMID:24373971
- PMID:25494100
- PMID:26700226
- PMID:27314403
- PMID:28687926
- PMID:29869029
- PMID:30953095
- PMID:31897425
- PMID:33066011
- PMID:33986251
- PMID:37862210
- PMID:38835115
- PMID:40689828
- PMID:41468432
