# bS18 in the KT2440 small ribosomal subunit

“We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID:35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/) In [7UNU](https://www.rcsb.org/structure/7UNU), chain R is bS18 (Q9HUN0), chain A is 16S rRNA, and chain F is bS6. Run `python check_structure.py 7UNU.cif.gz` with Biopython and SciPy. Distances use modeled heavy atoms. Interface conservation uses a global BLOSUM62 alignment with gap-open −10 and gap-extension −0.5. The second alignment uses the [E. coli sequence](P0A7T7.fasta) from UniProt P0A7T7.

KT2440 Q88DE9 and PAO1 Q9HUN0 share 72 identities across 76 aligned positions (lengths 76 and 76).

In 7UNU the closest modeled heavy atoms of PAO1 bS18 and 16S Ribosomal RNA (chain A) are 2.3 Å apart. Of 21 bS18 positions within 5 Å, 19 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 bS18 and 30S ribosomal protein S6 (chain F) are 2.7 Å apart. Of 14 bS18 positions within 5 Å, 12 are identical in KT2440.

KT2440 Q88DE9 and E. coli P0A7T7 share 58 identities across 75 aligned residue pairs (lengths 76 and 75).

## Proteomic observations

“This work delivers the first comprehensive systems biology insight into the electrogenic phenotype of P. putida KT2440 through carefully conducted transcriptomic, proteomic, and metabolomic analyses.” [PMID:39261865](https://pubmed.ncbi.nlm.nih.gov/39261865/) [Table S1](Weimer-Table-S1.tsv) identifies Q88DE9 in the three whole-cell controls. “Using a combination of LC-MS/MS approaches with protein and peptide fractionation steps we identified 1103 proteins from the cytosolic fraction of the Escherichia coli strain MC4100.” [PMID:18304323](https://pubmed.ncbi.nlm.nih.gov/18304323/) [Table S2](Ishihama-Table-S2.tsv) identifies the E. coli ortholog by accession P02374 (now P0A7T7). Run `python extract_tables.py Ishihama-S2.xls Weimer-S1.xlsx` with xlrd and openpyxl on the original [Ishihama S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) and [Weimer S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx) workbooks.

## Mapping provenance

The [PTHR13479 tree](https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR13479) places the target graft along PTN000336666 → PTN000336729 → PTN000336742 → PTN000336745 → PTN002298221. The [PAINT 19.0 export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/) can be checked by selecting PTN002298221 in the last field of PAINT_TreeGrafter_Annotations_TOTAL.txt.gz and the ancestor identifiers in field 2 of IBD.gaf. The matching graft row and ancestral IBD lines are shown below. This release recovers two of the four GO terms attributed to the node in the imported GOA.

```tsv
PTHR13479:AN406	PTHR13479:SF40  GO:0003735;GO:0022627;  PC00202;	PTN002298221
PANTHER	PTN000336729	PTN000336729		GO:0022627	GO_REF:0000033	IBD	UniProtKB:P0A7T7	C			protein	taxon:2	20180810	GO_Central		
PANTHER	PTN000336666	PTN000336666		GO:0003735	GO_REF:0000033	IBD	UniProtKB:P0A7T7|SGD:S000000852	F			protein	taxon:	20200808	GO_Central
```

The [UniRule main rule](https://rest.uniprot.org/unirule/UR000035354) lists these GO cross-references.

```json
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0019843","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
```
