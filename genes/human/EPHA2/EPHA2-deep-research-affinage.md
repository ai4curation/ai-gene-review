---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/EPHA2
affinage_run_date: 2026-06-09T23:54:43
uniprot_accession: P29317
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 41
citation_count: 41
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for EPHA2 (human)

## Current model (mechanistic narrative)

EphA2 is a receptor tyrosine kinase that operates as a bidirectional signaling hub controlling cell adhesion, migration, and proliferation, with opposing outputs determined by its activation mode [PMID:8139691, PMID:37972196]. In the canonical ligand-dependent pathway, binding of GPI-anchored ephrin-A1 (B61) induces receptor autophosphorylation [PMID:8139691, PMID:7890684] and engages downstream effectors: the p85 subunit of PI3K binds the cytoplasmic domain via its SH2 module [PMID:7982920], an SHC-GRB2 complex drives ERK nuclear translocation and Elk-1 activation [PMID:12400011], and rapid recruitment of SHP2 dephosphorylates FAK and paxillin to inactivate integrins and suppress spreading and migration [PMID:10655584]. Ligand engagement also drives Nck1-mediated recruitment of Git1 to suppress Arf6 and promote E-cadherin-based cell compaction [PMID:19193766], and inhibits ERK to restrain proliferation, accounting for its tumor-suppressive role in skin carcinogenesis [PMID:16849550]. A noncanonical, ligand-independent pathway is driven by Ser897 phosphorylation, catalyzed by PKA via the β2-adrenoceptor/cAMP axis [PMID:27385333], by RSK1/2 in response to chemotherapy [PMID:32115889], and downstream of AKT [PMID:35668076]; Ser897-phosphorylated EphA2 acts through the RhoG GEF Ephexin4, which assembles ELMO2 and the Rac GEF Dock4 to drive migration, invasion, and anoikis resistance [PMID:20679435, PMID:21621533], and forms EGFR-Ephexin1 complexes [PMID:35668076]. These opposing outputs are dictated by receptor oligomeric state: unliganded monomers favor pro-tumorigenic signaling [PMID:26363067], symmetric ectodomain interactions support tumor-suppressive clustering whereas asymmetric interactions drive oncogenic migration [PMID:37972196], the SAM domain restrains dimerization and kinase activation [PMID:27776928, PMID:28338017], PIP2 promotes transmembrane dimerization in the ligand-independent conformation [PMID:33277361], and negative charge in the kinase-SAM linker triggers a closed-to-extended conformational switch promoting oligomerization [PMID:34857764]. Receptor abundance is set by Cbl-mediated ubiquitination and degradation, which requires kinase activity [PMID:12147253] and is antagonized by ANXA1 [PMID:32737118], USP3 [PMID:38531846], and CLDN1 [PMID:37924938] to stabilize EphA2 and amplify oncogenic AKT signaling. EphA2 additionally functions as a pattern recognition receptor for fungal β-glucans, activating STAT3/MAPK and IL-17 immunity [PMID:29133884], phosphorylates NLRP3 at Tyr132 to block inflammasome activation [PMID:32352641], and serves as an entry/signaling receptor co-opted by Chlamydia trachomatis [PMID:25906164], Cryptococcus neoformans [PMID:29197141], and herpesviruses KSHV and EBV [PMID:33235207].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0140657 ATP-dependent activity, GO:0001618 virus receptor activity, GO:0140299 molecular sensor activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005886 plasma membrane, GO:0031410 cytoplasmic vesicle
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-168256 Immune System, R-HSA-1643685 Disease, R-HSA-392499 Metabolism of proteins
- **partners:** EFNA1, PIK3R1, CBL, NCK1, GIT1, NLRP3, EGFR, ANXA1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1994 | High | B61 (ephrin-A1) was identified as the ligand for the ECK (EphA2) receptor protein-tyrosine kinase; recombinant B61 induces autophosphorylation of ECK in intact cells, establishing a functional ligand-receptor pair. | PMID:8139691 | Nature |
| 1994 | High | Activation of the ECK (EphA2) receptor stimulates phosphatidylinositol 3-kinase (PI3K) activity; the p85 subunit of PI3K binds the cytoplasmic domain of ECK via its C-terminal SH2 domain, and this interaction is confirmed by co-immunoprecipitation in ligand-activated cells. | PMID:7982920 | The Journal of biological chemistry |
| 1994 | Medium | B61/ephrin-A1 can exist as a GPI-linked cell-surface protein capable of activating the ECK (EphA2) receptor, representing the first GPI-linked ligand for a receptor protein-tyrosine kinase. | PMID:7890684 | The Journal of biological chemistry |
| 1995 | Medium | SLAP (Src-like adapter protein), a novel protein with SH3 and SH2 adapter modules but no kinase domain, was identified as an interactor of activated ECK (EphA2) receptor via GST fusion protein binding. | PMID:7543898 | The Journal of biological chemistry |
| 2000 | High | Activation of endogenous EphA2 kinase by ephrin-A1 induces an inactive conformation of integrins and inhibits cell spreading, migration and integrin-mediated adhesion. EphA2 is constitutively associated with FAK in resting cells; within one minute of ephrin-A1 stimulation, SHP2 is recruited to EphA2, followed by dephosphorylation of FAK and paxillin, and dissociation of the FAK-EphA2 complex. | PMID:10655584 | Nature cell biology |
| 2001 | Medium | EphA2 is a transcriptional target of the p53 family (p53, p73, p63); a p53 response element in the EphA2 promoter is responsive to wild-type p53, p73, and p63 but not mutant p53. EphA2 induction correlates with p53 activation after DNA damage, and forced EphA2 expression increases apoptosis. | PMID:11641774 | Oncogene |
| 2002 | Medium | Ligand stimulation of EphA2 promotes ERK kinase nuclear translocation and phosphorylation, and activation of the Elk-1 transcription factor. EphA2 forms a molecular complex with SHC (via PTB and SH2 domains) and GRB2 (indirectly via SHC), and this complex is required for EphA2-mediated ERK activation. | PMID:12400011 | Oncogene |
| 2002 | Medium | EphA2 is negatively regulated by the ubiquitin ligase Cbl; kinase-active EphA2 recruits Cbl via Cbl's TKB domain and the RING finger domain of Cbl is required for its negative regulatory function. Kinase-inactive EphA2 cannot be regulated by Cbl. | PMID:12147253 | Biochemical and biophysical research communications |
| 2005 | High | EphA2 receptor kinase activity and phosphorylation are required for its tumor-promoting functions; kinase-dead or cytoplasmic-domain-deleted EphA2 mutants reduce tumor volume, increase apoptosis, reduce lung metastases, and abolish RhoA GTPase activation and cell migration in breast cancer models. | PMID:16103880 | Oncogene |
| 2009 | High | EphA2 engages Git1 via Nck1 to suppress Arf6 activity and regulate E-cadherin-based cell-cell adhesion. Ligand-activated EphA2 phosphorylated on Tyr594 binds the SH2 domain of Nck1, which via its SH3 domain recruits Git1 to suppress Arf6 activity, inducing cell compaction and polarization. | PMID:19193766 | Molecular biology of the cell |
| 2009 | Medium | Trastuzumab resistance in breast cancer cells is mediated by elevated EphA2; trastuzumab treatment promotes EphA2 phosphorylation by activating Src kinase, which amplifies PI3K/Akt and MAPK signaling in resistant cells. | PMID:20028874 | Cancer research |
| 2010 | High | Ephexin4 is a guanine nucleotide exchange factor for RhoG that interacts with EphA2 in breast cancer cells and acts downstream of EphA2 to promote ligand-independent cell migration and invasion via RhoG activation. RhoG recruits effector ELMO2 and Rac GEF Dock4 to form a complex with EphA2, and Dock4-mediated Rac activation is required for migration. | PMID:20679435 | The Journal of cell biology |
| 2011 | Medium | Ephexin4 mediates resistance to anoikis downstream of EphA2 through activation of RhoG and PI3K/Akt; Ephexin4 knockdown promotes anoikis with decreased RhoG activity and Akt phosphorylation in suspended cells. | PMID:21621533 | Experimental cell research |
| 2013 | Medium | EphA2 and Src cooperate in equatorial lens cell morphogenesis; EphA2 regulates Src/cortactin/F-actin complexes at cell vertices of hexagonal epithelial cells. Loss of EphA2 abolishes phosphorylated Src-Y424 and cortactin-Y466 at cell vertices, disrupts F-actin distribution, and leads to mislocalized E-cadherin junctions. | PMID:24026120 | Development |
| 2014 | Medium | Spatial organization of EphA2 at the cell-cell interface modulates trans-endocytosis of ephrinA1; EphA2-ephrinA1 trans-endocytosis is sensitive to lateral reorganization and is not efficiently internalized when spatial reorganization at contact sites is physically hindered. | PMID:24853748 | Biophysical journal |
| 2015 | Medium | EphA2 is a cell-surface receptor and intracellular signaling receptor for Chlamydia trachomatis; C. trachomatis activates EphA2, inducing PI3K/Akt signaling via the p85 subunit, promoting chlamydial replication. EphA2 lacking the intracellular cytoplasmic domain does not enhance PI3K activation or infection. | PMID:25906164 | PLoS pathogens |
| 2015 | Medium | Unliganded EphA2 forms dimers in the plasma membrane; a dimerization-deficient EphA2 mutant shows enhanced cell migration with increased Ser897 phosphorylation and decreased tyrosine phosphorylation, indicating that EphA2 pro-tumorigenic activity is mediated by the EphA2 monomer. | PMID:26363067 | The Journal of biological chemistry |
| 2016 | Medium | The EphA2 SAM domain inhibits receptor dimerization and decreases tyrosine phosphorylation; SAM domain deletion increases EphA2 oligomerization and constitutive kinase activation, as shown by FRET and phosphorylation assays. | PMID:27776928 | Biochimica et biophysica acta. Molecular cell research |
| 2016 | Medium | EphA2 SAM domain deletion induces constitutive kinase activation (elevated tyrosine autophosphorylation) and increases receptor oligomerization; ephrinA1 stimulation further increases oligomerization of SAM-deleted EphA2 to larger oligomers than wild-type. | PMID:28338017 | Scientific reports |
| 2016 | Medium | Protein kinase A (PKA), activated via the β2-adrenoceptor/cAMP axis, phosphorylates EphA2 at Ser897 (and nearby Ser/Thr residues), and this S897 phosphorylation can coexist with EphA2 tyrosine phosphorylation and block ephrin-A1-induced cell retraction mediated by EphA2 kinase activity. | PMID:27385333 | Molecular biology of the cell |
| 2016 | High | EphA2 is a functional signaling receptor for the growth factor progranulin; progranulin binds EphA2 with high affinity, causes prolonged receptor activation, stimulates MAPK and Akt downstream, and promotes capillary morphogenesis in an EphA2-dependent manner. | PMID:27903606 | The Journal of cell biology |
| 2016 | High | Crystal structures of 24 clinical kinase inhibitors bound to the EPHA2 kinase domain were determined; key, scaffold, potency, and selectivity residues in the ATP-binding site were defined, providing a structural classification system for EPHA2 inhibitor interactions. | PMID:27768280 | ACS chemical biology |
| 2017 | High | EphA2 functions as a pattern recognition receptor (PRR) for fungal β-glucans on Candida albicans in oral epithelial cells; β-glucan binding to EphA2 activates STAT3 and MAPK signaling in an inoculum-dependent manner, and EphA2-/- mice show impaired inflammatory response and reduced IL-17 signaling during oropharyngeal candidiasis. | PMID:29133884 | Nature microbiology |
| 2018 | Medium | C. neoformans promotes EphA2 activity via CD44-dependent phosphorylation of EphA2 at the blood-brain barrier, inducing receptor clustering and internalization that creates a permeable barrier facilitating fungal transmigration. | PMID:29197141 | Cellular microbiology |
| 2018 | Medium | Molecular dynamics simulations and biochemical studies reveal that PIP lipids interact with the EphA2 transmembrane, juxtamembrane, and kinase domains; positively charged patches on the kinase domain and juxtamembrane region induce nanoclusters of PIP molecules, and the kinase domain orientation relative to the membrane is modulated by the juxtamembrane region. | PMID:29887500 | Structure |
| 2019 | High | Crystal structures of the YSA peptide and derivatives in complex with EphA2 LBD show YSA targets the ephrin-binding pocket of EphA2 mimicking ephrin-A ligand contacts. C-terminal modifications convert YSA from antagonist to agonist by promoting bivalent EphA2 oligomerization and autophosphorylation, confirmed by quantitative FRET in live cells. | PMID:31015204 | The Journal of biological chemistry |
| 2019 | Medium | EphA2 regulates PTGS2 (COX-2) expression downstream through TGFβ signaling; EPHA2 deletion in pancreatic tumors reversed T cell exclusion and sensitized tumors to immunotherapy, and PTGS2 deletion recapitulated this phenotype. | PMID:31162144 | The Journal of clinical investigation |
| 2019 | High | Crystal structures of KSHV gHgL and EBV gHgL in complex with the EphA2 ligand-binding domain (LBD) show both viral glycoproteins bind the channel and peripheral regions of the LBD primarily using gL; binding was verified by cell-based fusion assays with mutations in key EphA2 residues. | PMID:33235207 | Nature communications |
| 2020 | Medium | ANXA1 competes with Cbl for binding to EphA2, inhibiting Cbl-mediated EphA2 ubiquitination and proteasomal degradation, thereby stabilizing EphA2 and increasing its oncogenic S897 phosphorylation in nasopharyngeal carcinoma. | PMID:32737118 | Cancer research |
| 2020 | Medium | RSK1/2 phosphorylates EphA2 at Ser897 in response to chemotherapy (cisplatin/carboplatin), driving an oncogenic ERK1/2-RSK1/2-EphA2-GPRC5A signaling switch; pharmacological RSK inhibition prevents EphA2-S897 phosphorylation and shifts signaling to canonical tumor-suppressive tyrosine phosphorylation with EphA2 downregulation. | PMID:32115889 | EMBO molecular medicine |
| 2020 | Medium | PIP2 promotes EphA2 transmembrane domain dimerization specifically in the small crossing-angle (ligand-independent) conformation, likely by alleviating electrostatic repulsion from juxtamembrane positively charged segments; this suggests PIP2 directly regulates EphA2 activation in the ligand-independent state. | PMID:33277361 | The Journal of biological chemistry |
| 2020 | Medium | EphA2 forms a protein complex with pendrin (SLC26A4), controlling pendrin localization. Ephrin-B2 binding to EphA2 triggers EphA2 autophosphorylation and co-internalization with pendrin. EphA2 mutants found in Pendred syndrome patients attenuate ephrin-B2-induced but not ephrin-A1-induced EphA2 internalization with pendrin. | PMID:32165640 | Nature communications |
| 2020 | High | EphA2 directly binds NLRP3 and phosphorylates it at Tyr132, interfering with ASC speck formation and blocking NLRP3-inflammasome activation in airway epithelial cells during reovirus infection. | PMID:32352641 | EMBO reports |
| 2021 | Medium | EphA2 phosphorylates YES1 kinase, which in turn phosphorylates ANXA2 at Tyr24, increasing ANXA2 nuclear distribution and driving gastric cancer invasion/migration; reexpression of ANXA2-Tyr24F mutant fails to rescue YES1-induced invasion, establishing the phosphorylation site's requirement. | PMID:33941853 | Oncogene |
| 2021 | High | Accumulation of multiple negative charges in the EphA2 kinase-SAM linker (mimicking phosphorylation) induces cooperative conformational changes from closed to extended in the intracellular region, perturbs the juxtamembrane and kinase domains, and promotes EphA2 oligomerization in cells. Multiple kinases catalyze linker phosphorylation. | PMID:34857764 | Nature communications |
| 2021 | Medium | EphA2 interacts with and phosphorylates YAP, leading to YAP stabilization, nuclear translocation, and activation in gastric cancer cells; EphA2-induced YAP activity drives chemotherapy resistance and tumor growth. | PMID:31376289 | International journal of cancer |
| 2023 | High | Ligand-free EphA2 assembles into multimers through two types of ectodomain interactions: (1) extended symmetric interactions required for ligand-induced clustering and tumor-suppressive signaling (inhibiting ERK/AKT, suppressing migration), and (2) asymmetric interactions between the amino terminus and membrane-proximal domain of neighboring receptors supporting oncogenic signaling and promoting migration and tumor invasiveness. | PMID:37972196 | Science |
| 2024 | Medium | USP3 deubiquitinase binds EPHA2 (via its F2 domain, with amino acid 203 critical) and reduces EphA2 protein degradation, leading to activation of the PI3K/AKT signaling pathway in osteosarcoma; EphA2 knockdown reverses the pro-tumor effects of USP3 overexpression. | PMID:38531846 | Cell death & disease |
| 2006 | Medium | Loss of EphA2 in mouse skin increases susceptibility to chemical carcinogenesis with enhanced tumor frequency, shortened latency, and faster growth; ephrin-A1 stimulation suppresses keratinocyte proliferation and inhibits ERK1/2 activities in wild-type but not EphA2-null keratinocytes, indicating ERK inhibition is one mechanism of EphA2 tumor suppression. | PMID:16849550 | Cancer research |
| 2022 | Medium | EGF stimulation induces binding of the RR domain of EGFR to the kinase domain of EphA2, and this interaction is promoted by Ephexin1 and by AKT-mediated Ser897 phosphorylation of EphA2; EGFR mutations L858R and T790M also promote EphA2 binding in an Ephexin1-dependent manner. | PMID:35668076 | Cell death & disease |
| 2023 | Medium | CLDN1 directly interacts with EphA2 via its PDZ-binding motif, increases EphA2 protein expression by inhibiting its degradation, and enhances downstream AKT signaling and CD44 expression to promote cancer stemness and chemoresistance in colorectal cancer. | PMID:37924938 | Cancer letters |

## Citations

- PMID:10655584
- PMID:11641774
- PMID:12147253
- PMID:12400011
- PMID:16103880
- PMID:16849550
- PMID:19193766
- PMID:20028874
- PMID:20679435
- PMID:21621533
- PMID:24026120
- PMID:24853748
- PMID:25906164
- PMID:26363067
- PMID:27385333
- PMID:27768280
- PMID:27776928
- PMID:27903606
- PMID:28338017
- PMID:29133884
- PMID:29197141
- PMID:29887500
- PMID:31015204
- PMID:31162144
- PMID:31376289
- PMID:32115889
- PMID:32165640
- PMID:32352641
- PMID:32737118
- PMID:33235207
- PMID:33277361
- PMID:33941853
- PMID:34857764
- PMID:35668076
- PMID:37924938
- PMID:37972196
- PMID:38531846
- PMID:7543898
- PMID:7890684
- PMID:7982920
- PMID:8139691
