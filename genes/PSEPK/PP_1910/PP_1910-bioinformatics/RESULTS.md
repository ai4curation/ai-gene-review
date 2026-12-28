# PP_1910 and the experimental YceD ortholog

KT2440 PP_1910 (Q88LM0) and E. coli YceD (P0AB28) share bacterial OrthoDB group 9786771at2, PANTHER subfamily PTHR38099:SF1 and Pfam domain PF02620. The [UniProtKB export](YceD-sequences.tsv) retains both sequences and their orthogroup assignments. The proteins are 175 and 173 residues long. [Reproduce the query](https://rest.uniprot.org/uniprotkb/search?query=%28accession%3AQ88LM0+OR+accession%3AP0AB28%29&fields=accession%2Cgene_names%2Corganism_id%2Cxref_panther%2Cxref_orthodb%2Cxref_pfam%2Csequence&format=tsv).

## Cytosol mapping

The graft PTN002445560 is a tree node. The [PANTHER tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR38099) identifies its leaf as PA2971 (Q9HZN3). The ancestor path is PTN002866258 → PTN002211339 → PTN002445560. The following records give the graft and the inherited annotation at the parent node, respectively. The experiment traces to E. coli YceD. [PAINT 19.0 export, 2026-08-28](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/).

```text
PTHR38099:AN7	PTHR38099:SF1  GO:0005829;  	PTN002445560
PANTHER	PTN002211339	PTN002211339		GO:0005829	GO_REF:0000033	IBD	UniProtKB:P0AB28	C			protein	taxon:1236	20170901	GO_Central
```

## Proteomic measurements

The Ishihama supplement uses P14189, a secondary accession of E. coli YceD P0AB28. Table S2 row 578 identifies YCED_ECOLI in the MC4100 experiment. “Using a combination of LC-MS/MS approaches with protein and peptide fractionation steps we identified 1103 proteins from the cytosolic fraction of the Escherichia coli strain MC4100.” [PMID:18304323](https://pubmed.ncbi.nlm.nih.gov/18304323/) Weimer Table S1 row 1037 identifies KT2440 Q88LM0 in three control samples of the cellular proteome. “This work delivers the first comprehensive systems biology insight into the electrogenic phenotype of P. putida KT2440 through carefully conducted transcriptomic, proteomic, and metabolomic analyses.” [PMID:39261865](https://pubmed.ncbi.nlm.nih.gov/39261865/) The KT2440 data establish expression. Fractionation evidence comes from E. coli.

Run `python extract_tables.py Ishihama-S2.xls Weimer-S1.xlsx` using xlrd and openpyxl to reproduce the two row extracts. [Ishihama Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) · [Weimer Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx).
