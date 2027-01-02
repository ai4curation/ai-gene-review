# Aat operon fitness on L-glutamate and L-aspartate

Borchert et al. published a KT2440 RB-TnSeq matrix and sample metadata. The table includes every aerobic, single-substrate experiment in that release using 10 mM L-glutamate or L-aspartate as the carbon or nitrogen source. Columns follow the AatJ, AatM, AatQ and AatP gene order. Each value is the published gene fitness score for that experiment. [Study](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Data release](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

| Experiment | Substrate | Role in medium | PP_1071 | PP_1070 | PP_1069 | PP_1068 |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| set10IT008 | L-glutamate | carbon source | -4.240 | -4.643 | -4.425 | -3.410 |
| set27IT038 | L-aspartate | nitrogen source | -0.442 | 0.193 | -0.112 | 0.069 |
| set27IT039 | L-aspartate | nitrogen source | -0.644 | -0.091 | -0.218 | -0.095 |
| set28IT045 | L-glutamate | nitrogen source | -1.696 | -0.393 | -0.227 | -0.497 |
| set28IT046 | L-glutamate | nitrogen source | -1.450 | -0.400 | -0.328 | -0.374 |

PP_1069 had a fitness score of -4.425 in the single glutamate carbon-source experiment. All four Aat genes showed a growth defect in that condition. PP_1069 scores were closer to zero in the four nitrogen-source experiments. Transposon fitness measures relative growth in a pooled culture and can include polar effects on downstream genes. Singh and Röhm's whole-cell uptake assays provide the independent evidence for transport of both substrates. [Uptake study](https://pubmed.ncbi.nlm.nih.gov/18310026/)

Run `python3 acidic_amino_acid_fitness.py` from this directory to reproduce the table. The script joins the deposited sample metadata to the fitness matrix by experiment ID.
