# bS16 in the PAO1 small subunit

KT2440 Q88MV6 and PAO1 Q9HXP9 share 73 identities across 83 aligned positions (lengths 83 and 83).

In 7UNU the closest modeled heavy atoms of PAO1 bS16 and 16S Ribosomal RNA (chain A) are 2.4 Å apart. Of 50 bS16 positions within 5 Å, 45 are identical in KT2440.

Run `python check_structure.py 7UNU.cif.gz` with Biopython and SciPy. The script checks chain P against UniProt Q9HXP9, aligns it with KT2440 Q88MV6, and measures heavy-atom distances to 16S rRNA, chain A. [7UNU coordinates](https://files.rcsb.org/download/7UNU.cif.gz)

## Proteomics

Sheet1, row 346: RS16_ECOLI | P02372 | 30S ribosomal protein S16

The accession P02372 is a secondary accession of E. coli P0A7T3. Run `uv run cytosol_table.py` to reproduce the lookup. [Ishihama et al., supplementary Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls)

Weimer-Table-S1.tsv contains the accession and three control measurements from row 349 of worksheet Add. File_2_Tab1. The spreadsheet reports whole-cell protein abundance in KT2440. [Weimer et al., supplementary Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx)

## Mapping and donor checks

Bacterial input condition from [ARBA00026971](https://rest.uniprot.org/arba/ARBA00026971) and translation mapping from [UR000036467](https://rest.uniprot.org/unirule/UR000036467), respectively.

```jsonl
{"conditions":[{"conditionValues":[{"value":"IPR000307"}],"type":"InterPro id","isNegative":false},{"conditionValues":[{"value":"IPR023803"}],"type":"InterPro id","isNegative":false},{"conditionValues":[{"value":"Bacteria","cvId":"2"}],"type":"taxon","isNegative":false}]}
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
```

QuickGO comparator queries on 2026-12-27 used the indicated geneProductId and goId with goUsage=exact. [Example query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P0A7T3&goId=GO%3A0000028&goUsage=exact)

```text
P0A7T3 GO:0000028: 1 exact annotations. IDA PMID:19343072
P0A7T3 GO:0022627: 3 exact annotations. IDA PMID:4587209, IDA PMID:4942549
P0A7U7 GO:0000028: 1 exact annotations. IDA PMID:3297162
P0A7U7 GO:0022627: 4 exact annotations. IDA PMID:3297162, IDA PMID:4587209, IDA PMID:4942549
P0A7S9 GO:0000028: 0 exact annotations.
P0A7S9 GO:0022627: 3 exact annotations. IDA PMID:4587209, IDA PMID:4942549
```
