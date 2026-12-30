# CDPK4 notes

- Candidate row: P. berghei ANKA `P62345`, `CDPK4_PLABA`, `CDPK4`, PlasmoDB
  locus `PBANKA_0615200`.
- `just fetch-gene PLABA CDPK4` initially hit a UniProt `429` on the reviewed
  `gene_exact` query. Re-running the same fetch with `--uniprot-id P62345`
  avoided the symbol search and created the UniProt, QuickGO and review seed.
- `PMID:15137943` is abstract-only in the local cache, so the review quotes only
  its abstract and uses the Swiss-Prot catalytic-activity block, not unreachable
  methods or results text, to support the serine kinase row.

## PANTHER and PAINT

`P62345` maps to the broad PTHR24349 serine/threonine-protein kinase family and
the family has Plasmodium CDPK leaves, including P. falciparum CDPK4 `Q8IBS5`.
The cached PAINT table carries `GO:0009931` calcium-dependent protein
serine/threonine kinase activity at `PTN000681419`, which is a good candidate
for the conserved CDPK molecular function.

`just paint-losses PLABA CDPK4` reports:

> PTHR24349: P62345 is not a leaf of this tree; losses not checked.

The candidate PAINT request is to add `P62345` as a P. berghei CDPK4 leaf under
PTHR24349. Even after placement, P. berghei entries still need PLABA terminal
IBA export enabled before the node can propagate IBAs into QuickGO.

## Curation decisions

- The row for `GO:0140530` MCM double hexamer assembly at replication origin is
  over-specific for CDPK4 itself. CDPK4 associates with the MCM2-7/Cdt1/ORC
  complex and phosphorylates SOC1 upstream of S-phase entry, but the current
  evidence does not show CDPK4 directly executes the origin-loading event.
- `GO:0005634` nucleus is refined to `GO:0000228` nuclear chromosome because
  the 2017 localization evidence places a small myristoylated large-isoform pool
  possibly on chromatin, and a eukaryotic chromosome pool preserves the nuclear
  location claim.
- The cytoplasm rows are retained as non-core broad localizations under the
  eukaryotic cytoplasm policy. The 2017 IFA and fractionation show a largely
  soluble population, but cytoplasm is still non-core beside the membrane and
  possible chromatin pools.
