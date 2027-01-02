---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATF7IP
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q6VMQ6
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 25
citation_count: 25
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATF7IP (human)

## Current model (mechanistic narrative)

ATF7IP (MCAF1) is an obligate nuclear cofactor of the histone H3K9 methyltransferase SETDB1 that drives genome-wide H3K9me3-dependent heterochromatin silencing of endogenous retroviruses, transposable elements, and specific gene loci [PMID:27732843, PMID:33256805]. Its central function is to control SETDB1 localization and stability: ATF7IP binds the N-terminal region of SETDB1 harboring its nuclear export signals and forms a 1:2 hetero-trimeric complex in which ATF7IP coiled-coil motifs directly compete with Crm1 for the SETDB1 NES, blocking nuclear export and retaining SETDB1 in the nucleus in a ubiquitinated, enzymatically active form [PMID:31576654, PMID:40339988]; loss of ATF7IP triggers proteasomal degradation of nuclear SETDB1 and phenocopies SETDB1 loss in H3K9me3 deposition and transgene silencing [PMID:27732843]. This requirement for ATF7IP as a SETDB1 nuclear-localization cofactor is conserved from Drosophila (Windei/Eggless) [PMID:19750210]. Beyond positioning SETDB1, ATF7IP acts as a recruitment and regulatory hub: its C-terminal fibronectin type-III domain binds co-repressors including ZMYM2 and MGA to direct SETDB1-mediated silencing, with MGA targeting SETDB1 to meiosis-related genes [PMID:33256805, PMID:40727931]; G9a/GLP tri-methylation of ATF7IP at an H3K9-like lysine recruits the HUSH-component reader MPP8 to promote provirus silencing [PMID:30286792]; and SUMOylation-dependent interaction with MBD1 links DNA methylation to H3K9me3 heterochromatin [PMID:16757475]. Through SETDB1-mediated H3K9me3, ATF7IP represses immune and developmental loci, silencing Il2 and Il7r in T cells to shape effector, memory and exhaustion responses [PMID:31217192, PMID:35110421, PMID:41973040], maintaining hematopoietic progenitor expansion and thymic homing [PMID:36577070, PMID:40670340], and restraining tumor-antigen and ERV expression so that its loss triggers type I interferon responses and T-cell infiltration [PMID:34462284]. ATF7IP also has SETDB1-independent activities, acting as a co-activator of Sp1-dependent transcription including at TERT/TERC to support telomerase [PMID:19106100].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098772 molecular function regulator activity, GO:0060090 molecular adaptor activity, GO:0140110 transcription regulator activity
- **localization:** GO:0005634 nucleus, GO:0005694 chromosome
- **pathway (Reactome):** R-HSA-4839726 Chromatin organization, R-HSA-74160 Gene expression (Transcription), R-HSA-168256 Immune System, R-HSA-392499 Metabolism of proteins
- **partners:** SETDB1, MBD1, MPP8, ZMYM2, MGA, SUMO-2/3, SP1, PARK7
- **complexes:** SETDB1-ATF7IP complex, HUSH complex (functional association)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2016 | High | ATF7IP is essential for SETDB1 stability: nuclear SETDB1 protein is degraded by the proteasome upon ablation of ATF7IP. Loss of ATF7IP phenocopies loss of SETDB1, with near-identical defects in global H3K9me3 deposition and similar transcriptome dysregulation, including failure of HUSH complex-mediated transgene silencing. | PMID:27732843 | Cell reports |
| 2019 | High | ATF7IP mediates retention of SETDB1 in the nucleus by binding to the N-terminal region of SETDB1 that harbors nuclear export signal (NES) motifs, thereby inhibiting Crm1-mediated nuclear export and promoting nuclear import. Nuclear SETDB1 accumulates in a more ubiquitinated, enzymatically active form. | PMID:31576654 | EMBO reports |
| 2025 | High | One copy of Setdb1 and two copies of ATF7IP form a 1:2 hetero-trimeric complex in vitro and in cells. ATF7IP self-associates into multimers that are resolved upon Setdb1 binding. ATF7IP binds the Setdb1 NES motifs via coiled-coil interactions and directly competes with Crm1 for these sites, blocking Crm1-mediated nuclear export of Setdb1. | PMID:40339988 | The Journal of biological chemistry |
| 2016 | High | SETDB1 and ATF7IP form a 1:1 stoichiometric complex in vitro. The SETDB1:ATF7IP complex efficiently catalyzes mono- and di-methylation of H3K9 peptides, but the binary complex shows 4-fold lower activity than SETDB1 alone due to a decreased kcat with comparable substrate KM. ATF7IP does not affect the distributive mechanism of H3K9 methylation by SETDB1. | PMID:26813693 | Biochemistry |
| 2006 | High | MCAF1 (ATF7IP) directly interacts with SUMO-2/3 and SUMO-1. SUMOylation of MBD1 facilitates the interaction between MBD1 and MCAF1. In cells, MCAF1 co-localizes with MBD1 in heterochromatin regions enriched in H3K9me3, HP1β, and HP1γ. Knockdown of SUMO-2/3 or SUMO-1 dissociates MCAF1, H3K9me3, and HP1 from MBD1-containing heterochromatin foci. | PMID:16757475 | The Journal of biological chemistry |
| 2018 | High | G9a/GLP tri-methylates ATF7IP at a histone H3K9-like lysine mimic. The chromodomain protein MPP8, a known H3K9me3-reader and component of the HUSH silencing complex, recognizes methylated ATF7IP via its chromodomain. Induction of SETDB1/MPP8-mediated provirus silencing is delayed in mESCs expressing only an un-methylatable ATF7IP mutant, but the ATF7IP–SETDB1 interaction itself does not depend on ATF7IP methylation. | PMID:30286792 | Epigenetics & chromatin |
| 2020 | High | The SETDB1-interaction region within ATF7IP is essential for SETDB1 nuclear localization and silencing of ERVs and integrated retroviral transgenes. The C-terminal fibronectin type-III (FNIII) domain of ATF7IP is dispensable for SETDB1 nuclear localization but contributes to efficient SETDB1 complex-mediated silencing; it acts as a binding hub for additional interacting proteins including ZMYM2 and MGA (via a consensus FAM motif). ZMYM2 was shown to be involved in efficient transgene silencing. | PMID:33256805 | Epigenetics & chromatin |
| 2009 | High | Windei (Wde), the Drosophila homolog of MCAF1/ATF7IP, is an essential cofactor of the H3K9 methyltransferase dSETDB1/Eggless required for its nuclear localization and function in female germ line cells. Deletion analysis combined with co-immunoprecipitation identified the regions in Wde and Egg necessary and sufficient for their interaction. | PMID:19750210 | PLoS genetics |
| 2008 | High | MCAF1 (ATF7IP) interacts directly with Sp1 and the general transcriptional apparatus through two evolutionarily conserved domains. Depletion of MCAF1 or Sp1 down-regulates TERT and TERC genes, reducing telomerase activity. MCAF1 promotes occupancy of active RNA Pol II and ERCC3 at the TERT promoter. | PMID:19106100 | The Journal of biological chemistry |
| 2014 | High | ATF7IP and MBD1 form a complex that is co-opted by the transcriptional regulator Aire for targeting and activating loci encoding tissue-specific antigens in thymic epithelial cells. Mbd1-/- mice develop autoimmunity and have a defect in Aire-dependent thymic expression of TSA genes. | PMID:24464130 | Nature immunology |
| 2014 | Medium | The Mbd1-Atf7ip-Setdb1 pathway contributes to maintenance of X chromosome inactivation (XCI) in somatic cells. siRNA-mediated knockdown of Atf7ip in MEFs induces reactivation of Xi-linked reporter genes, an effect strongly enhanced by additional inhibition of DNA methylation or Xist. Depletion of MBD1 or SETDB1, but not unrelated H3K9 methyltransferases, similarly reactivates Xi-linked reporters. | PMID:25028596 | Epigenetics & chromatin |
| 2019 | High | ATF7ip represses Il2 gene expression in T cells through deposition of H3K9me3 at the Il2-Il21 intergenic region. T cell-specific deletion of Atf7ip leads to aberrant overproduction of IL-2 upon TCR stimulation, impaired Th17 differentiation, and resistance to colitis in vivo. | PMID:31217192 | The Journal of experimental medicine |
| 2022 | High | ATF7ip targets transposable elements for H3K9me3 deposition at the Il7r locus and Il2-Il21 intergenic region in CD8+ T cells, repressing Il7r and Il2 expression. T cell-specific deletion of Atf7ip enhances IL-7R and IL-2 expression, leading to enhanced CD8+ T cell effector and memory responses. | PMID:35110421 | Journal of immunology |
| 2021 | Medium | Disruption of Atf7ip or Setdb1 in tumor cells restores tumor antigen expression, elevates endogenous retroviral (ERV) antigen levels and mRNA intron retention, triggers a type I interferon response, and increases T-cell infiltration. This was identified via a CRISPR-Cas9 suppressor screen in a syngeneic immune escape tumor model. | PMID:34462284 | Cancer immunology research |
| 2022 | High | In zebrafish, Atf7ip regulates hematopoiesis through Setdb1-mediated H3K9me3 modification of hematopoietic regulatory genes including cebpβ and cdkn1a, preventing premature myeloid differentiation and maintaining HSPC expansion. Loss of Atf7ip or Setdb1 also derepresses retrotransposons, activating Mda5/RLR innate immune signaling and driving stress myelopoiesis. | PMID:36577070 | PNAS |
| 2025 | Medium | MGA, a scaffolding component of PRC1.6, directly recruits SETDB1 to meiosis-related genes in mouse ESCs via its interaction with ATF7IP, depositing H3K9me3 and establishing a robustly repressed chromatin state beyond that achieved by PRC1/PRC2 alone. | PMID:40727931 | iScience |
| 2025 | High | In zebrafish, Atf7ip interacts with Setdb1 to catalyze H3K9me3 modification of the bach2b gene, derepressing ccr9a and irf4a expression and promoting lymphoid progenitor thymic homing and T cell differentiation. Depletion of ATF7IP in mice (CAG-CreERT2 and Mx1-iCre) impedes hematopoietic progenitor migration to the thymus, reducing T lymphopoiesis. | PMID:40670340 | Nature communications |
| 2005 | Medium | MCAF1 (ATF7IP) interacts with both the EBV transcription factor Rta and Sp1, forming a trimeric Sp1-MCAF1-Rta complex at Sp1 binding sites that activates Sp1-dependent transcription. The Rta-MCAF1 interaction is prevented when Rta is bound to an Rta-response element (RRE), restricting MCAF1's co-activator role to Sp1-dependent (non-RRE) promoters. | PMID:16314315 | Nucleic acids research |
| 2010 | Medium | MCAF1 (ATF7IP) acts as an intermediary enabling Rta and Zta (EBV transcription factors) to form a trimeric complex at Zta response elements (ZRE) in vitro and in cells, allowing synergistic transcriptional activation of EBV lytic genes. The interaction between Rta and Zta in vitro requires the region between amino acids 562–816 of MCAF1. | PMID:20385599 | Nucleic acids research |
| 2025 | Medium | ATF7IP promotes H3K9me3 deposition at the Il7r locus and Il2-Il21 intergenic region in CD8+ T cells, facilitating terminal T cell exhaustion. Loss of Atf7ip in CD8+ T cells decreases terminal exhaustion and increases progenitor-exhausted cell numbers in chronic viral infection and cancer models. | PMID:41973040 | Cancer immunology research |
| 2025 | Medium | ATF7IP inhibits ferroptosis in hepatocellular carcinoma cells by two mechanisms: (1) interacting with SETDB1 to epigenetically silence CYB5R2 transcription, thereby reducing cellular Fe2+ levels; and (2) stabilizing the antioxidant protein PARK7, preserving the transsulfuration pathway for glutathione production. | PMID:40716153 | Redox biology |
| 2023 | Medium | Atf7ip contributes to nuclear localization of Setdb1 in osteoblasts (MC3T3-E1 cells) but does not affect Setdb1 expression levels. Atf7ip negatively regulates Sp7 (Osterix) expression; Sp7 knockdown attenuates the pro-differentiation effect of Atf7ip deletion, placing Sp7 downstream of Atf7ip in osteoblast differentiation. Osteoblast-specific Atf7ip KO mice show increased bone formation. | PMID:36901736 | International journal of molecular sciences |
| 2015 | Medium | The ATF7IP-PDGFRB fusion protein constitutively activates PDGFRB kinase and downstream AKT and MAPK signaling, transforming Ba/F3 cells to cytokine-independent growth. Tyrosine-to-phenylalanine mutations at MAPK adaptor binding sites in the PDGFRB portion abolish transformation, indicating MAPK signaling is critical for ATF7IP-PDGFRB-mediated cell transformation. | PMID:26703895 | Experimental hematology |
| 2025 | Low | SETDB1/ATF7IP (heterodimer) and the downstream HUSH complex are negative regulators of the homology-directed repair sub-pathway ssDI (single-stranded DNA incorporation) specifically at transgenic reporter loci and HUSH-regulated single-copy genes, but not at other endogenous loci. This was identified in a genome-wide CRISPR KO screen. | PMID:41656257 | Epigenetics & chromatin |
| 2025 | Low | SETDB1, ATF7IP, SIN3A/B, and LRIF1 are necessary for epigenetic silencing activity conferred by a discrete D4Z4 fragment adjacent to a constitutively-driven reporter, establishing these factors as required components of D4Z4-mediated epigenetic repression of DUX4. | PMID:bio_10.1101_2025.02.19.639175 | bioRxiv (preprint) |

## Citations

- PMID:16314315
- PMID:16757475
- PMID:19106100
- PMID:19750210
- PMID:20385599
- PMID:24464130
- PMID:25028596
- PMID:26703895
- PMID:26813693
- PMID:27732843
- PMID:30286792
- PMID:31217192
- PMID:31576654
- PMID:33256805
- PMID:34462284
- PMID:35110421
- PMID:36577070
- PMID:36901736
- PMID:40339988
- PMID:40670340
- PMID:40716153
- PMID:40727931
- PMID:41656257
- PMID:41973040
- PMID:bio_10.1101_2025.02.19.639175
