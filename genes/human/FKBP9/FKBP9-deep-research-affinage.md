---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/FKBP9
affinage_run_date: 2026-06-09T23:54:43
uniprot_accession: P68106
self_evaluation_pairwise: win
n_discoveries: 8
citation_count: 8
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for FKBP9 (human)

## Current model (mechanistic narrative)

FKBP9 (FKBP60) is an endoplasmic reticulum-resident peptidyl-prolyl cis/trans isomerase that promotes cell survival and tumor progression by buffering ER stress and stabilizing oncogenic protein and RNA-binding partners [PMID:10524204, PMID:32111229]. It is retained in the ER via a C-terminal HDEL motif, carries PPIase signature domains and EF-hand Ca2+-binding motifs, exhibits FK506-inhibitable isomerase activity in vitro, and is phosphorylated in vivo [PMID:10524204, PMID:11710534]. In glioblastoma, FKBP9 activates ASK1-dependent p38MAPK signaling and suppresses the IRE1α-XBP1 ER stress pathway, conferring resistance to ER stress inducers, which themselves trigger its ubiquitination and degradation [PMID:32111229]; its own stability is maintained by the ER chaperone BiP/GRP78, which binds FKBP9 directly and prolongs its half-life, and FKBP9 loss in vivo reduces tumor formation and CHOP-related apoptosis [PMID:39281835]. Beyond the ER, FKBP9 uses its PPIase domain to engage the KH3-4 domains of IGF2BP1, stabilizing IGF2BP1 binding to m6A-modified MYC and PDGFB mRNAs to promote their stability and drive cell-cycle progression [PMID:41281450]. Lower-confidence findings additionally link FKBP9 to suppression of ferroptosis via GPX4 stabilization [PMID:42204437] and place it downstream of miR-3074-3p in odontogenic differentiation [PMID:37441553].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016853 isomerase activity, GO:0140096 catalytic activity, acting on a protein
- **localization:** GO:0005783 endoplasmic reticulum
- **pathway (Reactome):** R-HSA-8953897 Cellular responses to stimuli, R-HSA-162582 Signal Transduction, R-HSA-8953854 Metabolism of RNA
- **partners:** BIP, IGF2BP1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1999 | Medium | Mouse/human FKBP60 (FKBP9) localizes to the endoplasmic reticulum (via its C-terminal HDEL retention motif), exhibits peptidyl-prolyl cis/trans isomerase (PPIase) activity on N-succinyl-Ala-Ala-Pro-Phe-p-nitroanilide substrate (inhibited by FK506), binds Ca2+ in vitro via its C-terminal EF-hand motif, and is phosphorylated in vivo. | PMID:10524204 | Biochimica et biophysica acta |
| 2001 | Low | Mouse FKBP9 contains four PPIase signature domains and two EF-hand domains, sharing overall structural organization with FKBP65 but only 66% amino acid identity, and the Fkbp9 gene maps to mouse chromosome 6 (distinct from Fkbp6 on chromosome 11). | PMID:11710534 | Molecules and cells |
| 2013 | Low | Crystal structure of human FKBP22 (FKBP14) determined at 1.9 Å resolution, which serves as a structural prototype for EF-hand-containing ER-resident FKBPs including FKBP60 (FKBP9); the EF-hand motifs form a dimeric complex with a hydrophobic cavity, while the FKBP-type domains are separated by a cleft whose active sites can catalyze isomerization of two bonds in a polypeptide chain. | PMID:24272907 | Protein science : a publication of the Protein Society |
| 2020 | Medium | FKBP9 activates p38MAPK signaling via ASK1 in glioblastoma cells; knockdown of FKBP9 activates the IRE1α-XBP1 ER stress pathway; FKBP9 expression confers resistance to ER stress inducers; ER stress inducers cause FKBP9 ubiquitination and degradation. | PMID:32111229 | Journal of experimental & clinical cancer research : CR |
| 2023 | Medium | BiP (GRP78) directly binds FKBP9 with high affinity (identified by Co-IP followed by mass spectrometry), prolongs the half-life of the FKBP9 protein, and stabilizes FKBP9 expression; FKBP9 knockout in genetically engineered mice inhibits intracranial glioblastoma formation and prolongs survival by decreasing cellular proliferation and reducing ER stress-induced CHOP-related apoptosis. | PMID:39281835 | Genes & diseases |
| 2023 | Low | FKBP9 acts as a direct target of miR-3074-3p in human dental pulp stem cells; lentiviral overexpression of FKBP9 rescues odontogenic differentiation suppressed by miR-3074-3p, establishing FKBP9 as a key downstream mediator of miR-3074-3p in odontogenic regulation. | PMID:37441553 | Journal of tissue engineering |
| 2025 | Medium | FKBP9 interacts with the KH3-4 domains of IGF2BP1 through its peptidyl-prolyl isomerase (PPIase) domain, stabilizing IGF2BP1 binding to m6A-modified MYC and PDGFB mRNAs and promoting their stability; FKBP9 depletion causes cell cycle arrest and apoptosis in hepatocellular carcinoma cells. | PMID:41281450 | JHEP reports : innovation in hepatology |
| 2026 | Low | FKBP9 enhances colon cancer cell proliferation by inhibiting ferroptosis through upregulation of GPX4 expression and stabilizing GPX4 by preventing its autophagic degradation, thereby reducing reactive oxygen species levels. | PMID:42204437 | Cancer medicine |

## Citations

- PMID:10524204
- PMID:11710534
- PMID:24272907
- PMID:32111229
- PMID:37441553
- PMID:39281835
- PMID:41281450
- PMID:42204437
