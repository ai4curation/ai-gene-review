# KT2440 uL1 and its RNA targets

KT2440 uL1 (Q88QP4, 231 residues) and E. coli K-12 uL1 (P0A7L0, 234 residues) share 163 identities across 231 aligned residue pairs.

Run `python compare_ul1.py` with Biopython. The alignment uses the committed target and E. coli entry version 169. [K-12 reference sequence](https://rest.uniprot.org/unisave/P0A7L0?format=txt&versions=169)

Weimer et al. detected RplA in KT2440. The primary data extract preserves columns A–D and G–I of rows 3 and 29 in worksheet `Add. File_2_Tab1`. The three control log2 LFQ values measure native protein abundance. [PMID 39261865, Additional file 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx) · [Extract](PMID_39261865-Table-S1.tsv)

Ishihama et al. identified E. coli MC4100 RL1_ECOLI (P02384, now a secondary accession of P0A7L0) in the cytosolic fraction. The extract preserves columns A–C of Sheet1, rows 1 and 48. [PMID 18304323, Additional file 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) · [Extract](PMID_18304323-Table-S2.tsv)

Fu et al.'s published L1 RNA alignment contains a forward-strand KT2440 chromosome match at 535091–535117. PP_0443 (rplK) starts at 535135, and PP_0444 (rplA) immediately follows it. The predicted RNA element ends 18 nucleotides before the rplK start coordinate. This identifies a candidate binding site in the native locus. [PMID 23396277, supplementary Alignments/L1RNA.sto](https://pmc-oa-opendata.s3.amazonaws.com/PMC3616713.1/supp_gkt055_nar-02964-n-2012-File007.zip) · [KT2440 alignment row](PMID_23396277-L1RNA.txt) · [rplK coordinates](https://www.kegg.jp/entry/ppu:PP_0443) · [rplA coordinates](https://www.kegg.jp/entry/ppu:PP_0444)
