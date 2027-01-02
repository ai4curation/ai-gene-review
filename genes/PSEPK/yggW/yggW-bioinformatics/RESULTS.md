# Comparison of KT2440 YggW with HemW and HemN

Run `python compare_hemw.py` with Biopython from this checkout. The script aligns the committed canonical KT2440 YggW sequence (Q88CS9) independently to the assayed E. coli K-12 HemW (P52062) and the KT2440 biosynthetic paralog HemN (Q88F35). It uses global BLOSUM62 alignments with gap-open −10 and gap-extension −0.5. Counts exclude gaps. Residue positions start at 1 and use sequence version 1 for P52062 and Q88CS9.

P52062 and Q88CS9 share 221 identities in 366 aligned residue pairs.
P52062 C16 aligns to Q88CS9 C28.
P52062 C20 aligns to Q88CS9 C32.
P52062 C23 aligns to Q88CS9 C35.
P52062 F25 aligns to Q88CS9 F37.
Q88F35 and Q88CS9 share 109 identities in 361 aligned residue pairs.

Haskamp et al. compared the three cluster-ligating cysteines and the following phenylalanine with the four-cysteine motif in HemN. P52062 and Q88CS9 have both the HemW-like signature IPR004559 and subfamily PTHR13932:SF5. Q88F35 belongs to the biosynthetic SF6 subfamily. These observations place Q88CS9 with the heme-delivery proteins. The sequence cannot identify its native acceptor. [Biochemical comparison](https://pubmed.ncbi.nlm.nih.gov/29282292/)

The complete header and PP_5101 row in [RS-counts.csv](RS-counts.csv) come from the [authors’ count matrix at revision 8a02709](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv). Match the first field to PP_5101. All three glucose-grown KT2440 replicates have footprints for PP_RS26585 (hemW). This identifies translation at the locus. [Ribo-Seq study](https://pubmed.ncbi.nlm.nih.gov/40413180/)
