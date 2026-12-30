# PP_3314 expression in KT2440

## Matric stress

“We identified the differentially expressed genes in cells exposed to a mild matric stress (-0.4 MPa) for 4, 24, or 72 h.” [PMID:22138988](https://pubmed.ncbi.nlm.nih.gov/22138988/) The [deposited GSE25512 matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE25nnn/GSE25512/matrix/GSE25512_series_matrix.txt.gz) and [GPL11234 probe map](https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPL11nnn/GPL11234/soft/GPL11234_family.soft.gz) identify the measurements for PP_3314. Run `python check_matric_expression.py` to reproduce the values. The calculation uses physical matric-stress and matched surface-colony controls, averages three spots within each array, and gives each sample equal weight. The differences are descriptive contrasts on the deposited signal scale.

```text
Spot IDs and probe names: 7305 (PP_3314_1), 11219 (PP_3314_2), 14865 (PP_3314_1)
Group	Samples	Mean signal	Difference from control
Control at -0.5 kPa C	4	13.311	0.000
4 hr at -0.4 MPa P	4	10.907	-2.404
24 hr at -0.4 MPa P	3	11.665	-1.646
72 hr at -0.4 MPa P	4	11.633	-1.678
```

PP_3314 has a lower mean normalized signal than the control at all three sampled times. These data measure RNA abundance. The oligomeric state and client specificity of the protein require biochemical evidence.

## Ribosome profiling

The [footprint counts](RS-counts.csv) are the header and PP_3314 row from the [authors’ count matrix](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv). “P. putida was grown in glucose-containing M9 minimal medium in three biological replicates, and paired RNA-Seq and Ribo-Seq were performed.” [PMID:40413180](https://pubmed.ncbi.nlm.nih.gov/40413180/) Reads map to PP_3314 (PP_RS17280) in all three samples. The UniProt Q88HN9 and RefSeq WP_010954193.1 records encode identical 151-residue proteins. [UniProt](https://www.uniprot.org/uniprotkb/Q88HN9/entry) · [RefSeq](https://www.ncbi.nlm.nih.gov/protein/WP_010954193.1)
