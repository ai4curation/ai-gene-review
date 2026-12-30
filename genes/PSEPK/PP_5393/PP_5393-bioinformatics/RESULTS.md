# PP_5393 copper-binding site and expression

Run `python compare_copz.py` with Biopython. The global BLOSUM62 alignment uses gap-open −10 and gap-extension −0.5. Its inputs are the committed KT2440 target sequence, [B. subtilis CopZ O32221 version 153](https://rest.uniprot.org/unisave/O32221?format=txt&versions=153) and [KT2440 PP_0588 Q88QA6 version 112](https://rest.uniprot.org/unisave/Q88QA6?format=txt&versions=112). Numbering starts at 1. Identity counts exclude gaps.

```text
PP_5393: 66 residues, 21/64 aligned pairs identical.
B. subtilis CopZ C13 -> PP_5393 C11
B. subtilis CopZ C16 -> PP_5393 C14
PP_0588: 65 residues, 25/64 aligned pairs identical.
B. subtilis CopZ C13 -> PP_0588 C11
B. subtilis CopZ C16 -> PP_0588 C14
```

Bacillus subtilis CopZ Cys13 and Cys16 align to PP_5393 Cys11 and Cys14. There are 21 identities over 64 aligned residue pairs. The 66-residue target contains one HMA domain (1–63). Its CGSC pair aligns to the experimental CopZ site. The other KT2440 protein PP_0588 has CGHC at the equivalent site. Both retain the potential ligands, so the comparison cannot distinguish their native recipients. [CopZ copper-binding measurements](https://pubmed.ncbi.nlm.nih.gov/12238948/)

## Native measurements

[RS-counts.csv](RS-counts.csv) preserves the header and complete PP_5393 row from the [authors’ ribosome-footprint matrix at revision 8a02709](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv). The glucose-grown KT2440 replicates have 3,010, 3,755 and 1,354 counts. [Tibocha-Bonilla et al.](https://pubmed.ncbi.nlm.nih.gov/40413180/)

The [Table 3 extract](van-Duuren-Table-3.tsv) records the authors’ shared comparison group, strain definitions, locus, protein name, fold change and identification score. The shared group retains one line for the parental and JD1 comparisons. It gives no individual peptide assignments. Download the [accepted manuscript in van Duuren’s dissertation, chapter 2, printed p. 39](https://edepot.wur.nl/176647#page=40) and run `python extract_table.py <pdf>` with PyMuPDF to reproduce the extract. [Published article](https://doi.org/10.1016/j.jbiotec.2011.08.030)
