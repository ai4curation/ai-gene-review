# CobW evidence in KT2440

## Orthologs

The script [compare_cobw.py](compare_cobw.py) reads the target flat file and fetches the indicated UniSave versions of the assayed Rhodobacter capsulatus SB1003 protein (D5AV10, version 71) and the Pseudomonas aeruginosa PAO1 ortholog (Q9HZQ2, version 133). Run `python compare_cobw.py` with Biopython. All three carry TIGR02475. Global BLOSUM62 alignment uses a gap-opening score of −10 and extension score of −0.5. Positions are one-based.

Q88H57 and D5AV10 share 186 identities across 344 paired residues (355 and 348 residues, respectively).

Q88H57 14–21 (GFLGSGKT) aligns to D5AV10 14–21 (GFLGAGKT).

Q88H57 76–79 (CLCC) aligns to D5AV10 73–76 (CICC).

Q88H57 and Q9HZQ2 share 287 identities across 350 paired residues (355 and 375 residues, respectively).

Q88H57 14–21 (GFLGSGKT) aligns to Q9HZQ2 39–46 (GFLGAGKT).

Q88H57 76–79 (CLCC) aligns to Q9HZQ2 101–104 (CLCC).

Both alignments preserve the Walker A nucleotide-binding loop and three cysteines of the CXCC site. The site is shared with family members that acquire zinc. It does not determine the physiological metal.

## Genomic context and placement

PP_3508 and cobN (PP_3507) are separated by three bases and are transcribed in the same direction on the reverse strand. The AE015451.2 CDS records are complement(3980634..3981701) for cobW and complement(3976869..3980630) for cobN. These coordinates establish adjacency. A shared transcript and physical interaction have not been measured here. [KT2440 chromosome](https://www.ebi.ac.uk/ena/browser/view/AE015451.2)

The TreeGrafter node PTN002300953 is AN462, the PA2945 (Q9HZQ2) leaf below the PAINT gain node PTN000348904 (AN14). The PANTHER 19.0 lineage is AN0, AN14, AN432, AN447, AN457, AN462. The release has no reference leaf for Q88H57. To reproduce this check, use `PantherRelease().locate_node("PTN002300953")` and `tree("PTHR13748").lineage("AN462")` on the same release reader. The deposited PAINT slice assigns cytoplasm, zinc binding, zinc chaperone activity and protein maturation at AN14. The zinc-binding seed is E. coli YeiR. The zinc-delivery and maturation seeds lie on the AN15 daughter in eukaryotes. The cytoplasm seeds include E. coli YjiA. PAO1 inherits the zinc and maturation annotations. The KT2440 GOA file imports only cytoplasm through TreeGrafter. `just phylo PSEPK cobW` reports no IBA rows.

Q88H57 entry 104 has no annotated signal peptide or transmembrane segment. This topology is compatible with soluble CobW. The two parent ions for E. coli MC4100 YjiA (P24203) support the location at family level. [Ishihama-Table-S2.tsv](Ishihama-Table-S2.tsv) contains the first four columns for YjiA in sheet 1 of the authors’ [Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls).

## Native expression

[Weimer-Table-S1.tsv](Weimer-Table-S1.tsv) contains the identifiers and control log2 label-free quantifications from rows 3 and 232 of worksheet Add. File_2_Tab1. All three KT2440 total-proteome controls contain Q88H57. This establishes expression without resolving location, ligand or activity. [Weimer et al., Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx)

[RS-counts.csv](RS-counts.csv) contains the header and complete row for PP_3508 from the authors’ [ribosome-footprint dataset](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv).
