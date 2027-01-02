---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ZBTB7A
affinage_run_date: 2026-06-11T09:02:06
uniprot_accession: O95365
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 47
citation_count: 48
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ZBTB7A (human)

## Current model (mechanistic narrative)

ZBTB7A (FBI-1/LRF/Pokemon) is a sequence-specific BTB-zinc finger transcription factor that controls cell proliferation, differentiation, metabolism, and lineage-specific gene programs, acting predominantly as a transcriptional repressor while also functioning as a genome-wide chromatin accessibility transducer [PMID:15662416, PMID:25184678, PMID:29813070]. It is built from an N-terminal POZ/BTB domain that mediates homodimerization and a C-terminal array of four Krüppel-type zinc fingers that confer specific binding to GC-rich elements with flexible orientation and spacing [PMID:9973611, PMID:12750370]. Through its POZ domain it recruits corepressor–HDAC machinery (Sin3A/HDAC1, NCoR, SMRT, BCoR) to silence target promoters, drive histone H3/H4 deacetylation, and—via MBD3-dependent recruitment of the Mi-2/NuRD complex linked to DNMTs and HP1—impose DNA-methylation-based silencing [PMID:18801742, PMID:18368381, PMID:19244234, PMID:23658227]. The same POZ surface also directly competes with or sequesters other DNA-binding factors, including Sp1 at GC boxes, p53 at responsive elements, and SOX9, redirecting promoter occupancy [PMID:12004059, PMID:19244234, PMID:23727861]. Through this repertoire ZBTB7A represses cell-cycle and tumor-suppressor genes including ARF, Rb, and p21/CDKN1A, positioning it as a controller of the ARF–p53–p21 axis whose overexpression transforms cells and whose loss bypasses senescence [PMID:15662416, PMID:18801742, PMID:19244234, PMID:23727861]. ZBTB7A is a master repressor of glycolysis, binding and silencing GLUT3, PFKP, PKM, HK2, and LDHA, such that loss-of-function elevates aerobic glycolysis and sensitizes tumors to glycolytic inhibition [PMID:25184678, PMID:26455326, PMID:37066523]. In erythroid cells it is induced by KLF1 and directly represses fetal γ-globin (HBG1/HBG2) by binding two C:G quadruplets in the -200 bp promoter through ZF1, ZF2, and ZF4, a recognition mode resolved crystallographically and disrupted by HPFH point mutations [PMID:29296711, PMID:29610478, PMID:34592153]. Beyond classical repression, ZBTB7A modulates partner transcription factors and signaling through direct protein–protein interactions with NF-κB p65, the androgen receptor, Smad4, ETS-1, and SREBP-1, and regulates BCL-X alternative splicing by interacting with SAM68 [PMID:15917220, PMID:18682402, PMID:20812024, PMID:24514149, PMID:25514493, PMID:31444154]. Recurrent zinc-finger mutations that abolish DNA binding occur in t(8;21) AML and cooperate with RUNX1-RUNX1T1 to permit clonal expansion of hematopoietic progenitors, while context-dependent roles render ZBTB7A oncogenic or tumor-suppressive across cancer types [PMID:26455326, PMID:27252013, PMID:32115572].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity, GO:0003677 DNA binding, GO:0140098 catalytic activity, acting on RNA, GO:0098772 molecular function regulator activity
- **localization:** GO:0005634 nucleus, GO:0005654 nucleoplasm
- **pathway (Reactome):** R-HSA-74160 Gene expression (Transcription), R-HSA-1640170 Cell Cycle, R-HSA-1430728 Metabolism, R-HSA-4839726 Chromatin organization, R-HSA-162582 Signal Transduction, R-HSA-1643685 Disease
- **partners:** SP1, RELA, AR, SMAD4, KHDRBS1, SOX9, MBD3, SREBF1
- **complexes:** Sin3A-HDAC corepressor complex, NCoR/SMRT corepressor complex, Mi-2/NuRD-HDAC complex (via MBD3), ZBTB7A POZ-domain homodimer

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1997 | High | FBI-1 (ZBTB7A) was purified as a cellular factor that specifically binds to the HIV-1 inducer of short transcripts (IST), a bipartite DNA element downstream of the HIV-1 transcriptional start site; binding of FBI-1 to IST correlates with the ability of IST mutants to direct abortive (short) transcript synthesis, suggesting FBI-1 promotes transcription elongation blocks. | PMID:9199312 | Molecular and cellular biology |
| 1999 | High | FBI-1 (ZBTB7A) contains an N-terminal POZ/BTB domain and four C-terminal Krüppel-type zinc fingers; the C-terminus is sufficient for specific DNA binding, and FBI-1 forms homomers through its POZ domain (and in vivo through its zinc finger domain); FBI-1 also physically associates with HIV-1 Tat protein. | PMID:9973611 | Nucleic acids research |
| 2002 | High | The POZ domain of FBI-1 (ZBTB7A) directly interacts with the zinc finger DNA-binding domain of Sp1, preventing Sp1 from binding GC boxes on the ADH5/FDH promoter, thereby repressing transcription; this mechanism was shared by the POZ domains of PLZF and BCL-6. | PMID:12004059 | The Journal of biological chemistry |
| 2002 | Medium | FBI-1 stimulates HIV-1 Tat-activated transcription; this effect requires the same FBI-1 domain that mediates physical Tat–FBI-1 association in vivo. FBI-1 partially co-localizes with Tat and P-TEFb (Cdk9/CyclinT1) at nuclear speckles, and its nuclear distribution depends on its DNA-binding domain, cellular DNA, and active transcription. | PMID:11907272 | Molecular biology of the cell |
| 2003 | Medium | FBI-1 (ZBTB7A) binds to inverted, direct, and everted sequence repeats with the consensus G(A/G)GGG(T/C)(C/T)(T/C)(C/T) with high flexibility in orientation and spacing, indicating highly flexible DNA recognition by a POZ-domain protein. | PMID:12750370 | The Journal of biological chemistry |
| 2003 | Medium | FBI-1 (ZBTB7A) is induced during early human and murine preadipocyte differentiation and promotes adipogenesis; stably overexpressing FBI-1 in 3T3-L1 cells accelerated differentiation markers and lipid accumulation while reducing DNA synthesis and cyclin A expression, placing FBI-1 as a dual regulator switching cells from proliferation to differentiation. | PMID:14701838 | The Journal of biological chemistry |
| 2005 | High | Pokemon/ZBTB7A directly represses ARF tumor suppressor gene transcription through direct promoter binding; mouse embryonic fibroblasts lacking Zbtb7 are completely refractory to oncogene-mediated transformation, and Pokemon overexpression causes oncogenic transformation in vitro and in transgenic mice. | PMID:15662416 | Nature |
| 2005 | Medium | FBI-1 (ZBTB7A) interacts with the Rel homology domain of NF-κB p65 via its POZ domain in vivo and in vitro, enhances NF-κB-mediated E-selectin gene transcription, promotes nuclear localization and stability of p65, and also interacts with IκBα and IκBβ. | PMID:15917220 | The Journal of biological chemistry |
| 2006 | High | The BTB/POZ domain of human LRF/ZBTB7A adopts the canonical BTB homodimer fold; the lateral groove and charged pocket on the homodimer surface differ substantially from BCL6 BTB, and the 17-residue BCL6 Binding Domain (BBD) of SMRT co-repressor does not bind to the LRF BTB domain. | PMID:17189472 | Protein science |
| 2008 | High | FBI-1 (ZBTB7A) represses Rb gene transcription by binding to four GC-rich FBI-1-response elements (FREs) in the Rb promoter and by competing with Sp1 at GC-box 2 and FRE3; repression involves recruitment of a co-repressor–HDAC complex through the POZ domain, leading to deacetylation of H3 and H4 histones at the Rb promoter. FBI-1 also inhibits C2C12 myoblast differentiation by repressing Rb. | PMID:18801742 | The Journal of biological chemistry |
| 2008 | Medium | FBI-1 (ZBTB7A) and SREBP-1 interact directly via their DNA-binding domains and synergistically activate FASN gene transcription; FBI-1 alters the binding pattern of Sp1 and SREBP-1 on GC-box and SRE/E-box elements to drive higher Sp1 binding to the proximal FASN promoter. | PMID:18682402 | The Journal of biological chemistry |
| 2008 | Medium | FBI-1 (ZBTB7A) acts as a dual regulator in adipogenesis: it represses cyclin A through an indirect mechanism (inhibiting Sp1 binding at the cyclin A promoter) and represses E2F-4 directly via a FBI-1 binding element; FBI-1 binds Sin3A and HDAC-1 to form a repressor complex through its POZ domain. | PMID:18368381 | Journal of molecular medicine |
| 2009 | High | FBI-1 (ZBTB7A) represses p21CIP1 transcription by direct binding to the proximal Sp1-3 GC-box and distal p53-responsive elements, competing with both Sp1 and p53; it also recruits co-repressors mSin3A, NCoR, and SMRT, leading to deacetylation of Ac-H3 and Ac-H4 histones at the p21 promoter. FBI-1 functions as a master controller of the ARF–Hdm2–p53–p21 pathway. | PMID:19244234 | The Journal of biological chemistry |
| 2009 | Medium | eEF1A/CCS-3 directly interacts with FBI-1 (ZBTB7A) through both the zinc finger and POZ domains of FBI-1; CCS-3 enhances FBI-1-mediated transcriptional repression of p21CIP1 by facilitating interaction with co-repressors SMRT and BCoR at the POZ domain. | PMID:19471103 | Cellular physiology and biochemistry |
| 2010 | Medium | FBI-1 (ZBTB7A) acts as a co-repressor of the androgen receptor (AR) in prostate cancer cells; FBI-1 physically interacts with AR in a ligand-dependent manner and forms a ternary complex with AR and SMRT, enhancing recruitment of NCoR and SMRT to endogenous PSA upstream sequences. FBI-1-mediated inhibition of AR transcriptional activity is partially dependent on HDAC activity. | PMID:20812024 | Cellular and molecular life sciences |
| 2011 | High | ZBTB7A/LRF (FBI-1/OCZF) is expressed in osteoclasts, is upregulated by RANKL in primary macrophages, and is required for RANKL-induced osteoclast formation in vitro; transgenic mice overexpressing OCZF under the cathepsin K promoter show decreased bone volume, increased osteoclast number, and promoted osteoclast survival. | PMID:21590684 | Arthritis and rheumatism |
| 2011 | Medium | Pokemon/ZBTB7A directly binds GT boxes in the survivin promoter and induces survivin expression in breast cancer cells; ChIP and site-directed mutagenesis confirmed direct promoter binding. | PMID:21392388 | Breast cancer research |
| 2011 | Medium | FBI-1 (ZBTB7A) directly activates MT1-MMP promoter transcription by binding the ~600 bp 5'-flanking sequence of MT1-MMP (confirmed by promoter reporter assay and ChIP), leading to enhanced cancer cell migration and invasion; MT1-MMP knockdown abolished FBI-1-mediated invasion. | PMID:21176152 | Molecular cancer |
| 2012 | Medium | Pokemon/ZBTB7A directly binds the Bim promoter and suppresses Bim transcription, rendering liver cells resistant to anoikis; Pokemon knockdown enhances sensitivity to anoikis and chemical apoptotic stress, while ectopic Pokemon expression confers anoikis resistance. | PMID:22754333 | International journal of molecular sciences |
| 2012 | Medium | Pokemon/ZBTB7A directly binds the p65 promoter element at -434 to -430 bp and the IκBα promoter element at -453 to -448 bp, activating transcription of both, revealing a homeostatic regulatory role in NF-κB signaling. | PMID:23054188 | Molecular and cellular biochemistry |
| 2013 | High | FBI-1 (ZBTB7A) directly interacts with MBD3 in the nucleus; through MBD3, FBI-1 recruits the Mi-2/NuRD-HDAC complex to the CDKN1A promoter for epigenetic repression; MBD3 modulates FBI-1 interactions with co-repressors (decreasing NCoR/SMRT interaction, increasing BCoR interaction); BCoR links to DNMTs and HP1, enabling DNA methylation-based silencing of p21WAF/CDKN1A. | PMID:23658227 | Nucleic acids research |
| 2013 | High | ZBTB7A physically interacts with SOX9 and functionally antagonizes SOX9 transcriptional activity on target genes MIA (tumor invasion) and H19 (lncRNA precursor for RB-targeting miRNA); prostate-specific Zbtb7a inactivation accelerates Pten loss-driven tumorigenesis through bypass of Pten loss-induced cellular senescence, Rb downregulation, and invasive cancer. | PMID:23727861 | Nature genetics |
| 2013 | Medium | Pokemon/ZBTB7A silencing in HCC inhibits the PI3K/Akt and c-Raf/MEK/ERK pathways and modulates cell cycle regulators, suppressing cell proliferation and migration in vitro and tumor growth in xenograft mice. | PMID:23300578 | PloS one |
| 2013 | Medium | Pokemon/ZBTB7A directly binds the miR-21 promoter at GC boxes (-684 to -679 bp and -652 to -647 bp) and upregulates miR-21 transcription, which in turn suppresses Sprouty1 (a miR-21 target); site-directed mutagenesis of GC boxes abolished Pokemon regulation of miR-21. | PMID:23355454 | Journal of cellular biochemistry |
| 2014 | High | ZBTB7A directly binds to the promoters of key glycolytic genes GLUT3, PFKP, and PKM and transcriptionally represses them; ZBTB7A-deficient tumors exhibit elevated glycolysis and heightened sensitivity to glycolysis inhibition. | PMID:25184678 | Genes & development |
| 2014 | High | FBI-1 (ZBTB7A) interacts with the splicing factor SAM68 and reduces SAM68 binding to BCL-X mRNA, shifting BCL-X alternative splicing toward the anti-apoptotic BCL-XL variant and counteracting SAM68-mediated apoptosis; this splicing role requires HDAC activity. | PMID:24514149 | EMBO reports |
| 2014 | Medium | Pokemon/ZBTB7A directly interacts with Smad4, and this interaction is enhanced by TGF-β1 treatment; Pokemon overexpression decreases TGF-β-induced transcriptional activities by recruiting HDAC1 to the Smad4 complex and reducing Smad4–p300/CBP interaction, without affecting Smad2/3 activation or Smad complex formation. | PMID:25514493 | Biochimica et biophysica acta |
| 2014 | Low | FBI-1 (ZBTB7A) physically interacts with ETS-1, promotes ETS-1 nuclear accumulation, and enhances ETS-1 recruitment to target gene promoters; this occurs partly by FBI-1 downregulating p53-mediated inhibition of ETS-1. | PMID:24857950 | PloS one |
| 2015 | Medium | ZBTB7A directly binds the MCAM promoter and transcriptionally represses MCAM expression; loss of ZBTB7A leads to upregulation of MCAM and enhanced melanoma cell invasion and metastasis. | PMID:25995384 | Molecular cancer research |
| 2015 | High | Zinc finger domain mutations in ZBTB7A (identified in human cancers) result in loss of DNA-binding function; cells harboring these mutations show marked upregulation of glycolytic target genes (GLUT3, PFKP, PKM), increased glycolysis, and enhanced proliferation. | PMID:26455326 | Oncogene |
| 2016 | High | Recurrent ZBTB7A mutations (missense and truncating) affecting the C-terminal zinc-finger domain occur in 23% of AML t(8;21) patients; these mutations disrupt the transcriptional repressor activity and anti-proliferative effect of ZBTB7A, and their specific association with t(8;21) AML indicates leukaemogenic cooperativity with RUNX1/RUNX1T1. | PMID:27252013 | Nature communications |
| 2017 | Medium | KLF1 directly drives ZBTB7A expression in erythroid cells by binding to the ZBTB7A proximal promoter (confirmed by ChIP); an erythroid-specific regulatory mechanism upregulates a novel ZBTB7A transcript in the erythroid compartment. | PMID:29296711 | Blood advances |
| 2017 | Medium | ZBTB7A directly binds the LINC00473 promoter and transcriptionally represses LINC00473 expression in osteosarcoma; LINC00473 interacts with transcription factor C/EBPβ, facilitating its binding to the IL24 promoter to decrease chemoresistance. | PMID:28942243 | Neoplasia |
| 2017 | High | Zbtb7a induction in alveolar macrophages (AMs) is a critical early event in DSA-induced chronic lung allograft rejection; selective disruption of Zbtb7a in AMs reduced bronchiolar occlusion and immune responses to lung-restricted self-antigens; antigen presentation by AMs is Zbtb7a-dependent, as Zbtb7a-deficient AMs failed to induce antibody and T cell responses. | PMID:28701473 | Science translational medicine |
| 2018 | High | ZBTB7A directly binds the γ-globin gene promoter at the -200 bp region (containing two copies of four consecutive C:G base pairs) and acts as a major direct repressor of fetal HBG1/HBG2 (γ-globin) gene expression; naturally occurring HPFH-associated point mutations at -200 bp disrupt ZBTB7A binding and elevate γ-globin expression. | PMID:29610478 | Nature genetics |
| 2018 | Medium | HP1γ (CBX3) directly represses ZBTB7A expression in lung adenocarcinoma cells; knockdown of ZBTB7A significantly restores the proliferation, colony formation, and migration defects caused by HP1γ depletion, placing ZBTB7A downstream of HP1γ in a lung adenocarcinoma-promoting pathway; ZBTB7A in turn downregulates AXL expression. | PMID:29764865 | Cancer research |
| 2018 | High | Zbtb7a binds to a significant fraction of genomic promoters and enhancers genome-wide; it is required for inducible changes in chromatin accessibility driven by NF-κB p65 and other transcription factors (TFs); Zbtb7a associates with promoters independently of client TF binding and specifies promoters amenable to TF-induced accessibility changes, acting as an accessibility transducer. | PMID:29813070 | PLoS biology |
| 2019 | High | ZBTB7A mediates AR-dependent transcriptional repression in prostate cancer cells; ZBTB7A is recruited to E2F-Rb binding sites by AR and negatively regulates E2F1 transcriptional activity on DNA replication genes; AR recruitment of Rb strengthens the E2F-Rb repression complex; ZBTB7A suppresses castration-resistant prostate cancer growth in vitro and in vivo. | PMID:31444154 | Cancer research |
| 2019 | Medium | Under hypoxia, NF-κB (RelA/p65) binds NF-κB-binding elements in the ZBTB7A promoter and represses ZBTB7A expression, thereby de-repressing SLC16A3 (MCT4); FBI-1/ZBTB7A directly represses SLC16A3 by binding both FREs and HREs in the SLC16A3 promoter during normoxia. | PMID:31271899 | Biochimica et biophysica acta. Gene regulatory mechanisms |
| 2019 | Medium | ZBTB7A transcriptionally regulates ERα (ESR1) expression in ERα-positive breast cancer by binding the ESR1 promoter (+146 to +461 bp downstream of TSS), and inhibition of ZBTB7A upregulates E3 ligase TRIM25, enhancing ERα ubiquitination and proteasomal degradation; ERα in turn potentiates ZBTB7A expression post-translationally, forming a positive feedback loop. | PMID:30265334, PMID:31715186 | Journal of molecular cell biology / Life sciences |
| 2019 | Medium | ZBTB7A directly binds the LncRNA GAS5 promoter and transcriptionally suppresses GAS5 expression in osteosarcoma cells, reducing ER stress-induced apoptosis; miR-663a (induced by ER stress) directly targets the 3'UTR of ZBTB7A to downregulate it. | PMID:30753838 | Cancer letters |
| 2020 | High | BMP4 signaling opens chromatin at Zbtb7a/b loci early during primed-to-naive pluripotency transition (PNT); ZBTB7A in turn occupies and facilitates opening of naive pluripotent chromatin loci (activating nearby genes) while also occupying loci that are silenced, consistent with dual roles in chromatin remodeling during PNT. | PMID:32393886 | Nature cell biology |
| 2020 | High | Wild-type ZBTB7A prevents RUNX1-RUNX1T1 (AML1-ETO)-mediated clonal expansion of human CD34+ hematopoietic stem and progenitor cells; ZBTB7A mutations enable this clonal expansion. ZBTB7A loss increases glycolysis and sensitizes t(8;21) leukemic blasts to 2-deoxy-D-glucose. ZBTB7A expression in t(8;21) cells causes cell cycle arrest recapitulated by glycolysis inhibition. | PMID:32115572 | Oncogene |
| 2021 | High | X-ray crystal structures of the ZBTB7A DNA-binding domain (four zinc fingers) in complex with the γ-globin promoter -200 bp element reveal that ZF1 and ZF2 recognize the 5' C:G quadruple and ZF4 contacts the 3' C:G quadruple; HPFH-associated mutations that impair ZBTB7A binding most severely disrupt base pairs recognized by ZF1 and ZF2. | PMID:34592153 | Cell reports |
| 2022 | Medium | CRISPR activation screen identified ZBTB7A as a factor that, when upregulated, promotes cell survival and allows HCoV-229E to establish a persistent homeostatic infection rather than causing cell death; control of oxidative stress is a primary driver of cellular survival during HCoV-229E infection downstream of ZBTB7A. | PMID:36243002 | Cell reports |
| 2023 | Medium | ZBTB7A directly binds the EPB41L5 gene promoter and represses its transcription in glioblastoma cells; ZBTB7A depletion induces GBM progression and metastasis, while ZBTB7A expression dramatically inhibits GBM tumor growth by suppressing EPB41L5-driven EMT. | PMID:36596853 | Experimental & molecular medicine |
| 2023 | Medium | ZBTB7A directly binds the promoter regions of HK2 and LDHA, transcriptionally inhibiting their expression; small nucleolar RNA-derived fragment U3-miR reduces ZBTB7A mRNA stability (via ZBTB7A 3'UTR binding), thereby releasing HK2/LDHA repression and enhancing aerobic glycolysis in IDH1-wild-type glioblastoma cells. | PMID:37066523 | CNS neuroscience & therapeutics |

## Citations

- PMID:11907272
- PMID:12004059
- PMID:12750370
- PMID:14701838
- PMID:15662416
- PMID:15917220
- PMID:17189472
- PMID:18368381
- PMID:18682402
- PMID:18801742
- PMID:19244234
- PMID:19471103
- PMID:20812024
- PMID:21176152
- PMID:21392388
- PMID:21590684
- PMID:22754333
- PMID:23054188
- PMID:23300578
- PMID:23355454
- PMID:23658227
- PMID:23727861
- PMID:24514149
- PMID:24857950
- PMID:25184678
- PMID:25514493
- PMID:25995384
- PMID:26455326
- PMID:27252013
- PMID:28701473
- PMID:28942243
- PMID:29296711
- PMID:29610478
- PMID:29764865
- PMID:29813070
- PMID:30265334
- PMID:30753838
- PMID:31271899
- PMID:31444154
- PMID:31715186
- PMID:32115572
- PMID:32393886
- PMID:34592153
- PMID:36243002
- PMID:36596853
- PMID:37066523
- PMID:9199312
- PMID:9973611
