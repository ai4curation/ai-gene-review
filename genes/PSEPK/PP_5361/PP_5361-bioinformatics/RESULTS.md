# PP_5361 sequence and native expression

## Comparison with biochemically characterized ZigA

The assayed ATCC 17978 gene A1S_3411 encodes ABO13800.2 (421 residues). UniParc UPI0001786266 links this sequence to retired UniProtKB A3MA56, sequence version 2. The ENA CDS translation and UniSave entry 43 agree. The functional comparison uses this experimental donor. PAO1 PA5535 (Q9HT39) is a closer sequence comparator with no experimental GO annotation in the query.

ABO13800.2 and Q88C22 share 254 identities across 400 paired residues, covering 400 of 402 target residues. Donor residues 31–38 (GFLGAGKT) align to Q88C22 residues 12–19 (GFLGAGKS). The lysine is retained and the following threonine is replaced by serine, consistent with the Walker A GxxxxGK[S/T] consensus. The zinc-binding CICC sequence at donor residues 91–94 aligns exactly to Q88C22 residues 71–74. The independently identified target and PAO1 proteins both match the ZigA-specific NCBIfam NF038288. PA5535 and Q88C22 share 312 identities across 400 paired residues and have identical P-loop and CICC sequences.

Run `python compare_ziga.py ABO13800.2.fna Q9HT39.txt` using the [ENA coding sequence](https://www.ebi.ac.uk/ena/browser/api/fasta/ABO13800.2) and [PA5535 entry 111](https://rest.uniprot.org/unisave/Q9HT39?versions=111&format=txt). The script uses the tracked KT2440 UniProt sequence (Q88C22 entry 98, sequence version 1), genetic code 11, a global BLOSUM62 alignment and gap penalties of 10 and 0.5. The [archived donor record](https://rest.uniprot.org/unisave/A3MA56?versions=43&format=txt) identifies the original locus and versioned CDS.

## Native measurements

Weimer-Table-S1.tsv contains columns A–C and G–I from rows 3 and 93 of worksheet Add. File_2_Tab1. Q88C22 is quantified in all three KT2440 total-proteome controls. This identifies the protein without measuring activity, metal occupancy or compartment. [Weimer et al., Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx)

RS-counts.csv contains the header and complete PP_5361 row from the [ribosome-footprint dataset](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv). It maps PP_5361 to PP_RS27915 and the name zigA and records translation in three samples.

PRECISE321-Zur.tsv reproduces the single PP_5361 membership row and header from the [checked PRECISE321 export](../../../../projects/P_PUTIDA/tf_census/imodulon/memberships.tsv). PP_5361 belongs to the Zur expression module with a weight of 0.3084223 against a threshold of 0.0379699. RegPrecise independently lists PP5361, under the alias yciC, in the predicted KT2440 Zur regulon. Expression covariance and a comparative regulatory prediction support a zinc-related role. Neither measures physical Zur binding or identifies a zinc recipient. [RegPrecise regulon 16067](https://regprecise.lbl.gov/regulon.jsp?regulon_id=16067)
