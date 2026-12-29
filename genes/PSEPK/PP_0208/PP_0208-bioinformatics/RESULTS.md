# Nitrate fitness of PP_0208

The Borchert et al. KT2440 fitness matrix contains two nitrate nitrogen-source samples for PP_0208. PP_0208 insertion fitness was +0.012 in set27IT016 and −0.083 in set27IT017 with nitrate as the nitrogen source. The scores measure the relative growth of insertion mutants in each sample. They leave nitrate transport and the sulfonate substrate range unresolved. [Primary paper](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Matrix and sample descriptions at the analyzed revision](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

| Nitrate sample | Fitness |
| --- | ---: |
| set27IT016 | +0.012 |
| set27IT017 | -0.083 |

From the gene folder, run `python3 PP_0208-bioinformatics/fitness.py PATH_TO_RAW_DATA --locus PP_0208` with the two CSVs from the linked revision.
