---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/MKS1
affinage_run_date: 2026-06-10T02:59:50
uniprot_accession: Q9NXB0
self_evaluation_pairwise: win
faith_pct: 100.0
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

# Affinage mechanistic annotation for MKS1 (human)

## Current model (mechanistic narrative)

Human MKS1 is a B9-domain protein that operates at the ciliary transition zone to govern ciliogenesis, ciliary membrane composition, and ciliary signaling [PMID:19776033, PMID:32726168]. It localizes to basal bodies and the mother centriole from which the cilium grows, and its loss disrupts cilium formation across most tissues; the B9 domain is required for MKS1's own centriolar/transition-zone localization, and its deletion causes ciliogenesis failure [PMID:17185389, PMID:21045211]. At the transition zone MKS1 assembles with B9D2 and B9D1 into an ordered MKS1-B9D2-B9D1 complex whose members localize interdependently and which functions as a diffusion barrier for ciliary membrane proteins [PMID:32726168]. Through this position MKS1 regulates ciliary levels of ARL13B and INPP5E and cooperates with the BBSome (BBS4) and IFT machinery (IFT172, DYNC2H1) to traffic ARL13B and execute Hedgehog patterning, with loss of Mks1 expanding Shh signaling domains and impairing Gli3 repressor function [PMID:21045211, PMID:26490104, PMID:28291807]. MKS1 additionally interacts with the E2 ubiquitin-conjugating enzyme UBE2E1 and the E3 ligase RNF34: UBE2E1 ubiquitinates MKS1 reciprocally and, through a MKS1-UBE2E1 interaction at the ciliary base, processes phosphorylated β-catenin to regulate canonical Wnt signaling [PMID:35170427]. Pathogenic MKS1 mutations that disrupt the B9 domain attenuate the MKS1-B9D2 interaction and abolish transition-zone localization, linking MKS1 to ciliopathy [PMID:33193692].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060090 molecular adaptor activity, GO:0140096 catalytic activity, acting on a protein
- **localization:** GO:0005815 microtubule organizing center, GO:0005929 cilium
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1852241 Organelle biogenesis and maintenance, R-HSA-1266738 Developmental Biology
- **partners:** B9D2, B9D1, MKS3, UBE2E1, RNF34
- **complexes:** MKS1-B9D2-B9D1 transition zone complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2006 | High | MKS1 protein localizes to basal bodies in ciliated epithelial cells; siRNA-mediated knockdown of Mks1 blocks centriole migration to the apical membrane and consequent primary cilium formation. Co-immunoprecipitation shows MKS1 physically interacts with meckelin (MKS3 gene product). | PMID:17185389 | Human molecular genetics |
| 2006 | Medium | MKS1 was identified as a component of the flagellar apparatus basal body proteome by comparative genomics and proteomics, implicating it in ciliary functions. | PMID:16415886 | Nature genetics |
| 2009 | High | In vivo loss of mouse Mks1 leads to defective cilia formation in most tissues (but does not interfere with apical localization of epithelial basal bodies), and causes altered Hedgehog pathway signaling (expansion of Shh signaling domain in neural tube and limb). | PMID:19776033 | Human molecular genetics |
| 2009 | Medium | Stable shRNA knockdown of Mks1 in IMCD3 cells induced multi-ciliated and multi-centrosomal phenotypes, demonstrating that MKS1 is required for regulating cilia length and number through modulation of centrosome duplication. | PMID:19515853 | Human molecular genetics |
| 2009 | High | C. elegans MKS-1 and its related proteins MKSR-1 and MKSR-2 (B9-domain proteins) all localize to transition zones/basal bodies of sensory cilia in a largely co-dependent manner, indicating functional interdependence. Disrupting human MKSR1 or MKSR2 causes ciliogenesis defects. Genetic interactions between double mks/mksr C. elegans mutants manifest as increased lifespan due to abnormal insulin-IGF-I signaling. | PMID:19208769 | Journal of cell science |
| 2010 | High | Mks1 localizes to the mother centriole from which the cilium is generated in wild-type cells. A deletion mutation (del64-323) spanning the B9 domain prevents Mks1 from localizing to the centriole without disrupting centriole assembly itself, causing ciliogenesis failure in motile and non-motile cilia and disrupted Shh signaling (failed floor plate specification, expanded anterior Shh domain, reduced Gli3 repressor function). | PMID:21045211 | Disease models & mechanisms |
| 2010 | Medium | Genetic epistasis in C. elegans shows mks-1 and mks-3 function in a pathway together, and this pathway interacts with a separate nphp-1/nphp-4 pathway to influence cilia positioning, orientation, and formation; combined disruption of both pathways has cell non-autonomous effects on sensilla. | PMID:20150540 | Journal of the American Society of Nephrology |
| 2011 | Medium | MKS1-related B9-domain protein B9d2 binds IFT particle components and contributes to ciliary localization of Inversin (Nephrocystin 2), supporting transport of Opsin but not Peripherin to photoreceptor cilia. | PMID:21602787 | The EMBO journal |
| 2015 | Medium | MKS1 functions at the transition zone to regulate ciliary INPP5E content through an ARL13B-dependent mechanism; patient fibroblasts with MKS1 mutations show decreased ciliary ARL13B and INPP5E levels, and this is recapitulated in 3D spheroid rescue assays with mutant MKS1 alleles. | PMID:26490104 | Journal of medical genetics |
| 2017 | High | Genetic double-mutant analysis shows Mks1 cooperates with BBS4 (BBSome) to mediate trafficking of ARL13B (a ciliary membrane protein) to the cilium; Mks1;Bbs4 double mutants have exacerbated Hedgehog patterning defects and disrupted ciliary structure. Mks1 also genetically interacts with IFT-B component Ift172 and retrograde motor Dync2h1, demonstrating that the MKS transition zone complex facilitates IFT for cilium assembly. | PMID:28291807 | PloS one |
| 2020 | High | MKS1, B9D2, and B9D1 form a complex in the order MKS1-B9D2-B9D1; their localization to the transition zone is interdependent. This B9-domain complex acts as a diffusion barrier for ciliary membrane proteins. MKS1-KO and B9D2-KO cells show that the complex is involved in, but not essential for, normal cilia biogenesis, whereas complex formation is crucial for the diffusion barrier function. | PMID:32726168 | Molecular biology of the cell |
| 2020 | Medium | The c.1058delG mutation disrupts the B9 domain of MKS1, attenuates MKS1 interaction with B9D2, and impairs ciliary localization at the transition zone, demonstrating that the B9 domain is essential for integrity of the B9 protein complex and TZ localization. | PMID:33193692 | Frontiers in genetics |
| 2022 | High | MKS1 physically interacts with UBE2E1 (an E2 ubiquitin-conjugating enzyme) and RNF34 (an E3 ligase); UBE2E1 mediates both regulatory and degradative ubiquitination of MKS1, and UBE2E1 levels are co-dependent with MKS1. Loss of Mks1 sensitizes cells to proteasomal disruption, causing abnormal accumulation of ubiquitinated proteins. UBE2E1 polyubiquitinates β-catenin, and processing of phosphorylated β-catenin occurs at the ciliary base through MKS1-UBE2E1 functional interaction, regulating canonical Wnt signaling. | PMID:35170427 | eLife |
| 2022 | Low | Two novel MKS1 mutations (c.350C>A nonsense and c.1408-14A>G splice) disrupt the B9-C2 domain and attenuate MKS1 interaction with B9D2, the essential component of the ciliary transition zone. | PMID:35360848 | Frontiers in genetics |
| 2002 | Medium | In yeast Saccharomyces cerevisiae, Mks1p is a negative regulator of the RTG mitochondria-to-nucleus signaling pathway, acting between Rtg2p and the bHLH transcription factors Rtg1p/Rtg3p; Mks1p is a phosphoprotein that forms a complex with Rtg2p. In mks1Δ cells, RTG target gene expression is constitutive and bypasses Rtg2p requirement. | PMID:11907262 | Molecular biology of the cell |
| 2000 | Medium | In yeast, Mks1p is required for de novo generation of the [URE3] prion; mks1Δ strains cannot generate [URE3] de novo but can propagate introduced [URE3]. Mks1p negatively regulates Ure2p and is itself negatively regulated by ammonia and the Ras-cAMP pathway. | PMID:10823922 | Proceedings of the National Academy of Sciences of the United States of America |
| 1993 | Medium | In S. cerevisiae, MKS1 encodes a negative regulator acting downstream of the Ras-cAMP pathway: overexpression inhibits growth of cyr1 disruptants, and mks1 disruption partially suppresses the cyr1-230 temperature-sensitive mutation. MKS1 is involved in transcriptional regulation of several genes by cAMP. | PMID:8386801 | Molecular & general genetics |

## Citations

- PMID:10823922
- PMID:11907262
- PMID:16415886
- PMID:17185389
- PMID:19208769
- PMID:19515853
- PMID:19776033
- PMID:20150540
- PMID:21045211
- PMID:21602787
- PMID:26490104
- PMID:28291807
- PMID:32726168
- PMID:33193692
- PMID:35170427
- PMID:35360848
- PMID:8386801
