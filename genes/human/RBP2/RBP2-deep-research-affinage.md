---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/RBP2
affinage_run_date: 2026-06-10T06:43:36
uniprot_accession: P50120
self_evaluation_pairwise: 
n_discoveries: 30
citation_count: 30
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for RBP2 (human)

## Current model (mechanistic narrative)

RBP2 (KDM5A/JARID1A) is a nuclear histone demethylase that erases the active chromatin marks H3K4me3 and H3K4me2 through its JmjC catalytic domain, thereby acting as a transcriptional repressor that controls differentiation, cell-cycle, and lineage-specifying gene programs [PMID:17320161, PMID:17320163, PMID:17573780]. Its ARID domain binds a specific CCGCCC DNA motif and is required for demethylase activity in cells, coupling sequence-specific promoter engagement to mark removal [PMID:18270511]. RBP2 has no intrinsic targeting beyond this and is delivered to chromatin by a set of recruiting partners: it binds the retinoblastoma protein pRB directly, and pRB neutralizes RBP2 repressive activity to permit differentiation [PMID:15949438]; it associates with the pocket protein p130 via an LxCxE motif to repress E2F-responsive promoters in early G1 [PMID:29059406]; it is recruited by PRC2 to coordinate H3K4me3 erasure with H3K27me3-mediated silencing at Polycomb targets [PMID:18483221]; and it is brought to specific promoters by Mad1 (hTERT) and PIASY (IFN-β) [PMID:19762557, PMID:28970247]. Genome-wide, RBP2 occupies H3K4me3-marked promoters of mitochondrial-biogenesis and cell-cycle genes, and its loss derepresses these targets [PMID:18722178]. Functionally, RBP2 is oncogenic downstream of pRB loss: genetic ablation of Rbp2 reduces tumorigenesis and extends survival in Rb1+/- and Men1-defective mice, and even established Rb1-null tumors require RBP2 for ongoing growth [PMID:21788502, PMID:29610306]. It drives proliferation, metastasis, angiogenesis, and lineage maintenance by directly repressing CDK inhibitors (p21/p27/p16), E-cadherin, PTEN, and NOTCH while activating proliferative and pro-metastatic genes [PMID:19850045, PMID:23722541, PMID:31727771, PMID:25974964]. Strikingly, the same gene product, designated CRBP2, functions in intestinal enterocytes as a cytosolic retinoid-binding protein that also binds monoacylglycerols including the endocannabinoid 2-arachidonoylglycerol within its retinol-binding pocket, and Rbp2-null mice show altered mucosal 2-MAG levels and elevated GIP hormone secretion [PMID:32195347, PMID:33631211].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016491 oxidoreductase activity, GO:0003677 DNA binding, GO:0140110 transcription regulator activity, GO:0008289 lipid binding, GO:0140104 molecular carrier activity
- **localization:** GO:0005634 nucleus, GO:0005694 chromosome, GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-4839726 Chromatin organization, R-HSA-74160 Gene expression (Transcription), R-HSA-1640170 Cell Cycle, R-HSA-1643685 Disease, R-HSA-1266738 Developmental Biology, R-HSA-1430728 Metabolism
- **partners:** RB1, RBL2, MAD1, PIAS4, EZH2, HDAC1, NRIP1
- **complexes:** PRC2, MRG15 complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1993 | Medium | RBP2 is a large (~195 kDa) nuclear phosphoprotein that binds directly to the pRB pocket domain; complexes of pRB and RBP1 (but not explicitly RBP2) were detected in vivo and disrupted by HPV E7 protein. | PMID:8414517 | Oncogene |
| 1993 | Medium | In mucosal cells of the proximal small intestine, CRBP(II)/RBP2 protein levels and enzyme activities of retinal reductase and LRAT show nearly identical gradients along the duodenal-ileal axis, highest proximally, suggesting coordinate regulation and a role for RBP2 in channeling dietary retinoid to these enzymes. | PMID:8228637 | Journal of lipid research |
| 2001 | Medium | RBP2 binds to the DNA-binding domains of nuclear receptors (NRs) and potentiates NR-mediated transcription in an AF-2-dependent manner; both N-terminal and C-terminal domains of RBP2 are required for this transactivation, with the C-terminus being the NR-interacting region. RB enhances this effect. | PMID:11358960 | The Journal of biological chemistry |
| 2005 | High | pRB binds RBP2 directly; pRB/RBP2 complexes are detected in chromatin from differentiating cells. pRB promotes differentiation by neutralizing RBP2's repressive activity on differentiation genes; RBP2 siRNA phenocopies pRB restoration in coactivation and differentiation assays. | PMID:15949438 | Molecular cell |
| 2007 | High | RBP2 (JARID1A/KDM5A) is an H3K4me3/me2 demethylase: it specifically catalyzes removal of di- and trimethyl marks from histone H3 lysine 4, as demonstrated by in vitro demethylase assays with recombinant protein and cell-based assays showing increased H3K4me3 upon RBP2 loss. | PMID:17320161, PMID:17320163 | Cell |
| 2007 | High | RBP2 is recruited to target gene promoters (e.g., Hox genes) where it demethylates H3K4me3; during ES cell differentiation RBP2 is displaced from Hox genes coinciding with increased H3K4me3 and gene activation. C. elegans JARID1 homolog rbr-2 RNAi/mutation increases H3K4me3 levels and causes vulva formation defects. | PMID:17320161 | Cell |
| 2007 | High | RBP2 associates with the MRG15 chromodomain protein complex; RBP2 overexpression greatly reduces H3K4 methylation in human cells and recombinant RBP2 removes H3K4 methylation from histone tails in vitro. RBP2 knockdown increases H3K4 methylation within transcribed regions of active genes. | PMID:17573780 | Genes to cells |
| 2008 | High | PRC2 (Polycomb-Repressive Complex 2) recruits RBP2 to PcG target genes in mouse ES cells; this interaction is required for PRC2-mediated transcriptional repression during ES cell differentiation, demonstrating coordinated regulation of H3K27me3 (repressive) and H3K4me3 (active) marks. | PMID:18483221 | Genes & development |
| 2008 | High | RBP2 contains an ARID domain that binds specifically to a CCGCCC DNA motif; NMR structure of ARID was solved, binding contacts characterized, and ARID was shown to be required for RBP2 demethylase activity in cells and for transcriptional regulation. | PMID:18270511 | Nature structural & molecular biology |
| 2008 | High | Genome-wide location analysis shows RBP2 targets two classes of genes: differentiation-independent genes enriched for mitochondrial proteins and differentiation-dependent cell-cycle genes. RBP2 targets correlate with H3K4me3 occupancy, and RBP2 depletion upregulates these target genes. RBP2 regulates mitochondrial biogenesis through H3K4me3-modified nucleosomes. | PMID:18722178 | Molecular cell |
| 2009 | Medium | Mad1 recruits RBP2 to the hTERT gene promoter; Mad1 and RBP2 interact, co-occupy the hTERT promoter, and RBP2 demethylates H3K4 at this locus, contributing to stable transcriptional repression of hTERT in differentiated/normal cells. | PMID:19762557 | FASEB journal |
| 2009 | Medium | RBP2 depletion in gastric and cervical cancer cells triggers cellular senescence/growth arrest with elevated CDKIs (p21, p27, p16); RBP2 occupies CDKI gene promoters and its loss is accompanied by increased H3K4me3 at these promoters. | PMID:19850045 | Gastroenterology |
| 2011 | High | Genetic ablation of Rbp2 decreases tumor formation and prolongs survival in Rb1+/- and Men1-defective mice, establishing that RBP2 H3K4 demethylase activity is required downstream of Rb loss for tumorigenesis. | PMID:21788502 | Proceedings of the National Academy of Sciences of the United States of America |
| 2011 | Medium | CRBP2 binds 9-cis-retinol (Kd ~68 nM) and 9-cis-retinal (Kd ~5 nM) with high affinity, but does not significantly bind 9-cis-retinoic acid, as measured by fluorescence spectroscopy. | PMID:21382444 | Biochimica et biophysica acta |
| 2013 | High | RBP2 oncogenicity in lung cancer relies on its demethylase and DNA-binding activities; RBP2 directly binds promoters of p27, cyclin D1, and ITGB1, upregulating cyclins D1/E1 and ITGB1 while suppressing p27, contributing to proliferation and metastasis. | PMID:23722541 | Cancer research |
| 2014 | Medium | RBP2 promotes breast cancer metastasis as a pleiotropic positive regulator of metastasis genes including TNC; RBP2 loss suppresses tumor formation in MMTV-neu transgenic mice. | PMID:24582965 | Cell reports |
| 2014 | Medium | RBP2 directly binds to the VEGF promoter and regulates VEGF expression via H3K4 demethylation; RBP2 overexpression promotes angiogenesis and its knockdown reduces VEGF expression and microvessel density in vivo. | PMID:24716659 | Molecular cancer |
| 2015 | Medium | RBP2 directly binds to the E-cadherin promoter and suppresses its expression to facilitate EMT and metastasis; RBP2 is induced by TGF-β1 via p-Smad3, which recruits RBP2 to the E-cadherin promoter, forming a positive feedback loop (TGF-β1/p-Smad3/RBP2/E-cadherin/Smad3). | PMID:25974964 | Oncotarget |
| 2015 | Medium | RBP2 directly binds the miR-21 promoter and demethylates trimethylated H3K4 at this locus, thereby downregulating miR-21 expression; reduced miR-21 activates PDCD4, linking RBP2 to leukemia cell differentiation. | PMID:25575817 | Oncotarget |
| 2016 | Medium | miR-34a inhibits RBP2 expression by binding the 3' UTR of RBP2 mRNA; reduced RBP2 leads to decreased NOTCH1 and CYCLIN D1 expression and increased RUNX2, promoting osteogenic differentiation of human adipose-derived stem cells. | PMID:27453008 | Stem cell reports |
| 2016 | Medium | CagA from Helicobacter pylori induces RBP2 expression via the PI3K/AKT-Sp1 pathway (AKT phosphorylation → Sp1 directly binds RBP2 promoter); upregulated RBP2 then increases Cyclin D1 transcription contributing to gastric epithelial cell malignant transformation. | PMID:25015565 | Oncotarget |
| 2018 | Medium | RBP2 associates with pocket protein p130 via an LxCxE motif in a cell-cycle-stage-specific manner; p130 recruits RBP2 to E2F-responsive promoters in early G1 phase to demethylate H3K4 and repress gene expression. A point mutation in the LxCxE motif of RBP2 abolishes p130-interaction and promoter repression. | PMID:29059406 | Nucleic acids research |
| 2018 | Medium | Rbp2 interacts with Piasy via Piasy's PINIT domain (101-218 aa) binding to the JmjC domain (451-503 aa) of Rbp2; this interaction recruits Rbp2 to IFN-β gene promoters, demethylating H3K4me3 to attenuate type I IFN transcription. Enzymatically inactive Rbp2 (H483G/E485Q) fails to suppress IFN transcription. | PMID:28970247 | FASEB journal |
| 2018 | High | Conditional systemic ablation of RBP2 in tumor-bearing Rb1+/- mice is sufficient to slow tumor growth and significantly extend survival, demonstrating that established Rb1-null tumors require RBP2 for ongoing growth. | PMID:29610306 | Proceedings of the National Academy of Sciences of the United States of America |
| 2018 | Medium | RBP2 cooperates with ER co-activators/corepressors to epigenetically silence IGFBP4/5 via an RBP2-ER-NRIP1-HDAC1 complex, leading to IGF1R activation; RBP2 also stabilizes ErbB protein in a demethylase activity-independent manner, increasing IGF1R-ErbB crosstalk and PI3K-AKT activation to drive tamoxifen resistance. | PMID:29028222 | Journal of the National Cancer Institute |
| 2019 | High | KDM5A/RBP2 sustains ASCL1 expression and neuroendocrine differentiation in SCLC by repressing NOTCH2 and NOTCH target genes; CRISPR-based Kdm5a deletion in a mouse SCLC model decreased tumorigenesis and metastasis while increasing NOTCH activity. | PMID:31727771 | Genes & development |
| 2019 | Medium | RBP2 mediates dephosphorylation of BCR-ABL by directly downregulating PTEN expression (via H3K4 demethylase activity); PTEN then targets BCR-ABL phosphatase activity, establishing an RBP2/PTEN/BCR-ABL cascade in CML blast crisis. | PMID:31374292 | Cellular signalling |
| 2020 | High | RBP2 (CRBP2) binds 2-arachidonoylglycerol (2-AG) and other long-chain monoacylglycerols (MAGs) with affinities comparable to retinol; X-ray crystallographic studies establish that MAGs bind within the retinol-binding pocket of RBP2. Rbp2-null mice challenged with fat show elevated mucosal 2-MAG levels and elevated circulating GIP hormone. | PMID:32195347 | Science advances |
| 2021 | Medium | RBP2 inhibits transcriptional expression of NF-κB subunit p65 by binding to its promoter and demethylating tri/dimethylated H3K4; p65 in turn binds the miR-181d promoter and upregulates miR-181d, which targets RBP2, forming a miR-181d/RBP2/p65 feedback loop driving CML blast crisis. | PMID:33842368 | Frontiers in oncology |
| 2021 | High | CRBP2 selectively binds sn-1 and sn-2 MAGs with polyunsaturated C18-C20 acyl chains; crystal structures of CRBP2 with MAG derivatives reveal the molecular basis for ligand selectivity. Residues T51 and V62 are key amino acids enabling broadened ligand specificity to MAGs (vs. retinoid-specific CRBP1). | PMID:33631211 | Journal of lipid research |

## Citations

- PMID:11358960
- PMID:15949438
- PMID:17320161
- PMID:17320163
- PMID:17573780
- PMID:18270511
- PMID:18483221
- PMID:18722178
- PMID:19762557
- PMID:19850045
- PMID:21382444
- PMID:21788502
- PMID:23722541
- PMID:24582965
- PMID:24716659
- PMID:25015565
- PMID:25575817
- PMID:25974964
- PMID:27453008
- PMID:28970247
- PMID:29028222
- PMID:29059406
- PMID:29610306
- PMID:31374292
- PMID:31727771
- PMID:32195347
- PMID:33631211
- PMID:33842368
- PMID:8228637
- PMID:8414517
