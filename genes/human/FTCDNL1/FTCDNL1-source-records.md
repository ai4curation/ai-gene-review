# FTCDNL1 source records

## InterPro2GO

[GO mapping file](https://current.geneontology.org/ontology/external2go/interpro2go), version 2026/07/06 18:13:03, SHA-256 197d15cfe09d0831af4dbd19a69a191ee15aecbe1152144148a0ff62771a90ad. Lines selected by the three WITH identifiers and the two human GO terms.

```text
InterPro:IPR012886 Formiminotransferase, N-terminal subdomain > GO:folic acid binding ; GO:0005542
InterPro:IPR012886 Formiminotransferase, N-terminal subdomain > GO:transferase activity ; GO:0016740
InterPro:IPR022384 Formiminotransferase catalytic domain superfamily > GO:folic acid binding ; GO:0005542
InterPro:IPR022384 Formiminotransferase catalytic domain superfamily > GO:transferase activity ; GO:0016740
InterPro:IPR037064 Formiminotransferase, N-terminal subdomain superfamily > GO:folic acid binding ; GO:0005542
InterPro:IPR037064 Formiminotransferase, N-terminal subdomain superfamily > GO:transferase activity ; GO:0016740
```

## GPC3 proteomics

[PMID:39822733, Supplemental Table 1](https://www.ebi.ac.uk/biostudies/files/S-EPMC11737099/NIHMS2046037-supplement-Supplemental_Table_1.xlsx), worksheet Supplemental Table 1, A2:E2 and A147:E147, SHA-256 dce1dc0f6d1f710e9bb3459d6f5ba6ca66a991fd2c0f67c510dd0371ee3c04b8. The ratio cell is blank. The abundance column is not a count of isoform-unique peptides.

```text
Uniprot ID | Gene name ID | Name | TcoIP/Tcontrol | Abundance in coIP (TcoIP)
E5RQL4 | FTCDNL1 | Formiminotransferase N-terminal subdomain-containing protein |  | 10
```

## Human Protein Atlas

[ICC/IF antibody records](https://www.proteinatlas.org/ENSG00000226124.xml) and [cell-line RNA plot](https://www.proteinatlas.org/ENSG00000226124-FTCDNL1/subcellular), retrieved 2026-12-29. Columns give antibody, human cell line, reported staining, HPA GO mapping and nTPM. Both reagents recognize stretches also present in the UniProt sequence. Neither staining pattern identifies the C terminus of the product in the cells.

```text
HPA065748 | MCF-7 | vesicles | GO:0043231 | 4.5
HPA065748 | PC-3 | vesicles | GO:0043231 | 1.2
HPA065748 | U2OS | vesicles | GO:0043231 | 0.0
HPA078878 | MCF-7 | vesicles | GO:0043231 | 4.5
HPA078878 | PC-3 | vesicles | GO:0043231 | 1.2
HPA078878 | U2OS | vesicles | GO:0043231 | 0.0
```

## GlyGen

[GlyGen E5RQL4-1](https://api.glygen.org/protein/detail/E5RQL4-1/), retrieved 2026-12-29. The glycosylation list has one entry, with no residue coordinate or peptide sequence. Selected fields from that entry follow.

```text
O-linked | O-GlcNAcylation | G49108TO | PMID:30379171
```
