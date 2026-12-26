# PP_2955 membrane annotation

The UniProt subcellular-location crosswalk dated 2026-07-06 maps SL-0162 to membrane. [GO vocabulary mapping](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go)

```text
UniProtKB-SubCell:SL-0162 Membrane > GO:membrane ; GO:0016020
```

The ARBA rule in the PP_2955 UniProt record matches the IPR045863 transmembrane domain. The matching condition set and output are quoted below. [ARBA00004141](https://rest.uniprot.org/arba/ARBA00004141.json)

```json
{"conditions":[{"conditionValues":[{"value":"IPR045863"}],"type":"InterPro id","isNegative":false}]}
```

```json
{"location":{"value":"Membrane"},"topology":{"value":"Multi-pass membrane protein"}}
```

## Cytoplasmic-domain match in PP_2955

The InterPro protein match places IPR045861 at residues 14–237. [IPR045861 match for Q88IP4](https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR045861/protein/UniProt/Q88IP4)

```json
{"accession":"q88ip4","protein_length":303,"source_database":"unreviewed","organism":"160488","in_alphafold":true,"entry_protein_locations":[{"fragments":[{"start":14,"end":237,"dc-status":"CONTINUOUS"}],"representative":false,"model":null,"score":null}]}
```

## Transmembrane-domain match in PP_2955

IPR045863 spans residues 239–301 and contains both predicted helices. [IPR045863 match for Q88IP4](https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR045863/protein/UniProt/Q88IP4)

```json
{"accession":"q88ip4","protein_length":303,"source_database":"unreviewed","organism":"160488","in_alphafold":true,"entry_protein_locations":[{"fragments":[{"start":239,"end":301,"dc-status":"CONTINUOUS"}],"representative":false,"model":null,"score":null}]}
```
