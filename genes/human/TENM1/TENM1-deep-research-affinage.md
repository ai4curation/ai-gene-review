---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/TENM1
affinage_run_date: 2026-06-10T10:51:54
uniprot_accession: Q9UKZ4
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 6
citation_count: 5
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for TENM1 (human)

## Current model (mechanistic narrative)

TENM1 (ODZ1) is a type II transmembrane protein that functions both as a regulator of tumor cell invasion and in olfactory neural connectivity [PMID:27641332, PMID:27040985]. In glioblastoma stem-like cells, TENM1 is cleaved by signal peptide peptidase-like 2a (SPPL2a) upon differentiation, releasing an intracellular fragment that translocates to the nucleus and drives cytoskeletal remodelling and invasion in vitro and in vivo [PMID:27641332]. The nuclear fragment activates a Myc-dependent E-box transcriptional program that upregulates RhoA expression and activity, which in turn activates ROCK to promote invasion [PMID:27641332]. TENM1 transcription is induced by HIF2α under hypoxia through defined HIF consensus sites in its promoter [PMID:35054927], and it is directly repressed by miR-486 binding to its 3′UTR, with miR-486 restoration suppressing proliferation, invasion, and migration via ERK/Akt signaling and EMT in papillary thyroid carcinoma [PMID:31646573]. In vivo, Tenm1 knockout and point-mutant mice display altered odor localization and aversive odor sensing, consistent with a role in olfactory synaptic partner-matching [PMID:27040985].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity
- **localization:** GO:0005886 plasma membrane, GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-1643685 Disease, R-HSA-162582 Signal Transduction
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2016 | High | ODZ1/TENM1, a type II transmembrane protein, undergoes proteolytic cleavage by signal peptide peptidase-like 2a (SPPL2a) upon differentiation of glioblastoma stem-like cells, releasing an intracellular fragment that translocates to the nucleus and promotes cytoskeletal remodelling and invasion of GBM cells both in vitro and in vivo. | PMID:27641332 | Oncogene |
| 2016 | High | The nuclear intracellular fragment of ODZ1/TENM1 activates a transcriptional pathway via the E-box binding Myc protein, upregulating RhoA expression and activity, which subsequently activates ROCK to drive GBM cell invasion. | PMID:27641332 | Oncogene |
| 2016 | Medium | TENM1 plays a role in olfaction: Tenm1 knockout mice (Tenm1−/−) and point-mutated Tenm1(A/A) mice showed an altered ability to locate a buried food pellet, and Tenm1(A/A) mice displayed an altered ability to sense aversive odors, consistent with a function in olfactory synaptic partner-matching. | PMID:27040985 | Clinical genetics |
| 2016 | Low | TENM1 expression in the mid-secretory endometrium is directly regulated downstream of the EMX2 transcription factor; in infertile women with Müllerian duct anomaly (partially septate uterus), EMX2 and TENM1 mRNA and protein levels were both significantly elevated compared to controls, placing TENM1 as a downstream target of the HOXA10–EMX2 axis in the endometrium. | PMID:26896429 | Reproductive biomedicine online |
| 2022 | Medium | HIF2α transcriptionally upregulates ODZ1/TENM1 in glioblastoma stem cells under hypoxia: HIF2α knockdown by siRNA downregulated ODZ1 expression, and a HIF consensus binding site (GCGTG) 1358 bp from the TENM1 transcription start site and a HIF-like site (CCGTG) 826 bp from the TSS were identified; luciferase reporter assays confirmed that HIF stabilization increased ODZ1 promoter activity. | PMID:35054927 | International journal of molecular sciences |
| 2019 | Medium | TENM1 is a direct functional target of miR-486 in papillary thyroid carcinoma cells: miR-486 restoration suppressed TENM1 expression and inhibited cell proliferation, invasion, and migration via modulation of ERK and Akt signaling pathways and epithelial-mesenchymal transition; dual-luciferase reporter assay confirmed direct binding of miR-486 to TENM1 3′UTR. | PMID:31646573 | European review for medical and pharmacological sciences |

## Citations

- PMID:26896429
- PMID:27040985
- PMID:27641332
- PMID:31646573
- PMID:35054927
