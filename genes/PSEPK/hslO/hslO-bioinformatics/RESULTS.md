# Hsp33 redox switch and protein detection

Run `python compare_hsp33.py` with Biopython. It aligns the committed Q88R81 record globally to [E. coli K-12 Hsp33 P0A6Y5, UniSave version 151](https://rest.uniprot.org/unisave/P0A6Y5?format=txt&versions=151) using BLOSUM62 with gap-open −10 and gap-extension −0.5. Positions refer to the canonical sequences, starting at 1.

The full-length alignment has 109 identities in 286 aligned residue pairs (292 residues in P0A6Y5 and 299 in Q88R81).
E. coli Hsp33 Cys230 aligns to KT2440 Hsp33 Cys234.
E. coli Hsp33 Cys232 aligns to KT2440 Hsp33 Cys236.
E. coli Hsp33 Cys263 aligns to KT2440 Hsp33 Cys268.
E. coli Hsp33 Cys266 aligns to KT2440 Hsp33 Cys271.

The target and donor both match PTHR30111:SF1 and the Hsp33 N-terminal and C-terminal domain signatures. The two predicted target disulfides have the same pairings as the experimentally annotated disulfides in P0A6Y5. The full-length canonical numbering differs from the numbering used in the isolated structural construct.

Run `python extract_tables.py Ishihama-S2.xls Weimer-S1.xlsx` with xlrd and openpyxl. The [Ishihama workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) lists HSLO_ECOLI under P45803, a secondary accession of P0A6Y5. The [Weimer workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx) identifies Q88R81 in three KT2440 total-proteome controls. The extracted records retain the original identifiers. Only the first study fractionated the cytosol.

[RS-counts.csv](RS-counts.csv) preserves the header and complete PP_0252 row of the [authors’ footprint matrix at revision 8a02709](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv). All three glucose-grown KT2440 cultures yielded footprints for PP_RS01330.
