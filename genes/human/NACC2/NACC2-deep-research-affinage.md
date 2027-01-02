---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/NACC2
affinage_run_date: 2026-06-10T05:19:52
uniprot_accession: Q96BF6
self_evaluation_pairwise: tie
faith_pct: 100.0
n_discoveries: 5
citation_count: 5
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for NACC2 (human)

## Current model (mechanistic narrative)

NACC2 is a BTB-domain-containing nuclear protein that functions in transcriptional and cell-fate regulation and is co-opted in oncogenic gene fusion [PMID:38935636, PMID:40707718]. Its BTB domain mediates self-association: when fused to NTRK2 in the oncogenic NACC2-NTRK2 fusion found in pediatric glioblastoma, the BTB domain drives multimerization that is required for NTRK2 kinase activation and downstream MAPK, JAK/STAT, and PLCγ1 signaling, with mutations in the BTB charged pocket or monomer core abrogating this activity [PMID:38935636]. Endogenous NACC2 regulates the HDM2/TP53/RB axis in lung epithelial cells; loss of NACC2, including via LINE-1 retrotransposon insertion at the locus, de-represses HDM2 and lowers steady-state p53 and RB while elevating EGFR and LINE-1 ORF1p, identifying NACC2 as a tumor-suppressive node in malignant transformation [PMID:40707718]. NACC2 is also a direct miR-132 target whose levels rise upon miR-132 deficiency, linking it to inflammatory signaling and the early differentiation of adult neural stem cells toward astrocytes and neurons, and it marks reactive astrocytes around amyloid plaques [PMID:39256511]. Beyond these contexts, no further mechanistic detail on NACC2 has been characterized in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity
- **localization:** GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-1643685 Disease
- **partners:** NTRK2
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2024 | High | The BTB domain of NACC2, when fused to NTRK2 (as NACC2-NTRK2 oncogenic fusion), drives multimerization that is required for NTRK2 kinase domain activation and downstream signaling (MAPK, JAK/STAT, PLCγ1). Mutations disrupting the charged pocket or monomer core of the BTB domain significantly reduce kinase activity and downstream signaling. Removal of the transmembrane helix from the NTRK2 portion enhances fusion protein stability and increases activity, explaining oncogenicity of a distinct isoform seen in pediatric glioblastoma. | PMID:38935636 | PloS one |
| 2024 | Low | The BTB domains of NACC2 (and NACC1) are predicted to form dynamic filaments similar to those experimentally demonstrated for ZBTB8A and ZBTB18, where BTB-domain filamentation supports clustering into dynamic nuclear foci and contributes to transcriptional repression. Crystal structures of ZBTB8A and ZBTB18 BTB filaments were solved and concentration-dependent higher-order assemblies demonstrated; NACC2 BTB was computationally predicted to behave similarly. | PMID:38996459 | Molecular cell |
| 2024 | Medium | NACC2 is a direct target of miR-132 in adult neural stem cells (NSCs). miR-132 deficiency in mouse hippocampus increases Nacc2 expression and induces inflammatory signaling in adult NSCs. miR-132-dependent regulation of NACC2 is involved in the initial stages of human NSC differentiation towards astrocytes and neurons; however, NACC2 function in astrocytic maturation later becomes uncoupled from miR-132. NACC2 is present in reactive astrocytes surrounding amyloid plaques in mouse and human Alzheimer's disease hippocampus, and NACC2 levels anticorrelate with miR-132 levels in AD and upon induction of inflammation. | PMID:39256511 | Scientific reports |
| 2023 | Medium | miR-199a-3p directly targets NACC2 (validated by dual-luciferase reporter assay). NACC2 expression is elevated in H2O2-injured cardiomyocyte models, and this elevated NACC2 prevents miR-199a-3p-induced proliferation promotion in injured cardiomyocytes. | PMID:37033393 | International journal of clinical and experimental pathology |
| 2025 | Medium | LINE-1 retrotransposon insertion into the NACC2 locus reduces NACC2 mRNA and protein levels, which is associated with constitutive increases in HDM2 and TP53α mRNAs, aberrant expression of TP53β/γ isoforms, decreased steady-state p53 and RB proteins, and increased EGFR and LINE-1 ORF1p. Silencing of NACC2 in TP53 wild-type and TP53-null lung cancer cell lines recapitulated these changes, establishing NACC2 as a regulator of the HDM2/TP53/RB axis. Stable HDM2 overexpression increased LINE-1 ORF1p, suggesting a feedback loop. | PMID:40707718 | NPJ precision oncology |

## Citations

- PMID:37033393
- PMID:38935636
- PMID:38996459
- PMID:39256511
- PMID:40707718
