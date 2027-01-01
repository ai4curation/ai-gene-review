# PP_5094 and the experimentally characterized E. coli YggS

P67080 and Q88CT6 share 128 identical residues in 224 aligned residue pairs. The alignment covers 224 of 228 KT2440 residues and 224 of 234 E. coli residues. E. coli K36 aligns to KT2440 K36. The local nine-residue sequences are LAVSKTKPA in E. coli and LAVSKTKPA in KT2440.

Run `python compare_binding_site.py P67080.txt ../PP_5094-uniprot.txt` from this folder with the E. coli UniProt record. The script checks both accessions and sequence versions and uses a global BLOSUM62 alignment with affine gap penalties. Protein numbering is one-based. [E. coli YggS, P67080](https://www.uniprot.org/uniprotkb/P67080/entry)

## TreeGrafter and PAINT

PANTHER 19 places PTN004128245 at the internal node AN339 of PTHR10146. Its lineage is AN0, AN299, AN328, AN333, AN339. The reference tree lacks Q88CT6 as a leaf. The graft descends from the root PLP-binding and cytoplasm node PTN000015833. It lies outside PTN000015836, the Unikont vitamin B6 metabolic process node. These relationships can be reproduced with `PantherRelease.locate_node` and `FamilyTree.lineage`. [Family assessment](../../../../interpro/panther/PTHR10146/PTHR10146-review.yaml) · [PAINT snapshot](../../../../interpro/panther/PTHR10146/PTHR10146-paint.tsv)

## Primary data extracts

- Weimer-Table-S1.tsv contains columns A–C and G–I of rows 3 and 1407 of worksheet Add. File_2_Tab1. All three control samples have a quantified total-proteome value for KT2440 Q88CT6. [Additional file 2, Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx)
- RS-counts.csv contains the header and PP_5094 row of the authors' ribosome-profiling dataset. It maps PP_5094 to PP_RS26550 and reports 3011, 3235 and 1909 counts. [Primary count matrix, revision 8a02709](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv)
- Ishihama-Table-S2.tsv contains the first four columns of Sheet1, rows 1 and 609. YGGS_ECOLI was detected in the MC4100 cytosolic fraction. P52054, the accession used in the table, is a secondary accession of P67080. [Additional file 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) · [UniProt accession history](https://www.uniprot.org/uniprotkb/P67080/entry)
