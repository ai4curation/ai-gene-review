---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/BAG5
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9UL15
self_evaluation_pairwise: tie
faith_pct: 100.0
n_discoveries: 21
citation_count: 21
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for BAG5 (human)

## Current model (mechanistic narrative)

BAG5 is a multi-BAG-domain co-chaperone that couples Hsp70/HSC70 chaperone cycling to the control of protein stability and quality-control E3 ligase activity across neuronal, cardiac, tumor, and germ-cell contexts [PMID:15603737, PMID:20223214]. Its fifth BAG domain (BD5) binds the Hsp70 nucleotide-binding domain and triggers conformational changes that disrupt the nucleotide-binding groove, lowering ADP affinity and accelerating Hsp70-mediated refolding — establishing BAG5 as a nucleotide exchange factor [PMID:20223214], an activity it likewise exerts on HSC70 to drive substrate folding [PMID:35044787]. A recurrent theme is that BAG5 restrains E3 ubiquitin ligases: it inhibits Parkin and CHIP and antagonizes MDM2, thereby stabilizing substrates including alpha-synuclein, PTEN, and mutant p53 [PMID:15603737, PMID:21358815, PMID:24148769, PMID:27807478]. In Parkinson-relevant models BAG5 sequesters Parkin in aggregates, enhances dopaminergic neuron death, and impairs Parkin-dependent mitophagy while promoting alpha-synuclein oligomerization [PMID:15603737, PMID:31787745, PMID:21358815]; in cancer it stabilizes gain-of-function mutant p53 to promote proliferation and chemoresistance [PMID:27807478]. BAG5 also acts at the ER, binding GRP78/BiP and modulating the unfolded protein response, and relocalizes to the ER under stress [PMID:23448667]. Loss-of-function mutations in BAG5 cause inherited dilated cardiomyopathy, where BAG5 localizes to cardiomyocyte junctional membrane complexes and its NEF activity toward HSC70 maintains JMC structure and calcium handling, with AAV9-delivered wild-type BAG5 rescuing the phenotype in mice [PMID:35044787, PMID:38796549]. In the male germline BAG5 partners with HSPA8 and HSPA2 to fold structural substrates such as SPATA6 required for sperm head-tail coupling, and its loss causes acephalic spermatozoa and male infertility [PMID:38454159, PMID:39992433].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098772 molecular function regulator activity, GO:0044183 protein folding chaperone, GO:0140096 catalytic activity, acting on a protein
- **localization:** GO:0005829 cytosol, GO:0005783 endoplasmic reticulum, GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-392499 Metabolism of proteins, R-HSA-8953897 Cellular responses to stimuli, R-HSA-9612973 Autophagy, R-HSA-5357801 Programmed Cell Death
- **partners:** HSPA8, PARKIN, CHIP, PINK1, GRP78, P62, HSPA2, AKT
- **complexes:** BAG5-Hsp70-Parkin complex, BAG5-CHIP-Hsp70-alpha-synuclein complex, BAG5-HSPA8 complex, junctional membrane complex (cardiomyocyte)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2004 | High | BAG5 directly interacts with parkin and Hsp70. Within this complex, BAG5 inhibits parkin E3 ubiquitin ligase activity and Hsp70-mediated refolding of misfolded proteins. BAG5 enhances parkin sequestration within protein aggregates and mitigates parkin-dependent preservation of proteasome function, enhancing dopamine neuron death in an in vivo PD model. | PMID:15603737 | Neuron |
| 2010 | High | The fifth BAG domain (BD5) of BAG5 is responsible for interaction with the Hsp70 nucleotide-binding domain (NBD). Crystal structures of the BD5-NBD complex reveal that BD5 binding causes conformational changes in the NBD that disrupt the nucleotide-binding groove, reducing NBD affinity for ADP. BD5 and full-length BAG5 accelerate Hsp70-mediated refolding in vitro, establishing BAG5 as a nucleotide exchange factor (NEF) for Hsp70. | PMID:20223214 | Structure |
| 2011 | High | BAG5 forms a protein complex with CHIP (E3 ubiquitin ligase) and alpha-synuclein in brain, mediated by Hsp70 binding to CHIP's TPR domain and BAG5's BAG domains. BAG5 inhibits CHIP E3 ubiquitin ligase activity toward alpha-synuclein, reducing alpha-synuclein ubiquitinylation and thereby increasing alpha-synuclein oligomerization. | PMID:21358815 | PloS one |
| 2013 | Medium | BAG5 interacts with the ER-resident chaperone GRP78/BiP and enhances its ATPase activity. During ER stress, BAG5 relocates from the cytoplasm to the ER and inhibits ER-stress-induced apoptosis by suppressing the PERK-eIF2-ATF4 axis while enhancing the IRE1-Xbp1 axis of the unfolded protein response. | PMID:23448667 | BMC cancer |
| 2014 | Medium | BAG5 directly interacts with PINK1, stabilizes PINK1 by decreasing its ubiquitination, and thereby protects against mitochondrial dysfunction induced by MPP+ and rotenone. | PMID:24475098 | PloS one |
| 2013 | Low | BAG5, as an inhibitor of CHIP E3 ubiquitin ligase activity, reduces CHIP-mediated ubiquitination and degradation of PTEN, thereby maintaining PTEN protein levels via a ubiquitylation-dependent pathway. | PMID:24148769 | BMB reports |
| 2014 | Low | BAG2 and BAG5 stabilize pathogenic ataxin3-80Q by inhibiting its ubiquitination, as shown by co-immunofluorescence and western blotting experiments. | PMID:25006867 | The International journal of neuroscience |
| 2016 | Medium | BAG5 interacts with mutant p53 (mutp53) proteins and protects mutp53 from ubiquitination and degradation by E3 ubiquitin ligases MDM2 and CHIP, leading to mutp53 accumulation and gain-of-function activities including increased cell proliferation, tumor growth, cell migration, and chemoresistance. | PMID:27807478 | Cell discovery |
| 2017 | Low | BAG5 interacts with DJ-1 in mammalian cells, decreases DJ-1 stability, and weakens DJ-1's role in mitochondrial protection, possibly by influencing DJ-1 dimerization under stress conditions. | PMID:28348719 | Oxidative medicine and cellular longevity |
| 2019 | Medium | BAG5 impairs Parkin-dependent mitophagy by suppressing Parkin recruitment to damaged mitochondria and reducing movement of damaged mitochondria into lysosomes. BAG5 also enhances Parkin-mediated Mcl-1 degradation and cell death following severe mitochondrial insult, suggesting BAG5 regulates the bi-modal activity of Parkin. | PMID:31787745 | Cell death & disease |
| 2020 | Medium | BAG5 interacts with p62/SQSTM1, enhances formation of pathogenic alpha-synuclein oligomers, and regulates the levels and subcellular distribution of p62, bridging the chaperone network to autophagy-mediated protein degradation. | PMID:32850835 | Frontiers in cell and developmental biology |
| 2020 | Medium | Stress-induced p53 binds directly to the BAG5 promoter to stimulate BAG5 expression. Induced BAG5 binds alpha-synuclein and Hsp70 in cell cultures and PD patient brain lysates, and BAG5 expression is required for alpha-synuclein aggregation in SH-SY5Y cells. | PMID:33085644 | Aging |
| 2020 | Medium | PRMT6 physically interacts with and methylates BAG5, and this methylation enhances degradation of BAG5's binding partner HSC70. PRMT6 deficiency leads to increased BAG5-associated HSC70 stability, promoting autophagy and tumorigenicity in hepatocellular carcinoma. | PMID:33186656 | Cancer letters |
| 2022 | High | Loss-of-function mutations in BAG5 cause inherited dilated cardiomyopathy. BAG5 acts as a nucleotide exchange factor for HSC70, promoting ADP release and activating HSC70-mediated protein folding. BAG5 localizes to junctional membrane complexes (JMCs) in cardiomyocytes; its loss disrupts JMC structure and calcium handling. AAV9-mediated wild-type BAG5 gene delivery fully rescues the DCM phenotype in knock-in mice. | PMID:35044787 | Science translational medicine |
| 2020 | Low | BAG5 modulates fibronectin 1 (FN1) expression at the translational level in papillary thyroid cancer cells, promoting invasion via suppression of miR-144-3p, which targets the 3' UTR of FN1 transcript. | PMID:32275930 | Biochimica et biophysica acta. Molecular cell research |
| 2024 | High | BAG5 forms a complex with HSPA8 in spermatids and promotes folding of SPATA6 (a sperm head-tail coupling apparatus component) by enhancing HSPA8's affinity for substrate proteins. BAG5-deficient male mice show misfolded SPATA6, MYO5A, MYL6, DYNLT1, DCTN1, and DNAL1, leading to aberrant HTCA assembly, acephalic spermatozoa syndrome, and male infertility. | PMID:38454159 | EMBO reports |
| 2023 | Medium | BAG5 interacts with Akt at the linker region between its first and second BAG domains, and Akt phosphorylates BAG5's first BAG domain. BAG5 switches Akt from monoubiquitination to polyubiquitination (together with Hsp70), promoting Akt degradation. The BAG5-Akt complex forms under serum-starved conditions and dissociates upon HGF stimulation, coincident with BAG5 phosphorylation. | PMID:38139359 | International journal of molecular sciences |
| 2010 | Low | BAG5 directly interacts with Parkin through all four BAG domains and stabilizes Parkin protein by interfering with its degradation via the ubiquitin-mediated proteasomal pathway. | PMID:21131737 | Zhong nan da xue xue bao. Yi xue ban |
| 2025 | Medium | BAG5 interacts with HSPA2 (testis-specific HSP70 family member) in spermatocytes. BAG5 deficiency reduces HSPA2 levels, leading to germ cell apoptosis, impaired transcription of transition proteins (TNPs) and protamines (PRMs), defective nuclear protein exchange, sperm head deformity, and male infertility. | PMID:39992433 | Cellular and molecular life sciences |
| 2024 | Medium | A novel BAG5 frameshift variant (c.444_445delGA) causes DCM by impairing the ER stress response. Bag5-/- knock-in mice show reduced cardiac function and increased apoptosis following tunicamycin (ER stress) challenge, demonstrating BAG5 is required for normal ER stress response in the heart. | PMID:38796549 | Scientific reports |
| 2026 | Low | BAG5 interacts with HSPA1A (identified by immunoprecipitation-mass spectrometry). The HSPA1A-BAG5 complex promotes ubiquitination-mediated degradation of ATF2, subsequently downregulating apoptotic signaling in spermatogenic cells. | PMID:41558067 | Tissue & cell |

## Citations

- PMID:15603737
- PMID:20223214
- PMID:21131737
- PMID:21358815
- PMID:23448667
- PMID:24148769
- PMID:24475098
- PMID:25006867
- PMID:27807478
- PMID:28348719
- PMID:31787745
- PMID:32275930
- PMID:32850835
- PMID:33085644
- PMID:33186656
- PMID:35044787
- PMID:38139359
- PMID:38454159
- PMID:38796549
- PMID:39992433
- PMID:41558067
