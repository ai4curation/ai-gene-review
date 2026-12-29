---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/LZTR1
affinage_run_date: 2026-06-10T02:59:50
uniprot_accession: Q8N653
self_evaluation_pairwise: tie
faith_pct: 100.0
n_discoveries: 24
citation_count: 24
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for LZTR1 (human)

## Current model (mechanistic narrative)

LZTR1 is a BTB-Kelch substrate-specific adaptor for a CUL3 RING E3 ubiquitin ligase that restrains RAS-MAPK signaling by targeting RAS-family GTPases for ubiquitin-dependent degradation [PMID:30442762, PMID:30442766]. As the adaptor of the CRL3-LZTR1 complex, it ubiquitinates KRAS, HRAS, NRAS, and MRAS at conserved lysines (HRAS K170, MRAS K127), promoting their proteasomal turnover, attenuating their plasma-membrane association, and thereby dampening ERK1/2 activation and proliferation [PMID:30442762, PMID:31337872]; in vivo across flies and mice, RIT1 emerges as the genetically preferred substrate, since deletion of Rit1 rescues the lethality of Lztr1 loss [PMID:30872527, PMID:35467524]. Substrate engagement is gated by the GTPase nucleotide/mutational state and by post-translational marks: oncogenic KRAS mutations (G12D, G13D, Q61H, A146) abrogate LZTR1 capture and turnover [PMID:38453365, PMID:41542462], while a PAK1/2-phosphorylated/PP1C-dephosphorylated T148 switch and a GSK3-dependent input control RAS stability through LZTR1 [PMID:35114566, PMID:41542462]. Beyond RAS, LZTR1 directs CUL3-dependent lysosomal degradation of the receptor tyrosine kinases EGFR and AXL [PMID:36445254] and controls vesicular trafficking by ubiquitinating the ESCRT-III component CHMP1B to regulate recycling-endosome dynamics and VEGFR2 signaling [PMID:32175818]. Disease-associated mutations act through distinct mechanisms—disrupting substrate binding at the Kelch surface, CUL3 interaction, or LZTR1 dimerization—and dominant-negative variants poison wild-type LZTR1, causing accumulation of RAS/RIT1/MRAS and MAPK hyperactivation that underlies Noonan syndrome, schwannomatosis-like tumors, and cardiomyopathy, with MEK inhibition (trametinib) reversing cardiac phenotypes in mutant mice [PMID:30481304, PMID:36445254, PMID:39003740, PMID:39352760]. LZTR1 localizes to the cytoplasmic face of the Golgi via its second BTB domain [PMID:16356934].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0060090 molecular adaptor activity, GO:0016874 ligase activity
- **localization:** GO:0005794 Golgi apparatus, GO:0005829 cytosol, GO:0005768 endosome
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-392499 Metabolism of proteins, R-HSA-5653656 Vesicle-mediated transport, R-HSA-1643685 Disease
- **partners:** CUL3, KRAS, HRAS, MRAS, RIT1, CHMP1B, EGFR, AXL
- **complexes:** CRL3-LZTR1 (CUL3 RING E3 ligase)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2005 | Medium | LZTR1 (LZTR-1) localizes exclusively to the cytoplasmic surface of the Golgi network, with this localization mediated by its second BTB/POZ domain. Treatment with brefeldin A causes LZTR1 to redistribute into dispersed punctuated structures that co-localize with the Golgi marker GM130, identifying it as a Golgi matrix-associated protein. Upon induction of apoptosis, LZTR1 is phosphorylated on tyrosine residues and subsequently degraded via caspase- and proteasome-dependent pathways. | PMID:16356934 | The Journal of biological chemistry |
| 2018 | High | LZTR1 functions as a CUL3 (cullin 3) ubiquitin ligase adaptor that ubiquitinates RAS GTPases (KRAS, HRAS, NRAS, MRAS) at lysine-170 (HRAS) and lysine-127 (MRAS). LZTR1-mediated ubiquitination at K170 inhibits RAS signaling by attenuating RAS association with the plasma membrane. Disease-associated LZTR1 mutations disrupt either LZTR1-CUL3 complex formation or LZTR1 interaction with RAS proteins. | PMID:30442762 | Science (New York, N.Y.) |
| 2018 | High | Inactivation of LZTR1 (the CUL3 adaptor) in human CML cells leads to enhanced MAPK pathway activity and reduced sensitivity to tyrosine kinase inhibitors. Endogenous human LZTR1 associates with the main RAS isoforms. LZTR1 inactivation causes decreased ubiquitination and enhanced plasma membrane localization of endogenous KRAS. Knockdown of the Drosophila LZTR1 ortholog CG3711 results in a Ras-dependent gain-of-function phenotype. | PMID:30442766 | Science (New York, N.Y.) |
| 2019 | High | LZTR1 promotes polyubiquitination and proteasomal degradation of RAS GTPases (HRAS, NRAS, KRAS, MRAS), including oncogenic RAS mutants, via ubiquitin chains containing K48, K63, and K33 linkages. MRAS-K127 and HRAS-K170 are ubiquitination sites. LZTR1-mediated RAS degradation inhibits ERK1/2 activation and cell growth. LZTR1 also interacts with autophagy proteins LC3B and SQSTM1/p62, and co-expression of LZTR1 and RAS increases lipidated LC3B, but long-term chloroquine treatment has minimal effect on RAS levels, indicating autophagy plays a minor role compared to proteasomal degradation. | PMID:31337872 | Cell death and differentiation |
| 2019 | High | LZTR1 acts as an adaptor for proteasomal degradation of the RAS GTPase RIT1. Pathogenic mutations in either RIT1 (near switch II domain) or LZTR1 result in incomplete degradation of RIT1, causing RIT1 accumulation and dysregulated growth factor signaling. LZTR1 was identified as a RIT1 interactor by mass spectrometry. | PMID:30872527 | Science (New York, N.Y.) |
| 2019 | Medium | Dominant Noonan syndrome-causing LZTR1 mutations do not disrupt binding to CUL3 but are predicted to affect the Kelch domain surface mediating substrate binding. These dominant mutations enhance stimulus-dependent RAS-MAPK signaling, at least partly by increasing the RAS protein pool. Dominant NS mutations do not affect LZTR1 protein stability or subcellular localization, unlike missense changes occurring in recessive NS. | PMID:30481304 | Human molecular genetics |
| 2018 | Medium | LZTR1 binds to the RAF1-PPP1CB complex as detected by immunoprecipitation of endogenous LZTR1. Cells transfected with siRNA against LZTR1 show decreased levels of RAF1 phosphorylated at Ser259, indicating LZTR1 modulates RAF1 phosphorylation status within the RAS/MAPK pathway. | PMID:30368668 | Human genetics |
| 2020 | Medium | LZTR1 (night owl/nowl) negatively regulates Ras signaling and interacts genetically with Neurofibromin-1 (Nf1) in the control of night-time sleep in Drosophila. Knockdown of nowl or Nf1 in GABA-responsive sleep-promoting neurons elicits a sleep phenotype that can be rescued by increased GABAA receptor signaling, indicating Nowl regulates sleep through modulation of GABA signaling. Nowl is also required for metabolic homeostasis. | PMID:32339168 | PLoS genetics |
| 2020 | High | LZTR1 controls cardiovascular function by regulating vesicular trafficking. LZTR1 affects dynamics of fusion and fission of recycling endosomes by controlling ubiquitination of the ESCRT-III component CHMP1B (charged multivesicular protein 1B). NS-associated LZTR1 mutations diminish CHMP1B ubiquitination. LZTR1-mediated dysregulation of CHMP1B ubiquitination triggers endosomal accumulation and subsequent activation of VEGFR2, and decreases blood levels of soluble VEGFR2. Whole-body and vascular-specific Lztr1 knockout causes perinatal lethality from cardiovascular dysfunction; Lztr1 deletion in adult blood vessels leads to abnormal vascular leakage with defective adherent and tight junctions due to dysregulated vesicular trafficking. | PMID:32175818 | Circulation research |
| 2022 | High | In both fruit flies and mice, LZTR1 shows a biochemical preference for RIT1 orthologs over classical RAS GTPases. Embryonic lethality of homozygous Lztr1 null mice can be rescued by deletion of Rit1, demonstrating genetic epistasis and establishing RIT1 orthologs as the preferred in vivo substrates of LZTR1. | PMID:35467524 | eLife |
| 2022 | Medium | LZTR1 deficiency increases accumulation of RAS subfamily members and enhances cell proliferation, invasion, and xenograft tumor growth. LZTR1 inhibits KLHL12-mediated ubiquitination of SEC31A (a COPII component), and LZTR1 deficiency promotes collagen secretion via KLHL12. LZTR1-RIT1 and LZTR1-KLHL12 interactions are independent and do not directly interfere with each other. LZTR1 functions as a repressor of BTB-Kelch family member KLHL12. | PMID:37626065 | Cell death & disease |
| 2022 | Medium | GSK3 regulates LZTR1 function: inhibiting or silencing GSK3 in pancreatic cancer cells leads to a decline in Ras protein levels (wild-type and oncogenic KRAS) via a 3-fold decrease in Ras protein half-life. This decline is blocked by proteasome inhibition or LZTR1 knockdown, establishing a GSK3-regulated LZTR1-dependent mechanism controlling Ras protein stability and cell proliferation. | PMID:35114566 | Neoplasia (New York, N.Y.) |
| 2023 | High | LZTR1 is the substrate-specific adaptor of a CUL3-dependent ubiquitin ligase that targets EGFR and AXL receptor tyrosine kinases for ubiquitin-dependent degradation in the lysosome. Pathogenic cancer-associated LZTR1 mutations fail to promote EGFR and AXL degradation, resulting in dysregulated growth factor signaling. Conditional inactivation of Lztr1 and Cdkn2a in the mouse nervous system causes schwannoma-like tumors with aberrant accumulation of EGFR and AXL. | PMID:36445254 | Cancer discovery |
| 2024 | Medium | Oncogenic KRAS mutations G12D, G13D, and Q61H abrogate KRAS association with LZTR1, thereby affecting KRAS turnover by the CUL3/LZTR1 E3 ligase complex. Wild-type KRAS but not oncogenic mutants are efficiently captured by LZTR1. | PMID:38453365 | Life science alliance |
| 2024 | Medium | A homozygous LZTR1 L580P variant is predicted to alter binding affinity of dimerization domains, facilitating formation of linear LZTR1 polymers. This complex dysfunction results in accumulation of RAS GTPases and global pathological proteomic changes leading to cardiomyocyte hypertrophy. Cardiomyocyte-specific MRAS degradation is mediated by LZTR1 via non-proteasomal pathways, whereas RIT1 degradation is mediated by both LZTR1-dependent and LZTR1-independent pathways. Biallelic genetic correction of LZTR1 L580P rescues the molecular and cellular disease phenotype. | PMID:39003740 | Cell reports |
| 2024 | Medium | LZTR1 autosomal dominant mutations (G245R and R409C, corresponding to human G248R and R412C) cause dominant-negative inhibition of wild-type LZTR1 function. These mutants do not interact with RIT1 and result in accumulation of MRAS and RIT1 in cardiomyocytes, activating the MAPK signaling pathway. MEK inhibitor trametinib treatment ameliorates cardiac hypertrophy in mutant mice. | PMID:39352760 | JCI insight |
| 2024 | Medium | Novel small-molecule fragments (C53 and Z86) enhance the KRAS-LZTR1 protein-protein interaction in a dose-dependent manner, as shown by split-luciferase reporter assay, proximity biotinylation (BioID), thermal shift assays, and NMR spectroscopy. These fragments increase endogenous LZTR1 recruitment to KRAS. | PMID:39194017 | ACS chemical biology |
| 2025 | Medium | PP1C phosphatase dephosphorylates the conserved T148 residue on RAS, which permits LZTR1-dependent proteasomal degradation. Phosphorylation of RAS T148 by PAK1/2 kinases shields RAS from LZTR1-dependent degradation. KRAS A146 gain-of-function mutations (adjacent to T148) render LZTR1 ineffective at promoting degradation. KRAS protein is four-fold less stable in hematologic versus carcinoma cells due to this regulatory circuit. | PMID:41542462 | bioRxiv |
| 2025 | Medium | LZTR1 regulates MHC-I expression in epithelial cells through an NF-κB1-dependent mechanism. Mechanistically, LZTR1 modulates MHC-I transcription by regulating co-translational biogenesis of NF-κB1 (p50) in a ubiquitination-independent but proteasome-dependent manner through direct binding with ribosome and proteasome. Loss of LZTR1 leads to suppression of CD8+ TRM activation and proliferation and decreased IL-17A production. | PMID:41162356 | Cell discovery |
| 2025 | Medium | LZTR1 interacts with NOC2L (a histone acetyltransferase inhibitor), and this interaction is disrupted by dominant Noonan syndrome LZTR1 variants. Loss of LZTR1-NOC2L interaction leads to NOC2L upregulation, impaired p53 acetylation, reduced apoptosis, and compensatory increase in autophagy. LZTR1 variants are thermodynamically stable in vitro and associated with elevated pan-RAS levels and preferential activation of the DNA damage response. | PMID:41175093 | The Journal of clinical endocrinology and metabolism |
| 2025 | Medium | LZTR1 overexpression in melanoma activates ERBB3 receptor and its downstream targets PYK2 and SRC tyrosine kinases, enhancing cell invasion and actin cytoskeleton organization. LZTR1 associates with actin-related proteins. LZTR1 downregulation suppresses the protective autophagy-initiating factors ULK1 and AMBRA1, and upregulates SQSTM1/p62. LZTR1 regulates the ubiquitin proteasome system in melanoma cells. | PMID:40885854 | Oncogene |
| 2025 | Medium | In a cardiac-specific Lztr1 knockdown mouse model, Lztr1 deficiency activates the RAP1/MAPK/AKT signaling pathway leading to Ca2+ homeostasis disorder and cardiomyocyte apoptosis, recapitulating dilated cardiomyopathy pathology. The transcriptomic analysis identified the RAP1 pathway as a key downstream effector. | PMID:40967536 | International journal of biological macromolecules |
| 2025 | Medium | Full-length CRL3LZTR1-MRAS complex was successfully expressed and purified. MRAS binds tightly to LZTR1, in contrast to RIT1 and HRAS under these in vitro conditions. The presence of CRL3 (Cullin3 RING ligase) stabilizes and homogenizes LZTR1 by facilitating complex formation. | PMID:40204202 | Protein expression and purification |
| 2021 | Medium | Conditional knockout of Lztr1 restricted to the telencephalon results in increased MAPK pathway activation in white matter regions, altered expression of stage-specific oligodendrocyte lineage markers with increased oligodendrocyte progenitor cells (OPCs) and decreased oligodendrocyte differentiation markers, and increased GFAP astrocyte marker expression. | PMID:34222248 | Frontiers in cell and developmental biology |

## Citations

- PMID:16356934
- PMID:30368668
- PMID:30442762
- PMID:30442766
- PMID:30481304
- PMID:30872527
- PMID:31337872
- PMID:32175818
- PMID:32339168
- PMID:34222248
- PMID:35114566
- PMID:35467524
- PMID:36445254
- PMID:37626065
- PMID:38453365
- PMID:39003740
- PMID:39194017
- PMID:39352760
- PMID:40204202
- PMID:40885854
- PMID:40967536
- PMID:41162356
- PMID:41175093
- PMID:41542462
