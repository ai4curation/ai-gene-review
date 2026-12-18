---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/BCL3
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P20749
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 42
citation_count: 42
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for BCL3 (human)

## Current model (mechanistic narrative)

BCL3 is a nuclear ankyrin-repeat protein of the IκB family that governs NF-κB-dependent transcription by binding the p50 (NFKB1) and p52 (NFKB2) homodimers through its ankyrin-repeat domain, acting as either a transcriptional activator or repressor depending on context [PMID:1501714, PMID:10362352, PMID:11713278]. Unlike classical IκBs, BCL3 does not sequester NF-κB in the cytoplasm but redistributes p50 to the nucleus and modulates p52 homodimer DNA binding in a concentration-dependent fashion [PMID:8196632, PMID:9407099]. A central mechanism of its repressive function is protection of p50 homodimers from ubiquitination and proteasomal degradation, prolonging their occupancy of κB sites and dampening inflammatory gene expression—a function that requires defined p50 contact residues and underlies BCL3's anti-inflammatory role in macrophages, acinar cells, and T cells [PMID:24459141, PMID:26526716, PMID:15465827, PMID:28452361]. Beyond NF-κB, BCL3 serves as a coactivator for diverse transcription factors including AP-1 (via a C-terminal transactivation domain interacting with c-Jun, c-Fos, CBP/p300 and SRC-1), RXR, ERRα/PPARα-PGC-1α, and β-catenin/TCF, where it sustains Wnt target gene expression by maintaining β-catenin K49 acetylation against HDAC1 [PMID:10497212, PMID:9812988, PMID:19451226, PMID:30792270, PMID:32355204]. Its repressive activity is executed through recruitment of corepressors HDAC1/3/6 and the CtBP1/LSD1 complex [PMID:15469820, PMID:20547759]. BCL3 abundance and activity are tightly controlled by phosphorylation: GSK3 phosphorylation drives K48-ubiquitination and PSMB1-dependent proteasomal degradation, whereas Akt phosphorylation of Ser33 switches BCL3 to K63-ubiquitination promoting nuclear stabilization, and Erk2/IKK phosphorylation of Ser114/Ser446 converts it into a DNA-recruited coregulator [PMID:15469820, PMID:20558726, PMID:28689659]. Functionally, BCL3 promotes cell-cycle progression and oncogenesis (cyclin D1 induction, tumor cell survival via AKT, ErbB2-driven metastasis, glioblastoma EMT) and operates in non-transcriptional, cytoplasmic settings including platelet clot retraction, osteoclastogenesis, and CYLD-dependent regulation of RIP1 ubiquitination and YAP1 stability in hepatocyte apoptosis and regeneration [PMID:11713278, PMID:26033966, PMID:23149915, PMID:29973405, PMID:17110454, PMID:29933112, PMID:34853447, PMID:35351855].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity, GO:0098772 molecular function regulator activity, GO:0060090 molecular adaptor activity, GO:0003677 DNA binding
- **localization:** GO:0005634 nucleus, GO:0005829 cytosol, GO:0005654 nucleoplasm
- **pathway (Reactome):** R-HSA-168256 Immune System, R-HSA-162582 Signal Transduction, R-HSA-74160 Gene expression (Transcription), R-HSA-1640170 Cell Cycle, R-HSA-5357801 Programmed Cell Death, R-HSA-1643685 Disease
- **partners:** NFKB1, NFKB2, CYLD, TRAF6, CTBP1, PSMB1, CTNNB1, YAP1
- **complexes:** BCL3-NF-κB p50 homodimer complex, BCL3-NF-κB p52 homodimer complex, CtBP1/LSD1 corepressor complex, ERRα/PGC-1α coactivator complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1990 | Medium | BCL3 encodes a protein containing seven tandem copies of the SWI6/cdc10 (ankyrin repeat) motif, identifying it as structurally related to cell cycle and differentiation regulators; its expression markedly increases following mitogenic stimulation of normal blood cells. | PMID:2180580 | Cell |
| 1992 | High | BCL3 protein functions as an IκB-like inhibitor specific for NF-κB p50 (not p65 or c-Rel); its ankyrin repeat domain mediates complex formation with NF-κB dimers by contacting the conserved dimerization domain of NF-κB. | PMID:1501714 | Nature |
| 1994 | High | BCL3 is predominantly a nuclear protein; its N-terminus directs nuclear localization. Unlike IκBα, BCL3 does not retain p50 in the cytoplasm but instead alters subnuclear localization of p50 and can compete with IκBα to bring p50 into the nucleus. | PMID:8196632 | Molecular and cellular biology |
| 1997 | Medium | BCL3 phosphorylation modulates its interaction with NF-κB p52 homodimers in a concentration-dependent manner: at intermediate ratios all phosphoforms form a κB-binding complex with p52; at low BCL3/p52 ratios BCL3 enhances p52 binding and dissociates; at high ratios BCL3 forms an inhibitory higher-order complex. | PMID:9407099 | The Journal of biological chemistry |
| 1998 | Medium | BCL3 interacts with retinoid X receptor (RXR) via two distinct subregions and functions as a transcriptional coactivator of 9-cis-RA-induced RXR transactivation, in contrast to IκBβ which inhibits RXR. BCL3 also interacts with general transcription factors TFIIB, TBP, and TFIIA. | PMID:9812988 | The Journal of biological chemistry |
| 1998 | Medium | In thrombin-activated (anucleate) human platelets, BCL3 is synthesized de novo via a translational control pathway involving mTOR-dependent phosphorylation of 4E-BP1 (blocked by rapamycin and PI3K inhibitors); synthesized BCL3 binds to the SH3 domain of Fyn (p59fyn), a Src-related tyrosine kinase. | PMID:9576921 | Proceedings of the National Academy of Sciences of the United States of America |
| 1998 | Medium | GM-CSF and erythropoietin stimulation dramatically enhance nuclear translocation of BCL3 in erythroid progenitor cells; BCL3 binds to a κB enhancer in the c-myb promoter together with NF-κB2/p52 and activates c-myb reporter transcription in cooperation with p52 or p50. | PMID:9694711 | Blood |
| 1999 | Medium | BCL3 acts as a bridging factor between NF-κB p50/p52 and nuclear co-regulators Jab1, Pirin, Tip60, and Bard1, all identified via its ankyrin repeat domain. BCL3, p50, and Bard1, Tip60, or Pirin form quaternary complexes on NF-κB DNA-binding sites; the histone acetyltransferase Tip60 enhances BCL3-p50-activated transcription through an NF-κB site. | PMID:10362352 | Oncogene |
| 1999 | Medium | BCL3 stimulates AP-1 transactivation independently of NF-κB, either alone or with coactivators SRC-1 and CBP/p300. The C-terminal 158 residues of BCL3 contain an autonomous transactivation domain and interact directly with c-Jun, c-Fos, CBP/p300, and SRC-1; BCL3 co-precipitates with c-Jun in vivo and microinjection of BCL3 enhances DNA synthesis in fibroblasts. | PMID:10497212 | The Journal of biological chemistry |
| 2000 | Medium | IL-4 transcriptionally induces BCL3 expression via AP1 and AP1-like transcription factor binding sites in the BCL3 promoter (no TATA box); mutation of these sites abolishes IL-4-induced BCL3 promoter activity; Jun family protein overexpression transactivates the promoter and restores BCL3 expression without IL-4. | PMID:10779330 | Molecular and cellular biology |
| 2001 | Medium | BCL3 acts as a transcriptional coactivator with NF-κB p52 homodimers to directly activate the cyclin D1 promoter through an NF-κB binding site, accelerating G1 cell cycle progression and increasing Rb hyperphosphorylation in breast epithelial cells. | PMID:11713278 | Molecular and cellular biology |
| 2001 | Medium | BCL3 is an NF-κB-inducible gene: in HepG2 cells BCL3 is primarily cytoplasmic and is induced 6–12 h after TNF-α stimulation where it complexes with NF-κB1 homodimers; constitutively active RelA is sufficient to induce BCL3 expression via a κB2 site (−106 to −96) in the BCL3 promoter. BCL3 induction terminates nuclear NF-κB1 residence as part of an autoregulatory loop. | PMID:11387332 | The Journal of biological chemistry |
| 2003 | Medium | NF-κB regulates BCL3 transcription in T lymphocytes through an intronic enhancer (HS3, within intron 2) containing a κB site; mutation of this site abolishes enhancer activity; cotransfection with NF-κB p65 dramatically increases luciferase activity and IκBα expression reduces it. | PMID:14530344 | Journal of immunology |
| 2004 | High | BCL3 is a substrate for GSK3; GSK3-mediated phosphorylation (inhibited by Akt activation) targets BCL3 for proteasomal degradation and modulates its association with HDAC1, -3, and -6, thereby controlling expression of BCL3 target genes (e.g., SLPI, Cxcl1) and attenuating BCL3 oncogenicity. | PMID:15469820 | Molecular cell |
| 2004 | High | BCL3 and NF-κB p50 function as anti-inflammatory regulators in macrophages by attenuating TNFα transcription (via p50 homodimer binding to TNFα κB sites) and activating IL-10 expression; BCL3-mediated repression involves histone deacetylase recruitment (reversed by trichostatin A, enhanced by HDAC-1 overexpression); BCL3 expression is severely diminished in p50-deficient macrophages. | PMID:15465827 | The Journal of biological chemistry |
| 2004 | High | Knockout of Bcl3 (or p50) in mice prevents unloading-induced skeletal muscle fiber atrophy and abolishes NF-κB reporter activity in unloaded soleus/plantaris muscles, demonstrating that both genes are necessary for disuse atrophy and the associated slow-to-fast myosin isoform shift. | PMID:15546001 | The Journal of clinical investigation |
| 2005 | Medium | BCL3 is induced by DNA damage and is required for induction of Hdm2 gene expression, thereby suppressing persistent p53 activity; constitutive BCL3 expression suppresses DNA damage-induced p53 activation and inhibits p53-induced apoptosis through Hdm2 upregulation. | PMID:16384933 | Genes & development |
| 2006 | Medium | IL-6 induces BCL3 expression via STAT3 binding to an intronic enhancer (HS4) in the BCL3 gene; Stat3 siRNA abolishes IL-6-induced BCL3 expression; BCL3 represses its own transcription via NF-κB sites in the promoter and HS3. | PMID:16732314 | Oncogene |
| 2006 | High | mTOR-dependent synthesis of BCL3 in activated platelets is required for fibrin clot retraction: rapamycin blocks clot retraction; BCL3−/− mouse platelets have defective fibrin retraction mimicking rapamycin treatment; conversely, BCL3 overexpression in a surrogate cell line enhances clot retraction. | PMID:17110454 | Blood |
| 2007 | Medium | BCL3 interacts with the CREB coactivator TORC3 via its ankyrin repeat domain and represses HTLV-1 LTR-mediated transcription in a TORC3-dependent manner; BCL3-mediated repression is partially reversed by the HDAC inhibitor trichostatin A; BCL3 knockdown enhances CRE-mediated transcriptional activation. | PMID:17644518 | The Journal of biological chemistry |
| 2008 | Medium | EBV LMP1-CTAR1 induces BCL3 mRNA and nuclear translocation of BCL3 and p50 via constitutive STAT3 activation (not through IL-6); increased nuclear BCL3–p50 homodimer complexes positively regulate EGFR expression by binding NF-κB sites in the EGFR promoter (detected by ChIP). | PMID:18367518 | Journal of virology |
| 2009 | Medium | BCL3 interacts with PGC-1α and ERRα to coactivate ERRα-responsive target genes (e.g., PDK4) in cardiac myocytes; BCL3 synergizes with PGC-1α to coactivate ERRα and PPARα; a complex of ERRα, PGC-1α, and BCL3 is detected by ChIP on the PDK4 promoter ERRα-responsive element. | PMID:19451226 | Molecular and cellular biology |
| 2010 | Medium | BCL3 stabilizes CtBP1 by blocking proteasome-dependent degradation via a PXDLS/R motif-mediated interaction; Bcl3-dependent CtBP1 stabilization sustains repression of pro-apoptotic genes during apoptotic stimulation; the LSD1/CtBP complex is required for BCL3 transcriptional repression and oncogenic potential in keratinocytes. | PMID:20547759 | Molecular and cellular biology |
| 2010 | Medium | BCL3 degradation requires polyubiquitination at Lys13 and Lys26 (K48-linked) and binding to proteasome subunit PSMB1; PSMB1-depleted cells are defective in degrading polyubiquitinated BCL3; the E3 ligase FBW7 is dispensable for BCL3 degradation. | PMID:20558726 | The Journal of biological chemistry |
| 2010 | High | G-CSF stimulation rapidly induces BCL3 expression in myeloid progenitors in a STAT3-dependent manner; BCL3 protein accumulation attenuates granulopoiesis in an NF-κB p50-dependent manner; BCL3-deficient myeloid progenitors show enhanced proliferation and differentiation into granulocytes following G-CSF stimulation. | PMID:21157041 | The Journal of clinical investigation |
| 2011 | Medium | BCL3 directly binds to κB sites on atrophy-related genes (Trim63/MuRF1, Fbxo32/MAFbx, Ubc, Ctsl, Runx1, Tnfrsf12a, Cxcl10) in unloaded muscle, acting as a direct transcriptional regulator of these atrophy targets in complex with p50; p65 binding to the same sites decreased with unloading. | PMID:21249144 | PloS one |
| 2012 | High | BCL3 deletion in ErbB2-driven mammary tumors reduces metastasis (75% reduction in metastatic burden) and decreases tumor cell motility; BCL3 knockdown increases expression of migration inhibitors Nme1, Nme2, Nme3, Arhgdib, Timp1, and Timp2; independent knockdown of Nme1, Nme2, and Arhgdib partially rescues the motility phenotype, placing BCL3 upstream of these factors. | PMID:23149915 | Cancer research |
| 2014 | Medium | DC-SIGN recognition of fucose-expressing pathogens activates BCL3 via an IKKε–CYLD signaling axis: TLR-induced MK2 phosphorylates LSP1, recruiting IKKε and CYLD; IKKε suppresses CYLD deubiquitinase activity, leading to ubiquitinated BCL3 nuclear translocation. Nuclear BCL3 represses proinflammatory cytokine expression while enhancing IL-10 and TH2 chemokine expression. | PMID:24867235 | Nature communications |
| 2014 | Medium | BCL3-mediated inhibition of inflammatory gene expression requires direct interaction with NF-κB p50; amino acids 359-361 and 363 of p50 are critical for BCL3-p50 interaction; interaction-defective p50 is hyperubiquitinated with reduced half-life, and its expression in Nfkb1−/− cells recapitulates a Bcl3−/− hyperinflammatory phenotype. | PMID:24459141 | The Journal of biological chemistry |
| 2014 | Medium | BCL3 constrains differentiated Th1 cell plasticity, preventing their conversion to Th17-like cells in part through mechanisms involving RORγt expression; BCL3-deficient T cells fail to induce colitis or EAE, with a decrease in IFN-γ/GM-CSF-producing Th1 cells and an increase in Th17 cells. | PMID:25367572 | Immunity |
| 2015 | Medium | BCL3 promotes colorectal tumor cell survival via activation of the AKT signaling pathway (both PI3K- and mTOR-dependent), leading to phosphorylation of GSK-3β and FoxO1/3a; this survival function is dependent on interaction with NF-κB p50 or p52 homodimers. | PMID:26033966 | Gut |
| 2015 | High | BCL3 inhibits ubiquitination and proteasome-mediated degradation of p50 homodimers, thereby prolonging binding of NF-κB to DNA and suppressing NF-κB heterodimer-mediated inflammatory gene expression in acinar cells during acute pancreatitis; BCL3 expression in acinar (non-myeloid) cells, but not myeloid cells, is required for reduction of pancreatic inflammation (bone marrow chimera experiments). | PMID:26526716 | Gastroenterology |
| 2015 | Medium | BCL3 interacts with NF-κB p50 via contacts at ankyrin repeats 1, 6, and 7 and the N-terminal region of BCL3; a BCL3-derived mimetic peptide (based on ANK1) inhibits TLR-induced cytokine expression in vitro and prevents inflammation in a carrageenan-induced paw edema model in vivo. | PMID:25922067 | The Journal of biological chemistry |
| 2015 | Medium | BCL3 in T cells promotes Th1 pathogenicity and constrains conversion to Th17 fate; in Treg cells, BCL3 associates directly with NF-κB p50 to inhibit DNA binding of p50/p50 and p50/p65 dimers, and T-cell-specific BCL3 overexpression causes defective Treg development and spontaneous colitis. | PMID:28452361 | Nature communications |
| 2017 | High | Akt, Erk2, and IKK1/2 are kinases that phosphorylate BCL3. Akt phosphorylation of Ser33 induces switching from K48 to K63 ubiquitination, promoting nuclear localization and stabilization of BCL3. Erk2 and IKK1/2 phosphorylation of Ser114 and Ser446 converts BCL3 into a transcriptional coregulator by facilitating its recruitment to DNA. S114A/S446A mutant cells show proliferation and migration defects. | PMID:28689659 | Molecular cell |
| 2018 | Medium | BCL3 promotes glioblastoma epithelial-to-mesenchymal transition through promoter-specific NF-κB dimer exchange, with carbonic anhydrase II (CAII) identified as a downstream factor mediating BCL3-mediated resistance to temozolomide. | PMID:29973405 | Science translational medicine |
| 2018 | Medium | BCL3 interacts with TRAF6 through its ankyrin-repeat domain and inhibits osteoclastogenesis; TRAF6 interacts with CYLD to mediate BCL3 deubiquitination, facilitating cytoplasmic accumulation of BCL3 and repressing BCL3-p50 complex-mediated cyclin D1 transcription. | PMID:29933112 | Bone |
| 2019 | Medium | BCL3 acts as a co-activator of β-catenin/TCF-mediated transcriptional activity in colorectal cancer cells; BCL3 knockdown reduced β-catenin/TCF-dependent transcription and expression of intestinal stem cell genes LGR5 and ASCL2 (but not Myc or cyclin D1), and decreased spheroid/tumoursphere formation. | PMID:30792270 | Disease models & mechanisms |
| 2020 | Medium | BCL3 binds directly to β-catenin and maintains the acetylation of β-catenin at lysine 49 (Ac-K49-β-catenin) by limiting HDAC1-mediated deacetylation, thereby sustaining Wnt/β-catenin transcriptional activity and colorectal cancer stem cell self-renewal. | PMID:32355204 | Signal transduction and targeted therapy |
| 2021 | Medium | BCL3 promotes TNF-induced hepatocyte apoptosis by interacting with the deubiquitinase CYLD to synergistically switch RIP1 ubiquitination status and facilitate formation of the death-inducing Complex II, activating the caspase cascade; BCL3-deficient mice are protected against TNF/D-GalN-induced hepatotoxicity. | PMID:34853447 | Cell death and differentiation |
| 2022 | Medium | BCL3 forms a complex with YAP1 and deubiquitinates it, facilitating nuclear translocation of YAP1 and upregulation of Sox9, which promotes mature hepatocyte conversion to Sox9+HNF4α+ hepatocytes for liver regeneration after partial hepatectomy. | PMID:35351855 | Cell death & disease |
| 2005 | Medium | Akt1 phosphorylates Bcl10 (at Ser218 and Ser231) in response to TNFα; phosphorylated Bcl10 subsequently complexes with BCL3 to enter the nucleus; depletion of BCL3 blocks Bcl10 nuclear translocation. | PMID:16280327 | The Journal of biological chemistry |

## Citations

- PMID:10362352
- PMID:10497212
- PMID:10779330
- PMID:11387332
- PMID:11713278
- PMID:14530344
- PMID:1501714
- PMID:15465827
- PMID:15469820
- PMID:15546001
- PMID:16280327
- PMID:16384933
- PMID:16732314
- PMID:17110454
- PMID:17644518
- PMID:18367518
- PMID:19451226
- PMID:20547759
- PMID:20558726
- PMID:21157041
- PMID:21249144
- PMID:2180580
- PMID:23149915
- PMID:24459141
- PMID:24867235
- PMID:25367572
- PMID:25922067
- PMID:26033966
- PMID:26526716
- PMID:28452361
- PMID:28689659
- PMID:29933112
- PMID:29973405
- PMID:30792270
- PMID:32355204
- PMID:34853447
- PMID:35351855
- PMID:8196632
- PMID:9407099
- PMID:9576921
- PMID:9694711
- PMID:9812988
