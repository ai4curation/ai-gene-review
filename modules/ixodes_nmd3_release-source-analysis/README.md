# Identifying the tick participants

`participants.py` queries UniProtKB for every *Ixodes scapularis* member of PTHR45709, PTHR12746 and PTHR11726, together with the yeast experimental comparators and human LSG1. On 2027-01-01 it returned five tick records. It compares the full sequences of the two tick uL16 records before using the Q4PMB5 tree leaf for the reference-proteome RpL10 accession A0ACM8DGE5. The table reports sequence length and CRC64 so this identity can be checked.

For the other tick proteins, the placement inputs come from the PANTHER WITH/FROM identifiers in QuickGO. On 2027-01-01 the exact GO:0003924 rows gave PTN000872536 for LOC8028545 and PTN000872589 for LOC8025384. The exact GO:0043023 row gave PTN000978452 for Nmd3. These rows identify reference nodes. The experiments cited in the module establish the maturation roles.

```sh
for acc in A0ACM8DXR8 A0ACM8EBE3 A0ACM8DL15; do
  curl --fail --silent --show-error --get \
    'https://www.ebi.ac.uk/QuickGO/services/annotation/search' \
    -H 'Accept: application/json' --data-urlencode "geneProductId=$acc" \
    --data-urlencode 'goId=GO:0003924,GO:0043023' --data-urlencode 'goUsage=exact' |
    jq '.results[] | {geneProductId, goId, assignedBy, withFrom}'
done
```

From the repository root, run the following against the PANTHER 19.0 release database. The output records the event at the most recent common ancestor of each placement and its yeast comparator. Human Q9H089 and tick LOC8028545 each meet yeast P53145 at the same speciation node. The second tick GTPase meets P53145 at an older duplication.

```sh
uv run python modules/ixodes_nmd3_release-source-analysis/participants.py |
  diff -u modules/ixodes_nmd3_release-source-analysis/participants.tsv -
```
