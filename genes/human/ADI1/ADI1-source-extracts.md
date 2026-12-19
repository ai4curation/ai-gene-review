# Human ADI1 evidence extracts

## UniRule UR000336851

The COFACTOR and PATHWAY fields below are extracted from the UniRule entry, last modified 2026-07-20. The metal names are the two COFACTOR.cofactors[].name values. [UniRule JSON](https://rest.uniprot.org/unirule/UR000336851.json)

Fe(2+) | CHEBI:29033
Ni(2+) | CHEBI:49786

Binds either 1 Fe or Ni cation per monomer. Iron-binding promotes an acireductone dioxygenase reaction producing 2-keto-4-methylthiobutyrate, while nickel-binding promotes an acireductone dioxygenase reaction producing 3-(methylsulfanyl)propanoate

Amino-acid biosynthesis; L-methionine biosynthesis via salvage pathway; L-methionine from S-methyl-5-thio-alpha-D-ribose 1-phosphate: step 5/6

## Human Protein Atlas

Subcellular summary, ENSG00000182551 (ADI1), retrieved 2026-12-18. [Atlas subcellular record](https://www.proteinatlas.org/ENSG00000182551-ADI1/subcellular)

Mainly localized to the nucleoplasm. In addition localized to the Golgi apparatus.

## Reactome event compartment

Fields are stId, displayName and compartment[0].displayName. Both the catalyst and substrate/product reaction are described in the cached event summary. [Reactome event JSON](https://reactome.org/ContentService/data/query/R-HSA-1237119)

R-HSA-1237119 | Acireductone is oxidized to MOB | cytosol

## GO process definitions

[GO:0033353](https://www.ebi.ac.uk/QuickGO/term/GO:0033353)

A cyclic series of interconversions involving S-adenosyl-L-homocysteine, L-homocysteine, L-methionine and S-adenosyl-L-methionine (SAM). Couples utilization of the methyl group of SAM with recycling of the homocysteinyl group and regeneration of L-methionine.

[GO:0071267](https://www.ebi.ac.uk/QuickGO/term/GO:0071267)

Any process that generates L-methionine from derivatives of it, without de novo synthesis.

## MTA salvage term history

OLS records the replacement for the obsolete class in its GO record. [OLS term record](https://www.ebi.ac.uk/ols4/ontologies/go/classes/GO%3A0019509)

GO:0019509 | term replaced by | http://purl.obolibrary.org/obo/GO_0033353

## Yeast Adi1-GFP localization

Huh et al. (PMID:14562095) imaged the GFP-tagged product of YMR009W, identified as ADI1 in the Yeast Resource Center microscopy record. The first nine columns of the archived dataset are reproduced below. The localization summary refers to the visualized GFP fusion. The adjacent TAP fields refer to a separate abundance measurement. [Microscopy experiment 2338](https://yeastrc.org/pdr/viewMicroscopyExperiment.do?id=2338) · [Downloadable study data](https://gen-files.princeton.edu/sgdlite/yeast_datasets/localization/OSheaLocalization.WeissmanAbundance.tab)

```tsv
orfid	yORF	gene name	GFP tagged?	GFP visualized?	TAP visualized?	abundance	error	localization summary
4040	YMR009W		tagged	visualized	not TAP visualized	not visualized	NA	cytoplasm,nucleus
```
