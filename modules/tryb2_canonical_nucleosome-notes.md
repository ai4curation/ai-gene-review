# Chain assignments in the T. brucei canonical nucleosome

The archive lists the chain identifier in `pdbx_strand_id` and the aligned reference accession in `pdbx_db_accession`. The ten records below come from the `_struct_ref_seq` table. [PDB 8COM, deposited mmCIF](https://files.rcsb.org/download/8COM.cif.gz)

```text
loop_
_struct_ref_seq.align_id
_struct_ref_seq.ref_id
_struct_ref_seq.pdbx_PDB_id_code
_struct_ref_seq.pdbx_strand_id
_struct_ref_seq.seq_align_beg
_struct_ref_seq.pdbx_seq_align_beg_ins_code
_struct_ref_seq.seq_align_end
_struct_ref_seq.pdbx_seq_align_end_ins_code
_struct_ref_seq.pdbx_db_accession
_struct_ref_seq.db_align_beg
_struct_ref_seq.pdbx_db_align_beg_ins_code
_struct_ref_seq.db_align_end
_struct_ref_seq.pdbx_db_align_end_ins_code
_struct_ref_seq.pdbx_auth_seq_align_beg
_struct_ref_seq.pdbx_auth_seq_align_end
1  1 8COM A 1 ? 132 ? Q4GYX7 2   ? 133 ? 1   132
2  2 8COM B 1 ? 99  ? Q57Z31 2   ? 100 ? 1   99
3  3 8COM C 1 ? 133 ? Q57YA3 2   ? 134 ? 1   133
4  4 8COM D 1 ? 111 ? Q389T1 2   ? 112 ? 1   111
5  1 8COM E 1 ? 132 ? Q4GYX7 2   ? 133 ? 1   132
6  2 8COM F 1 ? 99  ? Q57Z31 2   ? 100 ? 1   99
7  3 8COM G 1 ? 133 ? Q57YA3 2   ? 134 ? 1   133
8  4 8COM H 1 ? 111 ? Q389T1 2   ? 112 ? 1   111
9  5 8COM I 1 ? 145 ? 8COM   -72 ? 72  ? -72 72
10 6 8COM J 1 ? 145 ? 8COM   -72 ? 72  ? -72 72
```

The alignment ranges above describe sequence coverage. For the DNA visible in the reconstruction, Deák et al. report “We could reliably model only 126 bp of the 145 bp present, presuming that the missing ends of the DNA are flexibly tethered (Figure 2C).” [PMID:37427792, Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC10450195/)
