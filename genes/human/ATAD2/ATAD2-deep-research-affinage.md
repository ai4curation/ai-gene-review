---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATAD2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q6PL18
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 31
citation_count: 31
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATAD2 (human)

## Current model (mechanistic narrative)

ATAD2 is a dual-domain chromatin regulator that couples histone acetylation reading to chromatin dynamics during DNA replication, transcription, and DNA repair [PMID:26459632, PMID:27612420]. Its bromodomain binds di-acetylated histone H4 at K5 and K12 — marks deposited on newly synthesized histones — recruiting ATAD2 to nascent chromatin and supporting PCNA loading and DNA replication [PMID:27612420, PMID:32015101]. Structural work shows the bromodomain pocket coordinates two acetyllysines through the conserved N1064, an 'RVF' shelf, and the ZA loop, giving di-acetyllysine binding higher specificity than single-mark recognition, and that this engagement is tuned by an intramolecular Cys1057–Cys1079 disulfide and by adjacent methylation/phosphorylation marks [PMID:34502039, PMID:30520161, PMID:38733345]. At gene promoters ATAD2 controls histone-chaperone turnover, clearing HIRA and FACT from nucleosomes at transcription start sites to maintain nucleosome-free regions, a function conserved from S. pombe to mammals [PMID:34580178]. ATAD2 acts broadly as a transcriptional co-activator, directly binding and stimulating MYC together with cofactors such as TWIST1, activating C/EBPβ-driven TGF-β1/EMT programs, and feeding E2F-dependent transcription [PMID:19843847, PMID:39686835, PMID:33757572]. Through these activities it drives oncogenic and metabolic gene programs across multiple cancers, including MYC-dependent growth, LDHA-mediated lactate production and immune evasion, and is functionally selective in MYC-dependent and E2F-driven tumors [PMID:23393560, PMID:41939918, PMID:41158756]. ATAD2 abundance is induced by E2F, HIF1α, and the MYBL2-MuvB complex and limited by ubiquitin-proteasomal degradation, including UBR5- and hypoxia-dependent pathways [PMID:19843847, PMID:31959473, PMID:36151333, PMID:41978312, PMID:34973392]. In male germ cells ATAD2 directs HIRA-dependent H3.3 deposition and histone-to-protamine exchange required for sperm chromatin condensation and fertility [PMID:41557467, PMID:41443838]. The yeast homolog Yta7 additionally functions as a co-chaperone for centromeric CENP-A/Cse4 deposition via Scm3/HJURP [PMID:32079723].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0042393 histone binding, GO:0140110 transcription regulator activity, GO:0140657 ATP-dependent activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005634 nucleus, GO:0000228 nuclear chromosome
- **pathway (Reactome):** R-HSA-4839726 Chromatin organization, R-HSA-74160 Gene expression (Transcription), R-HSA-1640170 Cell Cycle, R-HSA-69306 DNA Replication, R-HSA-73894 DNA Repair, R-HSA-1474165 Reproduction
- **partners:** MYC, HIRA, FACT, TWIST1, CEBPB, MKK3/6, TRIM25, UBR5
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2009 | High | ATAD2 binds the MYC oncogene and stimulates its transcriptional activity; ATAD2 expression is regulated by the pRB-E2F pathway and is limiting for S-phase entry. | PMID:19843847 | Cancer research |
| 2015 | High | ATAD2's bromodomain reads histone acetylation marks to guide ATAD2 to chromatin, resulting in increased chromatin accessibility and histone dynamics; Atad2 associates with chromatin remodelling, DNA replication, and DNA repair factors in embryonic stem cells. | PMID:26459632 | Journal of molecular cell biology |
| 2016 | High | ATAD2 is recruited to DNA replication sites via direct interaction with di-acetylated histone H4 at K5 and K12 (marks on newly synthesized histones); ATAD2 mutants deficient in binding these marks reduce DNA replication and impair PCNA loading onto chromatin. | PMID:27612420 | Oncotarget |
| 2017 | High | BAY-850, an ATAD2 bromodomain inhibitor, specifically induces ATAD2 bromodomain dimerization and prevents interactions with acetylated histones in vitro and with chromatin in cells. | PMID:29043777 | ACS chemical biology |
| 2012 | Medium | ANCCA/ATAD2 mediates androgen-induced expression of EZH2 (PRC2 component) in prostate cells, involving E2F and the histone H3K4me3 methylase MLL1 complex; ChIP confirmed ANCCA occupancy at the EZH2 promoter. | PMID:23038103 | The Prostate |
| 2013 | Medium | Knockdown of ATAD2 selectively impairs growth of cell lines that are also dependent on MYC, establishing a functional epistatic relationship between ATAD2 and MYC in cancer cells. | PMID:23393560 | PloS one |
| 2015 | Medium | ATAD2 directly interacted with MKK3/6 in HCC cells, preventing p38 activation and thereby inhibiting p38-mediated apoptosis; suppression of ATAD2 activates p53 and p38 apoptotic signaling. | PMID:26497681 | Oncotarget |
| 2020 | High | ATAD2 acts as an epigenetic reader on nascent chromatin by binding acetylated H4K5 and K12; ATAD2 depletion reduces nascent chromatin-associated acetylated H4, and HDAC2 (but not HDAC1) can compete with ATAD2 for these marks on nascent chromatin. ATAD2 depletion also reduced global RNA synthesis and nascent DNA-associated RNA. | PMID:32015101 | Molecular and cellular biology |
| 2021 | High | ATAD2 controls chromatin-bound HIRA turnover; loss of ATAD2 in human cancer cells, mouse ES cells, and S. pombe leads to accumulation of HIRA and trapping of HIRA and FACT on nucleosomes at transcription start sites, resulting in abnormal chaperone-bound nucleosomes at normally nucleosome-free regions. | PMID:34580178 | Life science alliance |
| 2021 | High | The ATAD2 bromodomain coordinates di-acetylated histone tails: one acetyllysine group engages the conserved asparagine N1064, 'RVF' shelf residues, and ZA loop; a second acetyllysine is coordinated by unique hydrophobic and electrostatic interactions within the same binding pocket, making di-acetyllysine coordination more specific than single-acetyllysine binding. | PMID:34502039 | International journal of molecular sciences |
| 2018 | High | The ATAD2 bromodomain contains a disulfide bridge near the base of the acetyllysine binding pocket (Cys1057-Cys1079); formation of this intramolecular disulfide bridge negatively impacts ligand binding affinities without altering the overall structure or flexibility of the acetyllysine binding pocket. | PMID:30520161 | Proteins |
| 2017 | Low | The ATAD2 bromodomain ZA loop creates an adaptable, disordered interface that allows binding of histone H4 peptides with different acetylation marks via an almost identical average interaction pattern, consistent with electrostatically driven, promiscuous binding with low acetylation-mark specificity. | PMID:28798233 | The Journal of biological chemistry |
| 2021 | High | ATAD2 interacts with C/EBPβ, promotes its nuclear translocation, and the complex directly binds the TGF-β1 promoter to activate TGF-β1 expression; downstream, TGF-β1 activates Smad3-dependent signaling leading to Snail expression and EMT in esophageal squamous cell carcinoma. | PMID:33757572 | Journal of experimental & clinical cancer research |
| 2019 | Medium | ANCCA/ATAD2 is required for efficient DNA damage response and homologous recombination; it mediates optimal expression and activation of Chk1, Chk2, and BRCA1, and is recruited to the BRCA1 promoter following DNA damage. ANCCA expression is induced by DNA-damaging agents and ionizing radiation. | PMID:31789405 | Oncology reports |
| 2020 | High | The yeast ATAD2 homolog Yta7 functions as a deposition factor for the centromeric histone H3 variant Cse4 (CENP-A); Yta7 co-immunoprecipitates with Cse4 and interacts with the Scm3 (HJURP) chaperone, acting as a co-chaperone for centromeric nucleosome assembly. | PMID:32079723 | Proceedings of the National Academy of Sciences of the United States of America |
| 2021 | Medium | Under severe hypoxia, ATAD2 is degraded by the proteasome via an O2/Fe2+/α-ketoglutarate-dependent dioxygenase-dependent mechanism (HIF-independent); this ATAD2 proteolysis causes decreased histone H3K27 acetylation, retards S-phase progression, and induces chemoresistance. Overexpression of ATAD2 blocked these effects. | PMID:34973392 | Cancer letters |
| 2020 | Medium | HIF1α directly binds the ATAD2 promoter (at an HBS and HAS element) under hypoxic conditions, driving ATAD2 transcriptional upregulation in stomach cancer cells. | PMID:31959473 | Biochemical and biophysical research communications |
| 2022 | Medium | ATAD2 is regulated by the MYBL2-MuvB (MMB) complex via CHR elements in the ATAD2 promoter; ATAD2 is a G2/M gene target of MYBL2, and ATAD2 ablation impairs mitotic progression and MYBL2-driven proliferation. ATAD2 silencing also feeds back to destabilize the MYBL2 protein. | PMID:36151333 | Cancer gene therapy |
| 2022 | Medium | TRIM25, an E3 ubiquitin ligase, interacts with ATAD2 and stabilizes ATAD2 protein upon genotoxic insult; ATAD2 in turn acts as a transcriptional co-activator of E2F transcription factors to promote TRIM25 expression, forming a positive feedback loop. | PMID:35085891 | Biochemical and biophysical research communications |
| 2026 | High | UBR5, a HECT-type E3 ubiquitin ligase, associates with ATAD2, promotes its ubiquitylation in vitro and in cells, and accelerates its proteasomal degradation; ATAD2 and UBR5 antagonistically regulate cell cycle gene expression. | PMID:41978312 | FEBS letters |
| 2026 | High | In mouse spermatogenesis, ATAD2 regulates HIRA-dependent H3.3 deposition and H3.3-mediated gene transcription; ATAD2 also modulates histone eviction and protamine assembly to ensure proper chromatin condensation and genome packaging in mature sperm. Atad2 knockout leads to abnormal genome organization in spermatozoa. | PMID:41557467 | eLife |
| 2025 | Medium | ATAD2 deficiency in mice causes subfertility with reduced sperm count, impaired motility, and abnormal morphology; loss of ATAD2 impairs DSB repair and chromosome synapsis in spermatocytes and disrupts spermiogenesis, with hundreds of genes dysregulated in round spermatids. | PMID:41443838 | The Journal of reproduction and development |
| 2024 | Medium | ATAD2 directly interacts with TWIST1 via their N-terminal regions and co-localizes in the nucleus; ATAD2 and TWIST1 synergistically activate MYC transcription in colorectal carcinoma cells, with both proteins localizing to the MYC promoter. | PMID:39686835 | Biochemistry |
| 2025 | Medium | WDR5 activates cell cycle signaling in T-ALL through ATAD2 as a downstream effector; IKAROS directly regulates WDR5 transcription, and CK2 inhibition restores IKAROS function to suppress WDR5/ATAD2 signaling. | PMID:39785511 | Blood |
| 2026 | Medium | ATAD2 enhances c-Myc-dependent LDHA transcription (confirmed by ChIP-qPCR), increasing lactic acid production and creating an immunosuppressive microenvironment that impairs CD8+ T cell function; Atad2 deletion reduces intratumoral lactic acid and improves anti-PD-1 therapy response in vivo. | PMID:41939918 | Frontiers in immunology |
| 2025 | Medium | ATAD2 expression is associated with MYC pathway activation in prostate cancer, and MYC and ATAD2 can regulate each other's expression in a subset of tumors; functional ATAD2 inhibition reduces prostate cancer metastasis and growth in bone using mouse models and bone invasion assays. | PMID:39907729 | Molecular cancer research |
| 2024 | High | Adjacent methylation or phosphorylation marks on histone ligands significantly weaken acetyllysine binding by the ATAD2 bromodomain, while the ATAD2B bromodomain can still bind acetylated histone ligands bearing adjacent modifications; structural studies reveal distinct binding pocket residues responsible for these differential responses. | PMID:38733345 | Journal of medicinal chemistry |
| 2025 | Medium | In melanoma, the MAP kinase pathway via E2F1 stimulates ATAD2 expression; ATAD2 inhibition activates ferroptosis by downregulating the ferroptosis suppressor GPX4 in both BRAF and NRAS mutant melanoma cells. | PMID:41331524 | EMBO reports |
| 2023 | Medium | ATAD2 inhibition in ovarian cancer predominantly alters expression of centromere regulatory genes, particularly CENPE; changes in CENPE expression following ATAD2 inhibition result in cell-cycle arrest and apoptosis. | PMID:37479754 | Cell death & disease |
| 2025 | Medium | ATAD2 cooperates with E2F1 to promote transcriptional activation of PDK1 in glioma cells; a positive feedback loop between ATAD2 and E2F1 enhances PDK1 expression, identified by RNA-seq and proteomics after ATAD2 knockdown. | PMID:41158756 | Genes & diseases |
| 2029 | Medium | ANCCA/ATAD2 interacts with E2F2 by co-immunoprecipitation and negatively regulates miR-520a; ANCCA/ATAD2 cooperatively promotes HCC cell growth by suppressing miR-520a (which inhibits E2F2) and directly binding E2F2, establishing an ANCCA-miR-520a-E2F2 regulatory loop. | PMID:27239961 | Oncogenesis |

## Citations

- PMID:19843847
- PMID:23038103
- PMID:23393560
- PMID:26459632
- PMID:26497681
- PMID:27239961
- PMID:27612420
- PMID:28798233
- PMID:29043777
- PMID:30520161
- PMID:31789405
- PMID:31959473
- PMID:32015101
- PMID:32079723
- PMID:33757572
- PMID:34502039
- PMID:34580178
- PMID:34973392
- PMID:35085891
- PMID:36151333
- PMID:37479754
- PMID:38733345
- PMID:39686835
- PMID:39785511
- PMID:39907729
- PMID:41158756
- PMID:41331524
- PMID:41443838
- PMID:41557467
- PMID:41939918
- PMID:41978312
