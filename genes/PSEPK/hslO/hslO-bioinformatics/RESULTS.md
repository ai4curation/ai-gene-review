# Hsp33 redox switch and protein detection

Run `python compare_hsp33.py` with Biopython. It aligns the committed Q88R81 record globally to [E. coli K-12 Hsp33 P0A6Y5, UniSave version 151](https://rest.uniprot.org/unisave/P0A6Y5?format=txt&versions=151) using BLOSUM62 with gap-open −10 and gap-extension −0.5. Both P0A6Y5 and Q88R81 have UniProt sequence version 1. Positions start at 1 in each canonical sequence.

The full-length alignment has 109 identities in 286 aligned residue pairs (292 residues in P0A6Y5 and 299 in Q88R81).
E. coli Hsp33 Cys230 aligns to KT2440 Hsp33 Cys234.
E. coli Hsp33 Cys232 aligns to KT2440 Hsp33 Cys236.
E. coli Hsp33 Cys263 aligns to KT2440 Hsp33 Cys268.
E. coli Hsp33 Cys266 aligns to KT2440 Hsp33 Cys271.

The target and donor both match PTHR30111:SF1 and the Hsp33 N-terminal and C-terminal domain signatures. The two predicted target disulfides have the same pairings as the experimentally annotated disulfides in P0A6Y5.

Won et al. report the four ligands as Cys232, Cys234, Cys262 and Cys265. In the deposited 1XJH structure, the four zinc contacts in `_struct_conn` identify the corresponding chain A residues below. The sequence alignment in `_struct_ref_seq` maps chain A residues 2–62 to P0A6Y5 residues 225–285. The deposition lists residue 1 as an initiating methionine. The structured claims use the canonical sequence coordinates. [Won et al.](https://pubmed.ncbi.nlm.nih.gov/15328602/) · [1XJH mmCIF](https://files.rcsb.org/download/1XJH.cif)

| Zinc ligand in the paper (N- to C-terminal order) | 1XJH chain A | E. coli P0A6Y5, sequence version 1 | KT2440 Q88R81, sequence version 1 |
| --- | --- | --- | --- |
| Cys232 | 7 | 230 | 234 |
| Cys234 | 9 | 232 | 236 |
| Cys262 | 40 | 263 | 268 |
| Cys265 | 43 | 266 | 271 |

Run `python extract_tables.py Ishihama-S2.xls Weimer-S1.xlsx` with xlrd and openpyxl. The [Ishihama workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) lists HSLO_ECOLI under P45803, a secondary accession of P0A6Y5. The [Weimer workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx) identifies Q88R81 in three KT2440 total-proteome controls. The extracted records retain the original identifiers. Only the first study fractionated the cytosol.

[RS-counts.csv](RS-counts.csv) preserves the header and complete PP_0252 row of the [authors’ footprint matrix at revision 8a02709](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv). All three glucose-grown KT2440 cultures yielded footprints for PP_RS01330.
