# PP_2676 in the KT2440 alcohol utilization locus

## Sequence and localization

PP_2676 (PedG, Q88JH3) has a predicted cleavable export signal at residues 1–37 and a family 3 solute-binding domain at 50–301 of the 308-residue precursor. The mature protein begins with glutamine. Its signal peptide and mature binding-protein fold support predicted soluble periplasmic localization. UniProt reports no transmembrane segment in the mature chain. The gene lies between the cytochrome gene pedF (PP_2675) and PP_2677 in the ped locus. [UniProt Q88JH3](https://www.uniprot.org/uniprotkb/Q88JH3/entry) · [KT2440 locus](https://www.kegg.jp/entry/ppu:PP_2676) · [Ped locus review, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12997753/)

The matching ARBA00027128 condition set consists of IPR001638, PTHR35936 and Pseudomonadati. Its output is GO:0005576 extracellular region. QuickGO includes GO:0005576 among the is_a/part_of ancestors of GO:0030288. The rule accounts for the broad electronic annotation. The target's export signal and mature-chain architecture support the finer inference. [UniProt ARBA rule](https://rest.uniprot.org/arba/ARBA00027128?format=json) · [QuickGO ancestry](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0030288/ancestors?relations=is_a,part_of)

## Paired native growth measurements

The table compares the deposited insertion-mutant fitness scores for PedG and neighboring cytochrome PedF in the same samples. Run `python alcohol_fitness.py /path/to/raw_data` with the two CSV files from the pinned Borchert et al. release. The script joins sample and locus records by experiment ID. [Primary fitness compendium](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Published matrix and sample table](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

| Alcohol as carbon source | Experiment | PP_2676 (PedG) | PP_2675 (PedF) |
| --- | --- | ---: | ---: |
| 2-methyl-1-butanol (C) | set12IT007 | -1.831 | -6.567 |
| 2-methyl-1-butanol (C) | set12IT037 | -1.548 | -4.736 |
| 1-Pentanol (C) | set16IT012 | -1.068 | -3.183 |
| 1-Pentanol (C) | set16IT013 | -0.865 | -3.469 |
| Butanol (C) | set16IT004 | -0.446 | -0.778 |
| Butanol (C) | set16IT005 | -0.341 | -0.930 |
| Ethanol (C) | set16IT014 | -0.743 | -1.485 |
| Ethanol (C) | set16IT015 | -0.421 | -1.108 |

PedG disruption reduces fitness in these eight alcohol-growth samples. The effect is smaller than for PedF in each matched sample. Growth is consistent with a role in alcohol utilization and leaves the biochemical step unresolved. Thompson et al. discuss the cytochrome's role and tested individual pedF mutants. Those experiments concern the neighboring gene. [Thompson et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7580535/)

## Comparison with MxaJ

Zhou et al. observed MxaJ bound to MxaF during assembly of the Methylobacterium extorquens AM1 methanol dehydrogenase. The published PedG analysis identifies a similar fold and proposes a dehydrogenase maturation role. No direct measurement of ligand recognition, cofactor insertion or a PedG–PedE/PedH interaction in KT2440 was found. [MxaJ assembly study](https://pubmed.ncbi.nlm.nih.gov/40683858/) · [PedG literature review](https://pubmed.ncbi.nlm.nih.gov/41705821/)
