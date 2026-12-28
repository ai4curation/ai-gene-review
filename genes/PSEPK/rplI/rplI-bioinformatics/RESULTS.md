# KT2440 bL9 and its rRNA contacts

“We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID:35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/) In [7UNU](https://www.rcsb.org/structure/7UNU), chain FA is PAO1 bL9 Q9HUN2. Run `python check_structure.py 7UNU.cif.gz` with Biopython and SciPy. The script compares modeled heavy atoms with chains A and Y and uses a global BLOSUM62 alignment (gap open −10, extension −0.5). The [E. coli donor sequence](P0A7R1.fasta) is from [UniProt P0A7R1](https://www.uniprot.org/uniprotkb/P0A7R1/entry).

KT2440 Q88DF1 and PAO1 Q9HUN2 share 108 identities across 148 aligned positions (lengths 148 and 148).

In 7UNU the closest modeled heavy atoms of PAO1 bL9 and 16S Ribosomal RNA (chain A) are 19.1 Å apart. Of 0 bL9 positions within 5 Å, 0 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 bL9 and 23S Ribosomal RNA (chain Y) are 3.0 Å apart. Of 8 bL9 positions within 5 Å, 7 are identical in KT2440.

KT2440 Q88DF1 and E. coli P0A7R1 share 93 identities across 148 aligned residue pairs (lengths 148 and 149).

The E. coli bL9 disome interface aligns to KT2440 as follows: K83 to T82, K89 to K88, F91 to F90.

“To comprehensively visualize bacterial translation, we reactivated ex vivo-derived E. coli polysomes in the PURE in vitro translation system and analyzed the actively elongating polysomes by cryo-EM.” [PMID:38409277](https://pubmed.ncbi.nlm.nih.gov/38409277/) “Our interface model provides mechanistic insights into the bL9 CTD interaction with the 16S rRNAQ; bL9L’s key interacting residue is Phe91, which reaches into the groove of h5/15Q and stacks with U368, which in turn base pairs with A55.” [PMID:38409277](https://pubmed.ncbi.nlm.nih.gov/38409277/) “This interaction is stabilized by the positively charged residues Lys83 and Lys89.” [PMID:38409277](https://pubmed.ncbi.nlm.nih.gov/38409277/) The donor contact involves a second ribosome. A single initiation complex contains no equivalent neighboring particle.

## Proteomic measurements

“Using a combination of LC-MS/MS approaches with protein and peptide fractionation steps we identified 1103 proteins from the cytosolic fraction of the Escherichia coli strain MC4100.” [PMID:18304323](https://pubmed.ncbi.nlm.nih.gov/18304323/) [Ishihama Table S2](Ishihama-Table-S2.tsv) lists bL9 as P02418, a secondary accession for P0A7R1. “This work delivers the first comprehensive systems biology insight into the electrogenic phenotype of P. putida KT2440 through carefully conducted transcriptomic, proteomic, and metabolomic analyses.” [PMID:39261865](https://pubmed.ncbi.nlm.nih.gov/39261865/) [Weimer Table S1](Weimer-Table-S1.tsv) lists Q88DF1 in the three whole-cell controls. Run `python extract_tables.py Ishihama-S2.xls Weimer-S1.xlsx` with xlrd and openpyxl on the [Ishihama workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) and [Weimer workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx).

## UniRule provenance

The main rule of [UR000103193](https://rest.uniprot.org/unirule/UR000103193) emits these GO cross-references.

```json
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0019843","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
```
