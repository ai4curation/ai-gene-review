# RF2 identity and localization evidence

KT2440 RF2 (A0A140FW22) and E. coli RF2 (P07012) share 258 identical residues across 364 aligned residue pairs. E. coli SPF205–207 and GGQ250–252 align to KT2440 SPF204–206 and GGQ249–251, respectively. This global BLOSUM62 alignment covers the entire 364-residue target and 364 of 365 donor residues. Both records carry the RF2-specific HAMAP profile MF_00094. Use the versioned E. coli sequence as input. [UniSave entry 206](https://rest.uniprot.org/unisave/P07012?versions=206&format=txt)

~~~sh
curl -fsSL 'https://rest.uniprot.org/unisave/P07012?versions=206&format=txt' -o P07012.txt
python compare_rf2.py P07012.txt
~~~

“Using a combination of LC-MS/MS approaches with protein and peptide fractionation steps we identified 1103 proteins from the cytosolic fraction of the Escherichia coli strain MC4100.” [PMID:18304323](https://pubmed.ncbi.nlm.nih.gov/18304323/) Sheet1, row 159 identifies native RF2_ECOLI (P07012), with 22 observed parent ions. The compartment assignment for KT2440 is inferred from this E. coli result. [Additional file 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) · [Extracted RF2 fields](Ishihama-Table-S2.tsv)

“P. putida was grown in glucose-containing M9 minimal medium in three biological replicates, and paired RNA-Seq and Ribo-Seq were performed.” [PMID:40413180](https://pubmed.ncbi.nlm.nih.gov/40413180/) The deposited counts for PP_1495 are 32,903, 34,218 and 19,107. They document expression under these conditions. [Deposited matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) · [Extracted PP_1495 row](RS-counts.csv)

To reproduce the extracts, download both linked tables and run the following with xlrd 2.x.

~~~sh
python extract_tables.py 1471-2164-9-102-S2.xls RS-counts.full.csv extracted
diff Ishihama-Table-S2.tsv extracted/Ishihama-Table-S2.tsv
diff RS-counts.csv extracted/RS-counts.csv
~~~

The KT2440 CDS for AMM02805.1 is annotated as join(AE015451.2:1700460..1700531,AE015451.2:1700533..1701555) with /ribosomal_slippage and locus_tag PP_1495. The one-base skip describes translation of the prfB message itself. The gene-level footprint counts do not measure frameshift efficiency. [ENA CDS](https://www.ebi.ac.uk/ena/browser/api/embl/AMM02805.1)

QuickGO gives a direct is_a edge from GO:0016149 to GO:0003747. [Ontology path](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0016149/paths/GO%3A0003747)
