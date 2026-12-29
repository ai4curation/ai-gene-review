# PTHR10388 EIF1 / EIF1B review notes

## Scope

- Human reviewed family members in the cached PANTHER reviewed-entry slice:
  - `P41567` / `EIF1` / `PTHR10388:SF10`
  - `O60739` / `EIF1B` / `PTHR10388:SF51`
- `EIF1` is the experimentally characterized eIF1/SUI1 translation initiation factor.
- `EIF1B` is a SUI1-domain paralog with no direct human translation-initiation assay in GOA; its functional rows are PAINT and InterPro/ARBA projections.

## PAINT tree receipt

Queried `.cache/panther_trees/19.0/PTHR10388.json.gz` after `just paint-losses human EIF1` / `just paint-losses human EIF1B` fetched the pinned PANTHER 19.0 tree:

- Human `EIF1` (`P41567`) resolves to leaf `PTN002470523`, subfamily `PTHR10388:SF10`.
- Human `EIF1B` (`O60739`) resolves to leaf `PTN002470522`, subfamily `PTHR10388:SF51`.
- `PTN000044131` is the family root, covers 463 leaves in the reviewed-entry phylo slice, and is the PAINT IBD node for `GO:0003723`.
- `PTN000044132` covers 87 leaves in the reviewed-entry phylo slice, includes the human `EIF1` and `EIF1B` leaves, and is the PAINT IBD node for `GO:0003743`, `GO:0016282`, and `GO:0043024`.
- `PTN004156862` is the broad vertebrate EIF1 branch that includes all cached reviewed `PTHR10388:SF10` leaves plus the `SF69` and `SF43` nested vertebrate SUI1 branches in the full PANTHER 19.0 tree.
- `PTN002571801` is the mammalian EIF1B branch that contains all `PTHR10388:SF51` leaves in the full PANTHER 19.0 tree.

## Literature and row decisions

- `PMID:9732867`, `PMID:12435632`, `PMID:14600024`, and `PMID:29987188` directly support human `EIF1` as a 40S/PIC factor for scanning and start-codon selection.
- `PMID:22156057` supports `EIF1` regulation of translational-initiation stringency in human cells.
- `PMID:10347211` and `PMID:7904817` support `EIF1` SUI1/eIF1 identity from cloned human cDNAs.
- The `PTN000044132` IBD is sound for conserved eIF1 activity; no cached PAINT IRD/IKR lies on either human lineage.
- The `PTN000044131` `GO:0003723` placement is broad, but it is not a PAINT-loss case: the seed set mixes short Arabidopsis eIF1/SUI1 factors with longer plant APO proteins, and `EIF1` sits next to mRNA and 18S rRNA in the 43S/48S PIC. The human IBA rows are therefore kept as non-core RNA-binding context next to `GO:0043024` and `GO:0003743`.
- All bare `GO:0005515` rows were removed under the protein-binding policy. The EIF1B rows are systematic Y2H pairs from `PMID:32296183` and `PMID:32814053`; EIF1's EIF3A/EIF3C, EIF4G1 and EIF5 pairs support the proposed `GO:0031369` translation-initiation-factor-binding row.
- `PMID:12426392` is a cytoplasmic-translation localization paper, but the cached abstract does not mention `EIF1` and the full text is unavailable. The nucleus IDA row that cites it is therefore left `UNDECIDED`; the cytoplasm IDA row is `TOO_GENERAL` because the review already accepts the cytoplasmic 43S and 48S preinitiation-complex rows.
- The `EIF1B` `GO:0006446` NAS row cites `PMID:7904817`, whose abstract names a human SUI1 isolog but does not test regulation of translational initiation or identify EIF1B; that row is left `UNDECIDED`.

## Module / GO-CAM fit

No EIF1/EIF1B activity appears in `gocams/index.tsv`. The family does not form a standalone two-subunit module: EIF1 acts as one component of the larger translation preinitiation machinery, while EIF1B is a conserved SUI1-domain paralog whose specific complex membership is not experimentally established in human.
