# MICOS13 source records

Run the two scripts from the repository root. Each writes a tab-separated table to standard output.

```sh
python genes/human/MICOS13/MICOS13-bioinformatics/records.py > genes/human/MICOS13/MICOS13-bioinformatics/records.tsv
python genes/human/MICOS13/MICOS13-bioinformatics/intact.py > genes/human/MICOS13/MICOS13-bioinformatics/intact.tsv
```

The MitoCoP rows identify MIC13 by Q5XKP0 in both the protein-group sheet and the high-confidence inventory. The table gives the original Excel sheet, columns and row number for each selection. The antibody rows give the cell line and all compartments reported for HPA042672. The reliability grade applies to immunofluorescence for the gene. The final rows give the UniProt-to-GO location mapping and the GO definitions used to distinguish SAM from MIB and to evaluate the dissociation mechanism required for GO:0140777. [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx) · [Human Protein Atlas](https://www.proteinatlas.org/ENSG00000174917.xml) · [UniProt location mappings](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go)

The IntAct extraction retains positive records matching both the PMID and the partner accession of each imported MICOS13 IPI row. The eight pairs have 24 distinct interaction accessions in this extract. [IntAct](https://www.ebi.ac.uk/intact/search?query=Q5XKP0)
