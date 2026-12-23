---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ARVCF
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: O00192
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 17
citation_count: 17
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ARVCF (human)

## Current model (mechanistic narrative)

ARVCF is an armadillo-repeat protein of the p120-catenin subfamily that functions both as a junctional regulator of classical cadherins and as a nuclear modulator of pre-mRNA processing [PMID:9126485, PMID:10725230, PMID:24644279]. Through its armadillo repeat domain it binds the membrane-proximal cytoplasmic (juxtamembrane) tail of classical cadherins—E-, M-, N-, and VE-cadherin—competing with p120-catenin for this site, and at the plasma membrane it stabilizes cadherin-catenin complexes and cadherin nanoclusters required for adherens junction integrity [PMID:10725230, PMID:11058098, PMID:35874813, PMID:42006337]. Its C-terminal PDZ-binding motif (DSWV) recruits PDZ-domain proteins including Erbin, ZO-1, and ZO-2, and the ZO proteins govern the balance between its membrane and nuclear pools in response to cell-cell adhesion cues [PMID:11821434, PMID:15456900]. ARVCF acts upstream of Rho-family GTPase signaling, suppressing RhoA activity in part through the Kazrin–p190B RhoGAP axis, and this activity underlies its requirement in vertebrate gastrulation, convergent extension, and neural crest-dependent craniofacial development [PMID:15067024, PMID:21062899, PMID:35476939]. In the nucleus, ARVCF binds the splicing factors SRSF1, p68/DDX5, and hnRNP H2 via its C-terminus to promote alternative splicing and alternative polyadenylation; this function is induced downstream of p53, where ARVCF shapes p53 target selectivity and apoptotic output [PMID:24644279, PMID:31827232, PMID:41058879]. Physiologically, loss of Arvcf causes cortical cataracts through N-cadherin complex destabilization in lens fiber cells and modulates dopamine synthesis and release in VTA dopaminergic neurons to support nicotine reward behavior [PMID:35874813, PMID:40082601].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0008092 cytoskeletal protein binding, GO:0060090 molecular adaptor activity, GO:0003723 RNA binding, GO:0098772 molecular function regulator activity
- **localization:** GO:0005886 plasma membrane, GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-1500931 Cell-Cell communication, R-HSA-8953854 Metabolism of RNA, R-HSA-162582 Signal Transduction, R-HSA-1266738 Developmental Biology
- **partners:** CDH1, CDH2, ERBIN, TJP1, TJP2, KAZN, SRSF1, DDX5
- **complexes:** cadherin-catenin complex, ARVCF–Kazrin–β2-spectrin complex, VE-cadherin interactome

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1997 | Medium | ARVCF encodes a 962-amino-acid protein containing a coiled-coil domain and 10 tandem armadillo repeats, with primary structure most closely related to p120-catenin, suggesting a role in protein-protein interactions at adherens junctions. It is hemizygous in VCFS patients with interstitial deletions. | PMID:9126485 | Genomics |
| 2000 | High | ARVCF associates with E-cadherin and competes with p120-catenin for interaction with the E-cadherin juxtamembrane domain. ARVCF also localizes to the nucleus, and this nuclear localization requires sequences in the amino-terminal end of ARVCF (distinct from the predicted bipartite NLS between repeats 6 and 7). ARVCF completely lacked the ability to induce the cell-branching phenotype of p120-catenin, and branching activity maps to the Armadillo repeat domain. | PMID:10725230 | Journal of cell science |
| 2000 | High | The armadillo repeat region of ARVCF is both sufficient and necessary for interaction with the 55 membrane-proximal amino acids of the M-cadherin cytoplasmic tail. The N-terminus of ARVCF is not required for junctional localization, but deletion of the four N-terminal armadillo repeats abolishes targeting to cadherin-based junctions in cardiomyocytes. | PMID:11058098 | Journal of cell science |
| 2002 | High | The Erbin PDZ domain binds with high affinity and specificity to the C-terminal PDZ-binding motif (DSWV-COOH) of ARVCF. Erbin co-localizes and co-precipitates with ARVCF complexed with beta-catenin and E/N-cadherin. Mutagenesis and peptide competition confirmed that the PDZ domain of Erbin mediates association with the cadherin-catenin complex through the ARVCF C-terminus. | PMID:11821434 | The Journal of biological chemistry |
| 2004 | High | ARVCF interacts via its C-terminal PDZ-binding motif with ZO-1 and ZO-2. ARVCF, ZO-1, and E-cadherin form a trimeric complex recruited to sites of initial cell-cell contact. Disruption of cell-cell adhesion releases ARVCF from the plasma membrane and increases nuclear localization. E-cadherin binding and plasma membrane localization of ARVCF require the PDZ-binding motif; nuclear localization can be mediated by ZO-2 PDZ domains. | PMID:15456900 | Molecular biology of the cell |
| 2004 | High | xARVCF and Xp120-catenin are each required for vertebrate (Xenopus) gastrulation and axial elongation. Depletion of either can be cross-rescued by exogenous xARVCF or Xp120, and each depletion is rescued by dominant-negative RhoA or dominant-active Rac, placing ARVCF functionally upstream of RhoA/Rac signaling in development. | PMID:15067024 | The Journal of cell biology |
| 2010 | High | Xenopus ARVCF (xARVCF) binds directly to Xenopus KazrinA (xKazrinA), and a ternary biochemical complex of xARVCF–xKazrinA–xβ2-spectrin was resolved. KazrinA also binds p190B RhoGAP. Loss of Kazrin leads to RhoA activation, altered actin organization, and ectodermal cell shedding, which is partially rescued by exogenous xARVCF. xKazrinA associates with delta-catenin and p0071-catenin but not p120-catenin. | PMID:21062899 | Journal of cell science |
| 2011 | Medium | Depletion of ARVCF in Xenopus results in delayed migration of cranial neural crest cells and defects in craniofacial skeleton and aortic arches, phenotypes that cooperate with Tbx1 depletion, indicating ARVCF and Tbx1 act in the same developmental pathway for 22q11.2DS phenotypes. | PMID:22028109 | Developmental dynamics |
| 2011 | Medium | Kazrin, ARVCF-catenin, and delta-catenin are all required for Xenopus craniofacial development; knockdown of Kazrin or ARVCF in the anterior neural region reduces cartilaginous head structures and eyes and impairs neural crest cell establishment and migration. Exogenous ARVCF partially rescues Kazrin knockdown, supporting a Kazrin:ARVCF functional relationship. | PMID:22028074 | Developmental dynamics |
| 2014 | High | Nuclear ARVCF interacts with splicing factors SRSF1 (SF2/ASF), RNA helicase p68 (DDX5), and hnRNP H2 in an RNA-independent manner. These interactions occur via the ARVCF C-terminus. ARVCF occurs in large RNA-containing complexes with spliced and unspliced mRNAs. Overexpression of ARVCF increases splicing activity of a reporter mRNA, and ARVCF depletion followed by RNA-seq reveals significant changes in alternatively spliced transcripts. | PMID:24644279 | The Journal of biological chemistry |
| 2019 | High | ARVCF is a direct transcriptional target of p53; activated p53 binds two distinct sites in the ARVCF gene (by ChIP-seq), inducing ARVCF expression at mRNA and protein levels. ARVCF knockdown inhibits p53-induced apoptosis. ARVCF interacts with hnRNPH2 and its knockdown causes dynamic changes in alternative splicing, indicating ARVCF indirectly regulates p53 target selectivity through splicing alterations. | PMID:31827232 | Oncogene |
| 2022 | High | Arvcf is required for Xenopus convergent extension (head-to-tail axis elongation) at the organismal but not isolated-tissue scale. The defect results from impaired tissue-scale force production, which arises from dampened pulsatile recruitment of cell adhesion and cytoskeletal proteins to cell membranes. | PMID:35476939 | Developmental cell |
| 2022 | High | Arvcf is required for N-cadherin complex stability in lens fiber cells. Arvcf-deficient mice develop cortical cataracts by >6 months of age with fiber cell separation and hexagonal lattice disorganization. Loss of Arvcf reduces membrane localization of N-cadherin, β-catenin, and αN-catenin, and shrinks cadherin nanoclusters (by super-resolution imaging). Arvcf KO also alters lens biomechanical properties. | PMID:35874813 | Frontiers in cell and developmental biology |
| 2025 | Medium | ARVCF is expressed in VTA dopaminergic neurons and its expression is upregulated by nicotine. Arvcf-KO mice show reduced dopamine synthesis and release in the nucleus accumbens upon nicotine stimulation and impaired nicotine-induced conditioned place preference. Inhibition of Arvcf in VTA dopaminergic neurons (via viral vector) decreased dopamine release within the VTA-NAc circuit and suppressed nicotine reward-related behavior; overexpression had the opposite effect. | PMID:40082601 | Communications biology |
| 2026 | High | ARVCF is a component of the VE-cadherin interactome in endothelial cells; it selectively binds a pool of VE-cadherin that is unbound from p120-catenin, through a mechanism involving its C-terminal intrinsically disordered regions. ARVCF depletion results in unstable junctions, loss of endothelial barrier function, and impaired collective cell migration. | PMID:42006337 | iScience |
| 2025 | Low | In hepatocytes, N-cadherin maintains hepatic polarity by facilitating RhoA inactivation through the p120-catenin family member ARVCF and its partner p190B RhoGAP (ARHGAP5), placing ARVCF as a component of the N-cadherin–RhoA inactivation axis opposing E-cadherin–driven RhoA activation. | PMID:bio_10.1101_2025.10.06.680681 | bioRxiv |
| 2025 | Medium | In B cell lymphoma cells, ARVCF maintains RRAGA 3'UTR length via alternative polyadenylation regulation and suppresses mTOR-EIF4G1 signaling, thereby inhibiting lymphoma proliferation. VIM (vimentin) deletion downregulates ARVCF protein, linking cytoskeletal disruption to APA-mediated mTOR activation via ARVCF. | PMID:41058879 | Human mutation |

## Citations

- PMID:10725230
- PMID:11058098
- PMID:11821434
- PMID:15067024
- PMID:15456900
- PMID:21062899
- PMID:22028074
- PMID:22028109
- PMID:24644279
- PMID:31827232
- PMID:35476939
- PMID:35874813
- PMID:40082601
- PMID:41058879
- PMID:42006337
- PMID:9126485
- PMID:bio_10.1101_2025.10.06.680681
