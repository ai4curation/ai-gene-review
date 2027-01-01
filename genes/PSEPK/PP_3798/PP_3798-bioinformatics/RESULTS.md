# PP_3798 homolog assignment

PP_3798 and PA2404 share 128 identical residues across 180 global alignment columns, with 176 residues aligned in both sequences. The immediate flanks are homologous in the same order and orientation: PP_3797 aligns to PA2403 (260/406 identical columns) and PP_3799 to PA2405 (80/109). Each adjacent pair of coding sequences overlaps by four bases on the forward strand in both genomes. KT2440 RefSeq WP_010954628.1 identifies the focal sequence as a PA2404 family protein. UniProtKB Q88GC6 and PAO1 Q9I177 both have sequence version 1. The combination of full-length sequence conservation and conserved neighbors supports positional orthology.

Run `python compare_locus.py` with Biopython to retrieve the six KEGG entries and reproduce the table. The global alignments use BLOSUM62 with a gap opening score of −10 and extension score of −0.5. The denominator includes gap columns. [KT2440 records](https://rest.kegg.jp/get/ppu:PP_3797+ppu:PP_3798+ppu:PP_3799) · [PAO1 records](https://rest.kegg.jp/get/pae:PA2403+pae:PA2404+pae:PA2405)

```
KT2440  PAO1    lengths  identical/columns  paired
PP_3797 PA2403  397/403   260/406             394
PP_3798 PA2404  177/179   128/180             176
PP_3799 PA2405  106/109   80/109             106
```

InterPro IPR016922 covers residues 1–176 of the 177-residue target. This family integrates PF27732 and PIRSF029505. Its record has no GO mapping. The predicted transmembrane segment at residues 20–38 is compatible with the localization of FpvH. [InterPro target match](https://www.ebi.ac.uk/interpro/protein/UniProt/Q88GC6/)

The accompanying Weimer-Table-S1.tsv retains the identifiers, three control LFQ columns and three BES t0 columns from the PP_3798 row of worksheet Add. File_2_Tab1. There are numerical LFQ values for Q88GC6 in all three controls. Peptide uniqueness was not assessed. [Published workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx)

RS-counts.csv retains the published header and the PP_3798 row, which identifies PP_RS19770 and reports 116, 86 and 65 footprints. The two datasets support expression of the KT2440 gene. Neither study measures its localization, ligand binding or iron uptake. [Deposited count matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv)
