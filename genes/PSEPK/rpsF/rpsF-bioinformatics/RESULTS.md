# KT2440 bS6 contacts in the PAO1 ribosome

“We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID:35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/) In [7UNU](https://www.rcsb.org/structure/7UNU), label chain F is PAO1 bS6 Q9HUM9, chain A is 16S rRNA and chain R is bS18. Run `python check_structure.py 7UNU.cif.gz` using Biopython and SciPy. Distances use modeled heavy atoms. The global sequence alignment uses BLOSUM62, gap opening −10 and extension −0.5. For the [E. coli protein](https://www.uniprot.org/uniprotkb/P02358/entry), the script uses residues 1–131, the encoded chain in the UniProt feature table. The displayed 135-residue sequence includes four additional glutamates.

KT2440 Q88DE8 and PAO1 Q9HUM9 share 121 identities across 139 aligned positions (lengths 141 and 139).

In 7UNU the closest modeled heavy atoms of PAO1 bS6 and 16S Ribosomal RNA (chain A) are 2.4 Å apart. Of 12 bS6 positions within 5 Å, 11 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 bS6 and 30S ribosomal protein S18 (chain R) are 2.7 Å apart. Of 20 bS6 positions within 5 Å, 17 are identical in KT2440.

KT2440 Q88DE8 and the encoded E. coli P02358 chain share 84 identities across 129 aligned residue pairs (lengths 141 and 131).

## Proteomic observations

“Using a combination of LC-MS/MS approaches with protein and peptide fractionation steps we identified 1103 proteins from the cytosolic fraction of the Escherichia coli strain MC4100.” [PMID:18304323](https://pubmed.ncbi.nlm.nih.gov/18304323/) [Ishihama Table S2](Ishihama-Table-S2.tsv) identifies P02358. “This work delivers the first comprehensive systems biology insight into the electrogenic phenotype of P. putida KT2440 through carefully conducted transcriptomic, proteomic, and metabolomic analyses.” [PMID:39261865](https://pubmed.ncbi.nlm.nih.gov/39261865/) [Weimer Table S1](Weimer-Table-S1.tsv) identifies Q88DE8 in all three whole-cell controls. Reproduce both extracts with `python extract_tables.py Ishihama-S2.xls Weimer-S1.xlsx` using xlrd and openpyxl on the [Ishihama workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) and [Weimer workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx).

## Mapping provenance

The [PTHR21011 tree](https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR21011) gives the path PTN001077198 → PTN001077242 → PTN009297369 → PTN009297370 → PTN004529241 → PTN001464202 → PTN001464208 → PTN002325775. In the [PAINT 19.0 export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/), select PTN002325775 in the last field of PAINT_TreeGrafter_Annotations_TOTAL.txt.gz and its ancestors in field 2 of IBD.gaf.

```tsv
PTHR21011:AN450	PTHR21011:SF1  GO:0003735;GO:0015935;GO:0022627;GO:0070181;  PC00202;	PTN002325775
PANTHER	PTN001464202	PTN001464202		GO:0022627	GO_REF:0000033	IBD	UniProtKB:P02358	C			protein	taxon:1224	20220310	GO_Central
PANTHER	PTN004529241	PTN004529241		GO:0015935	GO_REF:0000033	IBD	UniProtKB:P02358	C			protein	taxon:	20220310	GO_Central
PANTHER	PTN001077198	PTN001077198		GO:0003735	GO_REF:0000033	IBD	SGD:S000001486	F			protein	taxon:	20200808	GO_Central
PANTHER	PTN001077198	PTN001077198		GO:0070181	GO_REF:0000033	IBD	UniProtKB:P02358	F			protein	taxon:	20170228	GO_Central
```

The bacterial input set for [ARBA00026971](https://rest.uniprot.org/arba/ARBA00026971) is IPR000529, IPR014717, PTHR21011:SF1, Bacteria. [UR000084122](https://rest.uniprot.org/unirule/UR000084122) applies to nonfragment bacterial MF_00360 proteins. Its main rule emits these GO cross-references.

```json
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0019843","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
```
