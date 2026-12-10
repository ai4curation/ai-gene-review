---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ARRDC1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q8N5I2
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 6
citation_count: 6
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ARRDC1 (human)

## Current model (mechanistic narrative)

ARRDC1 is a plasma membrane α-arrestin adaptor that couples substrate recognition to ubiquitin-mediated turnover and drives the budding of extracellular vesicles [PMID:23886940, PMID:30035390]. It heterodimerizes with β-arrestins and uses its PPxY motifs to directly recruit the Itch E3 ubiquitin ligase, forming a tripartite complex that ubiquitylates substrates and routes them to lysosomal/proteasomal degradation; mutation of the PPxY motifs abolishes this activity [PMID:23886940]. Through this PPxY/Itch axis it promotes degradation of non-activated Notch [PMID:23886940] and binds the WW domains of YAP1 to control YAP1 protein stability, with loss of ARRDC1-driven YAP1 turnover relieving suppression of renal cell carcinoma growth, migration, invasion, and EMT [PMID:29416926]. Independently of its degradative role, ARRDC1 governs the biogenesis and protein cargo of both exosomes and ectosomes, and its membrane-budding activity can be redirected to actively load defined protein and nucleic-acid cargo into secreted vesicles [PMID:30035390, PMID:38785998, PMID:41392542]. The same membrane localization and ubiquitin-ligase-binding motif underlie an antiviral function: ARRDC1 binds alphavirus nonstructural protein nsP4 and promotes its ubiquitination-dependent degradation to restrict Semliki Forest virus replication [PMID:40824091].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060090 molecular adaptor activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005886 plasma membrane, GO:0031410 cytoplasmic vesicle
- **pathway (Reactome):** R-HSA-5653656 Vesicle-mediated transport, R-HSA-392499 Metabolism of proteins
- **partners:** ITCH, NOTCH, YAP1, NSP4
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2013 | High | ARRDC1 (α-arrestin 1) heterodimerizes with β-arrestins and uses its PPxY motifs to directly bind the Itch E3 ubiquitin ligase, forming a tripartite complex that promotes Itch-mediated ubiquitylation and lysosomal degradation of non-activated Notch receptor; mutation of ARRDC1 PPxY motifs reduces Notch ubiquitylation and impairs lysosomal degradation. | PMID:23886940 | Journal of cell science |
| 2018 | High | ARRDC1 interacts with YAP1 via its PPXY motifs (binding the WW domains of YAP1) and facilitates Itch E3 ubiquitin ligase-mediated ubiquitination and proteasomal/lysosomal degradation of YAP1, thereby negatively regulating YAP1 protein stability and suppressing renal cell carcinoma cell growth, migration, invasion, and EMT. | PMID:29416926 | American journal of cancer research |
| 2018 | Medium | ARRDC1 regulates the release of both exosomes and ectosomes (extracellular vesicles) and controls their protein cargo; deletion of Arrdc1 in mouse embryonic fibroblasts alters EV protein composition, including enrichment of mitochondrial proteins in ectosomes and depletion of apoptotic cleavage/cornified envelope proteins in exosomes. | PMID:30035390 | Proteomics |
| 2025 | High | ARRDC1 restricts Semliki Forest virus (alphavirus) replication by binding to viral nonstructural protein 4 (nsP4) and facilitating its ubiquitination-dependent degradation; this antiviral function requires ARRDC1's plasma membrane localization and its ubiquitin ligase binding motif (PPxY). | PMID:40824091 | Journal of virology |
| 2024 | Medium | Fusion of ARRDC1 to p53 (ARRDC1-p53) substantially increases loading of p53 fusion protein and its mRNA into small extracellular vesicles (sEVs), demonstrating that ARRDC1 serves as an active cargo-loading mechanism for sEV biogenesis; overexpression of ARRDC1 also boosts sEV production (elevated TSG101 and LAMP1). | PMID:38785998 | Biomolecules |
| 2025 | Medium | Engineered ARRDC1-mediated microvesicles (ARMMs) can be loaded with protein, mRNA, or CRISPR-Cas9 cargo and deliver them intracellularly; surface decoration with cell-targeting ligands enables selective delivery to CD8+ T cells or parvalbumin-positive neurons in vivo, demonstrating that ARRDC1's membrane budding activity can be harnessed for programmable intracellular cargo delivery. | PMID:41392542 | Journal of extracellular vesicles |

## Citations

- PMID:23886940
- PMID:29416926
- PMID:30035390
- PMID:38785998
- PMID:40824091
- PMID:41392542
