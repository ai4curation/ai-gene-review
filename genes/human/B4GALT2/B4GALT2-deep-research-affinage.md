---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/B4GALT2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: O60909
self_evaluation_pairwise: win
faith_pct: 85.71428571428571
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

# Affinage mechanistic annotation for B4GALT2 (human)

## Current model (mechanistic narrative)

B4GALT2 is a UDP-galactose:beta-N-acetylglucosamine beta-1,4-galactosyltransferase that adds galactose to N-glycans in a protein- and site-specific manner distinct from its paralog B4GALT1 [PMID:9405390, PMID:30017654]. Direct enzymatic reconstitution of soluble secreted constructs confirmed genuine galactosyltransferase activity, and the gene shares conserved sequence motifs and an identical genomic organization with B4GALT1 [PMID:9405390]. Engineered cells expressing only B4GALT2 galactosylate different glycoprotein substrates (e.g., erythropoietin versus a diamine-oxidase Fc-fusion) to differing extents, establishing intrinsic substrate selectivity [PMID:30017654]. Its expression is transcriptionally controlled by NFκB1 in a PI3K-dependent, mTOR-independent manner [PMID:28157400] and by ZNF30 in colorectal cancer [PMID:41965932]. Functionally, B4GALT2 N-glycosylates MUC20, and the glycosylated MUC20 engages Siglec-7 on macrophages to drive M2 polarization and immune evasion, with the ZNF30/B4GALT2/MUC20 axis promoting tumor growth and metastasis [PMID:41965932]. Cancer-associated mutations in colorectal cancer alter B4GALT2 localization, post-translational modification, enzymatic activity, and the migratory potential of carcinoma cells, contributing to aberrant glycosylation [PMID:27004849]. A coding variant (c.909C>T) is associated with platelet reactivity in clopidogrel-treated patients, consistent with a role in platelet surface glycoprotein processing [PMID:27213804].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity, GO:0140096 catalytic activity, acting on a protein
- **localization:** *(none)*
- **pathway (Reactome):** R-HSA-392499 Metabolism of proteins, R-HSA-168256 Immune System
- **partners:** MUC20
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1997 | High | B4GALT2 (beta4Gal-T2) encodes a functional UDP-galactose:beta-N-acetylglucosamine beta-1,4-galactosyltransferase. Soluble secreted constructs expressed in the baculovirus system demonstrated genuine galactosyltransferase enzymatic activity. The gene shares conserved sequence motifs and cysteine residues with B4GALT1 that are important for function, and has an identical genomic organization to B4GALT1. | PMID:9405390 | The Journal of biological chemistry |
| 2018 | High | In Chinese Hamster Ovary cells, B4GALT2 contributes to N-glycan galactosylation of specific proteins in a protein- and site-specific manner. Triple-deletion cell lines expressing only B4GALT2 showed that its contribution to galactosylation differed between erythropoietin and diamine-oxidase Fc-fusion proteins, demonstrating substrate specificity distinct from B4GALT1. | PMID:30017654 | Journal of biotechnology |
| 2016 | High | Cancer-associated mutations in B4GALT2 found in colorectal cancer cell lines markedly alter protein localization, post-translational modification, enzymatic activity, and/or the migratory potential of colon carcinoma cells, demonstrating that B4GALT2 mutations are functionally deleterious and contribute to aberrant glycosylation in CRC. | PMID:27004849 | Scientific reports |
| 2016 | Medium | The B4GALT2 c.909C>T variant is associated with lower on-treatment platelet reactivity in clopidogrel-treated patients, suggesting B4GALT2 influences clopidogrel sensitivity through atypical cell-surface glycoprotein processing and platelet adhesion. B4GALT2 is expressed in platelets. | PMID:27213804 | Clinical pharmacology and therapeutics |
| 2017 | Medium | NFκB1 transcriptionally activates B4GALT2 expression in bovine mammary epithelial cells (BMECs). Chromatin immunoprecipitation showed that methionine and estrogen triggered NFκB1 binding to the B4GALT2 gene promoter. This regulation is dependent on PI3K but not mTOR signaling. | PMID:28157400 | DNA and cell biology |
| 2021 | Medium | In medaka embryos, b4galt2 is essential for proper embryogenesis. siRNA knockdown and RNA overexpression (gain-of-function) experiments confirmed its requirement for normal development. b4galt2 is expressed mainly in the head region, and silver nanocolloid exposure enhances b4galt2 expression accompanied by altered glycan synthesis and embryonic deformities. | PMID:34543669 | Toxicology and applied pharmacology |
| 2022 | Medium | Atractylenolide-1 inhibits B4GALT2 expression in the colon of colitis mice, and overexpression of B4GALT2 reversed the therapeutic effect of atractylenolide-1, placing B4GALT2 as a target through which atractylenolide-1 regulates fructose/galactose-related metabolism and intestinal flora composition. | PMID:35114452 | Phytomedicine |
| 2026 | Medium | ZNF30 transcriptionally activates B4GALT2 expression in colorectal cancer cells. B4GALT2 mediates N-glycosylation of MUC20, and the glycosylated MUC20 interacts with Siglec-7 on macrophages to induce M2 polarization, promoting immune evasion. In vivo experiments confirmed that the ZNF30/B4GALT2/MUC20 axis promotes CRC growth and metastasis. | PMID:41965932 | Communications biology |
| 2018 | Low | The B4GALT2 c.909C>T variant is an independent predictor of on-treatment platelet reactivity (P2RY12-specific VASP phosphorylation and agonist-induced platelet aggregation) in a non-selected cohort of 174 clopidogrel-treated patients, replicating the finding from exome sequencing studies. | PMID:30020015 | Pharmacogenomics |

## Citations

- PMID:27004849
- PMID:27213804
- PMID:28157400
- PMID:30017654
- PMID:30020015
- PMID:34543669
- PMID:35114452
- PMID:41965932
- PMID:9405390
