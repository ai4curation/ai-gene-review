---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/SPAG17
affinage_run_date: 2026-06-10T07:46:38
uniprot_accession: Q6Q759
self_evaluation_pairwise: win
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

# Affinage mechanistic annotation for SPAG17 (human)

## Current model (mechanistic narrative)

SPAG17 is the mammalian ortholog of Chlamydomonas PF6 and functions as an essential structural component of the C1a projection of the central pair apparatus in motile cilia and sperm flagella, where its assembly is required for normal ciliary/flagellar motility [PMID:11251084, PMID:22278927]. Within the central apparatus it integrates a protein network, physically interacting with SPAG6 (PF16 ortholog), which in turn links to the PF20 ortholog, and the C1a projection it builds modulates both inner and outer dynein arm activity to control waveform [PMID:15827353, PMID:22278927]. SPAG17 loss compromises axonemal integrity: human loss-of-function mutations cause multiple morphological abnormalities of the flagella (MMAF) with an incomplete C1a projection and disrupted SPATA17 and SPAG6 organization [PMID:39686771], and hypomorphic mouse alleles destabilize the C1 microtubule of respiratory cilia in a tissue- and isoform-specific manner [PMID:32988999]. Beyond the axoneme, SPAG17 has distinct cell-biological roles in spermiogenesis, where it supports intramanchette transport of PCDP1 and IFT20 and facilitates the cytoplasm-to-nucleus translocation of protamines PRM1 and PRM2, with which it physically associates, enabling proper chromatin condensation [PMID:29690537, PMID:37766963]. SPAG17 is also required for normal primary cilia length in chondrocytes, osteoblasts, and fibroblasts, influencing skeletal growth [PMID:26017218], and acts cell-intrinsically as a negative regulator of TGF-β–driven fibrotic signaling in fibroblasts and endothelial cells [PMID:36116512].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005198 structural molecule activity, GO:0060090 molecular adaptor activity
- **localization:** GO:0005929 cilium, GO:0005856 cytoskeleton, GO:0005634 nucleus, GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-1474165 Reproduction, R-HSA-162582 Signal Transduction, R-HSA-1266738 Developmental Biology
- **partners:** SPAG6, PRM1, PRM2, IFT20, PCDP1, SPATA17
- **complexes:** central pair apparatus C1a projection

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2001 | High | The Chlamydomonas PF6 protein (ortholog of human SPAG17) is an essential axonemal component required for assembly of the C1-1a projection of the central pair microtubule; pf6 mutant flagella lack the 1a projection and twitch ineffectively, and the protein cosediments at 12.6S with several other polypeptides, indicating it forms a multi-protein complex. | PMID:11251084 | Molecular biology of the cell |
| 2005 | High | The mammalian PF6 protein (SPAG17) localizes to the central apparatus of the sperm flagellar axoneme and physically interacts with SPAG6 (mammalian ortholog of Chlamydomonas PF16); a fragment of SPAG17 corresponding to the SPAG6-interaction domain is absent from epididymal sperm of SPAG6-deficient mice. SPAG6 in turn binds the mammalian ortholog of PF20, establishing a SPAG17–SPAG6–PF20 protein network linking central apparatus components. | PMID:15827353 | Molecular & cellular proteomics : MCP |
| 2012 | High | Domains near the carboxyl-terminus of Chlamydomonas PF6 (SPAG17 ortholog) are essential for motility and/or assembly of the C1a projection, while the amino-terminal half stabilizes the C1a-34, C1a-32, and C1a-18 sub-complex and is required for wild-type beat frequency. Double-mutant analysis with outer dynein arm mutants indicates the C1a projection modulates both inner and outer dynein arm activity. | PMID:22278927 | Cytoskeleton (Hoboken, N.J.) |
| 2015 | High | Spag17 knockout mice exhibit skeletal malformations including shorter hind limbs, premature ossification of the femur, delayed cartilage/bone development in the tibia, fused sternebrae, and reduced skull mineralization. Primary cilia from chondrocytes, osteoblasts, and embryonic fibroblasts (MEFs) of knockout mice are shorter and fewer cells bear primary cilia; siRNA knockdown of Spag17 in wild-type MEFs reproduces the short primary cilia phenotype, indicating SPAG17 is required for normal primary cilia length. | PMID:26017218 | PloS one |
| 2018 | High | Spag17 knockout mice are infertile due to spermatogenesis arrested at the spermatid stage. Knockout spermatids display abnormally elongated manchette structures, defective sperm head morphology (irregular nuclear shape, reduced chromatin condensation, detached acrosomes), altered manchette microtubules, and disrupted intramanchette transport of proteins PCDP1 and IFT20, establishing a role for SPAG17 in manchette-dependent protein trafficking during spermiogenesis. | PMID:29690537 | International journal of molecular sciences |
| 2020 | High | A hypomorphic nonsense allele of Spag17 (K1746*, Pcdo) abolishes several SPAG17 isoforms in testis but not brain, demonstrating tissue-specific isoform requirements. SPAG17 is essential for sperm flagellum development and for stability of the C1 microtubule structure in respiratory motile cilia but is not required for brain ependymal cilia structure; ependymal ciliary beating frequency is altered but lateral ventricle CSF flow is not substantially changed, whereas aqueductal stenosis causes hydrocephalus. | PMID:32988999 | Disease models & mechanisms |
| 2022 | High | Knockdown of SPAG17 in human and mouse fibroblasts and microvascular endothelial cells triggers spontaneous myofibroblast transformation and constitutive TGF-β pathway activation. Spag17 knockout mice develop spontaneous skin fibrosis with increased dermal thickness, collagen deposition, stiffness, and altered collagen fiber alignment, identifying SPAG17 as a cell-intrinsic negative regulator of fibrotic responses. | PMID:36116512 | The Journal of investigative dermatology |
| 2023 | High | SPAG17 physically interacts with protamines PRM1 and PRM2 in the cytoplasm and nucleus of spermatids, as demonstrated by proximity ligation assay and confirmed by immunoprecipitation/mass spectrometry. Spag17 knockout spermatids and sperm show abnormal protamination (defective protamine content by chromomycin A3 staining) without changes in Prm1/Prm2 mRNA or total protein levels, and immunofluorescence reveals reduced nuclear/cytoplasmic ratios of protamines in knockout spermatids. In vitro experiments in somatic cells (MEFs) lacking SPAG17 show compromised nuclear translocation of PRM1 and PRM2, establishing that SPAG17 facilitates cytoplasm-to-nucleus transport of protamines during spermiogenesis. | PMID:37766963 | Frontiers in cell and developmental biology |
| 2024 | Medium | Homozygous loss-of-function SPAG17 mutations in human patients cause MMAF (multiple morphological abnormalities of the flagella) with absent SPAG17 protein along flagella; transmission electron microscopy shows incomplete C1a projection and higher frequency of missing axonemal microtubule doublets 1 and 9. Immunofluorescence and Western blot reveal disrupted expression of SPATA17 (another C1a projection component) and SPAG6 (spring layer marker) in patients' sperm, confirming that SPAG17 maintains structural integrity of the spermatozoal flagellar axoneme. | PMID:39686771 | Asian journal of andrology |
| 2025 | Medium | Loss of Spag17 in female mice results in impaired fertility, obstructed labor, and maternal death associated with accelerated ovarian aging, increased fibrosis, and cervical stiffness. At the molecular level, Spag17 loss activates proinflammatory, profibrotic, and senescence signaling pathways. Spag17 expression declines with age in ovarian tissue and is highly expressed in the cervix during pre- and post-parturition remodeling, indicating a role in female reproductive aging and cervical tissue remodeling. | PMID:40093080 | bioRxiv |

## Citations

- PMID:11251084
- PMID:15827353
- PMID:22278927
- PMID:26017218
- PMID:29690537
- PMID:32988999
- PMID:36116512
- PMID:37766963
- PMID:39686771
- PMID:40093080
