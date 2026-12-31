# Q5CPQ4 source record

`Q5CPQ4-uniprot-v108.tsv` is the unedited UniProtKB TSV retrieved on 2026-12-26. UniSave entry version 108 confirms the recommended protein name, locus, RefSeq accession, InterPro assignments and DHFR domain boundaries. [Archived record](https://rest.uniprot.org/unisave/Q5CPQ4?format=txt&versions=108)

```sh
curl -fsSG https://rest.uniprot.org/uniprotkb/search \
  --data-urlencode 'query=accession:Q5CPQ4' \
  --data-urlencode 'fields=accession,protein_name,gene_orf,organism_id,xref_refseq,xref_interpro,ft_domain,version' \
  --data-urlencode 'format=tsv'
```
