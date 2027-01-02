---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/PDGFRB
affinage_run_date: 2026-06-10T05:19:53
uniprot_accession: P09619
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

# Affinage mechanistic annotation for PDGFRB (human)

## Current model (mechanistic narrative)

PDGFRB encodes a receptor tyrosine kinase that, upon PDGF ligand binding, dimerizes and undergoes autophosphorylation to drive the proliferation, migration, and survival of mesenchymal and vascular mural cells [PMID:35946433]. PDGFRβ homodimers dimerize rapidly, generate high-amplitude phospho-ERK1/2 and phospho-AKT signaling, and are preferentially recycled to the membrane, in contrast to the faster-degraded PDGFRα homodimers [PMID:35946433]. Downstream of the activated receptor, PI3K/AKT signaling drives endothelial progenitor proliferation, migration, and angiogenesis [PMID:22355314], and AKT activation in tumor cells proceeds through a PDGFRβ/ACK1 axis in which the receptor phosphorylates ACK1 at Y635 to enable β-catenin nuclear translocation and cyclin D1 expression [PMID:25257795]. Receptor trafficking and signal compartmentalization depend on RhoB, which routes activated PDGFRβ to perinuclear late endosomes and supports nuclear localization of Src, Akt, and ERK [PMID:17951322]. The receptor's signaling output is tuned by direct physical partners: integrin α11 binds PDGFRβ ligand-dependently to promote JNK activation and CAF-driven tumor invasion [PMID:31287804], and cadherin-11 binds PDGFRβ to sensitize cells to PDGF-BB and sustain AKT-dependent proliferation and wound healing [PMID:31930567]. PDGFRB transcription is repressed by c-Myc through a post-binding, HDAC-dependent step [PMID:15226411], and is positively controlled by synectin via p300-dependent histone modification at its promoter [PMID:29263300]; the transcript is also targeted post-transcriptionally by miR-34a [PMID:24638095]. Physiologically, PDGFRβ is essential and ligand-specific for pericyte recruitment and vessel stability in vivo [PMID:18827023], and its conserved role in vascular mural cell development is demonstrated in zebrafish, where mutants lack brain pericytes and develop cranial hemorrhage [PMID:34310924]; PDGFRβ-positive cells also serve as the renal site of HIF-2α-dependent erythropoietin production [PMID:27220347]. Sustained PDGFRβ activity drives pathological fibrosis, as receptor activation alone in renal mesenchymal cells is sufficient to produce mesangioproliferative glomerulonephritis and interstitial fibrosis [PMID:31943786], and conversely promotes cardiomyocyte proliferation and heart regeneration through a PI3K/AKT/EZH2 axis [PMID:31340157]. Loss-of-function PDGFRB variants cause primary familial brain calcification (PFBC/IBGC) by abolishing kinase activity, reducing expression, or abrogating PDGF-BB binding [PMID:34494111, PMID:25292412], whereas ligand-independent gain-of-function variants drive infantile myofibromatosis [PMID:28334876, PMID:31017643] and fusiform cerebral aneurysms through constitutive ERK, SRC, AKT, and NF-κB signaling [PMID:31031011, PMID:37315111]. Oncogenic PDGFRB fusions (TEL/PDGFRβ, EBF1-PDGFRβ) constitutively activate the kinase to transform hematopoietic cells via JNK/SAPK and STAT5 signaling [PMID:10445851, PMID:28555080].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0140657 ATP-dependent activity, GO:0060089 molecular transducer activity, GO:0048018 receptor ligand activity, GO:0001618 virus receptor activity
- **localization:** GO:0005886 plasma membrane, GO:0005768 endosome
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1266738 Developmental Biology, R-HSA-1643685 Disease, R-HSA-74160 Gene expression (Transcription), R-HSA-8953854 Metabolism of RNA
- **partners:** PDGFRA, ACK1, ITGA11, CDH11, STAT3, RHOB, EBP50
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2022 | High | PDGFRβ homodimers dimerize more quickly and show increased autophosphorylation compared to PDGFRα homodimers in response to PDGF ligand. PDGFRα homodimers are trafficked and degraded more quickly after activation, whereas PDGFRβ homodimers are more likely to be recycled back to the cell membrane. PDGFRβ homodimer activation results in greater amplitude of phospho-ERK1/2 and phospho-AKT signaling, as well as increased proliferation and migration. Inhibition of clathrin-mediated endocytosis alters cellular trafficking and downstream signaling, particularly for PDGFRα homodimers. | PMID:35946433 | Journal of cell science |
| 2007 | High | RhoB GTPase is required for PDGFR-β trafficking to a perinuclear late endosomal compartment and for downstream nuclear localization of Src, Akt, and ERK in vascular smooth muscle cells. In RhoB knockout cells, PDGF-stimulated PDGFR-β trafficking to late endosomes is abrogated, phosphorylation of Akt and ERK1/2 is reduced, and cell proliferation in response to PDGF is lost. Restoring RhoB expression rescues these defects. | PMID:17951322 | Arteriosclerosis, thrombosis, and vascular biology |
| 2014 | High | PDGFR-β activation promotes glioma tumorigenesis via a PDGFR-β/ACK1/AKT signaling axis. PDGF treatment promotes formation of complexes containing PDGFR-β and ACK1; PDGFR-β phosphorylates ACK1 at Y635, which is required for sequential AKT activation. PDK1 interacts with ACK1 during PDGF stimulation (requiring T325 of ACK1), and this interaction is required for ACK1 binding to PDGFR-β. ACK1 Y635F or T325A mutants abolish PDGFR-β-induced AKT activation, β-catenin nuclear translocation, and cyclin D1 expression, blocking cell cycle progression and tumorigenesis. | PMID:25257795 | International journal of cancer |
| 2019 | High | Integrin α11 interacts physically with PDGFRβ in a ligand-dependent manner in cancer-associated fibroblasts and promotes JNK activation downstream of PDGFRβ, leading to tenascin C production and CAF-induced tumor cell invasion. Pharmacological inhibition of PDGFRβ or JNK impaired tumor cell invasion induced by integrin α11-positive CAFs. | PMID:31287804 | The Journal of clinical investigation |
| 2019 | Medium | Somatic activating PDGFRB variants (predominantly in the juxtamembrane domain or kinase activation loop) found in fusiform cerebral aneurysms confer non-ligand-dependent auto-phosphorylation with downstream activation of ERK, SRC, and AKT. These variant receptors are responsive to the kinase inhibitor sunitinib. | PMID:31031011 | American journal of human genetics |
| 2023 | High | Somatic PDGFRB mutations identified in intracranial aneurysms constitutively activate ERK and NF-κB signaling, enhance cell motility, and induce inflammation-related gene expression. Virus-mediated overexpression of mutant PDGFRB induced fusiform-like dilatation of the basilar artery in mice, blocked by systemic sunitinib administration. | PMID:37315111 | Science translational medicine |
| 2014 | High | PDGFRB mutations associated with idiopathic basal ganglia calcification (IBGC) impair receptor signaling. The L658P mutant has no kinase activity and fails to activate any downstream pathways. The R987W mutant activates Akt and MAP kinases but does not induce STAT3 phosphorylation and fails to phosphorylate phospholipase Cγ, and is more rapidly degraded upon PDGF binding. | PMID:25292412 | Journal of cellular and molecular medicine |
| 2022 | High | PDGFRB variants associated with primary familial brain calcification (PFBC) cause receptor loss of function through distinct mechanisms: some cause complete loss of tyrosine kinase activity; the p.Pro154Ser variant decreases receptor expression and abolishes PDGF-BB ligand binding; others show partial loss of function through reduced expression or reduced signaling. These findings establish that PFBC-associated PDGFRB variants result in loss-of-function rather than gain-of-function. | PMID:34494111 | Human molecular genetics |
| 2017 | High | The EBF1-PDGFRB fusion protein causes multimerization and autophosphorylation, activates STAT5 signaling, and confers IL-7-independent cell proliferation. The transmembrane (TM) domain of PDGFRB is critically required for nuclear export of EBF1 and loss of EBF1 transcription factor function; deletion of the TM domain partially rescues EBF1 function and restores IL-7 dependence without requiring kinase inhibition. EBF1-PDGFRB synergizes with loss of IKAROS function to drive fully penetrant B-ALL in vivo. | PMID:28555080 | Leukemia |
| 2017 | Medium | JUN and JUNB transcription factors directly regulate PDGFRB expression in NPM-ALK-driven lymphoma cells. Therapeutic inhibition of PDGFRB markedly prolonged survival of NPM-ALK transgenic mice. | PMID:23064464 | Nature medicine |
| 2012 | Medium | PDGFR-β/PI3K/Akt signaling pathway mediates PDGF-BB-induced proliferation, migration, and angiogenesis in endothelial progenitor cells. Pharmacological inhibition of PDGFR kinase (AG1295), PI3K (LY294002), or Akt (sc-221226) each blocked these PDGF-BB-induced phenotypes. | PMID:22355314 | PloS one |
| 2019 | High | PDGFR-β signaling promotes cardiomyocyte proliferation and heart regeneration through the PI3K/p-Akt pathway, which upregulates EZH2. Conditional knockout of Ezh2 blocks cardiomyocyte proliferation and H3K27me3 modification during neonatal heart regeneration with Ink4a/Arf upregulation, even in mice with myocyte-specific PDGFR-β activation. AAV9-mediated delivery of activated PDGFR-β enhances adult heart regeneration and systolic function. | PMID:31340157 | Cell reports |
| 2020 | High | PDGFR-β activation alone in renal mesenchymal cells is sufficient to drive progressive kidney fibrosis, causing mesangial cell pathological proliferation and phenotypic switch toward myofibroblasts, resulting in mesangioproliferative glomerulonephritis and interstitial fibrosis. PDGFR inhibition reversed fibrosis, more effectively in the tubulointerstitium than glomeruli. | PMID:31943786 | EMBO molecular medicine |
| 2004 | High | c-Myc binds to the proximal promoter of the PDGFRB gene in proliferating rat fibroblasts (demonstrated by chromatin immunoprecipitation). Promoter-binding and transcriptional repression of PDGFRB by c-Myc are separable activities: c-Myc mutants unable to repress PDGFRB still bind its promoter. Trichostatin A (TSA, HDAC inhibitor) blocks Myc repression of PDGFRB without disrupting promoter binding, indicating that repression requires a post-binding, HDAC-dependent step. | PMID:15226411 | Nucleic acids research |
| 2017 | High | Synectin regulates PDGFR-β and PDGFR-α through distinct mechanisms. For PDGFR-β, synectin knockdown reduces PDGFR-β transcription through histone modifications at the PDGFR-β promoter (dependent on p300 histone acetyltransferase, shown by chromatin IP). For PDGFR-α, synectin protects it from autophagic degradation; site-directed mutagenesis revealed that ubiquitination of specific PDGFR-α lysine residues is responsible for its autophagic degradation. Synectin knockdown decreases PDGF-dependent migration and proliferation of hepatic stellate cells. | PMID:29263300 | JCI insight |
| 2008 | Medium | PDGFRβ functions as a binding receptor for Chlamydia trachomatis at the cell surface. Inhibition of PDGFRβ by RNA interference or PDGFRβ-neutralizing antibodies significantly reduces bacterial binding. PDGFRβ is phosphorylated upon infection and recruited to the site of bacterial attachment. Bacterial internalization can occur independently through activation of Abl kinase, converging on phosphorylation of the Rac GEF Vav2 and actin nucleators WAVE2 and Cortactin. | PMID:18369471 | PLoS pathogens |
| 2004 | Medium | PDGF-BB and its receptor PDGFR-β are expressed in the developing mouse testis, with PDGFR-β specifically present on mesonephric p75NTR+ mesenchymal cells. PDGF-BB promotes migration and proliferation of these cells in vitro, and these responses involve MAPK and PI3K pathways (blocked by U0126 and LY294002, respectively). Addition of PDGF-BB to serum-free medium is sufficient to allow male urogenital ridge organ cultures to form testis cords. | PMID:14996938 | Journal of cell science |
| 2001 | Medium | Both PDGFRα and PDGFRβ promote fibroblast (NIH 3T3) cell migration, and their effects are additive. PDGFRβ activation alone (via dominant-negative α-PDGFR or antisense α-PDGFR constructs) is sufficient to induce NIH 3T3 cell migration, but with lower efficiency than co-activation of both receptors. This differs from smooth muscle cells where PDGFRα antagonizes PDGFRβ-induced migration. | PMID:11401517 | Biochemical and biophysical research communications |
| 2008 | Medium | PDGFR-β receptor (but not PDGFRα) is essential for vascular stability/pericyte recruitment in vivo. Anti-PDGFRβ neutralizing antibody significantly blocks PDGF-AB/FGF-2-induced vessel stability in a mouse cornea angiogenesis model, while PDGF-AA/FGF-2 (which does not bind PDGFRβ) cannot stabilize vessels. | PMID:18827023 | FASEB journal |
| 2021 | Medium | Pdgfrb signaling is conserved in zebrafish for vascular mural cell development. pdgfrb mutant zebrafish lack brain pericytes and show anatomically selective loss of vascular smooth muscle coverage (similar to mouse), but without early circulatory defects. At juvenile stages, pdgfrb mutants develop cranial hemorrhage and vessel dilation. pdgfrb mutants also display glomerular structural defects but normal hepatic stellate cell development, and defective mural cell investment on coronary vessels. | PMID:34310924 | Developmental biology |
| 2017 | Low | PDGFR-β/STAT3 signaling is a key pathway inhibited by the combination of melatonin and sorafenib in pancreatic cancer cells. Proximity ligation assay and immunoprecipitation confirmed PDGFR-β interaction with STAT3 in this context. | PMID:29953970 | Cellular physiology and biochemistry |
| 2016 | Medium | Pdgfra and pdgfrb genetically interact during palatogenesis in zebrafish and mouse. pdgfrb single mutants have no craniofacial defect, but pdgfra;pdgfrb double mutants show significantly more severe palatal defects than pdgfra single mutants, demonstrating genetic interaction. Time-lapse confocal imaging shows failure of proper neural crest condensation in double mutants. Both receptors are expressed by neural crest in pharyngeal arches. | PMID:26971580 | Developmental dynamics |
| 2014 | Medium | miR-34a directly targets the 3'-UTR of PDGFR-β mRNA (confirmed by dual-luciferase assay), inhibiting PDGFR-β protein expression at a post-transcriptional level, suppressing Ras/MAPK signaling, and downregulating cyclin D1, CDK4/CDK6, cyclin E, and CDK2, resulting in G0/G1 cell cycle arrest in renal mesangial cells. | PMID:24638095 | Cellular and molecular life sciences |
| 1999 | Medium | The TEL/PDGFR-β (T/P) fusion protein activates JNK/SAPK signaling through the PDGFR-β tyrosine kinase activity. A specific PDGFR-β kinase inhibitor abrogates JNK/SAPK activation. A dominant-negative MKK4 mutant prevents T/P-induced JNK/SAPK activation and decreases T/P-mediated apoptosis. PI3K inhibition potentiates T/P-mediated JNK/SAPK activation and cell death, indicating that PI3K promotes survival downstream of T/P. | PMID:10445851 | Oncogene |
| 2020 | Medium | Cadherin-11 (CDH11) binds directly to PDGFRβ and enhances cellular sensitivity to PDGF-BB by 10- to 100-fold, resulting in rapid and sustained AKT phosphorylation and promoting cell proliferation and tissue regeneration. Wound healing in Cdh11-/- mice is severely compromised, with decreased proliferation, AKT phosphorylation, and extracellular matrix synthesis. | PMID:31930567 | FASEB journal |
| 2017 | Low | GLI2 directly induces PDGFRB expression in gastric cancer cells by binding to the PDGFRB promoter region, confirmed by dual-luciferase assay. GLI2 or PDGFRB knockdown produces similar effects on reducing spheroid colony formation and CSC-related gene expression (CD44, Nanog, Oct4), placing PDGFRB downstream of GLI2 in a Hedgehog-driven CSC pathway. | PMID:28975979 | European review for medical and pharmacological sciences |
| 2003 | Medium | PDGFR-alpha and PDGFR-beta function as receptors for adeno-associated virus type 5 (AAV-5) transduction. Expression of PDGFR-alpha and PDGFR-beta correlated significantly with AAV-5 transduction permissiveness across 43 cell lines. The tropism of AAV-5 in vivo correlated with PDGFR-alpha expression pattern. | PMID:14502277 | Nature medicine |
| 2017 | Medium | PDGFRB gain-of-function mutations (in transmembrane, juxtamembrane, and kinase domains) activate receptor signaling in the absence of ligand and transform fibroblasts in sporadic infantile myofibromatosis. All but one mutant (D850V) were sensitive to imatinib; D850V was inhibited by dasatinib and ponatinib. | PMID:28334876 | Human molecular genetics |
| 2019 | Medium | All PDGFRB gain-of-function mutations found in pediatric myofibroma are associated with ligand-independent receptor activation, and all but one were sensitive to imatinib at clinically relevant concentrations. | PMID:31017643 | JAMA dermatology |
| 2016 | High | PDGFR-β-positive cells are the primary site of erythropoietin (EPO) production in the kidney. HIF-2α (not HIF-1α) is the essential transcription factor triggering EPO expression in PDGFR-β+ cells. Deletion of HIF-2α alone or combined with Vhl deletion in PDGFR-β+ cells abolishes EPO expression and reverses elevated hematocrit. | PMID:27220347 | Pflugers Archiv |
| 2003 | Low | NF2/Merlin overexpression in schwannoma cells accelerates internalization and degradation of PDGFR from the cell surface, inhibiting MAPK (Erk1/2) and PI3K (Akt) signaling downstream of PDGF. An interaction between PDGFR and EBP50/NHE-RF was found in primary human schwannoma tissue. | PMID:14612918 | International journal of oncology |

## Citations

- PMID:10445851
- PMID:11401517
- PMID:14502277
- PMID:14612918
- PMID:14996938
- PMID:15226411
- PMID:17951322
- PMID:18369471
- PMID:18827023
- PMID:22355314
- PMID:23064464
- PMID:24638095
- PMID:25257795
- PMID:25292412
- PMID:26971580
- PMID:27220347
- PMID:28334876
- PMID:28555080
- PMID:28975979
- PMID:29263300
- PMID:29953970
- PMID:31017643
- PMID:31031011
- PMID:31287804
- PMID:31340157
- PMID:31930567
- PMID:31943786
- PMID:34310924
- PMID:34494111
- PMID:35946433
- PMID:37315111
