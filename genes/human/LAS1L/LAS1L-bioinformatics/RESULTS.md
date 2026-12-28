# LAS1L in two human RNA capture surveys

In proliferating HeLa cells, Castello et al. identified LAS1L (ENSG00000001497) in the UV-crosslinked sample only. The primary result is in Excel row 2 of the worksheet `HeLa mRNA interactome.txt`. [Castello et al., Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S0092867412005764-mmc1.xls?download=1) · [PMID 22658674](https://pubmed.ncbi.nlm.nih.gov/22658674/)

In a human embryonic kidney cell line, Baltz et al. classified LAS1L as a class I hit. The protein group includes Q9Y4W2 and has a mean log2 enrichment of 3.32 across three experiments. Excel row 412 of `identified proteins` gives the protein group, which does not distinguish LAS1L isoforms. Neither table identifies a particular transcript bound by LAS1L. [Baltz et al., Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S1097276512004376-mmc1.xls?download=1) · [PMID 22681889](https://pubmed.ncbi.nlm.nih.gov/22681889/)

Download the linked Table S1 files as `castello.xls` and `baltz.xls`. Run the following from this directory. The parser verifies both workbook hashes, selects the unique LAS1L symbol in each original worksheet and reports one-based Excel row numbers.

```sh
uv run --no-project --with xlrd==2.0.2 python rna_capture.py castello.xls baltz.xls > reproduced.tsv
diff -u rna_capture.tsv reproduced.tsv
```
