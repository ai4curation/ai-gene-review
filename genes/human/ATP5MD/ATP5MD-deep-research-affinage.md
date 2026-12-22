---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP5MD
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q96IX5
self_evaluation_pairwise: win
faith_pct: 100.0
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

# Affinage mechanistic annotation for ATP5MD (human)

## Current model (mechanistic narrative)

ATP5MK encodes DAPIT (USMG5), a small single-transmembrane subunit of the mitochondrial ATP synthase (Complex V) that is required to maintain the ATP synthase population in mitochondria and to support maximal mitochondrial ATP synthesis [PMID:21345788]. Loss of DAPIT depletes the mitochondrial ATP synthase pool and reduces ATP synthesis without changing the transcription of the catalytic α- and β-subunits, indicating a post-transcriptional role in assembling or stabilizing the complex [PMID:21345788]. Mechanistically, DAPIT is specifically required for dimerization of Complex V: a disease-associated splice-site mutation that eliminates DAPIT protein reduces CV dimer abundance and ATP synthesis while leaving monomeric CV intact, and re-expression of wild-type USMG5 restores both dimerization and ATP production [PMID:29917077]. The dependence of glucose-driven ATP production and mitochondrial biogenesis on DAPIT in metabolically active cells underscores its role as a determinant of ATP synthase efficiency [PMID:32664368]. Homozygous loss-of-function splice variants in ATP5MK cause autosomal recessive mitochondrial Complex V deficiency presenting as Leigh syndrome / neurodegenerative disease, establishing DAPIT as the causative gene through impaired CV dimerization [PMID:29917077, PMID:40014158]. DAPIT additionally localizes to lysosomes, raising the possibility that it is a shared component of mitochondrial and lysosomal proton pumps [PMID:22688299], though this lysosomal function has not been functionally characterized in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005198 structural molecule activity
- **localization:** GO:0005739 mitochondrion, GO:0005764 lysosome
- **pathway (Reactome):** R-HSA-1430728 Metabolism
- **partners:** *(none)*
- **complexes:** Mitochondrial ATP synthase (Complex V)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2001 | Low | DAPIT (encoded by ATP5MK/USMG5) was identified as a novel 58-amino-acid protein with one putative transmembrane domain that is down-regulated in insulin-sensitive tissues (skeletal muscle, myocardium) in streptozotocin-induced diabetic rats, but not in insulin-insensitive brain, establishing its differential tissue expression pattern. | PMID:11757806 | Acta diabetologica |
| 2011 | High | Knockdown of DAPIT in HeLa cells causes loss of ATP synthase population in mitochondria, reduced mitochondrial ATP synthesis activity, slower growth in normal medium, and poorer viability in glucose-free medium, with no change in mRNA levels of ATP synthase α- and β-subunits, demonstrating that DAPIT is required for maintaining the ATP synthase population in mitochondria. | PMID:21345788 | The Journal of biological chemistry |
| 2012 | Medium | DAPIT protein is localized to mitochondria (confirming its role as an ATP synthase subunit) and also to lysosomes of HUVEC and HEK293T cells, suggesting it may be a component of both mitochondrial F-ATPase and lysosomal V-ATPase. | PMID:22688299 | European journal of histochemistry : EJH |
| 2015 | Medium | DAPIT over-expression in HEK293T cells decreased mtDNA content and mitochondrial mass, saturated the respiratory chain by decreasing H+-ATP synthase activity, increased mitochondrial membrane potential and superoxide levels, translocated HIF1α and β-catenin to the nucleus, increased glucose consumption and lactate production, and induced an epithelial-to-mesenchymal (EMT)-like transition with G1 cell cycle arrest. | PMID:26161955 | PloS one |
| 2017 | Medium | Knockdown of zebrafish z-usmg5 (ortholog of USMG5/ATP5MK encoding DAPIT) using morpholino oligonucleotides caused enlarged pericardial sac and atrial areas, reduced ventricular fractional shortening, upregulated natriuretic peptide expression, and downregulated calcium signalling pathway genes, demonstrating a role of DAPIT in cardiac energy metabolism and heart failure. | PMID:29234032 | Scientific reports |
| 2018 | High | A homozygous splice-site mutation (c.87+1G>C) in USMG5 (ATP5MK) in Ashkenazi Jewish patients with Leigh syndrome produces a truncated transcript lacking exon 3, resulting in undetectable USMG5/DAPIT protein, reduced CV dimer expression, and reduced ATP synthesis rate without altering monomeric CV expression. Rescue with wild-type USMG5 cDNA restored protein, increased CV dimerization, and enhanced ATP production, establishing DAPIT as required for mitochondrial complex V dimerization. | PMID:29917077 | Human molecular genetics |
| 2020 | Medium | In pancreatic β-cells (INS-1E), DAPIT mRNA and protein expression are sensitive to glucose levels; silencing DAPIT abolished the glucose-induced ATP increment (only 6% of ATP rise retained), reduced the phosphorylating/non-phosphorylating respiration ratio, and partially reduced mtDNA copy number increment, demonstrating that adequate DAPIT expression is required for maximum ATP synthesis efficiency and mitochondrial biogenesis in response to elevated glucose. | PMID:32664368 | Biomolecules |
| 2025 | Low | A novel homozygous splice donor variant (c.87+1G>A) in ATP5MK was identified by exome sequencing in four siblings with Mitochondrial Complex V (ATP synthase) deficiency nuclear type 6 (MC5DN6), presenting with neurodegenerative disease and intellectual disability, confirming the pathogenic role of ATP5MK loss-of-function mutations in this disorder. | PMID:40014158 | Neurogenetics |

## Citations

- PMID:11757806
- PMID:21345788
- PMID:22688299
- PMID:26161955
- PMID:29234032
- PMID:29917077
- PMID:32664368
- PMID:40014158
