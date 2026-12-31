# Comparison of KT2440 HslR with the assayed E. coli homolog

KT2440 HslR (Q88R83) and E. coli K-12 Hsp15 (P0ACG8) share 71 identical residues across 131 aligned residue pairs (54.2% identity). Both proteins are 133 residues long and both contain the S4 RNA-binding domain (IPR002942) and Hsp15 C-terminal domain (IPR060490). [KT2440 entry 106](https://rest.uniprot.org/unisave/Q88R83?versions=106&format=txt) · [K-12 entry 130](https://rest.uniprot.org/unisave/P0ACG8?versions=130&format=txt)

Figure 4 of Safdari et al. places E. coli Arg19 near the P-site tRNA and Arg10, Arg24, Arg28, Lys44 and Ser46 near H68 or H69 of 23S rRNA. Their aligned residues in KT2440 are Arg21, Arg12, Arg26, Lys30, Lys46 and Gly48, respectively. The positive charge is conserved at all five basic positions. Ser46 is replaced by glycine. The authors did not resolve individual hydrogen bonds at this interface. In an alignment anchored on the E. coli sequence, the PAO1 homolog PA5195 also has positive residues at the five basic positions. [PAO1 entry 116](https://rest.uniprot.org/unisave/Q9HTZ4?versions=116&format=txt) [Primary structure paper, Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC9757039/)

Ishihama et al., supplementary Table S2, Sheet1 row 1074, identifies HSLR_ECOLI in the MC4100 cytosolic lysate with two observed parent ions. P45802 is a secondary accession of P0ACG8. The accompanying TSV preserves the first four columns of the row. [Primary study](https://pubmed.ncbi.nlm.nih.gov/18304323/) · [Supplementary table](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls)

PP_0250 has fitness measurements in 332 experiments in the Borchert et al. KT2440 dataset. Matching the sample identifiers to the published temperature field returned 30 °C for all 332. The dataset supplies no temperature comparison for this locus. [Primary study](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Fitness matrix and sample metadata](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

## Reproduction

From the repository root, run `uv run --script genes/PSEPK/hslR/hslR-bioinformatics/compare_hslr.py`. The script downloads the two pinned UniSave entries and both CSVs from the dataset revision linked above into a temporary directory. For an offline run with those inputs already saved, pass `P0ACG8.txt Q9HTZ4.txt raw_data/` as the three arguments.

The script compares the gene folder's KT2440 sequence and the donor using the first optimal global BLOSUM62 alignment in Biopython 1.85, with gap opening −10 and extension −0.5. The two donor-to-Pseudomonas alignments are merged on the common K-12 sequence for residue mapping. Positions are one-based and the identity denominator excludes gap columns.
