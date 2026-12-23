---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ASF1B
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9NVP2
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 16
citation_count: 16
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ASF1B (human)

## Current model (mechanistic narrative)

ASF1B is a histone H3-H4 chaperone with a specific, non-redundant role in cell proliferation and chromatin assembly during DNA replication [PMID:21179005, PMID:27753532]. Its activity depends on intact histone-binding capacity—the V94R binding-deficient mutant fails to drive proliferation—and on histone H3.3 in particular, which synergizes with ASF1B and is required for its proliferative effect [PMID:27753532]. Genome-wide, ASF1B occupies the majority of H3.3 nucleosomes and determines H3.3 enrichment at promoters and enhancers, working with the chromatin remodeler BRG1 and H3K27ac to control lineage gene programs; its loss de-represses developmentally silenced genes [PMID:42100853]. ASF1B is functionally coupled to replication machinery via HCF-1, with which it co-localizes at replication foci, and its depletion impairs DNA replication [PMID:20133788]. Diverging from the paralog ASF1A, ASF1B carries distinct N- and C-terminal determinants that specify preferential chaperone interactions [PMID:23645555], and it is selectively required to sustain proliferation, such that loss triggers S-phase arrest and Chk1/Chk2 checkpoint activation [PMID:21179005, PMID:35599471]. ASF1B chaperone function is held in check by CDAN1, which assembles cytosolic complexes that sequester ASF1B through two B-domains and histone-H3-mimicking helices [PMID:bio_10.1101_2024.08.08.607204]. In proliferative and oncogenic contexts ASF1B is transcriptionally induced by FOXM1 and feeds forward to regulate downstream effectors such as PRDX3 [PMID:38537775], stabilizes CDK9 [PMID:32848135], and recruits chromatin modifiers including the lactyltransferase p300 to promote H3K18 lactylation [PMID:42193960]. In vivo, ASF1B is required for normal meiotic entry and gonad development and for pre-implantation embryo proliferation [PMID:26850882, PMID:34906203].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0042393 histone binding, GO:0060090 molecular adaptor activity
- **localization:** GO:0005634 nucleus, GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-4839726 Chromatin organization, R-HSA-69306 DNA Replication, R-HSA-1640170 Cell Cycle
- **partners:** HCF-1, CDK9, CDAN1, CDIN1, BRG1, P300, HOXB3, TLK1
- **complexes:** CDAN1-CDIN1-ASF1 cytosolic complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2010 | High | ASF1B expression is proliferation-dependent: both mRNA and protein decrease upon cell cycle exit in cultured cells. Depletion of ASF1B severely compromises proliferation and leads to aberrant nuclear structures, indicating a specific requirement for ASF1B (not ASF1a) in cell proliferation. | PMID:21179005 | The EMBO journal |
| 2010 | High | HCF-1 directly and simultaneously interacts with both HSV DNA replication proteins and ASF1B. ASF1B co-localizes with HCF-1 at viral replication foci late in HSV infection, and depletion of ASF1B results in significantly reduced viral DNA accumulation, indicating ASF1B functions in viral DNA replication via chromatin reorganization downstream of HCF-1 recruitment. | PMID:20133788 | Proceedings of the National Academy of Sciences of the United States of America |
| 2013 | Medium | ASF1a and ASF1b, which arose by gene duplication at the ancestor of jawed vertebrates, have distinct preferential interactions with different H3-H4 chaperones; regions outside the primary interaction surface (in the N- and C-terminal regions) are key determinants of these preferential interactions, as demonstrated by biochemical and structural analyses. | PMID:23645555 | Molecular biology and evolution |
| 2016 | High | ASF1B promotes human β-cell proliferation in a histone-binding-dependent manner; the histone-binding-deficient mutant V94R fails to induce proliferation. Co-expression of histone H3.3 (but not H3.1 or H3.2) synergistically augments ASF1B-mediated β-cell proliferation, and suppression of endogenous H3.3 attenuates the stimulatory effect of ASF1B, establishing that ASF1B requires histone H3.3 binding for its proliferative function. | PMID:27753532 | Cell cycle (Georgetown, Tex.) |
| 2016 | Medium | Loss of ASF1B in mice reduces female reproductive capacity; ASF1B is specifically expressed in germ cells with peak expression correlating with meiosis, and Asf1b-null female mice show altered timing of meiotic entry and defective gonad development, indicating ASF1B plays a role in chromatin modifications at meiotic entry. | PMID:26850882 | Reproduction (Cambridge, England) |
| 2020 | Medium | ASF1B forms stable complexes with CDK9 and positively regulates CDK9 stabilization in cervical cancer cells; ASF1B knockdown reduces CDK9 protein levels. | PMID:32848135 | Cell death & disease |
| 2021 | Medium | Asf1a, but not Asf1b, is required for histone H3.3 assembly in the paternal pronucleus after fertilization. Knockdown of Asf1b (but not Asf1a) nearly eliminates nuclear accumulation of PCNA in morula-stage embryos, indicating ASF1B specifically safeguards pre-implantation embryo development by regulating cell proliferation, while Asf1a regulates H3K56ac levels and Oct4 expression. | PMID:34906203 | Epigenetics & chromatin |
| 2022 | Low | ASF1B knockdown in HCC cells reduces expression of PCNA, cyclinB1, cyclinE2, and CDK9, and ASF1B interacts with CDK9 in HCC cells, consistent with a role for ASF1B-CDK9 complex in cell cycle regulation. | PMID:35087760 | Frontiers in oncology |
| 2022 | Low | ASF1B knockdown increases S-phase cell cycle arrest and activates checkpoint kinases Chk1 and Chk2, indicating ASF1B normally suppresses replication checkpoint activation in pancreatic cancer cells. | PMID:35599471 | Cancer biomarkers : section A of Disease markers |
| 2023 | Low | ASF1B interacts with and occupies the TLK1 gene locus (ChIP assay), and the interaction between ASF1B and TLK1 promotes proliferation, cell cycle progression, and metastasis of low-grade glioma cells; overexpression of TLK1 rescues the effects of ASF1B interference. | PMID:36947060 | Annals of medicine |
| 2024 | Medium | Transcription factor FOXM1 directly binds the ASF1B promoter region and regulates ASF1B transcription. In turn, ASF1B regulates PRDX3 transcription in a FOXM1-dependent manner, forming a FOXM1-ASF1B-PRDX3 axis that controls GC cell proliferation and oxidative stress balance. | PMID:38537775 | Cancer letters |
| 2024 | High | CDAN1 dimerizes and assembles into cytosolic complexes with CDIN1 and multiple copies of ASF1A/B. Cryo-EM structures reveal that CDAN1 engages ASF1B via two B-domains (found in other ASF1-binding partners) and two helices that mimic histone H3 binding. CDAN1 can recruit two ASF1 molecules simultaneously and sequesters/inhibits ASF1 chaperone function; ASF1A and ASF1B have different requirements for CDAN1 engagement. | PMID:bio_10.1101_2024.08.08.607204 | bioRxiv (preprint) |
| 2025 | Medium | ASF1B promotes gastric cancer progression by downregulating histone H2AC20, which activates the PI3K/AKT and ERK1/2 signaling pathways; identified by IP-MS and TMT proteomics to define the ASF1B-interacting protein network. | PMID:40041497 | Frontiers in pharmacology |
| 2026 | Medium | ASF1B recruits the transcription factor HOXB3, promoting ZDHHC9 transcription. ZDHHC9 then palmitoylates PCBP1 at residue C109, inhibiting PCBP1 ubiquitination and suppressing SLC7A11-mediated ferroptosis, thus promoting gastric cancer liver metastasis. Identified by immunoprecipitation and LC-MS analyses. | PMID:41535416 | NPJ precision oncology |
| 2026 | High | ASF1B occupies >70% of H3.3 nucleosomes in mouse fetal liver erythroid cells and determines H3.3 enrichment at erythroid gene promoters and enhancers. ASF1B predominantly regulates H3.3-encoding genes and erythroid genes (with ASF1A serving a compensatory function). Loss of ASF1B de-represses embryonic/fetal globin genes by altering H3.3 enrichment, erythroid transcription factor binding, and chromatin accessibility. The regulatory pathway involves recruitment of chromatin remodeler BRG1 and accumulation of H3K27ac at active chromatin. | PMID:42100853 | Nucleic acids research |
| 2026 | Medium | ASF1B recruits the lactyltransferase p300, thereby promoting histone H3K18 lactylation (H3K18la) in hepatocellular carcinoma cells, forming a positive feedback loop with H3K18la. | PMID:42193960 | Cells |

## Citations

- PMID:20133788
- PMID:21179005
- PMID:23645555
- PMID:26850882
- PMID:27753532
- PMID:32848135
- PMID:34906203
- PMID:35087760
- PMID:35599471
- PMID:36947060
- PMID:38537775
- PMID:40041497
- PMID:41535416
- PMID:42100853
- PMID:42193960
- PMID:bio_10.1101_2024.08.08.607204
