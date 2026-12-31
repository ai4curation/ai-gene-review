# Frr homologs and experimental evidence

KT2440 Frr (Q88MH7) shares 130 of 185 aligned residues with PAO1 Frr (O82853) and 105 of 185 with E. coli K-12 Frr (P0A805). Each alignment covers both proteins end to end without gaps. All three carry the RRF family signature IPR002661 and belong to PTHR20982:SF3. The characterized PAO1 protein is also the PANTHER leaf used by TreeGrafter for KT2440. [KT2440, entry 112](https://rest.uniprot.org/unisave/Q88MH7?versions=112&format=txt) · [PAO1, entry 126](https://rest.uniprot.org/unisave/O82853?versions=126&format=txt) · [K-12, entry 159](https://rest.uniprot.org/unisave/P0A805?versions=159&format=txt)

To reproduce the counts, download the two linked donor flat files. Run `python compare_frr.py O82853.txt P0A805.txt` with Biopython 1.85. The script uses the committed KT2440 sequence and the first global BLOSUM62 alignment with gap opening −10 and extension −0.5. The denominator counts aligned residue pairs.

## Proteomics

Ishihama et al. identified Frr in the E. coli MC4100 cytosolic fraction. Supplementary Table S2, Sheet1 row 124, lists 26 observed parent ions for RRF_ECOLI. Its accession P16174 is the secondary accession on the K-12 P0A805 record. The accompanying TSV preserves the first four columns of that row. [PMID:18304323](https://pubmed.ncbi.nlm.nih.gov/18304323/) · [Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls)

Ray et al. identified PP_1594 protein in KT2440 and measured a cobalt-to-control abundance ratio of 2.83 for spot 559. Table 1 reports abundance under metal exposure. A mechanistic assay of Frr would measure binding or recycling. [PMID:23235558, Table 1](https://doi.org/10.1039/C2MT20147J) · [Author copy with table](https://www.researchgate.net/publication/233908999_Pseudomonas_putida_KT2440_response_to_nickel_or_cobalt_induced_stress_by_quantitative_proteomics)

The published KT2440 fitness matrix has 4,732 locus rows and 332 experiment columns. Its locusId column has no PP_1594 entry, so the matrix supplies no native disruption phenotype for Frr. [PMID:38323821](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Matrix revision](https://github.com/fModules/putida-code/blob/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data/rb_tn_Seq_332.csv)
