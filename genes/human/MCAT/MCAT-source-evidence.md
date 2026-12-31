# MCAT source data

## Poly(A)-RNA interactome capture

The human RBPbase workbook identifies the gene in columns A–D of row 21059, Sheet 1. Column D is Hs_HEK293-RIC, accession RBPBASE000000007.1. The accompanying RIC_STUDIES metadata identifies this study as Hs_Baltz2012 (DOI 10.1016/j.molcel.2012.05.021). The authors' original Table S1 is titled “Summary of Identified Proteins, Related to Figure 2.” The gene-level call below is from the public RBPbase compilation. [RBPbase workbook](https://apps.embl.de/rbpbase/data/RBPbase_Hs_DescriptiveID.xlsx) · [Study metadata](https://apps.embl.de/rbpbase/data/RIC_STUDIES.Rda) · [Baltz et al.](https://pubmed.ncbi.nlm.nih.gov/22681889/)

| UNIQUE | ID | Description | Hs_HEK293-RIC / RBPBASE000000007.1 |
| --- | --- | --- | --- |
| MCAT | ENSG00000100294 | malonyl-CoA-acyl carrier protein transacylase [Source:HGNC Symbol;Acc:HGNC:29622] | YES |

## Human Protein Atlas localization

The antibody ID, cell line, GOId and location below are from the MCAT XML cell-expression record. [HPA XML](https://www.proteinatlas.org/ENSG00000100294.xml) · [Subcellular images](https://www.proteinatlas.org/ENSG00000100294-MCAT/subcellular)

| Antibody | Cell line | GOId | Location |
| --- | --- | --- | --- |
| HPA003122 | HEK293 | GO:0005739 | mitochondria |

## InterPro2GO

The entry name and mapped GO term are from the IPR001227 record. [InterPro metadata](https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001227)

| Entry | Entry name | Mapped GO term | GO label |
| --- | --- | --- | --- |
| IPR001227 | Acyl transferase domain superfamily | GO:0016740 | transferase activity |

## Reactome pathway membership

The pathway's hasEvent list directly contains the MCAT reaction. The catalyst activity of that reaction resolves to the MCAT molecule in the matrix. [Parent hasEvent list](https://reactome.org/ContentService/data/query/R-HSA-77289) · [Catalyst](https://reactome.org/ContentService/data/query/8933543)

| Parent stable ID | Parent display name | Child stable ID | Child display name |
| --- | --- | --- | --- |
| R-HSA-77289 | Mitochondrial Fatty Acid Beta-Oxidation | R-HSA-8933547 | MCAT transfers Mal from Mal-CoA to NDUFAB1 |

Reactome returns one ancestor path for R-HSA-8933547, through R-HSA-77289 (Mitochondrial Fatty Acid Beta-Oxidation) to R-HSA-8978868 (Fatty acid metabolism). Reparenting the reaction directly to the latter pathway would preserve its place in lipid metabolism. [Reaction ancestors](https://reactome.org/ContentService/data/event/R-HSA-8933547/ancestors) · [Fatty acid metabolism](https://reactome.org/content/detail/R-HSA-8978868)
