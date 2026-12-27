# Human bS1m and the PTHR13447 family

**Contacts in human mitoribosomes.** In 3J9M, chain AW contacts seven protein chains at a 4 Å heavy-atom cutoff. Amunts et al. identify bS1m, bS21m and mS37 at the mRNA exit in Figure 6C. In 7QI4, the nearest modeled mRNA atom is 26.21 Å from bS1m and the nearest 12S rRNA atom is 6.56 Å away. Both structures place the protein in a network of protein contacts. The measurements apply to deposited atoms in those particles. [PMID:25838379](https://pubmed.ncbi.nlm.nih.gov/25838379/) · [PMID:38769321](https://pubmed.ncbi.nlm.nih.gov/38769321/) · [Distances and source hashes](structure.txt) · [Chain and sample identities](mappings.tsv)

**Cellular capture.** Castello Table S1 row 542 identifies MRPS28 in the crosslinked human HeLa sample. Baltz Table S1 row 182 identifies the MRPS28 protein group in human HEK293 cells. The worksheets contain protein identifications and enrichment measurements. Neither assigns an RNA nucleotide to MRPS28. MitoCoP Table S1 independently identifies Q9Y2Q9 as the leading accession of group 11775. [Castello supplement](https://ars.els-cdn.com/content/image/1-s2.0-S0092867412005764-mmc1.xls?download=1) · [Baltz supplement](https://ars.els-cdn.com/content/image/1-s2.0-S1097276512004376-mmc1.xls?download=1) · [MitoCoP supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx) · [Extracted rows](tables.tsv)

**Family alignment.** Of the 29 PANTHER 19.0 leaves, 28 retain lysine at the column corresponding to human Lys119. Xenopus A0A8J1KWC5 has proline immediately after an eight-position gap. Xenopus A0A8J1L0V3 retains lysine and also carries an InterPro TPD52 signature. These are sequence predictions. Bovine P82928 shares 157 of 182 jointly occupied alignment positions with human bS1m and maps to chain f of the bovine 28S structure. [Alignment and InterPro results](family.txt) · [3JD5](https://www.rcsb.org/structure/3JD5)

**Reactome.** Each of the eleven human events reaches Q9Y2Q9 through the 28S complex R-HSA-5368239 and MRPS28 entity R-HSA-5368201. [Reactome](https://reactome.org/content/detail/R-HSA-5368201) · [Event paths](participants.tsv)

## Reproduction

Run from the repository root with the project Python environment, the pinned PANTHER 19.0 release, Biopython, SciPy, openpyxl and xlrd.

```sh
b=genes/human/MRPS28/MRPS28-bioinformatics
python "$b/structure.py" > "$b/structure.txt"
python "$b/family.py" > "$b/family.txt"
python "$b/records.py" tables > "$b/tables.tsv"
python "$b/records.py" mappings > "$b/mappings.tsv"
python "$b/records.py" participants > "$b/participants.tsv"
```

For locally downloaded publisher workbooks, pass `--castello PATH --baltz PATH` to `records.py tables`. The respective Table S1 SHA-256 values were `5597b8c3690f652d31f419df9e0c4866d08ab8680526425f9768bfb53bc83a3b` and `9a41f6a82fb688fa3bd3437030c9ea6be460e2eafb85b532babb331fe577553e`. Structural distances use model 1, polymer heavy atoms and unlabelled or primary (A) alternate conformers. Family comparisons exclude alignment columns containing a gap in either sequence.
