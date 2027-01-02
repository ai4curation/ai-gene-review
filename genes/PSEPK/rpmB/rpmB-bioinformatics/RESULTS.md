# KT2440 bL28 at the 23S rRNA surface

“We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID:35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/) In [PDB 7UNU](https://www.rcsb.org/structure/7UNU), label chain WA is PAO1 bL28 Q9HTN8. Chains Y and Z are 23S and 5S rRNA. Run `python check_structure.py 7UNU.cif.gz` with Biopython and SciPy using the [deposited coordinates](https://files.rcsb.org/download/7UNU.cif.gz). The script compares heavy atoms and aligns Q88C99 to Q9HTN8 and [E. coli P0A7M2](https://rest.uniprot.org/uniprotkb/P0A7M2.fasta) with BLOSUM62, gap opening −10 and extension −0.5.

KT2440 Q88C99 and PAO1 Q9HTN8 share 70 identities across 78 aligned positions (lengths 78 and 78).

In 7UNU the closest modeled heavy atoms of PAO1 bL28 and 23S Ribosomal RNA (chain Y) are 2.5 Å apart. Of 44 bL28 positions within 5 Å, 43 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 bL28 and 5S Ribosomal RNA (chain Z) are 68.2 Å apart. Of 0 bL28 positions within 5 Å, 0 are identical in KT2440.

KT2440 Q88C99 and E. coli P0A7M2 share 60 identities across 78 aligned residue pairs (lengths 78 and 78).

## Proteomic observations

“Using a combination of LC-MS/MS approaches with protein and peptide fractionation steps we identified 1103 proteins from the cytosolic fraction of the Escherichia coli strain MC4100.” [PMID:18304323](https://pubmed.ncbi.nlm.nih.gov/18304323/) [Table S2](Ishihama-Table-S2.tsv) identifies E. coli bL28 as RL28_ECOLI (P02428, secondary accession of P0A7M2). “This work delivers the first comprehensive systems biology insight into the electrogenic phenotype of P. putida KT2440 through carefully conducted transcriptomic, proteomic, and metabolomic analyses.” [PMID:39261865](https://pubmed.ncbi.nlm.nih.gov/39261865/) [Table S1](Weimer-Table-S1.tsv) identifies Q88C99 in each of the three KT2440 whole-cell controls. Run `python extract_tables.py Ishihama-S2.xls Weimer-S1.xlsx` with xlrd and openpyxl on the [Ishihama workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) and [Weimer workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx).

## Mapping provenance

The [PTHR13528 tree](https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR13528) places the target graft on the path PTN001004914 → PTN008549586 → PTN001413430 → PTN001413431 → PTN002298533. In the [PAINT 19.0 export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/), select PTN002298533 in the last field of PAINT_TreeGrafter_Annotations_TOTAL.txt.gz and its ancestors in field two of IBD.gaf. The structural gain sits at the family root. The cytosolic gain is on the proteobacterial branch.

```tsv
PTHR13528:AN339	PTHR13528:SF2  GO:0003735;GO:0022625;  PC00202;	PTN002298533
PANTHER	PTN001004914	PTN001004914		GO:0003735	GO_REF:0000033	IBD	UniProtKB:P0A7M2|SGD:S000004806	F			protein	taxon:	20170228	GO_Central
PANTHER	PTN001413430	PTN001413430		GO:0022625	GO_REF:0000033	IBD	UniProtKB:P0A7M2	C			protein	taxon:1224	20170228	GO_Central
```

[UR000036472](https://rest.uniprot.org/unirule/UR000036472) matches nonfragment bacterial MF_00373 proteins and has a separate chloroplast condition set. Its main rule emits these GO cross-references.

```json
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0019843","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
```
