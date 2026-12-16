---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP4A
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P20648
self_evaluation_pairwise: tie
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

# Affinage mechanistic annotation for ATP4A (human)

## Current model (mechanistic narrative)

ATP4A encodes the catalytic α-subunit of the gastric H+/K+-ATPase required for gastric acid secretion and normal gastric mucosal homeostasis [PMID:16048577]. Loss of α-subunit function produces achlorhydria with progressive gastric hyperplasia, mucocystic and intestinal metaplasia, and upregulation of growth and stem/progenitor markers in knockout mice [PMID:16048577], and the α-subunit is necessary for the proper acid-secretory ultrastructure of oxynticopeptic cells (intact tubulovesicular system) and for the transcriptional coordination of downstream ion transporters such as kcne2, clcn2, cftr, and slc4a2b [PMID:40372704]. In humans, a homozygous transmembrane-domain missense mutation (p.Arg703Cys) abolishes proton liberation into the gastric lumen, causing achlorhydria and hypergastrinemia that drives type I gastric neuroendocrine tumor formation [PMID:25678551]. ATP4A is epigenetically silenced in gastric cancer by intragenic CpG methylation, reversible by demethylating agents with concomitant DNMT1 downregulation [PMID:31884095], and its loss in vivo activates PI3K/AKT/mTOR/HIF-1α signaling consistent with a Warburg metabolic shift [PMID:31904088]. Beyond the stomach, ATP4A acts upstream of Wnt/β-catenin signaling to induce Foxj1 and drive motile ciliogenesis: in Xenopus left-right development it is required for cilia polarization, leftward flow, and Foxj1 induction at the gastrocoel roof plate [PMID:22832275], and in the mucociliary epidermis it is required for Foxj1 and myb expression, apical actin formation, basal body docking, and secretory cell specification [PMID:25848696]. In bile-acid-stimulated epithelial cells, ATP4A is upregulated downstream of TGR5/JAK2/STAT3 signaling to promote proliferation and migration [PMID:41320587].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005215 transporter activity, GO:0140657 ATP-dependent activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-382551 Transport of small molecules, R-HSA-162582 Signal Transduction
- **partners:** *(none)*
- **complexes:** gastric H+/K+-ATPase

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2012 | Medium | ATP4a is required for Wnt/β-catenin-regulated Foxj1 induction and Wnt/PCP-dependent cilia polarization in Xenopus left-right development. Gene knockdown or pharmacological inhibition of ATP4 compromised leftward flow, reduced cilia number and length at the gastrocoel roof plate (GRP), and downregulated Foxj1 in the superficial mesoderm from which the GRP develops. | PMID:22832275 | Cell reports |
| 2015 | Medium | ATP4a and canonical Wnt signaling are required in the Xenopus mucociliary epidermis for Foxj1 expression downstream of ciliated cell fate specification; ATP4a is also necessary in multiciliated cells for myb expression, apical actin formation, basal body docking and alignment. Furthermore, ATP4-dependent Wnt/β-catenin signaling is a prerequisite for foxa1-mediated specification of small secretory cells. Pharmacological inhibition of ATP4 in the mature epithelium caused loss of multiciliated cells and impaired mucociliary clearance. | PMID:25848696 | Developmental biology |
| 2005 | High | Mice lacking the H/K-ATPase α-subunit (Atp4a−/−) are achlorhydric and develop progressive gastric hyperplasia, mucocystic metaplasia, incomplete intestinal metaplasia, and upregulation of growth factors (TFF3, osteopontin, CD44, chromogranin A, RegIIIγ/δ) without histological neoplasia, establishing that Atp4a is required for gastric acid secretion and normal gastric mucosal homeostasis in vivo. | PMID:16048577 | Journal of gastroenterology and hepatology |
| 2015 | Medium | A homozygous missense mutation in ATP4A (p.Arg703Cys) in the 14th exon, located in a transmembrane domain, prevents proton liberation from parietal cells into the gastric lumen, causing achlorhydria and hypergastrinemia that drives type I gastric neuroendocrine tumor formation. | PMID:25678551 | Human molecular genetics |
| 2019 | Medium | Atp4a expression is silenced in gastric cancer cells and tumor tissue by intragenic DNA methylation (in exons 9–14, CpG-rich region); pharmacological demethylation with 5-aza-CdR or 18β-glycyrrhetinic acid reactivates Atp4a concomitant with DNMT1 downregulation, identifying intragenic CpG methylation as the epigenetic mechanism suppressing Atp4a in gastric cancer. | PMID:31884095 | Life sciences |
| 2020 | Medium | Atp4a−/− mice develop parietal cell atrophy, intestinal metaplasia with elevated MUC2, increased AMACR and Ki-67 in dysplastic areas, elevated p53, and activation of PI3K/AKT/mTOR/HIF-1α/LDHA/SIRT6 signaling, linking loss of H+/K+-ATPase α-subunit function to activation of the Warburg effect via PI3K/AKT/mTOR pathway. | PMID:31904088 | Bioscience reports |
| 2025 | High | CRISPR-Cas9 knockout of atp4a in Astyanax mexicanus fish produces achlorhydric animals in which: (1) HKA-β-subunit transcript and protein remain unaltered despite absence of α-subunit protein; (2) pepsinogen (pga, pgc), kcne2, kcc4, and clcn2 transcript levels are reduced; (3) cftr and slc4a2b transcript levels are increased; and (4) gastric gland lumen is dilated and oxynticopeptic cells have large cytoplasmic inclusions with a less-developed tubulovesicular system, demonstrating that the α-subunit is required for normal acid-secretory ultrastructure and transcriptional coordination of downstream ion transporters. | PMID:40372704 | American journal of physiology. Gastrointestinal and liver physiology |
| 2025 | Medium | Deoxycholic acid (DCA) activates the TGR5/JAK2/STAT3 signaling axis to upregulate ATP4A expression in vocal fold leukoplakia (VFL) epithelial cells, promoting their proliferation and migration; ATP4A knockdown reverses DCA-induced proliferation and migration, placing ATP4A downstream of TGR5/JAK2/STAT3 in this bile acid-driven signaling pathway. | PMID:41320587 | Journal of voice : official journal of the Voice Foundation |
| 2013 | Low | Homology modeling of the ATP4A α-subunit identified inhibitor-binding amino acid active pockets; molecular docking showed that omeprazole and rabeprazole have strong binding interactions with the modeled α-subunit, and a gene regulatory network for ATP4A interactions with proteins involved in ion channel regulation was constructed. | PMID:24432139 | Systems and synthetic biology |

## Citations

- PMID:16048577
- PMID:22832275
- PMID:24432139
- PMID:25678551
- PMID:25848696
- PMID:31884095
- PMID:31904088
- PMID:40372704
- PMID:41320587
