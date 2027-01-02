# B4GAT1 and LARGE2 in BioPlex 2.0

The BioPlex 2.0 directed interaction file for HEK293T cells contains one row with B4GAT1 as bait and LARGE2 as prey. The release uses their historical symbols. The paper describes the affinity purification and mass spectrometry assay. The directed edge identifies a co-purified pair and does not establish direct binding. [BioPlex 2.0 directed interactions](https://bioplex.hms.harvard.edu/data/BioPlex_2.0_293T_DirectedEdges.tsv) · [Huttlin et al., PMID:28514442](https://pubmed.ncbi.nlm.nih.gov/28514442/)

```yaml
transcribed_record:
  bait_gene_id: 11041
  bait_symbol: B3GNT1
  prey_gene_id: 120071
  prey_symbol: GYLTL1B
```

From this directory, the following command reproduces `bioplex.tsv` with the source header and field values. The source file has 59,584 data rows and SHA-256 `df42422d446915fe382796ab15077938d5920f78fdf9feda687563b763218e41`.

```bash
curl -fsSL 'https://bioplex.hms.harvard.edu/data/BioPlex_2.0_293T_DirectedEdges.tsv' |
  awk -F '\t' 'NR == 1 || ($1 == "\"11041\"" && $3 == "\"120071\"")' |
  sed 's/\r$//' > bioplex.tsv
```
