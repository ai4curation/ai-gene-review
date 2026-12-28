# Inositol catabolism in the K-12 MG1655 annotation

Source: [KEGG organism-to-KO assignments](https://rest.kegg.jp/link/ko/eco), retrieved 2026-12-27. The organism identifier is eco.

```sh
curl --fail --silent --show-error https://rest.kegg.jp/link/ko/eco > eco-ko.tsv
for ko in K03335 K03336 K03337 K03338 K00874; do
  awk -v id="ko:$ko" '$2 == id {print $1, $2; n++} END {print id, n+0}' eco-ko.tsv
done
```

The K-12 MG1655 catalog assigns zero genes to each of K03335 (IolE), K03336 (IolD), K03337 (IolB) and K03338 (IolC). The KdgK positive control returns eco:b3526 for K00874.

The catalog therefore supplies no canonical route through IolB to the IolC substrate. An absent KO assignment cannot exclude an unannotated reaction or an alternative source of the substrate.
