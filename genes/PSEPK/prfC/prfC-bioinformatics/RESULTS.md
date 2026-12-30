# RF3 orthology and localization

KT2440 PrfC shares 352 identities across 526 paired residues with E. coli RF3 (P0A7I4), and 472 across 527 with P. aeruginosa PAO1 RF3 (Q9HXB0). All three KT2440 GTP-binding segments match both orthologs exactly. The GTP-binding annotations on Q88PH8 cover SHPDAGKT (18–25), DTPGH (86–90) and NKLD (140–143). The global BLOSUM62 alignments use the target UniProt record and the two archived entries below.

~~~sh
curl -fsSL 'https://rest.uniprot.org/unisave/P0A7I4?versions=156&format=txt' -o P0A7I4.txt
curl -fsSL 'https://rest.uniprot.org/unisave/Q9HXB0?versions=135&format=txt' -o Q9HXB0.txt
python compare_rf3.py P0A7I4.txt Q9HXB0.txt
~~~

PTN002461315 is a PANTHER leaf for PA3903 (Q9HXB0) in PAO1. The TreeGrafter file gives the three GO terms on a single mapping line. [PANTHER tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR43556) · [Extracted mapping](TreeGrafter-node.tsv)

~~~sh
curl -fsSL 'https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz' | gzip -dc | grep -w PTN002461315
~~~

“Using a combination of LC-MS/MS approaches with protein and peptide fractionation steps we identified 1103 proteins from the cytosolic fraction of the Escherichia coli strain MC4100.” [PMID:18304323](https://pubmed.ncbi.nlm.nih.gov/18304323/) Additional file 2, Sheet1, row 254 identifies RF3_ECOLI under P33998, a secondary accession of P0A7I4, with 17 observed parent ions. [Workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) · [Extracted fields](Ishihama-Table-S2.tsv)

“P. putida was grown in glucose-containing M9 minimal medium in three biological replicates, and paired RNA-Seq and Ribo-Seq were performed.” [PMID:40413180](https://pubmed.ncbi.nlm.nih.gov/40413180/) The PP_0872 row records 23,499, 22,351 and 11,559 footprints. These counts measure native expression. [Deposited matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) · [Extracted row](RS-counts.csv)

Download both linked tables and run the extraction script with Python and xlrd 2.x.

~~~sh
python extract_tables.py 1471-2164-9-102-S2.xls RS-counts.full.csv extracted
diff Ishihama-Table-S2.tsv extracted/Ishihama-Table-S2.tsv
diff RS-counts.csv extracted/RS-counts.csv
~~~

The UniRule conditions are Bacteria, HAMAP MF_00072 and exclusion of protein fragments. The target matches all three. The ARBA00026818 condition set matching this target uses Pseudomonadota with IPR027417 and IPR035647. [UniRule](https://rest.uniprot.org/unirule/UR000076306.json) · [ARBA](https://rest.uniprot.org/arba/ARBA00026818.json)

QuickGO defines GO:0016149 by direct stop-codon specificity and GO:0016150 as a guanine nucleotide-binding release factor without codon specificity. [GO:0016149](https://www.ebi.ac.uk/QuickGO/term/GO:0016149) · [GO:0016150](https://www.ebi.ac.uk/QuickGO/term/GO:0016150)
