---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ASH2L
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9UBL3
self_evaluation_pairwise: win
faith_pct: 85.71428571428571
n_discoveries: 37
citation_count: 37
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ASH2L (human)

## Current model (mechanistic narrative)

ASH2L is a core scaffolding and regulatory subunit of the SET1/MLL (COMPASS-family) histone H3K4 methyltransferase complexes that couples chromatin marking to gene activation across embryogenesis, hematopoiesis, neurogenesis, and meiosis [PMID:31164666, PMID:31315048, PMID:39992154]. Structurally, its N-terminal forkhead-like winged-helix (HWH) domain binds DNA directly and is required for recruitment to target loci such as the HOX and β-globin regions, H3K4 trimethylation, and chromatin domain demarcation [PMID:21660059, PMID:21642971]. Within the WRAD core, ASH2L is essential for H2B-ubiquitylation–dependent trans-stimulation of all three H3K4 methylation states through its WH motif residue K99, and it contributes a non-active-site surface that, with RbBP5, forms a second active site on nucleosomes required for MLL1 dimethylation activity [PMID:23453805, PMID:24680668]. Its SDI domain binds and stabilizes DPY30, which in turn stabilizes ASH2L and reciprocally boosts MLL complex compaction and methyltransferase activity on nucleosomes; disrupting this interface dysregulates genome-wide H3K4me2/me3 placement [PMID:30270175, PMID:36065180, PMID:35563756]. ASH2L does not act constitutively but is targeted to specific loci by sequence-specific transcription factors and signaling inputs—including Mef2d (downstream of p38 MAPK), Ap2δ, NF-Y, GATA3, MYC, OCT4/SOX2/NANOG, and Tfap2a—to deposit activating H3K4me3 at lineage- and stimulus-specific genes [PMID:18026121, PMID:18495928, PMID:21445285, PMID:24782528, PMID:25258321, PMID:31555818, PMID:36162552]. ASH2L is itself post-translationally modified, being arginine-methylated at R296 by PRMT1/PRMT5 and lactylated at K312 by AARS1/HDAC1, the latter directing MLL recruitment to VEGFA for tumor angiogenesis [PMID:21285357, PMID:40726441]. Beyond canonical methyltransferase scaffolding, ASH2L supports stable transcription pre-initiation complex assembly at p53 pro-apoptotic targets [PMID:25023704] and acts non-canonically in vascular smooth muscle by forming a KLF5–FBXW7 complex that accelerates KLF5 ubiquitin-proteasomal degradation independently of H3K4me3 [PMID:39996311].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0003677 DNA binding, GO:0140096 catalytic activity, acting on a protein, GO:0140110 transcription regulator activity, GO:0060090 molecular adaptor activity, GO:0042393 histone binding
- **localization:** GO:0005634 nucleus, GO:0000228 nuclear chromosome
- **pathway (Reactome):** R-HSA-4839726 Chromatin organization, R-HSA-74160 Gene expression (Transcription), R-HSA-1266738 Developmental Biology, R-HSA-1640170 Cell Cycle
- **partners:** DPY30, WDR5, RBBP5, MLL1, MYC, OCT4, KLF5, GATA3
- **complexes:** WRAD (WDR5-RBBP5-ASH2L-DPY30) core, SET1/MLL (COMPASS) H3K4 methyltransferase complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2011 | High | Crystal structure of the N-terminal domain of ASH2L reveals an atypical PHD finger (without histone tail-binding activity) and a winged-helix (WH) motif that directly binds DNA. DNA-binding-deficient mutants reduced ASH2L localization to the HOX locus, and a single K131A mutation in the WH domain broke chromatin domain boundary, implicating ASH2L in chromosome demarcation. | PMID:21660059 | EMBO reports |
| 2011 | High | Crystal structure of ASH2L reveals a forkhead-like helix-wing-helix (HWH) domain that binds DNA. In vivo, the HWH domain is required for binding to the β-globin locus control region, H3K4 trimethylation, and maximal β-globin gene expression. | PMID:21642971 | Nature structural & molecular biology |
| 2013 | High | ASH2L, via its N-terminal winged-helix (WH) motif (specifically K99), is essential for H2B ubiquitylation (H2Bub)-dependent H3K4 methylation by the MLL complex. Crosstalk between H2Bub and H3K4 methylation can occur in trans (ubiquitin does not need to be on nucleosomes or histones), and promotes MLL activity for all three methylation states. MLL3 does not respond to H2Bub, indicating regulatory specificity among MLL family members. | PMID:23453805 | Molecular cell |
| 2014 | High | A non-active-site surface of the MLL1 SET domain (termed the Kabuki interaction surface, KIS) is required for interaction with the RbBP5/Ash2L heterodimer. Mutations at this surface (modeled on Kabuki syndrome MLL2 mutations) abolish H3K4 dimethylation by the MLL1 core complex and disrupt MLL1–WRAD or MLL1–RbBP5/Ash2L interaction, implicating Ash2L in forming a second active site within SET1 family core complexes. | PMID:24680668 | Journal of molecular biology |
| 2018 | High | Structural and genome-wide studies reveal that an extensive interaction network at the Dpy-30/Ash2L interface is critical for correct genome-wide placement of H3K4me2 and H3K4me3 but only modestly contributes to in vitro KMT2 methyltransferase activity. H3K4me2 peaks persisting after Dpy-30 loss occur in highly transcribed regions, indicating interplay between COMPASS kinetics and RNA polymerase cycling. | PMID:30270175 | Structure |
| 2022 | High | DPY30 functions as an ASH2L-specific stabilizer: it increases ASH2L stability and enhances ASH2L-mediated interactions, promoting compaction and stabilization of the MLL1 complex to increase its HKMT activity. DPY30-stabilized ASH2L acquires additional interfaces with H3 and nucleosomal DNA, boosting MLL1 complex methyltransferase activity on nucleosomes. | PMID:36065180 | iScience |
| 2011 | High | PRMT1 (and PRMT5) methylate Ash2L on Arg-296 both in vitro and in cells, representing the first post-translational modification identified on Ash2L and demonstrating cross-talk between chromatin-modifying enzyme complexes. | PMID:21285357 | The Journal of biological chemistry |
| 2007 | High | Ash2L-containing methyltransferase complexes are recruited to specific muscle-specific gene promoters during differentiation, directed by the transcriptional regulator Mef2d. p38 MAPK signaling phosphorylates Mef2d to modulate this interaction, resulting in H3K4me3 at target promoters and epigenetic marking for gene expression. | PMID:18026121 | Nature structural & molecular biology |
| 2010 | Medium | Ash2L physically interacts with Tbx1 in both yeast two-hybrid and mammalian co-immunoprecipitation assays, acts as a transcriptional co-activator in luciferase reporter assays, and overlapping expression patterns exist during development. Ash2l-null embryos die early in gestation, demonstrating Ash2l is essential for early embryogenesis. | PMID:20463296 | Experimental biology and medicine |
| 2008 | Medium | Ap2delta physically interacts exclusively with Ash2l (identified by yeast two-hybrid), and this interaction mediates Ap2delta transactivation. Ap2delta associates with endogenous ASH2L and MLL2 (ALR) in a complex that methylates H3K4. Ap2delta recruits Ash2l and ALR to the Hoxc8 locus, leading to H3K4me3 and gene activation. | PMID:18495928 | PNAS |
| 2011 | Medium | NF-Y acts upstream of H3K4me3 deposition by specifically recruiting Ash2L to CCAAT-containing promoters. Knockdown of NF-Y subunits prevents promoter association of Ash2L (but not MLL1 or WDR5), causing a dramatic drop in H3K4me3. Endogenous NF-Y and Ash2L interact in vivo. Additionally, Ash2L knockdown globally reduces H3K4me3 with concomitant increase in H3K79me2. | PMID:21445285 | PloS one |
| 2014 | Medium | ASH2L and MYC interact directly in vitro and co-localize in cells and on chromatin. MYC associates with H3K4 methyltransferase activity dependent on ASH2L. MYC stimulates demethylation and acetylation of H3K27 through association with KMT2 complexes. WDR5, another KMT2 subunit, also binds directly to MYC. | PMID:24782528 | Nucleic acids research |
| 2010 | Medium | Ash2L is recruited to the inactive X chromosome (Xi) by Xist RNA concomitantly with Saf-A and macroH2A, characterizing a developmental transition to Xi maintenance. A mutant Xist that does not cause gene repression still triggers Ash2L recruitment and chromosome-wide H4 hypoacetylation, indicating that Ash2L recruitment is mechanistically separable from gene silencing. | PMID:20150277 | Development |
| 2014 | Medium | ASH2L is recruited to the enhancer of the ERα (ESR1) gene through GATA3, and acts as a co-activator of GATA3 to promote ERα transcription in breast cancer cells. Depletion of ASH2L suppresses ERα expression; forced expression of ASH2L induces it. | PMID:25258321 | The Journal of biological chemistry |
| 2014 | Medium | Ash2L is required for P53-dependent apoptosis: upon P53 stabilization, pro-apoptotic target promoters are enriched with H3K4me3 and Wdr5, RbBP5, and Ash2L. Ash2L silencing abrogates P53-induced target gene expression and reduces RNA Pol II Ser5-CTD phosphorylation, TFIIB, and TFIIF (RAP74) occupancy, indicating Ash2L aids formation of a stable transcription pre-initiation complex. | PMID:25023704 | Oncogene |
| 2019 | Medium | Ash2l directly binds to super-enhancers of stemness genes (Jarid2, Nanog, Sox2, Oct4) and recruits Oct4/Sox2/Nanog (OSN) to form an Ash2l/OSN complex that drives enhancer activation and pluripotency. The W118A mutation disrupting the Ash2l-Oct4 interaction fails to rescue enhancer activation, validating the direct interaction is required. CRISPRi blocking of Ash2l-binding motifs at super-enhancers prevents OSN recruitment. | PMID:31555818 | Nucleic acids research |
| 2019 | Medium | Loss of Ash2l in the murine hematopoietic system causes global reduction of H3K4 methylation, deregulated gene expression (including downregulation of mitosis-associated genes), accumulation of LSK cells in G2-phase, and failure of hematopoietic stem/progenitor cell proliferation and differentiation. | PMID:31164666 | Scientific reports |
| 2019 | Medium | ASH2L loss in neural progenitor cells impairs H3K4me3, reduces Wnt-β-catenin signaling transcriptional machinery, inhibits S-phase entry of NPCs, and causes neocortex malformation with fewer neurons. Overexpressing β-catenin after ASH2L elimination rescues the proliferation deficiency, placing ASH2L upstream of Wnt signaling in neurogenesis. | PMID:31315048 | Cell reports |
| 2022 | Medium | Loss of Ash2l in mouse embryo fibroblasts (MEFs) causes global reduction of H3K4me1 and H3K4me3, increased histone H3 loading and reduced chromatin accessibility at CpG island promoters, downregulation of FoxM1-responsive genes, and induction of senescence. Exogenous FOXM1 is sufficient to delay senescence. | PMID:35819198 | Nucleic acids research |
| 2022 | Medium | Loss of Ash2l reduces chromatin accessibility at promoters, increases loading of histone H3, alters activating and repressive histone marks, and alters CTCF binding (lost at promoter-associated sites, gained at intergenic sites), correlating with gene repression. | PMID:36513698 | Scientific reports |
| 2022 | Medium | The ASH2L SDI (Sdc1 DPY30 interaction) domain is required for recognition and binding of DPY30. Loss of Ash2l causes DPY30 degradation via the ubiquitin-proteasomal pathway. Three specific amino acids in the SDI domain are essential for DPY30 binding. Overexpression of DPY30 in Ash2l-depleted cells rescues Ccnd1 expression and abnormal cell cycle, indicating DPY30 can act in other complexes independently of ASH2L. | PMID:35563756 | Cells |
| 2009 | Medium | Ap2delta is required for recruitment of Ash2l-containing complexes to the Fgfr3 promoter, and this recruitment leads to H3K4me3 and Fgfr3 transcriptional activation. Ash2l and Ap2delta co-regulate 42 genes identified by genome-wide expression profiling. | PMID:20046871 | PloS one |
| 2019 | Medium | Cell-penetrating peptides derived from ASH2L's DPY30-binding domain specifically inhibit DPY30's interaction with ASH2L and reduce H3K4 methylation in cells, suppressing growth of MLL-rearranged leukemia and MYC-dependent hematologic cancer cells. | PMID:31251903 | Experimental cell research |
| 2018 | Medium | ASH2L-B, a major isoform highly expressed in embryonic stem cells, is directly activated by OCT4 transcription. ASH2L-B is required for somatic cell reprogramming and for H3K4 methylation levels during reprogramming. | PMID:30269953 | Stem cell reports |
| 2020 | Medium | ASH2L associates with ERα and is recruited to cis-regulatory elements of the PAX2 gene, where it modulates H3K4me3 and H3K27me3 levels to enhance ERα-mediated transactivation. Knockdown of ASH2L reduces PAX2 expression and suppresses endometrial cancer cell proliferation and migration. | PMID:32279431 | Cancer science |
| 2023 | Medium | ASH2L is essential for meiotic prophase progression but dispensable for mitosis in differentiated spermatogonia. Ash2l deficiency causes global loss of H3K4me3 at promoters, downregulation of genes in H3K9 di-methylation, DNA methylation and piRNA pathways important for transposon repression, leading to meiotic arrest with failures in chromosomal synapsis and ectopic LINE1-ORF1P expression. | PMID:39992154 | Development |
| 2022 | Medium | Dpy-30 and Ash2L associate (by co-immunoprecipitation) with neural plate border transcription factors Msx1 and Tfap2a in Xenopus. ChIP demonstrates Ash2L and H3K4me3 accumulate at the sox10 promoter in a Tfap2a-dependent manner, establishing that Ash2l interacts with specific transcription factors to recruit COMPASS to neural crest gene regulatory regions. | PMID:36162552 | Developmental biology |
| 2023 | Medium | ASH2L interacts with SET1/MLL family members (SETD1A, SETD1B, MLL1, MLL2) in glioblastoma cells as determined by mass spectrometry. ASH2L depletion leads to cell cycle arrest, apoptosis, and downregulation of cell cycle regulatory genes (TRA2B, BARD1, KIF20B, ARID4A, SMARCC1) as determined by RNA-seq and CUT&RUN. | PMID:37974198 | Cell communication and signaling |
| 2023 | Medium | ASH2L-mediated H3K4me3 at the HIPK2 and ADAM17 promoters triggers their transcription, leading to aberrant activation of Notch1 signaling, contributing to fibrosis and inflammation in diabetic nephropathy. Loss of ASH2L in db/db mice reduces glomerular injury. | PMID:37879562 | Translational research |
| 2023 | Medium | ASH2L upregulation activates STEAP4 transcription (via H3K4me3) in endothelial cells, elevating copper uptake through CTR1, triggering oxidative stress and inflammatory responses that cause endothelial dysfunction. Endothelial-specific ASH2L knockdown in db/db mice restores endothelium-dependent relaxation. | PMID:37903897 | Acta pharmacologica Sinica |
| 2025 | Medium | In pulmonary arterial smooth muscle cells, ASH2L deficiency promotes SMC proliferation and vascular remodeling independently of canonical H3K4me3-based transcriptional activation. Instead, ASH2L forms a protein complex with KLF5 and FBXW7, accelerating ubiquitin-proteasomal degradation of KLF5. Loss of ASH2L promotes KLF5 recruitment to the NOTCH3 promoter and enhances NOTCH3 expression. | PMID:39996311 | Circulation research |
| 2025 | Medium | AARS1 and HDAC1 mediate lactylation of ASH2L at lysine 312 (K312-lac). ASH2L-K312-lac is enriched in VEGFA genomic regions, facilitates targeted recruitment of the MLL complex, and enhances VEGFA expression through synergistic activation of enhancers and promoters, promoting tumor angiogenesis in HCC. | PMID:40726441 | Advanced science |
| 2019 | Medium | ASH2L promotes ASH2L-mediated H3K4me3 and scavenger receptor (including PPARγ) transcription in endothelial cells, and enhances CD36/TLR4 interaction to activate NF-κB pro-inflammatory signaling. Endothelial-specific Ash2l knockdown reduces atherosclerotic lesion formation in ApoE-/- mice. | PMID:38280036 | Cellular and molecular life sciences |
| 2019 | Medium | Glucocorticoid receptor (uGR) and ASH2L interact in a common protein complex in myeloid leukemia cells, with uGR and ASH2L binding to BCL2L1 via chromatin looping to maintain BCL-XL over-expression. Upon dexamethasone treatment, GR and ASH2L recruitment is reduced, BCL-XL expression diminishes, and apoptosis is induced. | PMID:31870784 | Biochimica et biophysica acta. Gene regulatory mechanisms |
| 2014 | Low | Depletion of WAR subcomplex components (WDR5, ASH2L, RBBP5) leads to increased levels of unspliced FOS transcripts without necessarily affecting mature transcript levels or H3K4me3 at the promoter, revealing a role for ASH2L in coordinating transcription with efficient pre-mRNA processing. | PMID:24715476 | Cellular & molecular biology letters |
| 2012 | Low | RNAi knockdown of Ash2l in embryonic stem cells reduces H3K4 methylation levels and drives cells to a silenced chromatin state with elevated H3K9me3. Genome-wide ChIP-seq shows Ash2l is enriched at genes regulating open chromatin, including chromatin remodeler Chd7, c-Myc, and H3K9 demethylase Kdm4c. | PMID:23239880 | The Journal of biological chemistry |
| 2023 | Medium | ASH2L-mediated H3K4me3 at the Onecut2 (a bivalent locus) promoter maintains its expression in neural stem/progenitor cells. Loss of Ash2l reduces Onecut2 expression; constitutive Onecut2 expression rescues defective NSPC proliferation and differentiation. Onecut2 modulates TGF-β signaling, and TGF-β inhibitor treatment rectifies the Ash2l-deficient NSPC phenotype. | PMID:37433907 | Cell death and differentiation |

## Citations

- PMID:18026121
- PMID:18495928
- PMID:20046871
- PMID:20150277
- PMID:20463296
- PMID:21285357
- PMID:21445285
- PMID:21642971
- PMID:21660059
- PMID:23239880
- PMID:23453805
- PMID:24680668
- PMID:24715476
- PMID:24782528
- PMID:25023704
- PMID:25258321
- PMID:30269953
- PMID:30270175
- PMID:31164666
- PMID:31251903
- PMID:31315048
- PMID:31555818
- PMID:31870784
- PMID:32279431
- PMID:35563756
- PMID:35819198
- PMID:36065180
- PMID:36162552
- PMID:36513698
- PMID:37433907
- PMID:37879562
- PMID:37903897
- PMID:37974198
- PMID:38280036
- PMID:39992154
- PMID:39996311
- PMID:40726441
