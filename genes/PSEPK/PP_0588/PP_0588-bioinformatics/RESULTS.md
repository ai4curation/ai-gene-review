# PP_0588 and the CopZ copper-binding site

Run `python compare_copz.py` with Biopython. The script aligns the sequence in the committed Q88QA6 record to [CopZ O32221 version 153](https://rest.uniprot.org/unisave/O32221?format=txt&versions=153) and compares [PP_5393 Q88BZ0 version 95](https://rest.uniprot.org/unisave/Q88BZ0?format=txt&versions=95) separately. Global alignment uses BLOSUM62 and gap-open and extension scores of −10 and −0.5. Positions are one-based. Identity counts exclude alignment gaps.

```text
PP_0588: 65 residues, 25/64 aligned pairs identical.
B. subtilis CopZ C13 -> PP_0588 C11
B. subtilis CopZ C16 -> PP_0588 C14
PP_5393: 66 residues, 21/64 aligned pairs identical.
B. subtilis CopZ C13 -> PP_5393 C11
B. subtilis CopZ C16 -> PP_5393 C14
```

Bacillus subtilis CopZ Cys13 and Cys16 align to Cys11 and Cys14 of KT2440 PP_0588. Both pairs lie in an MXCXXC motif. The HMA domain occupies residues 1–63 of the 65-residue target. The second KT2440 HMA protein PP_5393 also retains both cysteines. This comparison identifies a plausible copper-binding site but cannot resolve native partners, metal selectivity, or the division of labor between the two KT2440 proteins. [CopZ metal-binding study](https://pubmed.ncbi.nlm.nih.gov/12238948/)

## Native expression

[RS-counts.csv](RS-counts.csv) is the header and PP_0588 line from the authors’ [KT2440 footprint matrix](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv). It maps PP_0588 to PP_RS03095 and reports counts of 904, 923 and 273 in three cultures. [Ribosome profiling](https://pubmed.ncbi.nlm.nih.gov/40413180/)
