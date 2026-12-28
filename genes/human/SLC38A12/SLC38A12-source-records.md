# SLC38A12 source records

[UniProt subcellular location to GO mapping](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go), checked 2026-12-27.

    UniProtKB-SubCell:SL-0162 Membrane > GO:membrane ; GO:0016020

[Human Protein Atlas microscopy](https://www.proteinatlas.org/ENSG00000109066-TMEM104/subcellular) and [gene record](https://www.proteinatlas.org/ENSG00000109066.json), checked 2026-12-27. The first line gives the recorded symbol, IF reliability and main location. Each following line gives the antibody, human cell line, RNA expression in nTPM and scored staining pattern.

    TMEM104 | Approved | Nucleoplasm
    HPA044330 A-431 10.3 Nucleoplasm
    HPA044330 U-251MG 20.4 Nucleoplasm Golgi apparatus
    HPA044330 U2OS 12.3 Nucleoplasm Golgi apparatus

## Human lysosome proteomics

PMID:34585663, Supplementary file 1, worksheet `LysoIP-TMEM192 3xHA-NegControl`, row 160. These are the reported means, ratio and nominal p-value from the sheet. The protein identification rests on one peptide. [Download the workbook](https://cdn.elifesciences.org/articles/72328/elife-72328-supp1-v2.xlsx)

    Q8NE00 | TMEM104 | 1 peptide | untagged control mean 6.7171 | TMEM192-3xHA mean 31.1860 | ratio 4.6428 | p = 0.0002136

PMID:39724071, ProteomeXchange PXD052082, `report.pg_matrix_PBMC_Lyso-IP.tsv`. Selected the protein group Q8NE00 and the six RN-DS_220212_PBMCs_TMEM192-IP and six Mock-IP columns in run order 01–06. Values are the deposited protein-group intensities. The group lists Q8NE00 and Q8NE00-2 together. [Download the PBMC matrix](https://ftp.ebi.ac.uk/pride/data/archive/2025/01/PXD052082/report.pg_matrix_PBMC_Lyso-IP.tsv)

    Q8NE00 | TMEM104 | TMEM192-IP 1262160, 1338410, 1285830, 1623860, 1184390, 965567 | Mock-IP 481711, 301516, 407225, 464771, 450549, 324577
