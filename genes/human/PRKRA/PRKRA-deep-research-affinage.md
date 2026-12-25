---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/PRKRA
affinage_run_date: 2026-06-10T06:43:35
uniprot_accession: O75569
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 13
citation_count: 13
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for PRKRA (human)

## Current model (mechanistic narrative)

PRKRA (PACT/RAX) is a double-stranded RNA-binding protein that functions as a central activator of the integrated stress response (ISR), coupling cellular stress to translational control [PMID:33049316, PMID:40280134]. Upon stress, PACT undergoes homodimerization through its third dsRNA-binding domain and physically engages the protein kinase PKR, driving PKR activation and downstream eIF2α phosphorylation; in unstressed cells PACT and PKR are held inactive in complexes with the inhibitory protein TRBP, and stress dissociates these inhibitory interactions to license pro-apoptotic PACT-PACT and PACT-PKR contacts [PMID:33049316]. In pluripotent cells lacking an active interferon/PKR system, the PACT dimer itself acts as the genuine dsRNA sensor and represses global protein synthesis in a PKR-independent manner by sequestering eIF2 complexes away from the translation machinery, a mechanism that restricts RNA virus replication; this dsRNA sensing depends on binding affinity, since m1ψ modification of dsRNA reduces PACT binding and relieves translational repression [PMID:40280134, PMID:41099713]. PACT-mediated PKR activation and eIF2α phosphorylation are required for normal cerebellar development and Purkinje neuron dendritic arborization in vivo, and dsRNA-binding-disrupting mutations cause broad developmental defects [PMID:39512178, PMID:22194846]. DYT-PRKRA (DYT16) dystonia is caused by PRKRA mutations that strengthen PACT-PACT and PACT-PKR interactions, dysregulating the ISR and promoting caspase-dependent apoptosis; a frameshift mutant that loses dsRNA and PKR binding but retains TRBP binding displaces PACT from TRBP to activate PKR, and a separate mutation augments dsRNA-triggered IFN-β induction via RIG-I signaling [PMID:33049316, PMID:31246344, PMID:35625640]. The flavonoid luteolin disrupts pathological PACT-PKR interactions and protects DYT-PRKRA cells from apoptosis [PMID:33049316, PMID:36874028]. Beyond stress signaling, PACT contributes to miRNA biogenesis through interaction with Dicer [PMID:21937511, PMID:30305341], modulates DMRT1-driven transcription [PMID:32251494], and acts as a transcriptional regulator of MMP1 via NF-κB in cancer contexts [PMID:37484321].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0003723 RNA binding, GO:0098772 molecular function regulator activity, GO:0140110 transcription regulator activity, GO:0140313 molecular sequestering activity
- **localization:** GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-8953897 Cellular responses to stimuli, R-HSA-168256 Immune System, R-HSA-8953854 Metabolism of RNA, R-HSA-392499 Metabolism of proteins
- **partners:** EIF2AK2, TARBP2, DICER1, DMRT1, RELA
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2020 | High | Five DYT16 substitution mutations in PACT/PRKRA cause stronger PACT-PACT homodimerization interactions and enhanced PKR activation, leading to dysregulation of the integrated stress response (ISR) and increased apoptosis in patient-derived lymphoblasts. In the absence of stress, PACT and PKR are both bound and inhibited by TRBP; under stress, inhibitory PACT-TRBP and PKR-TRBP interactions dissociate, enabling pro-apoptotic PACT-PACT and PACT-PKR interactions. The flavonoid luteolin disrupts PACT-PKR interactions and rescues the enhanced ER-stress sensitivity. | PMID:33049316 | Neurobiology of disease |
| 2019 | High | A frameshift (FS) DYT16 mutation in PACT produces a truncated protein that loses its ability to bind dsRNA and to interact directly with PKR, but retains the ability to interact with PACT itself and with the PKR-inhibitory protein TRBP. When expressed in mammalian cells, the truncated protein aggregates and triggers caspase-dependent apoptosis both in a PKR/PACT-dependent and independent manner. Interaction of the FS mutant with TRBP displaces PACT from the TRBP-PACT complex, resulting in PKR activation and apoptosis. | PMID:31246344 | Journal of cellular biochemistry |
| 2024 | High | A frameshift mutation in the murine Prkra gene (Prkralear-5J) produces a truncated PACT/RAX protein that retains its ability to interact with PKR but inhibits PKR activation, resulting in reduced eIF2α phosphorylation in the cerebellum and Purkinje neurons. Homozygous mutant mice show abnormal cerebellar development and severe lack of Purkinje neuron dendritic arborization, establishing PACT-mediated PKR activation and eIF2α phosphorylation as required for normal cerebellar development. | PMID:39512178 | Disease models & mechanisms |
| 2025 | High | Prkra dimer (via its dimerized dsRNA-binding domain 3) acts as the genuine dsRNA sensor in pluripotent cells (zebrafish embryos and mouse embryonic stem cells) in the absence of an active interferon system. Upon dsRNA binding, activated Prkra dimer sequesters eIF2 complexes away from the translation machinery, inhibiting global protein synthesis in a PKR-independent manner. This mechanism restricts RNA virus replication in zebrafish embryos and compensates for PKR function in differentiated cells. | PMID:40280134 | Molecular cell |
| 2025 | High | N1-methylpseudouridine (m1Ψ) modification of IVT mRNA significantly reduces its binding affinity to the Prkra dimer, thereby preventing Prkra-mediated global translation repression in early zebrafish embryos (pluripotent cells). Unmodified IVT mRNA dsRNA by-products activate Prkra to induce cell necrosis and delay maternal-zygotic transition by reducing global translation efficiency. | PMID:41099713 | Nucleic acids research |
| 2011 | High | A missense mutation (Serine 130 to Proline) in the second RNA-binding domain of mouse Prkra (RAX/PACT) disrupts dsRNA binding without affecting mRNA expression, but significantly lowers steady-state protein levels in the brain. Homozygous rep mice display defects in ear development, growth, craniofacial development, and ovarian structure, establishing the dsRNA-binding function of Prkra as important for multiple developmental processes. | PMID:22194846 | PloS one |
| 2022 | Medium | The DYT-PRKRA P222L mutation in PACT augments PACT's ability to induce IFN-β in response to dsRNA via the RIG-I signaling pathway. Basal expression of IFN-β and interferon-stimulated genes (ISGs) is higher in DYT-PRKRA patient cells, and IFN-β and ISGs are induced to higher levels in DYT-PRKRA cells following dsRNA stimulation, demonstrating that P222L enhances PACT's role in type I IFN induction. | PMID:35625640 | Biomolecules |
| 2023 | Medium | Luteolin, a plant flavonoid previously identified as an inhibitor of the PACT-PKR interaction by high-throughput screening, markedly disrupts pathological PACT-PKR interactions in DYT-PRKRA cells (carrying enhanced PACT-PKR interaction mutations) and protects these cells against apoptosis. | PMID:36874028 | Frontiers in pharmacology |
| 2011 | Medium | PRKRA (PACT) is a direct target gene of liver-specific miR-122. miR-122 and siRNA-mediated knockdown of PRKRA both facilitate the accumulation of newly synthesized miRNAs (but do not detectably affect endogenous miRNA levels), implicating PRKRA in regulation of miRNA biogenesis, consistent with its known role as a Dicer-interacting protein. | PMID:21937511 | Nucleic acids research |
| 2018 | Medium | PRKRA/PACT promotes chemoresistance in mucinous ovarian cancer (MOC) via its interaction with Dicer, which regulates expression of miR-515-3p. miR-515-3p, in turn, increases sensitivity to oxaliplatin by targeting AXL. PRKRA knockdown combined with oxaliplatin produced significant antitumor effects in orthotopic mouse MOC models. | PMID:30305341 | Molecular cancer therapeutics |
| 2020 | Medium | PACT/PRKRA interacts with the transcription factor DMRT1 (identified by immunoprecipitation from Xenopus testis followed by MS/MS), and significantly enhances DMRT1-driven transcriptional activity in transfected 293T cells. p53 represses DMRT1 activity and strongly attenuates the enhancement conferred by PACT/PRKRA. | PMID:32251494 | Genetics and molecular biology |
| 2023 | Medium | PRKRA upregulates the transcription of MMP1 via the NF-κB pathway in pancreatic cancer cells. ChIP and dual-luciferase reporter assays demonstrated that the NF-κB subunit P65 binds to the MMP1 promoter downstream of PRKRA. PRKRA knockout decreased organoid proliferation, while overexpression enhanced xenograft growth and chemoresistance. | PMID:37484321 | Heliyon |
| 2025 | Low | PRKRA knockdown in hepatic cell lines (HepG2, HuH7) increases intracellular total cholesterol and decreases LDL uptake, while PRKRA overexpression has the opposite effect. Mechanistically, reduced PRKRA levels are associated with HMGCS1 upregulation (increased cholesterol biosynthesis) and LDLR downregulation (reduced LDL uptake), as revealed by transcriptome sequencing. | PMID:40349061 | Lipids in health and disease |

## Citations

- PMID:21937511
- PMID:22194846
- PMID:30305341
- PMID:31246344
- PMID:32251494
- PMID:33049316
- PMID:35625640
- PMID:36874028
- PMID:37484321
- PMID:39512178
- PMID:40280134
- PMID:40349061
- PMID:41099713
