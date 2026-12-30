---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP5PO
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P48047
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

# Affinage mechanistic annotation for ATP5PO (human)

## Current model (mechanistic narrative)

ATP5PO encodes the oligomycin sensitivity-conferring protein (OSCP), a structural component of the peripheral stalk that links the F1 and F0 domains of the mitochondrial F1F0-ATP synthase (complex V), expressed ubiquitously but most strongly in muscle and heart [PMID:7490082]. Its function is required for proper complex V assembly and activity: a homozygous splice variant (c.87+3A>G) causing skipping of exon 2 reduces ATP5PO protein, destabilizes the peripheral stalk, and lowers complex V hydrolytic activity, and the exon-2-deleted protein fails to complement a yeast OSCP-null strain, establishing exon 2 as essential for function [PMID:35621276, PMID:40913360]. This loss of function underlies a mitochondrial disorder presenting as Leigh-like disease in affected patients [PMID:35621276, PMID:40913360]. ATP5PO activity is tuned by post-translational modification: SIRT3 binds and deacetylates ATP5PO at K162 in cardiomyocytes to limit mitochondrial damage [PMID:41233904], and HDAC2-regulated crotonylation at K51 controls ATP5PO protein stability and downstream phospholipid metabolism under chronic stress [PMID:38645677]. Balanced ATP5PO expression is also required for enteric nervous system development, where it acts genetically in the RET pathway, with both loss and overexpression compromising neuronal differentiation and mitochondrial ATP production [PMID:38128843].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005198 structural molecule activity
- **localization:** GO:0005739 mitochondrion
- **pathway (Reactome):** R-HSA-1430728 Metabolism
- **partners:** SIRT3, HDAC2
- **complexes:** mitochondrial ATP synthase (complex V)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1995 | Medium | ATP5PO (OSCP subunit) was cloned and identified as a key structural component of the stalk of the mitochondrial F1F0-ATP synthase, encoded on chromosome 21q22.1-q22.2, with >80% amino acid identity to bovine and murine OSCP subunits, and expressed in all human tissues, most strongly in muscle and heart. | PMID:7490082 | Genomics |
| 2022 | High | A homozygous splice variant (c.87+3A>G) in ATP5PO causing skipping of exon 2 results in decreased ATP5PO protein, defective complex V assembly with markedly reduced peripheral stalk proteins, and reduced complex V hydrolytic activity in patient fibroblasts; expression of the exon-2-deleted human ATP5PO in yeast deleted for its homolog (yATP5) failed to rescue oxidative phosphorylation-dependent growth, demonstrating that exon 2 is required for protein function. | PMID:35621276 | Journal of inherited metabolic disease |
| 2022 | Medium | CLDN10 overexpression upregulates acetylation and expression levels of ATP5PO (ATP5O), leading to mitochondrial dysfunction with increased ROS, increased NDUFS2/SDHB/Cleaved-Caspase 3/E-cadherin, and decreased mitochondrial membrane potential; knockdown of ATP5O in CLDN10-overexpressing cells reverses these effects, placing ATP5O downstream of CLDN10 in regulating mitochondrial function and suppressing ccRCC growth and metastasis. | PMID:35414767 | International journal of biological sciences |
| 2022 | Medium | Under chronic stress, ATP5O K51 crotonylation is decreased due to HDAC2 hyperphosphorylation at S424 (which enhances HDAC2 decrotonylation activity); this reduction in ATP5O crotonylation causes decreased gross ATP5O protein levels and downregulated phospholipid metabolism. Correcting HDAC2 hyperphosphorylation restored ATP5O levels and partially rescued phospholipid metabolism. | PMID:38645677 | Research (Washington, D.C.) |
| 2023 | Medium | ATP5PO overexpression in zebrafish caused a significant reduction in enteric nervous system (ENS) cells; in vitro, overexpression paradoxically reduced ATP5PO protein levels, impaired neuronal differentiation, and reduced mitochondrial ATP production in a neuroblastoma cell line. Genetic epistasis was demonstrated between ATP5PO and ret (the principal Hirschsprung disease gene), establishing ATP5PO as a regulator of ENS development acting in the same pathway as RET. | PMID:38128843 | Biochimica et biophysica acta. Molecular basis of disease |
| 2025 | High | SIRT3 deacetylates ATP5O at the K162 site in primary mouse cardiomyocytes; deacetylation mimics decreased mitochondrial damage while acetylation mimics promoted mitochondrial damage. CVB-D upregulates SIRT3 expression, which increases ATP5O acetylation (at K162) and enhances mitochondrial function. ATP5O knockout inhibited the protective effects of SIRT3 overexpression in DCM, establishing SIRT3 as a writer and K162 as a functional acetylation site on ATP5O. | PMID:41233904 | Chinese medicine |
| 2025 | Medium | A homozygous splice variant (c.87+3A>G) in ATP5PO in a patient caused approximately 35% of normal ATPase enzyme activity in fibroblasts (relative to citrate synthase), providing functional evidence that ATP5PO is required for complex V assembly and function. | PMID:40913360 | American journal of medical genetics. Part A |

## Citations

- PMID:35414767
- PMID:35621276
- PMID:38128843
- PMID:38645677
- PMID:40913360
- PMID:41233904
- PMID:7490082
