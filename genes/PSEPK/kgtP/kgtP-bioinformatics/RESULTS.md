# KT2440 PP_1400 substrate evidence

The PP_1400 mutant fitness score was −2.834 on 10 mM alpha-ketoglutarate and −0.131 on 10 mM succinate. Each acid was tested once in this release. On 1,5-pentanediol, the two PP_1400 scores were −1.867 and −2.618. Competitive growth on a diol cannot identify which oxidation product crosses the membrane. [Thompson et al., short-chain diol results](https://doi.org/10.1128/AEM.01665-20)

| Carbon source | Experiment | PP_1400 (KgtP) | PP_1378 (PcaT) |
| --- | --- | ---: | ---: |
| Succinate | set10IT043 | −0.131 | −0.117 |
| Alpha-ketoglutarate | set10IT044 | −2.834 | +0.094 |
| 1,5-Pentanediol | set12IT008 | −1.867 | +0.057 |
| 1,5-Pentanediol | set12IT038 | −2.618 | +0.187 |

PP_1400 shares 85.0% global sequence identity with PA5530 (374/440 columns) and 53.3% with E. coli KgtP (236/443 columns). PA5530 and PP_1400 match the same PANTHER subfamily (PTHR43528:SF5). Its proline betaine transporter label does not explain the measured C5-dicarboxylate phenotypes of these two proteins. The more distant E. coli carrier belongs to SF1. The uptake experiment with PA5530 supports substrate transfer. The E. coli vesicle assay supplies the evidence for proton coupling. [Lundgren et al.](https://pubmed.ncbi.nlm.nih.gov/24794562/), [Seol and Shatkin](https://pubmed.ncbi.nlm.nih.gov/1556144/)

Run `python compare_carriers.py DATA_DIR` with `updated_sample_table.csv` and `rb_tn_Seq_332.csv` from the pinned release in DATA_DIR. The script matches loci and sample identifiers and compares the local versioned UniProt sequences with global BLOSUM62 alignments (gap opening −10, extension −0.5). Identity includes all alignment columns. [Fitness data at revision f68ee00](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)
