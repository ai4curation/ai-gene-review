# FMO6P mapping records

GO Consortium InterPro2GO and UniProtKB subcellular location mappings retrieved on 2026-12-29.

[InterPro2GO](https://current.geneontology.org/ontology/external2go/interpro2go)

```text
InterPro:IPR000960 Flavin monooxygenase FMO > GO:flavin adenine dinucleotide binding ; GO:0050660
InterPro:IPR000960 Flavin monooxygenase FMO > GO:NADP binding ; GO:0050661
InterPro:IPR002255 Flavin monooxygenase (FMO) 3 > GO:N,N-dimethylaniline monooxygenase activity ; GO:0004499
InterPro:IPR020946 Flavin monooxygenase-like > GO:N,N-dimethylaniline monooxygenase activity ; GO:0004499
InterPro:IPR020946 Flavin monooxygenase-like > GO:flavin adenine dinucleotide binding ; GO:0050660
InterPro:IPR020946 Flavin monooxygenase-like > GO:NADP binding ; GO:0050661
```

[UniProtKB subcellular locations to GO](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go)

```text
UniProtKB-SubCell:SL-0162 Membrane > GO:membrane ; GO:0016020
```

## ARBA provenance

UniProt ARBA00028788, rule version 0, retrieved 2026-12-29. This complete condition set matches the O60774 FunFam cross-reference and the Haplorrhini lineage recorded in UniProt. [UniProt rule JSON](https://rest.uniprot.org/arba/ARBA00028788.json)

```json
{
  "conditions": [
    {
      "conditionValues": [
        {
          "value": "3.50.50.60:FF:000073"
        }
      ],
      "type": "FunFam id",
      "isNegative": false
    },
    {
      "conditionValues": [
        {
          "value": "Haplorrhini",
          "cvId": "376913"
        }
      ],
      "type": "taxon",
      "isNegative": false
    }
  ]
}
```
