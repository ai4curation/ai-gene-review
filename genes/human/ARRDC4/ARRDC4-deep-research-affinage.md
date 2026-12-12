---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ARRDC4
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q8NCT1
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 9
citation_count: 9
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ARRDC4 (human)

## Current model (mechanistic narrative)

ARRDC4 is an α-arrestin scaffold protein that couples nutrient transporter trafficking, extracellular vesicle biogenesis, and innate immune signaling [PMID:35950500, PMID:34188787, PMID:28594402]. Through specific residues in its C-terminal arrestin-fold domain, ARRDC4 binds the glucose transporter GLUT1 and drives its endocytosis and lysosomal trafficking, thereby restricting cellular glucose uptake; in cardiomyocytes this promotes glucose-deprivation ER stress and cell death during ischemia, and its loss augments myocardial glucose uptake, glycogen storage, and mitochondrial respiration to protect against infarction and hyperglycemic injury [PMID:35950500, PMID:38946541]. This glucose-restricting axis is wired into a feedback loop in which high glucose drives MondoA-dependent transcriptional upregulation of ARRDC4 [PMID:38946541]. ARRDC4 is also required for extracellular vesicle biogenesis: K29-linked polyubiquitination at Lys270 by the E3 ligase Nedd4-2 enables EV release and the packaging of cargo such as the metal transporter DMT1, and in epididymal epithelium ARRDC4-dependent EVs confer functional competence on sperm [PMID:35106941, PMID:34188787]. In innate immunity, ARRDC4 acts as a scaffold that recruits TRIM65 to K63-ubiquitinate MDA5 and activate proinflammatory signaling during enterovirus infection, and during influenza A infection it senses the viral PA protein and engages PFKM to potentiate an FBP–HSP90β–IKK antiviral axis [PMID:28594402, PMID:40875808]. m6A methylation of ARRDC4 mRNA by METTL14, read by YTHDF2, governs its transcript stability and its tumor-suppressive output in colorectal cancer [PMID:34916487].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060090 molecular adaptor activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005886 plasma membrane, GO:0005739 mitochondrion
- **pathway (Reactome):** R-HSA-5653656 Vesicle-mediated transport, R-HSA-168256 Immune System, R-HSA-382551 Transport of small molecules
- **partners:** GLUT1, NEDD4-2, MDA5, TRIM65, PFKM, WWP1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2017 | Medium | ARRDC4 interacts with MDA5 via its arrestin-like N domain and recruits the E3 ubiquitin ligase TRIM65 to enhance K63-linked polyubiquitination of MDA5, thereby activating downstream innate signaling and proinflammatory cytokine transcription during EV71 infection. | PMID:28594402 | Cell death & disease |
| 2021 | Medium | METTL14-mediated m6A methylation of ARRDC4 mRNA promotes its degradation via the reader protein YTHDF2, reducing ARRDC4 levels and suppressing ZEB1-driven CRC metastasis; knockdown of METTL14 stabilizes ARRDC4 mRNA in a YTHDF2-dependent manner. | PMID:34916487 | Cell death & disease |
| 2021 | High | Arrdc4 is required for extracellular vesicle (EV) biogenesis by epididymal epithelial cells; Arrdc4 knockout mice show reduced EV production, and supplementation of knockout sperm with wild-type EVs rescues premature acrosome reaction and restores zona pellucida binding. | PMID:34188787 | Journal of extracellular vesicles |
| 2022 | High | ARRDC4 binds GLUT1 through specific residues in its C-terminal arrestin-fold domain, induces GLUT1 endocytosis, and blocks cellular glucose uptake in cardiomyocytes, leading to glucose deprivation-induced ER stress and cardiomyocyte death during ischemia; Arrdc4 knockout mice show increased myocardial glucose uptake, glycogen storage, and protection against myocardial infarction. | PMID:35950500 | Circulation research |
| 2022 | High | Lysine 270 (K270) of Arrdc4 is ubiquitinated with K29-linked polyubiquitin chains by the E3 ligase Nedd4-2; this modification is critical for Arrdc4-dependent EV biogenesis and for trafficking of the divalent metal transporter DMT1 into EVs. The K270R mutation reduces EV release, decreases DMT1 packaging into EVs, lowers DMT1 activity, and increases intracellular DMT1 degradation. | PMID:35106941 | Journal of extracellular vesicles |
| 2024 | High | High glucose promotes nuclear translocation of MondoA, which transcriptionally upregulates Arrdc4, leading to increased lysosomal GLUT1 trafficking and blocked glucose transport in cardiomyocytes, forming a feedback mechanism; Arrdc4 deletion augments tissue glucose transport and mitochondrial respiration, protecting against hyperglycemia-induced cardiac and skeletal muscle damage. | PMID:38946541 | Circulation research |
| 2025 | Medium | ARRDC4 senses influenza A virus infection by directly interacting with the viral PA protein; upregulated ARRDC4 binds PFKM at His298 to increase its enzymatic activity, promoting production of fructose-1,6-bisphosphate (FBP), which inhibits K48-linked ubiquitination-mediated degradation of HSP90β and enhances its interactions with IKKβ and IKKε to potentiate NF-κB- and IRF7-mediated antiviral innate immunity. | PMID:40875808 | Proceedings of the National Academy of Sciences of the United States of America |
| 2026 | Medium | In colorectal cancer-initiating cells, ARRDC4 translocates to the mitochondrial matrix where it reprograms lipid metabolism; upregulated ARRDC4 promotes exosome secretion and its binding partner WWP1 is packaged into and released via ARRDC4-dependent exosomes, after which secreted WWP1 is taken up by surrounding CRC cells to inhibit EMT and migration. | PMID:42163297 | Cancer cell international |
| 2025 | Low | Depletion of Arrdc4 in breast cancer cells suppresses glucose uptake and reduces gasdermin E levels, thereby preventing pyroptosis and increasing circulating tumor cell aggressiveness; conversely, Arrdc4 overexpression enhances gasdermin E-triggered pyroptosis and hinders tumor progression in immunocompetent (but not immunocompromised) mice. | PMID:bio_10.1101_2025.01.26.634904 | bioRxiv |

## Citations

- PMID:28594402
- PMID:34188787
- PMID:34916487
- PMID:35106941
- PMID:35950500
- PMID:38946541
- PMID:40875808
- PMID:42163297
- PMID:bio_10.1101_2025.01.26.634904
