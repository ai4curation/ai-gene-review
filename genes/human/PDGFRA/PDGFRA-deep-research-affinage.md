---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/PDGFRA
affinage_run_date: 2026-06-10T05:19:53
uniprot_accession: P16234
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 28
citation_count: 28
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for PDGFRA (human)

## Current model (mechanistic narrative)

PDGFRA is a type III receptor tyrosine kinase that transduces extracellular cues into proliferative, migratory, and differentiation programs during development and is a principal oncogenic driver when its kinase activity becomes deregulated [PMID:12522257, PMID:23970477, PMID:1846043]. In its resting state the kinase is auto-inhibited by insertion of the juxtamembrane domain into the active site, which stabilizes a 'DFG-out' inactive conformation maintained by Asp842 contacts with the activation loop; the activation-loop mutation D842V disrupts this stabilization, constitutively activates the kinase, and raises ATP affinity, explaining both ligand-independent signaling and imatinib resistance [PMID:27349873]. Constitutive activation arises through multiple routes: activation-loop and juxtamembrane point mutations (D842V, V561D) [PMID:15928335, PMID:27349873], extracellular-domain mutations such as Y288C that cause ER retention with ligand-independent dimerization [PMID:30389923], intragenic deletions and gene fusions (KDR-PDGFRA, FIP1L1-PDGFRA) [PMID:20889717, PMID:17440089], and ligand or paracrine inputs including PDGF-A and the endothelial proteoglycan Endocan, which binds and activates the receptor to drive Myc-dependent chromatin remodeling [PMID:11544480, PMID:39773984]. Activated PDGFRA engages a converging signaling network — PI3K/AKT/mTOR (with SHP-2/PTPN11 acting upstream of PI3K), RAS/MEK/ERK, and STAT/NF-κB cascades — that mediates proliferation, migration, and lineage output [PMID:17440089, PMID:21393858, PMID:22271894, PMID:11544480]. ERK activity in turn feeds back on receptor surface levels by directing PDGFRA between endosomal recycling and Golgi retention [PMID:24489888]. These mutations are the dominant oncogenic mechanism in KIT-wild-type GIST, inflammatory fibroid polyps, pediatric and H3.3 G34R/V high-grade glioma, and FIP1L1-PDGFRA eosinophilic leukemia, motivating conformation-selective inhibitors such as avapritinib that engage the active state to overcome D842V resistance [PMID:12522257, PMID:29093181, PMID:17440089, PMID:23970477, PMID:18686281, PMID:33259802]. Developmentally, Pdgfra is required for cardiac fibroblast and endocardial/myocardial assembly, neural crest palatogenesis, chondrocyte progenitor specification via Wnt9a suppression, and marks bipotential oligodendrocyte progenitors [PMID:24000064, PMID:26971580, PMID:32800757, PMID:1846043, PMID:28167492, PMID:21947029].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0140657 ATP-dependent activity, GO:0060089 molecular transducer activity, GO:0001618 virus receptor activity
- **localization:** GO:0005886 plasma membrane, GO:0005768 endosome, GO:0005794 Golgi apparatus, GO:0005783 endoplasmic reticulum
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1643685 Disease, R-HSA-1266738 Developmental Biology, R-HSA-5653656 Vesicle-mediated transport
- **partners:** PTPN11, EGFR, ESM1, FIP1L1, KDR, CTNNB1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2003 | High | PDGFRA harbors activating intragenic mutations in ~35% of KIT-wild-type GISTs, making KIT and PDGFRA mutations alternative and mutually exclusive oncogenic mechanisms in GISTs; both activate overlapping downstream signaling intermediates. | PMID:12522257 | Science |
| 2005 | High | PDGFRA exon 12 mutations (e.g., V561D, SPDHE566-571R) and exon 14 substitution (N659K) are imatinib-sensitive, whereas most exon 18 codon D842 substitutions (D842V, RD841-842KI, DI842-843IM) are imatinib-resistant in vitro; D842Y is an exception that retains imatinib sensitivity. | PMID:15928335 | Journal of Clinical Oncology |
| 2010 | High | PDGFRA gene rearrangements, including an intragenic deletion of exons 8 and 9 (PDGFRA-Δ8,9) and a KDR-PDGFRA gene fusion, occur in 40% of PDGFRA-amplified GBMs; both rearrangements produce constitutively elevated tyrosine kinase activity and transforming potential reversible by PDGFR blockade. | PMID:20889717 | Genes & Development |
| 2016 | High | Crystal structure of the PDGFRA kinase domain in the auto-inhibited form reveals that the juxtamembrane (JM) domain inserts into the active site stabilizing a 'DFG out' (inactive) conformation; Asp842 makes extensive contacts with activation-loop residues to maintain this conformation. The D842V mutation disrupts this stabilization, constitutively activates the kinase, and increases ATP affinity, together explaining imatinib resistance. | PMID:27349873 | Biochemical and Biophysical Research Communications |
| 2017 | High | BLU-285 (avapritinib), designed to interact preferentially with the active conformation of PDGFRA, potently inhibits the activation-loop mutant PDGFRA D842V with subnanomolar potency, overcoming the resistance seen with type II inhibitors (imatinib) that require the inactive 'DFG out' conformation. | PMID:29093181 | Science Translational Medicine |
| 2024 | High | Crystal structures of avapritinib in complex with wild-type and mutant PDGFRA (and KIT) reveal the inhibitor binding mode and identify a sub-pocket (Gα-pocket) critical for inhibitor engagement; this structural information was used to design derivatives that overcome drug resistance. | PMID:38167404 | Nature Communications |
| 2007 | High | The FIP1L1-PDGFRA fusion protein promotes myeloproliferation in human CD34+ hematopoietic progenitors by activating PI3K, ERK1/2, and STAT5 signaling; STAT5 activation is dependent on the FIP1L1 N-terminal domain (aa 30-233), and combined PI3K + ERK1/2 inhibition significantly reverses colony formation. | PMID:17440089 | Cancer Research |
| 2011 | High | SHP-2 (PTPN11) mediates PDGFRA-driven gliomagenesis: abrogation of the PDGFRA–SHP-2 binding interface or pharmacological SHP-2 inhibition disrupts PI3K interaction with PDGFRA, suppresses downstream AKT/mTOR activation, and impairs tumorigenicity of Ink4a/Arf-null cells; activated PI3K rescues this effect, placing SHP-2 upstream of PI3K/AKT/mTOR. | PMID:21393858 | Journal of Clinical Investigation |
| 2013 | High | Novel somatic PDGFRA missense mutations and in-frame deletions/insertions in pediatric high-grade gliomas result in ligand-independent receptor activation blocked by PDGFR small-molecule inhibitors; expression of these mutants in p53-null mouse astrocytes confers proliferative advantage and generates HGGs in vivo with complete penetrance. | PMID:23970477 | Cancer Research |
| 2012 | High | ETV6-PDGFRB and FIP1L1-PDGFRA fusion oncogenes activate STAT1, STAT3, STAT5, and NF-κB in human CD34+ hematopoietic progenitors; NF-κB activation is downstream of PI3K, and NF-κB inhibition blocks eosinophil differentiation and expression of eosinophil markers (IL-5 receptor, eosinophil peroxidase). | PMID:22271894 | Haematologica |
| 2018 | High | PDGFRA extracellular domain mutation Y288C results in primary high-mannose glycosylation consistent with ER retention, constitutive dimerization and phosphorylation in the absence of ligand, and constitutive activation of Akt, ERK1/2, and STAT3; this mutant is resistant to PDGFR inhibitors but sensitive to PI3K/mTOR and MEK inhibitors. | PMID:30389923 | Nature Communications |
| 2020 | Medium | Secondary resistance to avapritinib in PDGFRA-mutant GIST is caused by secondary mutations in PDGFRA exons 13, 14, and 15 (V658A, N659K, Y676C, G680R) that interfere with avapritinib binding; most resistant tumors remain dependent on PDGFRA oncogenic signaling. | PMID:32972961 | Cancer Discovery |
| 2001 | Medium | PDGF-A/PDGFRA signaling promotes medulloblastoma cell migration and drives RAS/MAPK pathway activation (dose-dependent phosphorylation of MEK1, MEK2, p42/p44 MAPK); neutralizing antibodies to PDGFRA block MEK/MAPK phosphorylation and inhibit migration. | PMID:11544480 | Nature Genetics |
| 2008 | Medium | Activating PDGFRA mutations (exons 12 and 18, including D842V) are found in 70% of inflammatory fibroid polyps, demonstrating that gain-of-function PDGFRA mutations drive neoplastic rather than reactive growth in IFPs. | PMID:18686281 | Journal of Pathology |
| 2013 | Medium | Conditional deletion of Pdgfra in murine epicardium (Tbx18-Cre) prevents differentiation of epicardium-derived cells into mature cardiac fibroblasts, while canonical Wnt, Hh, and Fgfr1/2 signaling are dispensable for epicardial development. | PMID:24000064 | Cardiovascular Research |
| 2016 | Medium | Pdgfra and Pdgfrb genetically interact during palatogenesis in zebrafish and mouse: double mutants show significantly more severe palatal defects than pdgfra single mutants; in zebrafish, this interaction affects neural crest condensation in maxillary arches without affecting proliferation or cell death. | PMID:26971580 | Developmental Dynamics |
| 2020 | Medium | In CKD, PDGFRA is translocated to early endosomes upon sonic hedgehog overexpression; within the endosome, PDGFRA activates TGFB1/SMAD signaling to promote GMC differentiation into myofibroblasts, ECM deposition, and vascular fibrosis; conditional Pdgfra KO in GLI1+ mesenchymal cells suppresses neointima formation and improves AVF patency. | PMID:33001865 | JCI Insight |
| 2020 | Medium | Pdgfra directs embryonic mesenchymal stem cell differentiation toward chondrocyte progenitors by inhibiting Wnt9a transcription and its downstream beta-catenin signaling; activating Wnt signaling rescues the ectopic cartilage phenotype caused by excessive Pdgfra activity. | PMID:32800757 | Developmental Biology |
| 2017 | Medium | EGFRvIII-driven GBM tumorigenesis requires PDGFRA co-stimulatory signaling; simultaneous pharmacological inhibition of both EGFRvIII and PDGFRA kinases is necessary for anti-tumor efficacy in EGFRvIII-expressing GBM patient-derived xenografts. | PMID:33707748 | Oncogene |
| 2017 | Medium | EGFR functionally transactivates PDGFRA and induces EGFR-PDGFRA receptor heterodimerization in GBM tumor sphere lines; EGF-induced transactivation and heterodimerization are abolished by EGFR inhibitors. | PMID:28831081 | Scientific Reports |
| 2014 | Medium | Cell-surface expression of PDGFRA in glioma cells is negatively regulated by ERK-dependent trafficking: MEK inhibition (U0126) reduces PDGFRA co-localization with endosomal recycling markers (clathrin, RAB11, EEA1) and increases co-localization with the Golgi marker Giantin, diverting PDGFRA from recycling to Golgi retention, reducing surface PDGFRA and glioma cell proliferation. | PMID:24489888 | PloS One |
| 2022 | Medium | FLNC deficiency induces nuclear translocation of beta-catenin (CTNNB1), which subsequently activates PDGFRA signaling; this was demonstrated by co-immunoprecipitation and proteomic identification of CTNNB1 as a FLNC downstream target, and pharmacological inhibition of PDGFRA with crenolanib improved contractile function in patient-specific iPSC-derived cardiomyocytes. | PMID:35196083 | Science Advances |
| 1991 | High | The mouse patch (Ph) mutation carries a deletion encompassing the Pdgfra gene: Ph homozygotes lack Pdgfra genomic sequences and Pdgfra mRNA, establishing that Pdgfra loss-of-function causes the Ph developmental phenotype. | PMID:1846043 | PNAS |
| 2017 | Medium | In alveolar rhabdomyosarcoma, Src family kinases potentiate PDGFRA signaling; acquired resistance to PDGFRA inhibition involves upregulation of Src-Raf-MAPK signaling downstream of PDGFRA; in Pdgfra-knockout tumors, Src inhibition had no effect on viability, establishing PDGFRA as the required nodal point for Src-Raf activity. | PMID:22960170 | Biochemical and Biophysical Research Communications |
| 2025 | Medium | Endocan (ESM1), an endothelial-secreted proteoglycan, directly binds and activates PDGFRA; subsequent PDGFRA signaling enhances chromatin accessibility at the Myc promoter and upregulates Myc expression, inducing stable phenotypic changes (proliferation, migration, angiogenesis) in GBM cells; ponatinib (PDGFRA inhibitor) increases survival in Esm1 wild-type but not Esm1-knockout mouse GBM model. | PMID:39773984 | Nature Communications |
| 2017 | Medium | pdgfra is required for proper medial migration of both endocardial and myocardial precursors during zebrafish cardiac assembly; pdgfra mutants (truncated protein fused with mRFP by gene trapping) display defective endocardial migration to the midline, leading to abnormal myocardial fusion. | PMID:28167492 | Biology Open |
| 2011 | Medium | CD140a (PDGFRα) identifies human oligodendrocyte progenitor cells (OPCs) in fetal forebrain as a bipotential mitotic population capable of oligodendrocyte or astrocyte fate specification; CD140a+ cells transplanted into hypomyelinated shiverer mice migrate robustly and myelinate more efficiently than A2B5+ cells. | PMID:21947029 | Nature Biotechnology |
| 2020 | Medium | 50% of H3.3 G34R/V gliomas bear co-occurring activating PDGFRA mutations that show strong selection pressure at recurrence; a chromatin loop connecting PDGFRA to GSX2 regulatory elements in interneuron progenitor cells promotes PDGFRA overexpression, and mutant PDGFRA is potently oncogenic while G34R/V can become dispensable for tumor maintenance. | PMID:33259802 | Cell |

## Citations

- PMID:11544480
- PMID:12522257
- PMID:15928335
- PMID:17440089
- PMID:1846043
- PMID:18686281
- PMID:20889717
- PMID:21393858
- PMID:21947029
- PMID:22271894
- PMID:22960170
- PMID:23970477
- PMID:24000064
- PMID:24489888
- PMID:26971580
- PMID:27349873
- PMID:28167492
- PMID:28831081
- PMID:29093181
- PMID:30389923
- PMID:32800757
- PMID:32972961
- PMID:33001865
- PMID:33259802
- PMID:33707748
- PMID:35196083
- PMID:38167404
- PMID:39773984
