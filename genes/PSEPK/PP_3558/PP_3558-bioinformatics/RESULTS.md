# Fitness of KT2440 HutX, HutW and HutT insertion mutants

Borchert et al. published pooled transposon mutant fitness estimates for KT2440. The table gives every single-substrate carbon or nitrogen experiment for histidine, proline, choline, carnitine and betaine in their 332-sample matrix. PP_5031 (HutT) provides a comparator for histidine uptake. From this directory, run `python3 fitness.py` to reproduce the table. [Publication](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Deposited fitness and sample tables](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

| Experiment | Condition | PP_3558 | PP_3559 | PP_5031 |
| --- | --- | ---: | ---: | ---: |
| set10IT010 | L-Histidine (C) | 0.038 | -0.142 | -4.534 |
| set27IT054 | L-Proline (N) | -0.148 | 0.065 | -0.006 |
| set27IT055 | L-Proline (N) | 0.050 | -0.336 | 0.061 |
| set27IT062 | L-Histidine (N) | -0.173 | -0.070 | -0.468 |
| set27IT063 | L-Histidine (N) | 0.146 | -0.237 | -0.565 |
| set28IT005 | Choline chloride (N) | 0.109 | -0.209 | 0.137 |
| set28IT006 | Choline chloride (N) | 0.066 | -0.109 | 0.074 |
| set28IT007 | Carnitine Hydrochloride (N) | 0.112 | 0.147 | 0.028 |
| set28IT008 | Carnitine Hydrochloride (N) | 0.110 | 0.193 | 0.040 |
| set28IT009 | Betaine (N) | 0.001 | -0.459 | 0.130 |
| set28IT010 | Betaine (N) | 0.196 | -0.154 | 0.083 |

On histidine as the carbon source the HutT insertion has a pronounced disadvantage. The HutX and HutW scores are close to zero in the same sample. The nitrogen-source samples likewise show no comparable defect for HutX or HutW. These experiments measure growth of pooled mutants. Redundant uptake or different induction conditions could conceal transport activity.
