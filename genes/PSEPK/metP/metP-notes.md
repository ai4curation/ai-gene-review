# MetP evidence notes

## KT2440 locus and substrate

MetP forms the membrane pathway of the predicted PP_0221/MetP/MetN2 methionine importer. BiGG iJN1463 lists both triplets in METabcpp and METDabcpp. The L-methionine reaction also includes an alternative Yhd transporter. These are gene–reaction rules, so they establish the model assignment but leave locus-specific flux and ligand preference open. Searches for `PP_0219`, `metP`, `KT2440` and methionine uptake or binding found model assignments and homolog studies. I found no direct ligand or stereospecific transport assay on this KT2440 protein. [BiGG L-methionine reaction](https://biggdata.ucsd.edu/models/iJN1463/reactions/METabcpp) · [BiGG D-methionine reaction](https://biggdata.ucsd.edu/models/iJN1463/reactions/METDabcpp)

MetP forms the membrane pathway of the predicted PP_0221/MetP/MetN2 methionine importer. The E. coli system provides a biochemical comparator for the two predicted KT2440 systems. Its measured affinity and D/L preference are specific to the assayed protein. [Structural comparison](../metQ/metQ-bioinformatics/RESULTS.md) · [E. coli transport structure](https://pubmed.ncbi.nlm.nih.gov/30352853/) · [Binding and transport selectivity](https://doi.org/10.1016/j.jbc.2025.110493)

The bacterial methionine cycle describes intracellular metabolism downstream of uptake. Transport supplies free methionine from outside the cell. [Module boundary](../../../modules/bacterial_methionine_cycle.yaml)

KT2440 MetQ retains ten of the twelve 4YAH contact identities, including Asn214. PP_0221 retains seven and has Ile221 at the equivalent position. This difference limits transfer of stereospecific transport to the second locus. The E. coli structure places Asn229 against the amino acid backbone. [4YAH primary study](https://pubmed.ncbi.nlm.nih.gov/25803078/)

The Falcon and Perplexity research providers were unavailable in this runtime. The primary papers and database records were checked manually.

The KT2440 FEBA lookup returned no accessible data source for this locus.
