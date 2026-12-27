---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP4B
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P51164
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 9
citation_count: 8
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP4B (human)

## Current model (mechanistic narrative)

ATP4B encodes the β subunit of the gastric H+/K+-ATPase, an obligate heterodimer with the α subunit (ATP4A) that mediates active proton transport for acid secretion [PMID:25993003, PMID:32250454]. Comparative genomics across gnathostome lineages establishes ATP4B as an essential, non-redundant component of gastric acid secretion, its loss tracking convergently with secondary loss of stomach function [PMID:24307675]. Functional acid secretion requires the fully assembled pump and proper post-translational maturation: ectopic expression of ATP4A and ATP4B together (but not ATP4B alone) drives mitochondrial damage and induction of inflammatory genes IL1B, PTGS2, and TNFA, indicating that the catalytic activity of the complete complex—not the β subunit in isolation—produces these downstream effects [PMID:32250454]. Beyond the stomach, the heterodimer is expressed at luminal/apical membranes of pancreatic duct cells and of gill and renal collecting-duct ionocytes, where pharmacological pump inhibition blocks H+ transport and K+ (Rb+) absorption [PMID:25993003, PMID:32611790]. The assembled H+/K+-ATPase is the primary autoantigen of autoimmune gastritis, and peripheral clonal deletion of antigen-specific CD4+ T cells is required to maintain tolerance [PMID:17603058]. In gastric cancer, ATP4B is transcriptionally silenced by intragenic DNA hypermethylation and H3K9 hypoacetylation, and its restored expression suppresses proliferation, migration, invasion, and tumorigenicity while inducing apoptosis through quality control of mitochondrial metabolism [PMID:28281974, PMID:33111209].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005215 transporter activity, GO:0140657 ATP-dependent activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-382551 Transport of small molecules, R-HSA-168256 Immune System
- **partners:** ATP4A
- **complexes:** Gastric H+/K+-ATPase (ATP4A/ATP4B heterodimer)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2015 | Medium | The gastric H+/K+-ATPase, composed of HKα1 (ATP4A) and HKβ (ATP4B) subunits, is expressed and functional in human pancreatic duct cells (Capan-1 line and human pancreas), where it localizes to luminal membranes. Proton pump inhibitors (PPIs) inhibited recovery of intracellular pH from acidosis in Capan-1 cells, indicating the pump actively contributes to H+ transport and HCO3- secretion in the pancreatic duct. | PMID:25993003 | PloS one |
| 2017 | Medium | ATP4B expression in gastric cancer (GC) cells is silenced by intragenic DNA hypermethylation and histone H3 lysine 9 hypoacetylation near the transcriptional start site. Treatment with the DNA methyltransferase inhibitor 5-AZA or histone deacetylase inhibitor TSA restored ATP4B expression in GC cell lines; ChIP confirmed that TSA enhanced H3K9ac at the intragenic region. This silencing mechanism was specific to GC cells and was not operative in hepatocellular carcinoma or pancreatic cancer cells where ATP4B was also silenced. | PMID:28281974 | Oncology research |
| 2020 | Medium | Restoration of ATP4B expression in gastric cancer cells suppressed cell proliferation, viability, migration, invasion, and tumorigenicity, and induced apoptosis, while ATP4B silencing had opposite effects. iTRAQ-based quantitative proteomics revealed that ATP4B overexpression exerts quality control on mitochondrial metabolism and function, placing ATP4B in a pathway regulating mitochondrial metabolism and apoptosis. | PMID:33111209 | Gastric cancer |
| 2020 | Medium | The gastric H+/K+-ATPase (Atp4a/Atp4b heterodimer) is expressed in an apical ionocyte distribution in gill and kidney (collecting tubules/ducts) of Nile tilapia. Ex vivo K+ (Rb+) uptake in gill and kidney was significantly inhibited by omeprazole and SCH28080, establishing a functional role for the HKA pump in K+ absorption in these extra-gastric organs. | PMID:32611790 | The Journal of experimental biology |
| 2021 | Medium | Expression of both ATP4A and ATP4B subunits (full functional proton pump) in human hypopharyngeal FaDu cells elicited mitochondrial damage and upregulation of IL1B, PTGS2, and TNFA; expression of ATP4B alone did not produce these effects, indicating that acid secretion by the complete assembled proton pump (not the β subunit alone) drives inflammatory and potentially oncogenic molecular changes. | PMID:32250454 | The Laryngoscope |
| 2007 | Medium | The gastric H+/K+-ATPase (encoded by Atp4a and Atp4b) is the primary autoantigen of autoimmune gastritis. Extra-thymic clonal deletion of H+/K+-ATPase-specific CD4+ T cells is required to prevent disease; T cells from H+/K+-ATPase-deficient mice (antigen-inexperienced) were highly pathogenic and resistant to regulatory T cell suppression, while peripheral antigen exposure deleted autoaggressive clones and restored susceptibility to Treg suppression. | PMID:17603058 | Gastroenterology |
| 2024 | Low | In a PMM2-deficiency patient-derived gastric assembloid model, loss of PMM2 was associated with decreased glycosylation of ATP4B and impaired gastric acid secretion, indicating that proper glycosylation of the ATP4B (β) subunit is required for functional H+/K+-ATPase activity and acid secretion. | — | bioRxiv |
| 2013 | Medium | Loss of the Atp4b gene (along with Atp4a, pgc, and pga/pgc) correlates with secondary stomach loss across multiple gnathostome lineages including Holocephali, dipnoids, monotremes, and agastric teleosts, establishing ATP4B as an essential and non-redundant component of gastric acid secretion whose loss marks the absence of gastric function. | PMID:24307675 | Proceedings. Biological sciences |
| 2019 | Low | MEG3 lncRNA acts upstream of miR-181a-5p, which in turn targets ATP4B mRNA; restoration of MEG3 expression in MGC-803 gastric cancer cells inhibited migration, invasion, and proliferation and promoted apoptosis, placing ATP4B as a downstream effector in a MEG3/miR-181a-5p/ATP4B regulatory axis. | PMID:31584879 | Aging |

## Citations

- PMID:17603058
- PMID:24307675
- PMID:25993003
- PMID:28281974
- PMID:31584879
- PMID:32250454
- PMID:32611790
- PMID:33111209
