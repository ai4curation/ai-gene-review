# Human MTRFR contacts and family alignment

In model 1 of human 7A5H the closest modeled distances from MTRFR chain C to P-site tRNA, MTRES1 and 16S rRNA are 2.36, 2.75 and 2.37 Å, respectively. The measurements use polymer heavy atoms, the primary conformer and author identifiers. The TSV identifies each atom pair. The uncompressed coordinate file has SHA-256 `0afbf8a4abf7d3e9de54659e1777d67ca91c3497093c8876b4e91e6e2be06465`. [Deposited model](https://www.rcsb.org/structure/7A5H) · [Contacts](contacts.tsv)

The nearest modeled heavy-atom pair between MTRFR and tRNA is Arg99 NH1 to the phosphate oxygen OP2 of C72 (2.36 Å, author numbering). The paper separately describes an Arg99 contact with C71 in Figure S6C ([PMID:33243891](https://pubmed.ncbi.nlm.nih.gov/33243891/), “conserved Arg99 of the GGQ domain hydrogen-bonds with C71 of the terminal 3’CCA”). The closest-pair calculation reports one distance across the interface and does not assign hydrogen bonds.

Columns 133–135 of the PANTHER 19.0 alignment correspond to human G71, G72 and Q73. All 53 sequences have GGQ there. The PAINT gain contains 50 leaves. A 45-leaf clade contains all three donors. The other five have mitochondrial locations supported by inference in QuickGO. [Alignment and tree counts](family.txt) · [Database lookups](records.tsv)

The source tables record the MitoCoP protein group (worksheet 2, row 167), two Reactome events for MTRFR and the IntAct affinity-capture records for MYLK2. [Source records](records.tsv) · [IntAct experiments](intact.tsv)

From the repository root, with the project environment active, run the following commands to reproduce the tables.

```sh
d=genes/human/MTRFR/MTRFR-bioinformatics
python "$d/contacts.py" | diff "$d/contacts.tsv" -
python "$d/family.py" .cache/panther_release/PANTHER19.0.sqlite | diff "$d/family.txt" -
python "$d/records.py" records | diff "$d/records.tsv" -
python "$d/records.py" intact | diff "$d/intact.tsv" -
```
