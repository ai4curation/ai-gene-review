# FOXO3B mapping and sequence evidence

The GO Consortium external2go files accessed on 2026-12-30 give the following mappings. [InterPro2GO](https://current.geneontology.org/ontology/external2go/interpro2go) · [UniProtKB subcellular locations](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go)

```text
InterPro:IPR001766 Fork head domain > GO:DNA-binding transcription factor activity ; GO:0003700
InterPro:IPR001766 Fork head domain > GO:sequence-specific DNA binding ; GO:0043565
InterPro:IPR001766 Fork head domain > GO:regulation of DNA-templated transcription ; GO:0006355
UniProtKB-SubCell:SL-0091 Cytosol > GO:cytosol ; GO:0005829
```

Human FOXO3B ends at Gly290, aligned to FOXO3 Gly205. FOXO3 Asn208, Arg211, His212 and Ser215 have no aligned FOXO3B residues.

To reproduce the comparison, read the release 19.0 PTHR45767 alignment for UniProtKB O43524 and A0A2Z4LIS9. Locate the unique WGNLSYADLI string in both sequences and both alignment rows. It begins at displayed O43524 position 157 and A0A2Z4LIS9 position 242. Follow the aligned columns from that anchor, checking against the respective full UniProt sequences.

| O43524 | Alignment column (1-based) | A0A2Z4LIS9 |
|---|---:|---|
| G205 | 171 | G290 |
| N208 | 174 | gap |
| R211 | 177 | gap |
| H212 | 178 | gap |
| S215 | 181 | gap |
