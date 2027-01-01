# IRS2 notes

## Research inputs

Falcon and Perplexity deep research were unavailable in this environment, so this review was curated from the cached
UniProt record, cached GOA rows, PTHR10614 metadata, Reactome records, the local PANTHER 19.0 tree extract and
primary papers already present under `publications/`. Transferred PTHR10614 IBA rows were checked against
`IRS2-phylo.yaml` before deciding PAINT-derived cellular-component calls.

## Curation summary

IRS2 shares the IRS-family receptor-adaptor role but carries different specialized outputs from IRS1. A direct binding
paper reports that IRS2 interacts with both INSR and IGF1R [source: PMID:8662806 "IRS-2 interacts directly with the IR and the insulin-like growth factor I receptor"], and platelet evidence shows IRS2 phosphorylation and p85 recruitment after IGF1
stimulation [source: PMID:17827393 "IGF-1 stimulates tyrosine phosphorylation of insulin receptor substrate-1 (IRS-1) and IRS-2 and their association with the p85 subunit of phosphoinositide-3 kinase (PI3K)."].

The cached human skeletal-muscle abstract separates IRS2 from IRS1 metabolically: IRS1/Akt2 were required for glucose
metabolism, whereas IRS2/Akt1 was implicated in lipid metabolism [source: PMID:16814735 "A key role of IRS-2 and Akt1 in lipid metabolism was revealed"]. For that reason, the broad IRS2 glucose-process rows were not accepted from the same paper,
while the lipid-metabolic row was kept as contextual rather than core receptor-adaptor biology.

PMID:15572028 supports a beta-cell role for IRS2, including lower apoptosis in human islets after IRS2 overexpression
[source: PMID:15572028 "Overexpression of IRS2 in human islets significantly decreased apoptosis of beta-cells"]. Its insulin
secretion statement in the cached abstract is from rat islets [source: PMID:15572028 "increased basal and D-glucose-stimulated insulin secretion"], so the human IRS2 `GO:0032024` rows are kept as non-core orthology-supported beta-cell outputs rather
than promoted to core direct human secretion annotations.

IRS2 is kept with core cytosol and plasma-membrane rows. The PAINT extract shows that both cytosol and plasma-membrane
projections include a one-to-one mouse Irs2 seed; because IRS2's core adaptor activity uses a soluble IRS2 pool that
docks activated receptors at the membrane, the review keeps both locations. The cached Human Protein Atlas IRS2
subcellular page reports a supported Cytosol main location with antibody HPA054664, matching the deposited HPA `IDA`
cytosol row.
