---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATG4B
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9Y4P1
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 33
citation_count: 33
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATG4B (human)

## Current model (mechanistic narrative)

ATG4B is the cysteine protease that processes and deconjugates all four mammalian ATG8 homologues (LC3, GABARAP, GATE-16, Apg8L/ATG8L), positioning it as a central enzymatic node in the autophagy machinery [PMID:14530254, PMID:16704426]. It is a papain-superfamily cysteine protease with a Cys74-His280-Asp278 catalytic triad whose active-site entrance is masked by a regulatory loop; substrate engagement is driven by LC3 Phe119 lifting this loop to admit the LC3 tail, while the N-terminal tail detaches to expose a flat surface compatible with access to membrane-bound LC3-PE [PMID:19322194, PMID:16325851]. Recognition is bipartite and exquisitely sequence-specific: the LC3 ubiquitin-like core binds full-length ATG4B with low-nanomolar affinity and the ATG4B C-terminal tail contributes a ≥1000-fold affinity gain, while a 'molecular ruler' mechanism reading the LC3 C-terminal motif (Gln116/Phe119/Gly120) confers cleavage-site fidelity [PMID:32686895, PMID:36264309]. ATG4B performs both pro-LC3 priming and LC3-PE delipidation, and its catalytic level must be balanced—dominant-negative ATG4B(C74A) sequesters LC3 and blocks autophagosome closure, whereas its delipidation activity controls LC3 membrane binding/dissociation dynamics and the efficiency of autophagosome formation at early autophagic membranes [PMID:19104152, PMID:34562084]. ATG4B activity is governed by a dense layer of post-translational control: stimulatory phosphorylation at Ser383/Ser392 by MST4 and at Ser34 by PFKP enhances protease activity and flux, ULK1 phosphorylation at Ser316 inhibits it (reversed by PP2A-PP2R3B), and additional inhibitory inputs include UBE3C-mediated K33 ubiquitination at Lys119, EP300 acetylation at Lys39 (antagonized by SIRT2 deacetylation), S-nitrosation at Cys189/Cys292, and ROS/REDD1-TXNIP redox suppression; RNF5 ubiquitination controls the stability of the membrane-associated pool [PMID:29232556, PMID:33607258, PMID:28821708, PMID:38146933, PMID:36056541, PMID:25916556, PMID:23093945, PMID:28633005]. At the transcriptional level, C/EBPβ, Egr-1, and HSF1 link ATG4B expression to adipogenesis and to radiation- and chemotherapy-induced protective autophagy [PMID:23754749, PMID:28134935, PMID:28889000]. Beyond bulk autophagy, ATG4B delipidates LC3B from melanosomal membranes during melanosome trafficking, processes centrosomal LC3B to permit normal cell cycle progression, and promotes GABARAP-directed selective degradation of TBK1 to dampen type-I interferon signaling [PMID:28598240, PMID:37701987, PMID:37434364].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016787 hydrolase activity, GO:0008092 cytoskeletal protein binding
- **localization:** GO:0005829 cytosol, GO:0031410 cytoplasmic vesicle, GO:0005815 microtubule organizing center, GO:0005739 mitochondrion
- **pathway (Reactome):** R-HSA-9612973 Autophagy, R-HSA-392499 Metabolism of proteins, R-HSA-1640170 Cell Cycle, R-HSA-168256 Immune System
- **partners:** LC3B, GABARAP, RNF5, ULK1, UBE3C, RAB7B, TMED10, MST4
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2009 | High | Crystal structures of catalytically inert human ATG4B in complex with processed and unprocessed LC3 reveal the mechanism of substrate recognition and catalysis: the regulatory loop masking the active site entrance is lifted by LC3 Phe119, forming a groove for the LC3 tail to enter the active site, while the N-terminal tail masking the active site exit is detached, exposing a flat surface that may enable access to membrane-bound LC3-PE. | PMID:19322194 | The EMBO journal |
| 2005 | High | Crystal structure of human ATG4B at 2.0 Å resolution shows it is a cysteine protease with a catalytic triad of Cys74, His280, and Asp278, comprising a 'protease domain' resembling papain superfamily cysteine proteinases and an 'auxiliary domain' of unknown function; residues R229 and W142 are specifically essential for substrate recognition and catalysis of both precursor processing and de-conjugation. | PMID:16325851 | Journal of molecular biology |
| 2003 | High | A single protease, ATG4B (Apg4B/autophagin-1), is the processing and deconjugating enzyme for all four mammalian ATG8 homologues: GATE-16, GABARAP, MAP1-LC3, and Apg8L, as demonstrated by electrophilic activity-based probes that form specific adducts in crude cell lysates. | PMID:14530254 | The Journal of biological chemistry |
| 2017 | High | MST4 (STK26) kinase phosphorylates ATG4B at serine residue 383, which stimulates ATG4B protease activity and increases autophagic flux; radiation induces MST4 expression, ATG4B phosphorylation, and autophagy; inhibition of MST4 or ATG4B suppresses autophagy and glioblastoma tumorigenicity. | PMID:29232556 | Cancer cell |
| 2017 | High | ULK1 phosphorylates ATG4B at serine 316, resulting in inhibition of its catalytic activity both in vitro and in vivo; the phosphatase PP2A-PP2R3B removes this inhibitory phosphorylation, providing a reversible phospho-switch that regulates ATG4B activity to coordinate LC3 processing during autophagy. | PMID:28821708 | Nature communications |
| 2015 | High | Phosphorylation of ATG4B at Ser-383 and Ser-392 increases its hydrolase activity toward LC3 substrate; phosphorylation-deficient ATG4B shows reduced interactions with lipid-conjugated LC3 (but not unconjugated LC3), and reconstitution of atg4b−/− cells with phospho-deficient ATG4B demonstrates a role for these sites in LC3 delipidation and autophagic flux. | PMID:26378241 | The Journal of biological chemistry |
| 2015 | High | A REDD1/TXNIP pro-oxidant complex regulates ATG4B activity through reactive oxygen species: stress conditions induce ROS via REDD1/TXNIP, which suppresses the redox-sensitive ATG4B cysteine endopeptidase activity, thereby reducing LC3B delipidation and activating autophagy; loss of REDD1 or TXNIP increases ATG4B catalytic activity and causes failed autophagy in vivo. | PMID:25916556 | Nature communications |
| 2012 | High | The membrane-associated E3 ubiquitin ligase RNF5 ubiquitinates ATG4B and controls its stability, specifically regulating the membranal fraction of ATG4B and thereby limiting LC3 processing, phagophore formation, and basal autophagy levels; RNF5 mutants retaining E3 ligase activity but unable to associate with ATG4B no longer affect LC3 puncta. | PMID:23093945 | PLoS genetics |
| 2017 | High | ATG4B S-nitrosation at Cys189 and Cys292 (induced by high glucose/NO) compromises both its pro-LC3 processing and LC3-PE deconjugation activities, suppressing autophagosome biogenesis and causing neurotoxicity; GABARAPL1 processing is least affected by this modification compared to other substrates. | PMID:28633005 | Autophagy |
| 2018 | Medium | AKT phosphorylates ATG4B at Ser34, which has little effect on autophagic flux but promotes the Warburg effect (increased lactate, glucose consumption, decreased oxygen consumption) in HCC cells by impairing mitochondrial function including F1Fo-ATP synthase activity; Ser34 phosphorylation enhances ATG4B mitochondrial localization and co-localization with F1Fo-ATP synthase. | PMID:29165041 | Autophagy |
| 2021 | Medium | PFKP (phosphofructokinase 1 platelet isoform) acts as a protein kinase that phosphorylates ATG4B at Ser34 under amino acid deprivation; this phosphorylation enhances ATG4B protease activity and autophagic flux; amino acid deprivation strengthens the ATG4B–PFKP interaction, and PFKP loss reduces LC3-II degradation. | PMID:33607258 | Cellular signalling |
| 2024 | Medium | UBE3C is an E3 ubiquitin ligase of ATG4B that assembles K33-branched ubiquitin chains on ATG4B at Lys119 without causing ATG4B degradation; K33-ubiquitination reduces ATG4B protease activity and ATG4B–LC3 interaction, inhibiting autophagic flux; under starvation, the ATG4B–UBE3C interaction decreases and K33-linked ubiquitin chains are removed. | PMID:38146933 | Autophagy |
| 2022 | Medium | SIRT2 deacetylates ATG4B at lysine 39 (K39), enhancing ATG4B protease activity and autophagic flux; EP300/p300 acetylates ATG4B K39, antagonizing SIRT2; starvation reduces the CCNE-CDK2 complex, decreases SIRT2 Ser331 phosphorylation, activates SIRT2, promotes ATG4B K39 deacetylation, and initiates autophagy; validated in sirt2−/− mice. | PMID:36056541 | Autophagy |
| 2019 | Medium | TMED10 directly binds to ATG4B and negatively regulates its proteolytic activity for LC3 cleavage; this interaction is diminished under autophagy-activating conditions (rapamycin, serum deprivation); in Alzheimer disease, reduced TMED10 expression increases ATG4B activity and autophagy. | PMID:30821607 | Autophagy |
| 2017 | Medium | The small GTPase Rab7b interacts and co-localizes with ATG4B on vesicles; Rab7b depletion increases autophagic flux, and Rab7b regulates LC3 processing by modulating ATG4B activity, identifying Rab7b as a negative regulator of autophagy through its interaction with ATG4B. | PMID:28835545 | EMBO reports |
| 2006 | Medium | Human ATG4B (but not ATG4A or ATG4C) cleaves the C-terminus of Atg8L in vitro, and Atg8L undergoes E1 (ATG7) and E2 (ATG3) conjugation reactions, identifying it as the fourth mammalian ATG8-conjugation modifier processed by ATG4B. | PMID:16704426 | The FEBS journal |
| 2006 | Medium | ATG4B knockdown in PC12 cells suppresses the in vitro cleavage of recombinant proLC3 to LC3-I, confirming ATG4B plays a major role in LC3 processing; ATG4B protein and mRNA are ubiquitously expressed across rat tissues with highest levels in brain (particularly neurons of cerebellum and olfactory bulb) and testis. | PMID:16874114 | Autophagy |
| 2009 | Medium | Overexpression of catalytically inactive ATG4B(C74A) mutant sequesters LC3 paralogues, blocks formation of the ATG7–LC3 intermediate, causes accumulation of ATG5-positive autophagic structures, and prevents autophagosome closure, demonstrating that excess ATG4B mutant inhibits autophagy at the level of LC3 lipidation and autophagosome sealing. | PMID:19104152 | Autophagy |
| 2013 | Medium | C/EBPβ transcriptionally activates Atg4b expression by directly binding to its promoter, which is required for autophagy induction during adipocyte differentiation; Atg4b-dependent autophagy mediates degradation of Klf2 and Klf3 (negative regulators of adipogenesis) via the adaptor protein p62/SQSTM1. | PMID:23754749 | Molecular and cellular biology |
| 2017 | Medium | Egr-1 transcription factor binds to the ATG4B promoter upon ionizing radiation and upregulates ATG4B expression in HCC cells, thereby inducing protective autophagy and radioresistance; dominant-negative Egr-1 suppresses radiation-induced ATG4B expression, autophagy, and cell migration. | PMID:28134935 | Oncogenesis |
| 2017 | Medium | ATG4B and LC3B mediate melanosome trafficking on cytoskeletal tracks: LC3B labels melanosomes and enables assembly of a microtubule translocon complex for intracellular positioning; ATG4B enzymatically delipidates LC3B from melanosomal membranes at the microtubule-actin crossover junction; melanosomes transferred to keratinocytes lack melanocyte-specific LC3B. | PMID:28598240 | Autophagy |
| 2022 | Medium | ATG4B localizes to early autophagic membranes in an LC3B-dependent manner; during autophagy, ATG4B and LC3B undergo rapid cytosol/isolation membrane exchange but not at completed autophagosomes; ATG4B activity controls the efficiency of autophagosome formation by impacting LC3B membrane binding/dissociation. | PMID:34562084 | Journal of molecular cell biology |
| 2013 | Low | ATG4B interacts with Bcl-2 by co-immunoprecipitation, and ATG4B upregulation promotes disassociation of the Bcl-2–Beclin1 complex, releasing Beclin1 to activate the autophagic pathway in cadmium-treated A549 cells. | PMID:30458278 | Free radical biology & medicine |
| 2015 | Low | SLC27A4 directly interacts with ATG4B (by co-IP and GST pull-down) in lung cancer cells, maintains ATG4B protein stability and intracellular concentration, and thereby facilitates autophagy induction in response to nutrient deprivation or chemotherapy stress. | PMID:26662804 | Tumour biology |
| 2022 | Medium | Copper ion (but not other metal ions) directly inhibits ATG4B protease activity and induces ATG4B cysteine oxidation-dependent oligomer formation; copper promotes formation of insoluble ATG4B aggregates along with p62- and ubiquitin-positive aggregates; ATG4B overexpression partially reduces Mallory body formation and rescues impaired autophagy in Wilson disease cell models. | PMID:35349929 | Redox biology |
| 2020 | Medium | ATG4B cleaves LC3-PE using a molecular ruler mechanism dependent on the LC3 C-terminal motif (residues Gln116, Phe119, Gly120); the C-terminal tail of ATG4B is required for LC3 binding and proteolysis (contributing ≥1000-fold to binding affinity) but not for cleavage of a short peptide substrate; distinct from the Legionella effector RavZ which lacks this molecular ruler mechanism. | PMID:32686895 | Chembiochem |
| 2022 | Medium | Biochemical and biophysical characterization shows the ubiquitin-like core of LC3B (residues 1–115, lacking the C-terminal cleavage site) binds full-length ATG4B with a KD in the low nanomolar range (10–30-fold tighter than pro-LC3B substrate); the C-terminal tail of ATG4B contributes ≥1000-fold higher binding affinity; binding of LC3B-115 does not alter the ATG4B active-site conformation, supporting a bipartite binding model. | PMID:36264309 | Biochemistry |
| 2023 | Low | ATG4B promotes GABARAP-directed selective autophagic degradation of TBK1, thereby antagonizing antiviral type-I interferon signaling; ATG4B knockdown enhances IFN signaling and antiviral immunity. | PMID:37434364 | Autophagy |
| 2019 | Medium | ATG4B host cysteine protease can hydrolyze the substrate of EV71 3C protease with comparable activity, and genetic disruption of ATG4B reduces EV71 viral proliferation in vivo, identifying ATG4B as indispensable for EV71 replication. | PMID:31554687 | Journal of virology |
| 2021 | Low | SIRT3 deacetylates ATG4B, and DHM (dihydromyricetin) increases SIRT3 expression leading to SIRT3-mediated ATG4B deacetylation, upregulating ATG4B protein levels and inducing autophagy to attenuate palmitic acid-induced oxidative stress in hepatocytes; the protective effect is abolished in SIRT3-inhibited or ATG4B heterozygous knockout cells. | PMID:34503544 | Nutrition & metabolism |
| 2023 | Medium | ATG4B accumulates in pancreatic acinar cells after ethanol treatment, directly inhibits autophagosome formation by reducing LC3-II levels through enhanced ATG4B enzymatic activity and strengthened interaction with LC3-II; adenoviral ATG4B overexpression inhibits autophagy and aggravates trypsinogen activation and necrosis; shRNA ATG4B knockdown enhances autophagosome formation and alleviates ethanol-induced acinar cell damage. | PMID:37431575 | American journal of physiology. Gastrointestinal and liver physiology |
| 2017 | Medium | HSF1 transcription factor upregulates ATG4B expression by directly binding to the ATG4B gene promoter at position −1429 to −1417, thereby enhancing epirubicin-induced protective autophagy and reducing HCC cell sensitivity to chemotherapy. | PMID:28889000 | Cancer letters |
| 2023 | Medium | Pro-LC3B accumulated aberrantly at the centrosome upon ATG4B knockout, with concomitant increases in centrosomal proteins PCM1 and CEP131; this was rescued by exogenous ATG4B, revealing a role for ATG4B in processing LC3B at the centrosome to permit normal cell cycle progression; ATG4B and ATG4A double knockout causes delays in both G1-S phase transition and mitosis. | PMID:37701987 | Journal of cell science |

## Citations

- PMID:14530254
- PMID:16325851
- PMID:16704426
- PMID:16874114
- PMID:19104152
- PMID:19322194
- PMID:23093945
- PMID:23754749
- PMID:25916556
- PMID:26378241
- PMID:26662804
- PMID:28134935
- PMID:28598240
- PMID:28633005
- PMID:28821708
- PMID:28835545
- PMID:28889000
- PMID:29165041
- PMID:29232556
- PMID:30458278
- PMID:30821607
- PMID:31554687
- PMID:32686895
- PMID:33607258
- PMID:34503544
- PMID:34562084
- PMID:35349929
- PMID:36056541
- PMID:36264309
- PMID:37431575
- PMID:37434364
- PMID:37701987
- PMID:38146933
