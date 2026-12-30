# PP_3314 expression in KT2440

## Matric stress

“We identified the differentially expressed genes in cells exposed to a mild matric stress (-0.4 MPa) for 4, 24, or 72 h.” [PMID:22138988](https://pubmed.ncbi.nlm.nih.gov/22138988/) The [deposited GSE25512 matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE25nnn/GSE25512/matrix/GSE25512_series_matrix.txt.gz) and [GPL11234 probe map](https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPL11nnn/GPL11234/soft/GPL11234_family.soft.gz) identify the measurements for PP_3314. Run `python check_matric_expression.py` to reproduce the values. The calculation uses physical matric-stress and matched surface-colony controls, averages three spots within each array, and gives each sample equal weight. Each group’s SD describes variation among biological arrays after averaging the three spots per array. GEO describes quantile normalization and labels the deposited values “Normalized signal intensity”. The sample metadata do not specify a log transformation or base, so differences below are in deposited signal units. [GEO sample processing and value definition](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM627419)

```text
Spot IDs and probe names: 7305 (PP_3314_1), 11219 (PP_3314_2), 14865 (PP_3314_1)
Group	Samples	Mean signal	Sample SD	Difference from control	Array signals
Control at -0.5 kPa C	4	13.311	0.201	0.000	GSM627433=13.541, GSM627434=13.381, GSM627435=13.257, GSM627436=13.066
4 hr at -0.4 MPa P	4	10.907	0.193	-2.404	GSM627419=10.979, GSM627420=11.108, GSM627421=10.893, GSM627422=10.649
24 hr at -0.4 MPa P	3	11.665	0.266	-1.646	GSM627423=11.649, GSM627424=11.938, GSM627425=11.408
72 hr at -0.4 MPa P	4	11.633	0.984	-1.678	GSM627426=12.615, GSM627427=11.218, GSM627428=10.454, GSM627429=12.246
```

PP_3314 has a lower mean normalized signal than the control at all three sampled times. These data measure RNA abundance. The oligomeric state and client specificity of the protein require biochemical evidence.

## Ribosome profiling

The [footprint counts](RS-counts.csv) are the header and PP_3314 row from the [authors’ count matrix](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv). “P. putida was grown in glucose-containing M9 minimal medium in three biological replicates, and paired RNA-Seq and Ribo-Seq were performed.” [PMID:40413180](https://pubmed.ncbi.nlm.nih.gov/40413180/) Reads map to PP_3314 (PP_RS17280) in all three samples. The UniProt Q88HN9 and RefSeq WP_010954193.1 records encode identical 151-residue proteins. [UniProt](https://www.uniprot.org/uniprotkb/Q88HN9/entry) · [RefSeq](https://www.ncbi.nlm.nih.gov/protein/WP_010954193.1)
