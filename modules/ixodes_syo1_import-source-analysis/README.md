# Identifying tick symportin and its ribosomal protein cargo

From the repository root, run the comparison with the project Python environment and PANTHER 19 database installed.

~~~sh
uv run python modules/ixodes_syo1_import-source-analysis/compare.py
~~~

The UniProtKB 2026_04 query retrieves every taxon 6945 record in the symportin, uL18 and uL5 families, plus the named human and budding-yeast references. The archived PANTHER leaf and persistent identifier belong to the reference protein in that row. PTHR13347 has no IXOSC leaf in release 19. The current tick assignments use UniProt family calls, InterPro signatures and full-length global alignments to UniProt reference sequences (BLOSUM62, gap open −10, extension −0.5). Paired residues are alignment columns containing amino acids in both sequences.

The two tick uL5 records have different lengths and match human RPL11 at 153 of 178 paired residues each. They establish a candidate cargo class. The comparison does not distinguish their loci or identify an imported product.

## Literature search

Europe PMC returned the following counts on 2027-01-01. PMID 39139404, an *I. scapularis* ISE6-cell study, was among the 29 positive-control results. The broader query searches the cargo and import terms in titles and abstracts. A zero applies only to that search. [Control paper](https://pubmed.ncbi.nlm.nih.gov/39139404/)

| Query | Hits |
| --- | ---: |
| `TITLE_ABS:"Ixodes scapularis" AND (SYO1 OR HEATR3 OR LOC8043073 OR symportin)` | 0 |
| `LOC8043073 OR A0ACM8DR61` | 0 |
| `(TITLE_ABS:"Ixodes scapularis" OR TITLE_ABS:"I. scapularis" OR TITLE_ABS:"black-legged tick" OR TITLE_ABS:"blacklegged tick" OR TITLE_ABS:"deer tick") AND (TITLE_ABS:SYO1 OR TITLE_ABS:HEATR3 OR TITLE_ABS:symportin OR ((TITLE_ABS:RPL5 OR TITLE_ABS:uL18) AND (TITLE_ABS:chaperone OR TITLE_ABS:"nuclear import")))` | 0 |
| `TITLE_ABS:"Ixodes scapularis" AND HSP70` | 29 |
