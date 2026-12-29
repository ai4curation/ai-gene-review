# bL33 in the Pseudomonas ribosome

“We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID:35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/) In [PDB 7UNU](https://www.rcsb.org/structure/7UNU), label chain BB is PAO1 bL33 (Q9HTN9), and chains Y and Z are 23S and 5S rRNA. Run `python check_structure.py 7UNU.cif.gz` with Biopython and SciPy, using the [deposited coordinates](https://files.rcsb.org/download/7UNU.cif.gz). The alignments use BLOSUM62 and gap opening and extension scores of −10 and −0.5. The RNA distances use modeled heavy atoms. [P0A7N9](https://rest.uniprot.org/uniprotkb/P0A7N9.fasta) is the E. coli K-12 ortholog.

KT2440 Q88CA0 and PAO1 Q9HTN9 share 47 identities across 51 aligned positions (lengths 51 and 51).

In 7UNU the closest modeled heavy atoms of PAO1 bL33 and 23S Ribosomal RNA (chain Y) are 2.3 Å apart. Of 26 bL33 positions within 5 Å, 23 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 bL33 and 5S Ribosomal RNA (chain Z) are 20.1 Å apart. Of 0 bL33 positions within 5 Å, 0 are identical in KT2440.

KT2440 Q88CA0 and E. coli P0A7N9 share 41 identities across 51 aligned residue pairs (lengths 51 and 55).

## Expression and fractionation

“This work delivers the first comprehensive systems biology insight into the electrogenic phenotype of P. putida KT2440 through carefully conducted transcriptomic, proteomic, and metabolomic analyses.” [PMID:39261865](https://pubmed.ncbi.nlm.nih.gov/39261865/) [Table S1](Weimer-Table-S1.tsv) identifies PP_5281 in the three KT2440 whole-cell controls. “Using a combination of LC-MS/MS approaches with protein and peptide fractionation steps we identified 1103 proteins from the cytosolic fraction of the Escherichia coli strain MC4100.” [PMID:18304323](https://pubmed.ncbi.nlm.nih.gov/18304323/) [Table S2](Ishihama-Table-S2.tsv) identifies RL33_ECOLI under P02436, the secondary accession of P0A7N9. To reproduce these two extracts, run `python extract_tables.py Ishihama-S2.xls Weimer-S1.xlsx` with xlrd and openpyxl on the [Ishihama workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) and [Weimer workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx).

## Electronic mappings

The [PTHR15238 tree](https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR15238) places the target graft along PTN000391312 → PTN000391343 → PTN008558786 → PTN000391350 → PTN000391352 → PTN002309830. In the [PAINT 19.0 release](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/), match PTN002309830 in the final field of PAINT_TreeGrafter_Annotations_TOTAL.txt.gz, then its ancestor IDs in column 2 of IBD.gaf. The bacterial cytosolic-complex gain is below the family root.

```tsv
PTHR15238:AN126	PTHR15238:SF1  GO:0003735;GO:0015934;GO:0022625;  PC00202;	PTN002309830
PANTHER	PTN000391343	PTN000391343		GO:0022625	GO_REF:0000033	IBD	UniProtKB:P0A7N9	C			protein	taxon:2	20170228	GO_Central
PANTHER	PTN000391312	PTN000391312		GO:0003735	GO_REF:0000033	IBD	UniProtKB:P0A7N9	F			protein	taxon:	20170228	GO_Central
PANTHER	PTN000391312	PTN000391312		GO:0015934	GO_REF:0000033	IBD	UniProtKB:P0A7N9	C			protein	taxon:	20180817	GO_Central
```

The matching condition set in [ARBA00026971](https://rest.uniprot.org/arba/ARBA00026971) requires IPR001705, IPR011332, IPR038584 and Bacteria. [UR000034401](https://rest.uniprot.org/unirule/UR000034401) uses MF_00294 for nonfragment bacterial proteins, with a separate branch for chloroplasts. The main rule emits these GO cross-references.

```json
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0019843","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
```
