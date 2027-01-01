# Tick Nmd3 and exportin assignments

The UniProtKB search on 2027-01-01 retrieved all *Ixodes scapularis* records in PTHR12746 or PTHR11223 and the two human comparators. The five returned rows are in `participants.tsv`. The human accessions identify the comparators for the biochemical and oocyte studies. The receptor on the tick exportin-1 branch shares IPR014877 with human XPO1. The other tick receptor has the exportin-5 C-terminal signature IPR045478.

```sh
curl --fail --silent --show-error --get 'https://rest.uniprot.org/uniprotkb/search' \
  --data-urlencode 'query=(organism_id:6945 AND (xref:panther-PTHR12746 OR xref:panther-PTHR11223)) OR accession:O14980 OR accession:Q96D46' \
  --data-urlencode 'fields=accession,organism_id,gene_names,protein_name,xref_interpro,xref_panther' \
  --data-urlencode 'format=tsv' --data-urlencode 'size=500'
```

QuickGO searches on the same date supplied the PANTHER node in WITH/FROM for each tick product. For exact GO:0000055, TreeGrafter placed A0ACM8DL15 at PTN000978452 and A0ACM8DMV5 at PTN000880902. The exact GO:0005049 IEA row for A0ACM8F274 gave PTN000131753. These are electronic annotation origins. The graft nodes for the first two current accessions point to release-19 reference leaves named B7QLL0 and B7PJG1. The third points to an internal node.

```sh
for acc in A0ACM8DL15 A0ACM8DMV5 A0ACM8F274; do
  curl --fail --silent --show-error --get \
    'https://www.ebi.ac.uk/QuickGO/services/annotation/search' \
    -H 'Accept: application/json' --data-urlencode "geneProductId=$acc" \
    --data-urlencode 'goId=GO:0000055,GO:0005049' --data-urlencode 'goUsage=exact' |
    jq '.results[] | {geneProductId, goId, assignedBy, withFrom}'
done
```

From the repository root, the following command reproduces `placements.tsv` against the PANTHER 19.0 database. It follows each graft to the common ancestor with the human comparator and tests whether the graft descends from the corresponding PAINT GO:0000055 gain. The Nmd3 and exportin-1 grafts share a bilaterian speciation ancestor with their human counterparts. Ranbp21 meets human XPO1 at the older family duplication.

```sh
uv run python modules/ixodes_pre60s_nuclear_export-source-analysis/check_placement.py
```

A Europe PMC title/abstract search on 2027-01-01 returned zero results for `TITLE_ABS:("Ixodes scapularis" OR "blacklegged tick") AND TITLE_ABS:(Nmd3 OR Xpo1 OR Crm1 OR "exportin-1") AND TITLE_ABS:(60S OR ribosome OR ribosomal)`. The tick-specific interaction remains an inference. The experiments quoted in the module are reported in the abstracts of PMID:12724356 and PMID:12773398.
