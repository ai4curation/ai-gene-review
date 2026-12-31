# NfuA sequence comparison and expression in KT2440

Run `python compare_nfua.py` with Biopython. The global BLOSUM62 alignment uses the committed Q88KB2 record and [E. coli P63020, UniSave version 155](https://rest.uniprot.org/unisave/P63020?format=txt&versions=155), gap open −10 and extension −0.5. Positions start at 1 and identities exclude gaps.

The full-length alignment has 103 identities in 191 aligned residue pairs (191 residues in P63020 and 194 in Q88KB2).
E. coli NfuA Cys149 aligns to KT2440 NfuA Cys152.
E. coli NfuA Cys152 aligns to KT2440 NfuA Cys155.

Both proteins match the NfuA family (IPR017726), the A-type carrier core (IPR000361) and the Nfu domain (IPR001075). Q88KB2 lists both aligned residues as predicted ligands. The comparison supports transfer of the carrier function. It does not identify the native recipient.

[Weimer et al., Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx) reports PP_2378/Q88KB2 in the total proteome. Run `python extract_table.py 12934_2024_2509_MOESM3_ESM.xlsx` with openpyxl to extract the accession and its three control measurements from sheet `Add. File_2_Tab1` to [Weimer-Table-S1.tsv](Weimer-Table-S1.tsv).

[RS-counts.csv](RS-counts.csv) preserves the header and PP_2378 row from [the authors’ footprint-count matrix, revision 8a02709](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv). Each of the three glucose-grown KT2440 cultures yielded footprints at PP_2378.
