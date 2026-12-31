# KCTD1 and its relatives in PTHR14499

Run the following commands from the project root with the project interpreter. The family analysis uses the local PANTHER 19.0 release and the PAINT rows in this family directory. The other two scripts retrieve the database records at the URLs given in their output.

```sh
python genes/human/KCTD1/KCTD1-bioinformatics/family.py
python genes/human/KCTD1/KCTD1-bioinformatics/records.py
python genes/human/KCTD1/KCTD1-bioinformatics/mappings.py
```

- **family.tsv** records the number of release-tree leaves under each of 11 PAINT nodes, the membership and common ancestor of each of 35 subfamilies, and the placement of all 492 leaves. Human KCTD1 Asp69 maps to alignment column 44 and is retained in all 16 SF65 sequences. Pro20 is outside the profile alignment. These measurements cannot distinguish corepression from other forms of AP-2 regulation.
- **records.tsv** contrasts the two ape SF119 records in the KCTD1 clade with the three primate SF112 records in the KCTD7 clade. UniProt retains SF119 for the two ape proteins. It names each of the three SF112 proteins KCTD15 and lists no PANTHER cross-reference. The family review leaves the transfer of KCTD7 membrane annotations to those three records unresolved.
- **reactome.tsv** identifies the compartment and the individual KCTD1 input for the modeled association with TFAP2 dimers.
- **mappings.tsv** gives the native InterPro2GO and UniProt compartment mappings and the conditions of the matching ARBA rule. The human oligomerization evidence comes from the experiments cited on the gene rows.
