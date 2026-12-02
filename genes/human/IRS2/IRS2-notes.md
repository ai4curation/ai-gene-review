# IRS2 notes

## Research inputs

Falcon and Perplexity deep research were unavailable in this environment, so this review was curated from the cached
UniProt record, cached GOA rows, PTHR10614 metadata, Reactome records and primary papers already present under
`publications/`. The PAINT SQLite release was not locally available, so transferred PTHR10614 cellular-component rows
were judged from the row evidence and were not given an explicit tree-loss interpretation.

## Curation summary

IRS2 shares the IRS-family receptor-adaptor role but carries different specialized outputs from IRS1. A direct binding
paper reports that IRS2 interacts with both INSR and IGF1R [PMID:8662806, "IRS-2 interacts directly with the IR and the
insulin-like growth factor I receptor"], and platelet evidence shows IRS2 phosphorylation and p85 recruitment after IGF1
stimulation [PMID:17827393, "IGF-1 stimulates tyrosine phosphorylation of insulin receptor substrate-1 (IRS-1) and IRS-2
and their association with the p85 subunit of phosphoinositide-3 kinase (PI3K)."].

The cached human skeletal-muscle abstract separates IRS2 from IRS1 metabolically: IRS1/Akt2 were required for glucose
metabolism, whereas IRS2/Akt1 was implicated in lipid metabolism [PMID:16814735, "A key role of IRS-2 and Akt1 in lipid
metabolism was revealed"]. For that reason, the broad IRS2 glucose-process rows were not accepted from the same paper,
while the lipid-metabolic row was kept as contextual rather than core receptor-adaptor biology.

PMID:15572028 supports a beta-cell role for IRS2, including lower apoptosis in human islets after IRS2 overexpression
[PMID:15572028, "Overexpression of IRS2 in human islets significantly decreased apoptosis of beta-cells"]. Its insulin
secretion statement in the cached abstract is from rat islets [PMID:15572028, "increased basal and D-glucose-stimulated
insulin secretion"], so the human IRS2 `GO:0032024` rows are kept as non-core orthology-supported beta-cell outputs rather
than promoted to core direct human secretion annotations.

Cytosol is no longer a core location. The UniProt IRS2 cytosol statement is by similarity from mouse, and neither the
Reactome compartments nor the HPA-derived row in the seeded annotations give primary human evidence for exact cytosol
localization.
