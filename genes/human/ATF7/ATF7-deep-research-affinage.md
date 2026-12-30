---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATF7
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P17544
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

# Affinage mechanistic annotation for ATF7 (human)

## Current model (mechanistic narrative)

ATF7 (ATFa) is a stress-responsive bZIP transcription factor that binds CRE/AP-1 elements as homodimers or as heterodimers with Jun proteins (c-Jun, Jun-B, Jun-D), and operates predominantly as a chromatin-based epigenetic repressor whose activity is gated by stress-activated phosphorylation [PMID:8290251, PMID:26322480]. In its basal unphosphorylated state, ATF7 occupies target promoters and recruits H3K9 methyltransferases — G9a and ESET — to deposit repressive H3K9me2/me3 marks and silence genes including Htr5b, UCP1, p16Ink4a, and subtelomeric TERRA loci [PMID:19893493, PMID:26322480, PMID:30826729, PMID:31294895]. Upon stress or cytokine input (LPS, TNF-α, oxidative or dietary stress, high temperature), p38 MAPK phosphorylates conserved N-terminal threonines (Thr51/Thr53) in a sequential two-step mechanism, releasing ATF7 from chromatin, lowering repressive marks, and derepressing targets — a switch that underlies innate immunological memory in macrophages, stress-induced and intergenerational telomere shortening transmitted through sperm, cellular senescence, and adipocyte differentiation [PMID:18950637, PMID:26322480, PMID:29490055, PMID:30407559, PMID:32197065]. This repressor-to-activator switch is conserved in C. elegans, where the ortholog ATF-7 represses PMK-1 p38 MAPK-regulated innate immunity genes basally and is converted to an activator of pathogen-induced genes upon direct PMK-1 phosphorylation [PMID:20369020, PMID:30789901]. ATF7 activity is further tuned by SUMO modification — which delays nuclear entry and is mutually exclusive with Thr51/53 phosphorylation [PMID:17264123, PMID:18950637] — by interaction with TAF12/TFIID that potentiates activation [PMID:15735663], by CDK1/cyclin-B phosphorylation at Thr51/53 and Thr112 during mitosis that stabilizes ATF7 and supports G2/M progression and cyclin D1 expression [PMID:25545367, PMID:26101806], and by a cytoplasmic splice isoform (ATF7-4) that sequesters the activating kinase [PMID:21858082]. Beyond repression, ATF7 directly activates target promoters such as PINK1 to support mitophagy and intestinal epithelial repair [PMID:31958521, PMID:40586859].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity, GO:0003677 DNA binding, GO:0060090 molecular adaptor activity
- **localization:** GO:0005634 nucleus, GO:0000228 nuclear chromosome, GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-74160 Gene expression (Transcription), R-HSA-4839726 Chromatin organization, R-HSA-168256 Immune System, R-HSA-162582 Signal Transduction, R-HSA-1640170 Cell Cycle
- **partners:** JUN, TAF12, EHMT2, SETDB1, JDP2, IRF2BP2, PTP4A1, MAPK9
- **complexes:** TFIID, AP-1 (ATF7/Jun and ATF7/JDP2 dimers)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1994 | High | ATF7 (ATFa) proteins heterodimerize with c-Jun, Jun-B, and Jun-D (but not effectively with c-Fos for DNA binding), and ATFa/c-Jun heterodimers bind ATF, CRE, and AP1 sites; coexpression of c-Jun stimulates ATFa-dependent reporter activity. A C-terminal element negatively interferes with ATFa intrinsic activation. These interactions were confirmed by reciprocal co-immunoprecipitation and EMSA with in vitro synthesized proteins, and ATFa/c-Jun complexes were detected in HeLa cell extracts. | PMID:8290251 | Oncogene |
| 1994 | Medium | ATF-a0, a splice variant of ATF7 (ATFa) lacking the P/S/T-rich transactivation domain, has no transactivating function on the E-selectin NF-ELAM1/deltaA element and acts as a dominant inhibitor when heterodimerized with full-length ATFa, completely blocking its transactivating activity. Both ATFa forms bind the p50 subunit of NF-κB as shown by affinity chromatography. | PMID:8288576 | The Journal of biological chemistry |
| 1995 | Medium | ATFa interacts with c-Jun and c-Fos in vivo; complexes containing ATFa and either c-Jun or c-Fos were specifically retained on glutathione-agarose beads from crude extracts of transfected cells expressing GST-ATFa fusions. The leucine zipper domain of ATFa is essential for this interaction. | PMID:7702840 | BioTechniques |
| 1995 | Low | The retinoblastoma gene product (pRb) differentially modulates ATFa and ATF2: co-expression of pRb strongly inhibits ATFa transcriptional activity on the TGF-β2 promoter CRE element, while it has additive or greater stimulatory effects with ATF2, revealing a functional distinction between these two related factors. | PMID:7786026 | Archives of biochemistry and biophysics |
| 1996 | Medium | ATF7 (ATFa) is associated in vivo with JNK/SAP kinase activity (identified as 54/55 kDa JNK2) as revealed by co-immunoprecipitation from whole cell extracts. Two independent regions mediate kinase binding: the major site is within N-terminal residues 1–82 (containing the metal-chelating element); a weaker site is in the basic region preceding the leucine zipper. | PMID:8649858 | Oncogene |
| 1996 | Medium | The ATFa gene maps to chromosome 12 (band 12q13); ATFa isoforms are generated by alternative splice donor site usage; ATFa protein accumulates in the nucleus of transfected cells and the nuclear localization signal was mapped to the region adjacent to the leucine zipper domain. A minimal promoter of ~200 bp retains near-full transcriptional activity. | PMID:8939888 | The Journal of biological chemistry |
| 1999 | Medium | The N-terminal activation domain of ATF7 (ATFa) requires specific threonine residues (Thr51 and Thr53) in addition to the metal-binding domain for transcriptional activation. Although the N-terminal domain stably binds JNK2, ATFa is not itself a JNK2 substrate in vivo; instead, the N-terminal domain serves as a JNK2-docking site, allowing ATFa-associated partners such as JunD to be phosphorylated by the bound kinase. | PMID:10376527 | Oncogene |
| 2000 | Medium | A novel protein mAM (mouse ATFa-associated Modulator, 1306 residues) was identified by yeast two-hybrid screening using the N-terminal half of ATF7 as bait. mAM colocalizes and interacts with ATFa in mammalian cells, contains a bipartite NLS, possesses ATPase activity, and downregulates transcriptional activity in an ATPase-independent manner by interacting with components of the basal transcription machinery (TFIIE, TFIIH, and RNA Pol II itself). | PMID:10777215 | Oncogene |
| 2001 | Medium | ATF-7 physically interacts with the PRL-1 protein-tyrosine phosphatase; the interaction was initially identified by yeast two-hybrid and confirmed biochemically. The interaction maps to ATF-7's bZIP region and PRL-1's phosphatase domain. PRL-1 is able to dephosphorylate ATF-7 in vitro. ATF-7 homodimers bind CRE elements specifically. | PMID:11278933 | The Journal of biological chemistry |
| 2005 | High | ATF7 interacts directly with TAF12 (hsTAF12, a subunit of TFIID), and this interaction potentiates ATF7-induced transcriptional activation. Overexpression of hsTAF12 stimulates ATF7-dependent transcription; ChIP confirms ATF7-TAF12 co-occupancy at an ATF7-responsive promoter in vivo. TAF12-mediated activation is competitively inhibited by TAF4. Both TAF12 isoforms (TAF12-1 and -2) interact with the ATF7 activation region through their histone-fold domain, but only TAF12-1 mediates activation through its N-terminal region. | PMID:15735663 | Oncogene |
| 2007 | High | ATF7 is sumoylated in vitro (using RanBP2 as E3 SUMO ligase) and in vivo at a consensus IKEE motif within its N-terminal activation domain. Sumoylation delays ATF7 nuclear entry and inhibits its transcriptional activity by (i) impairing its association with TAF12 and (ii) blocking binding to specific sequences within target promoters. | PMID:17264123 | Nucleic acids research |
| 2008 | High | p38β2 MAPK phosphorylates ATF7 at Thr51 in a sequential two-step mechanism: an unknown kinase first phosphorylates Thr53, which then permits p38β2 to phosphorylate Thr51. EGF treatment triggers this cascade. Phosphorylation at Thr51/53 and sumoylation of ATF7 are mutually exclusive modifications; phosphorylation increases ATF7 transcriptional activity via enhanced TAF12 association, while excluding sumoylation. | PMID:18950637 | Journal of molecular biology |
| 2009 | High | ATF7 silences transcription of the serotonin receptor 5B gene (Htr5b) by directly binding its 5'-regulatory region and mediating histone H3-K9 trimethylation via interaction with the ESET histone methyltransferase. Upon social isolation stress, ATF7 is phosphorylated via p38 and released from the Htr5b promoter, upregulating Htr5b. Atf7-deficient mice exhibit abnormal behavior and increased Htr5b mRNA in the dorsal raphe nucleus. | PMID:19893493 | The EMBO journal |
| 2010 | High | C. elegans ATF-7, an ortholog of mammalian ATF2/ATF7, functions as a repressor of PMK-1 p38 MAPK-regulated innate immunity genes in the basal state and switches to an activator upon direct phosphorylation by PMK-1. Loss-of-function mutations in atf-7 restore basal expression of PMK-1-regulated genes in pmk-1 null mutants (genetic epistasis), but pathogen-induced gene induction by P. aeruginosa PA14 is abrogated in atf-7 loss-of-function animals. | PMID:20369020 | PLoS genetics |
| 2011 | Medium | A cytoplasmic alternatively spliced isoform of ATF7, named ATF7-4, inhibits both ATF7 and ATF2 transcriptional activity by blocking the first phosphorylation event on Thr53/Thr71 residues. ATF7-4 sequesters the Thr53-phosphorylating kinase in the cytoplasm. Upon stimulus-induced phosphorylation, ATF7-4 is poly-ubiquitinated and degraded, releasing the kinase and enabling ATF7/ATF2 activation. | PMID:21858082 | PloS one |
| 2013 | Medium | ATF7 physically interacts with TAF12 in osteoclast (OCL) precursors (confirmed by reciprocal co-immunoprecipitation). ATF7 contributes to 1,25-(OH)2D3-induced CYP24A1 (24-hydroxylase) gene expression; knockdown of ATF7 in MVNP-expressing OCL precursors decreases CYP24A1 induction by 1,25-(OH)2D3 and reduces TAF12 binding to the CYP24A1 promoter (by ChIP). | PMID:23426901 | Journal of bone and mineral research |
| 2014 | Medium | Cdk1-cyclin B1 phosphorylates ATF7 at Thr51/Thr53 from early prophase to anaphase during mitosis (in the absence of stress). Knockdown of ATF7 decreases cell proliferation rate and M-phase cell number. Expression of a mitotically non-phosphorylatable ATF7 mutant inhibits G2/M progression despite endogenous ATF7 presence. Mitotic phosphorylation of ATF7 promotes activation of Aurora kinases. | PMID:25545367 | PloS one |
| 2015 | High | ATF7 mediates innate immunological memory in macrophages by suppressing innate immunity genes through recruitment of the histone H3K9 dimethyltransferase G9a to chromatin. LPS treatment induces p38-mediated phosphorylation of ATF7, causing its release from chromatin and a decrease in repressive H3K9me2 marks; the partially open chromatin structure and increased basal expression of target genes are maintained long-term. | PMID:26322480 | Nature immunology |
| 2015 | Medium | ATF7 phosphorylation on residue Thr112 occurs exclusively during mitosis and is CDK1/cyclin B-dependent. ATF7 is excluded from condensed chromatin during mitosis. Thr112 phosphorylation protects ATF7 from proteasomal degradation (demonstrated using a transduced neutralizing intrabody), but does not affect displacement from condensed chromatin. ATF7 silencing by CRISPR/Cas9 decreases cyclin D1 protein levels, suggesting ATF7 re-localizes to chromatin after telophase to drive cyclin D1 expression. | PMID:26101806 | Cell cycle |
| 2018 | High | ATF7 and telomerase are localized on telomeres via interactions with the Ku complex. In response to TNF-α, ATF7 is phosphorylated by p38, leading to the release of ATF7 and telomerase from telomeres and resulting in telomere shortening. ATF7-deficient mice show telomere shortening consistent with this mechanism. | PMID:29490055 | Nucleic acids research |
| 2019 | High | TNF-α induces p38-dependent phosphorylation of ATF7 in mouse testicular germ cells, causing release of ATF7 from the TERRA gene promoter in the subtelomeric region, disrupting heterochromatin and inducing TERRA (telomere repeat-containing RNA). This TERRA is transgenerationally transmitted to zygotes via sperm and causes telomere shortening in offspring. | PMID:30407559 | Nucleic acids research |
| 2019 | High | In C. elegans, PMK-1-ATF-7 signaling regulates a majority of all genes induced by P. aeruginosa infection. ATF-7 occupies regulatory regions of pathogen-induced genes in a PMK-1-dependent manner (ChIP-Seq). A subset of ATF-7-regulated pathogen-induced target genes directly contribute to host defense. | PMID:30789901 | PLoS genetics |
| 2019 | Medium | ATF7 is required for adipocyte differentiation; it interacts with histone dimethyltransferase G9a in adipocytes to repress interferon-stimulated genes (which suppress adipogenesis). ATF7 binds transcriptional regulatory regions of the UCP1 gene and silences it by controlling H3K9 dimethylation. Ablation of ATF7 promotes beige fat biogenesis in inguinal white adipose tissue. | PMID:30826729 | iScience |
| 2019 | Medium | ATF7 binds the p16Ink4a gene promoter and recruits H3K9 di- and trimethyltransferases to silence p16Ink4a expression. With age or oxidative stress, p38-mediated phosphorylation of ATF7 increases and ATF7 is released from the promoter, leading to decreased H3K9me2 at the locus and accelerated p16Ink4a accumulation. Atf7-/- mice have shorter lifespans than wild-type mice. | PMID:31294895 | Genes to cells |
| 2020 | High | ATF7 binds the promoter regions of ~2,300 genes including cholesterol biosynthesis-related and tRNA genes in testicular germ cells (TGCs). A paternal low-protein diet (LPD) induces ROS, which activates p38 to phosphorylate ATF7 in TGCs; this leads to ATF7 release from chromatin, decreased H3K9me2 on target genes, and increased tRNA fragment expression in spermatozoa. These epigenetic changes are transmitted to offspring and alter liver gene expression and metabolism. Atf7+/- mutation phenocopies paternal LPD effects. | PMID:32197065 | Molecular cell |
| 2020 | Medium | ATF2 and ATF7 are required for intestinal epithelial repair but dispensable for homeostasis. Activating phosphorylation of ATF2 and ATF7 occurs mainly in intestinal crypts. Intestine-specific double-mutant mice show impaired regenerative response to DSS or irradiation, with increased apoptosis, severe ulceration, and failure to regenerate colonic crypts. Organoids from double-mutant epithelium show growth disadvantage and impaired wound healing. | PMID:31958521 | Cellular and molecular gastroenterology and hepatology |
| 2022 | Medium | ATF7 accumulates in the nucleus of porcine embryos and localizes to pericentromeric heterochromatin after the late 4-cell stage, co-localizing with HP1. ATF7 knockdown reduces blastocyst rate and cell number, and decreases HP1 and H3K9me2 levels. High temperature induces p38 phosphorylation of ATF7, reducing H3K9me2 and HP1 levels; inhibition of p38 activity alleviates these effects. | PMID:36254813 | Cell proliferation |
| 2023 | Medium | ATF7 inhibits NF-κB signaling and increases H3K9 dimethylation (H3K9me2) to suppress cellular senescence and SASP secretion. Loss of ATF7 induces cellular senescence while overexpression delays it. In C. elegans, ATF7 overexpression suppresses aging biomarkers and extends lifespan. | PMID:37163432 | Aging and disease |
| 2023 | Medium | HNEAP (a piRNA) interacts with DNMT1 and reduces m5C methylation of Atf7 mRNA, increasing ATF7 protein levels. Elevated ATF7 then downregulates transcription of Chmp2a (an inhibitor of necroptosis), reducing CHMP2A levels and promoting cardiomyocyte necroptosis. Loss of HNEAP inhibits necroptosis and improves cardiac function in I/R-injured mice. | PMID:37870216 | Advanced science |
| 2024 | Medium | ATF7 forms an AP-1 heterodimer with JDP2 in AML cells; IRF2BP2 is recruited by the ATF7/JDP2 dimer to chromatin and counteracts its gene-activating function on inflammatory pathway genes. Loss of IRF2BP2 leads to overactivation of inflammatory pathways and strongly reduced cell proliferation. | PMID:38801077 | Nucleic acids research |
| 2025 | Medium | ATF7 directly binds to and transcriptionally activates the PINK1 promoter (a master mitophagy regulator) as demonstrated by ChIP-seq and luciferase reporter assays. Loss of ATF7 or PINK1 in intestinal epithelial cells impairs mitophagy, disrupts mitochondrial membrane potential, increases ROS, and exacerbates DSS-induced colitis in vivo. | PMID:40586859 | FASEB journal |

## Citations

- PMID:10376527
- PMID:10777215
- PMID:11278933
- PMID:15735663
- PMID:17264123
- PMID:18950637
- PMID:19893493
- PMID:20369020
- PMID:21858082
- PMID:23426901
- PMID:25545367
- PMID:26101806
- PMID:26322480
- PMID:29490055
- PMID:30407559
- PMID:30789901
- PMID:30826729
- PMID:31294895
- PMID:31958521
- PMID:32197065
- PMID:36254813
- PMID:37163432
- PMID:37870216
- PMID:38801077
- PMID:40586859
- PMID:7702840
- PMID:7786026
- PMID:8288576
- PMID:8290251
- PMID:8649858
- PMID:8939888
