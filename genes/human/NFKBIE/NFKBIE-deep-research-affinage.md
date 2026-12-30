---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/NFKBIE
affinage_run_date: 2026-06-10T05:19:52
uniprot_accession: O00221
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 7
citation_count: 7
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for NFKBIE (human)

## Current model (mechanistic narrative)

NFKBIE encodes IκBε, a negative feedback inhibitor of the NF-κB pathway whose loss releases NF-κB-driven transcription and proliferation, particularly in B cells [PMID:27670424, PMID:32170099]. Genetic disruption of NFKBIE — through recurrent promoter mutations, truncating deletions, or function-impairing coding variants — is recurrent across B-cell malignancies and desmoplastic melanoma, and the variant rs2233434 directly enhances NF-κB activity in reporter assays, establishing IκBε as a tumor-suppressive restraint on NF-κB [PMID:26343386, PMID:27670424, PMID:23028356]. In a Nfkbie-knockout mouse model, IκBε loss is B-cell autonomous, amplifying marginal zone, B1, and germinal center B-cell populations through increased proliferation and heightened TLR-stimulated NF-κB activation, and it cooperates with mutant MYD88 to drive proliferation [PMID:32170099]. In chronic lymphocytic leukemia, loss-of-function NFKBIE mutations allow malignant B cells to be selected by microenvironmental NF-κB-activating signals, promote immune escape via PD-L1 upregulation and expansion of exhausted CD8+ T cells, and confer selective resistance to BTK inhibition by ibrutinib [PMID:38486128]. IκBε function extends beyond malignancy: it regulates SLC19A1 expression to control cellular methotrexate uptake, and its expression is post-transcriptionally upregulated by FTO-mediated m6A demethylation [PMID:26587663, PMID:41137957].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098772 molecular function regulator activity, GO:0140110 transcription regulator activity
- **localization:** *(none)*
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-168256 Immune System, R-HSA-1643685 Disease
- **partners:** NFKB1, MYD88
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2015 | Medium | Recurrent promoter mutations in NFKBIE (encoding IκBε, an NF-κB inhibitor) were identified in 14.5% of desmoplastic melanoma samples, implicating loss of NF-κB inhibition as a driver mechanism in this cancer subtype. | PMID:26343386 | Nature genetics |
| 2016 | Medium | NFKBIE encodes IκBε, a negative feedback regulator of NF-κB; truncating deletions in NFKBIE lead to loss of this inhibitory function and are associated with NF-κB deregulation in B-cell malignancies including primary mediastinal B-cell lymphoma. | PMID:27670424 | Blood |
| 2012 | Medium | Functional non-synonymous SNPs in NFKBIE (including rs2233434) enhance NF-κB activity in vitro, establishing that coding variants in IκBε affect its ability to inhibit the NF-κB pathway. | PMID:23028356 | PLoS genetics |
| 2020 | High | Nfkbie deficiency in mice leads to amplification of marginal zone B cells, expansion of B1 B-cell subsets, and expansion of germinal center B-cells through increased cell proliferation in a B-cell autonomous manner; Nfkbie-deficient B1 cells show hyperproliferation and increased NF-κB activation upon Toll-like receptor stimulation; Nfkbie deficiency cooperates with mutant MYD88 signaling to enhance B-cell proliferation in vitro. | PMID:32170099 | Blood cancer journal |
| 2016 | Medium | Knockdown of NFKBIE in a human RA synovial cell line reduces SLC19A1 mRNA (the main methotrexate membrane transporter) and decreases intracellular accumulation of MTX derivatives; overexpression of the Val194Ala mutant NFKBIE similarly decreases SLC19A1 mRNA compared to wild-type NFKBIE, indicating that IκBε regulates SLC19A1 expression and thereby controls cellular MTX uptake. | PMID:26587663 | Modern rheumatology |
| 2024 | Medium | Loss-of-function mutations in NFKBIE result in CLL cells being selected by microenvironmental NF-κB-activating signals; NFKBIE-mutated CLL cells induce immune escape through expansion of exhausted CD8+ T-cells and increased PD-L1 expression on malignant B-cells, and display selective resistance to ibrutinib (BTK inhibitor), consistent with an NF-κB–dependent survival mechanism. | PMID:38486128 | Leukemia |
| 2025 | Medium | The m6A demethylase FTO reduces m6A methylation at three specific sites in NFKBIE mRNA/transcript, thereby upregulating NFKBIE expression; dual-luciferase reporter assays showed FTO overexpression modulates wild-type but not mutant NFKBIE promoter/regulatory activity; NFKBIE overexpression partially rescues the FTO-driven oncogenic phenotypes (proliferation, migration, invasion) in TNBC cells, placing NFKBIE downstream of FTO-mediated m6A regulation. | PMID:41137957 | Clinical and experimental medicine |

## Citations

- PMID:23028356
- PMID:26343386
- PMID:26587663
- PMID:27670424
- PMID:32170099
- PMID:38486128
- PMID:41137957
