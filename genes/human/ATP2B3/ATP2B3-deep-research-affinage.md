---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP2B3
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q16720
self_evaluation_pairwise: win
faith_pct: 83.33333333333333
n_discoveries: 12
citation_count: 12
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP2B3 (human)

## Current model (mechanistic narrative)

ATP2B3 (PMCA3) is a plasma membrane Ca2+-ATPase that actively extrudes cytosolic Ca2+ to maintain Ca2+ homeostasis, with prominent roles in neuronal and adrenal cells [PMID:27035656, PMID:7770003]. In neurons it is expressed primarily in cell processes, where it shapes Ca2+ handling: its loss accelerates differentiation and triggers compensatory upregulation of other Ca2+ transporters (PMCA1, PMCA4, SERCA), and it regulates Ca2+ specifically in sub-plasma membrane microdomains [PMID:7770003, PMID:22921123, PMID:36207321]. Pump activity is negatively regulated by 14-3-3epsilon (and 14-3-3zeta) through phosphorylation-independent binding that blunts the cell's ability to restore basal Ca2+ after a transient [PMID:18029012]. Loss-of-function somatic mutations clustered in the transmembrane domain — including in-frame deletions/indels such as Leu425_Val426del and K416_F418delinsN — impair Ca2+ export, elevate basal intracellular Ca2+, and produce a Na+-dependent depolarizing current; this drives upregulation of aldosterone synthase (CYP11B2) and its regulator NR4A2, accounting for autonomous aldosterone secretion in aldosterone-producing adenomas [PMID:23416519, PMID:24082052, PMID:27035656, PMID:34572956]. Germline mutations in the catalytic P-domain (G733R) and adjacent to the calmodulin-binding region (E1081Q) impair Ca2+ handling, with the E1081Q effect dependent on the b splice variant, linking PMCA3 dysfunction to cerebellar ataxia [PMID:28807751, PMID:36207321]. Knockdown of ATP2B3 also confers resistance to erastin-induced ferroptosis through the P62-KEAP1-NRF2-HO-1 axis [PMID:37298147].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0005215 transporter activity, GO:0016787 hydrolase activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** *(none)*
- **partners:** YWHAE, YWHAZ
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2013 | Medium | Somatic hotspot mutations in ATP2B3 (encoding plasma membrane Ca2+-ATPase 3) were identified in aldosterone-producing adenomas (APAs). Electrophysiological ex vivo studies on primary adrenal adenoma cells provided evidence for inappropriate depolarization of cells with ATP2B3 alterations, consistent with loss of normal Ca2+ pump function driving autonomous aldosterone secretion. | PMID:23416519 | Nature genetics |
| 2013 | Medium | Somatic ATP2B3 mutations in APAs lead to upregulation of CYP11B2 (aldosterone synthase) gene expression. Overexpression of ATP2B3 mutants in HAC15 adrenal cells resulted in increased CYP11B2 and its transcriptional regulator NR4A2 expression. | PMID:24082052 | Hypertension (Dallas, Tex. : 1979) |
| 2016 | High | The APA-associated ATP2B3 Leu425_Val426del mutation causes: (1) reduced Ca2+ export due to loss of physiological pump function; (2) elevated basal intracellular Ca2+ and increased Ca2+ influx; (3) a Na+-dependent inward current that strongly depolarizes the plasma membrane. These effects collectively increase aldosterone synthase (CYP11B2) mRNA expression and enhance aldosterone production. | PMID:27035656 | Endocrinology |
| 2007 | High | The 14-3-3epsilon protein interacts with PMCA3 (ATP2B3) in a phosphorylation-independent manner, and this interaction inhibits PMCA3 pump activity. Co-expression of 14-3-3epsilon with PMCA3 in CHO cells substantially decreased the ability of cells to restore basal Ca2+ concentration following an InsP3-induced Ca2+ transient. The 14-3-3zeta isoform also interacted with PMCA3. | PMID:18029012 | Cell calcium |
| 1995 | Medium | PMCA3 protein is expressed in rat brain neurons and is localized primarily in cell processes (granule cell processes in cerebellum, dendritic fields in hippocampus CA1), with the translated protein having an observed molecular mass of ~135 kDa as predicted from molecular cloning. | PMID:7770003 | Brain research. Molecular brain research |
| 1994 | Medium | ATP2B3 (PMCA isoform 3) was mapped to human chromosome Xq28 by fluorescence in situ hybridization (FISH), somatic cell hybrid analysis, and genetic linkage analysis. | PMID:8187550 | Cytogenetics and cell genetics |
| 2017 | Medium | A novel PMCA3 G733R substitution in the catalytic P-domain impairs the pump's ability to control cellular Ca2+ handling under both basal and stimulated conditions. Homology modeling and molecular dynamics revealed that the mutated residue maintains the correct 3D configuration of the local pump structure. | PMID:28807751 | Biochimica et biophysica acta. Molecular basis of disease |
| 2022 | Medium | The ataxia-linked PMCA3 E1081Q mutation (immediately upstream of the calmodulin-binding domain) shows a splicing variant-dependent effect: in the full-length b variant it abolishes the pump's capacity to reduce sub-plasma membrane [Ca2+], while in the truncated a variant it selectively increases Ca2+ extrusion activity in sub-plasma membrane microdomains. | PMID:36207321 | Cell death & disease |
| 2012 | Medium | Downregulation of PMCA3 in PC12 cells accelerates dibutyryl-cAMP-induced neuronal differentiation and results in longer neurites, altered expression of voltage-dependent Ca2+ channels (VDCCs), and compensatory upregulation of PMCA1, PMCA4, and SERCA, indicating that PMCA3 participates in the control of neuronal Ca2+ handling machinery and differentiation. | PMID:22921123 | Cell calcium |
| 2023 | Medium | ATP2B3 knockdown in HT-22 cells alleviates erastin-induced ferroptosis by acting through the P62-KEAP1-NRF2-HO-1 pathway: knockdown reversed upregulation of P62, NRF2, HO-1, NQO1 and downregulation of KEAP1 induced by erastin, and reduced ROS production. HO-1 overexpression reversed the protective effect of ATP2B3 inhibition, confirming pathway placement. | PMID:37298147 | International journal of molecular sciences |
| 2021 | Medium | A novel ATP2B3 K416_F418delinsN somatic mutation causes a functional defect: HAC15 adrenal cells transfected with this mutant showed increased CYP11B2 expression and increased aldosterone production. | PMID:34572956 | Cancers |
| 2011 | Low | Suppression of PMCA3 in GH3 cells increased GAD65 expression, indicating that PMCA3 activity modulates GABA synthesis machinery in pituitary cells. | PMID:21798237 | Biochemical and biophysical research communications |

## Citations

- PMID:18029012
- PMID:21798237
- PMID:22921123
- PMID:23416519
- PMID:24082052
- PMID:27035656
- PMID:28807751
- PMID:34572956
- PMID:36207321
- PMID:37298147
- PMID:7770003
- PMID:8187550
