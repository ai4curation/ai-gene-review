# Tb-TrpRS1 (Tb927.3.5580, Q580R7)

## 2026-12-31 — compartment-specific tRNA charging

Charrière et al. identify Tb927.3.5580 as Tb-TrpRS1 and Tb927.8.2240 as Tb-TrpRS2. The UniProt record for Q580R7 links Tb927.3.5580 and Tb03.5L5.820 in TREU927. The individual reductions in charged tRNA identify the compartment served by each paralog. In the paired recombinant assay, TrpRS1 charged the CCA form and TrpRS2 charged both CCA and UCA. The Figure 5E comparison used heterologously produced tRNAs. The study separately implicates native U33 thiolation as a second antideterminant for TrpRS1. [Primary charging study](https://pubmed.ncbi.nlm.nih.gov/16636268/) · [Localization and genetic study](https://pubmed.ncbi.nlm.nih.gov/17924007/)

In the TREU927 SmOxP9 atlas, TableS3 row 6095 records C-terminal “cytoplasm” (faint=n) and N-terminal “cytoplasm” (faint=n). The accompanying TSV retains the location observations from columns N, P, Y and AA. Workbook SHA-256 `9831e667d47a0c2706bbd2598d3207dc727ff22c3608a281b368ca2ad91c0aa4`. [Atlas](https://pubmed.ncbi.nlm.nih.gov/36804636/) · [Supplementary Data 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC9981465.1/41564_2022_1295_MOESM2_ESM.xlsx)

PANTHER places Q580R7 in PTHR10055:SF1, below duplication PTN000006455. The shared root PTN000006388 supports the ancestral charging activity. The individual experiments resolve the compartment and substrate preferences. GO retired the tryptophan-specific process because GO:0004830 captures amino acid specificity. QuickGO lists GO:7770128 for the cytosolic charging route. The ontology release used by the repository validator does not yet resolve it, so the structured review uses GO:0006418 and records cytosol as the site of the core activity. [GO obsoletion comment](https://www.ebi.ac.uk/QuickGO/term/GO:0006436) · [Compartment-specific charging](https://www.ebi.ac.uk/QuickGO/term/GO:7770128)

The reaction in EC 6.1.1.2 specifies ATP as a substrate and AMP and diphosphate as products. The class-I signatures support aminoacylation at family resolution. [Reference reaction](https://rest.kegg.jp/get/ec:6.1.1.2)

On the repository ontology release used for this review, `just validate TRYB2 Q580R7` reported `Value 'GO:7770128' not in dynamic enum 'GOBiologicalProcessEnum' (expanded from ontology)` and `Term 'GO:7770128' not found in ontology` when the cytosolic charging term was used in the structured review.
