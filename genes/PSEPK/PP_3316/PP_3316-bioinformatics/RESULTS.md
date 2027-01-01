# Coding start and expression of KT2440 PP_3316

The submitted chromosome and the RefSeq chromosome annotate the same reverse-strand locus with different starts. Their proteins share the entire shorter sequence and the same stop codon.

AE015451.2 PP_3316 complement(3751060..3753882) AAN68923.1 940 aa
NC_002947.4 PP_RS17290 complement(3751060..3753831) WP_049587857.1 923 aa
The entire 923-residue RefSeq translation matches the last 923 residues of the submitted translation.

Run `python check_models.py AE015451.2.embl GCF_000007565.2_ASM756v2_genomic.gbff.gz` on the two versioned genome records. [ENA AE015451.2](https://www.ebi.ac.uk/ena/browser/view/AE015451.2) · [RefSeq assembly GCF_000007565.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000007565.2/)

The authors' ribosome-profiling table reports 1690, 1726 and 1155 footprints for PP_3316 in three native KT2440 samples. Its 2772-nt feature agrees with the RefSeq CDS length including the stop codon. Counts summed over the gene do not resolve the initiation site. The two-line CSV preserves the original header and locus row. [Published RS-counts.csv, revision 8a02709](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv)

## PANTHER placement and compartment evidence

PANTHER 19.0 places the GOA TreeGrafter reference PTN002267805 at PTHR11638 AN527, the PA0459/Q9I659 leaf. Its lineage is AN0, AN506, AN525, AN527. Q88HN7 is assigned to SF145 in UniProt and is absent from the reference leaf index. The PAINT root PTN000181243 (AN0) carries cytoplasm, ATP hydrolysis activity and cellular response to heat. The family review proposes excluding four clades from the heat-response annotation. Their roots AN507, AN184, AN790 and AN43 are all outside the graft lineage. These findings can be reproduced with `PantherRelease.locate_node` and `FamilyTree.lineage` against PANTHER19.0.sqlite. [Family assessment](../../../../interpro/panther/PTHR11638/PTHR11638-review.yaml)

Ishihama et al. identified two bacterial PAINT root comparators in the E. coli MC4100 cytosolic fraction. The TSV preserves the identifiers, descriptions and observed-parent-ion counts from the first four columns of Supplementary Table S2, Sheet1, rows 27 and 403. CLPB_ECOLI uses the secondary accession P03815 for P63284. CLPA_ECOLI uses P15716 for P0ABH9. This fractionation did not measure KT2440 PP_3316. [Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls)
