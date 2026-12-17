# EIF1 review notes

## 2026-12-05

Reviewed human `EIF1` as the characterized member of PANTHER family `PTHR10388`.

Key direct evidence:

- `PMID:12435632` reconstituted 48S complex formation from purified components and found that 40S, eIF3, and the eIF2 ternary complex form a 43S complex that can bind a 5' UTR and, "in the presence of eIF1 scan along it and locate the initiation codon"; without eIF1 the 43S complexes could not discriminate cognate from noncognate initiation codons.
- `PMID:9732867` showed that eIF1 and eIF1A are essential for initiation in the reconstituted mammalian system; without them, 43S preinitiation complexes bound the cap-proximal region but were unable to reach the initiation codon.
- `PMID:14600024` used directed hydroxyl-radical probing to place eIF1 "on the interface surface of the platform of the 40S subunit" near the ribosomal P site.
- `PMID:22813744`, `PMID:23623729`, and `PMID:29987188` support EIF1 binding to EIF5, EIF3A/EIF3C, and EIF4G1; the individual IPI rows still use bare `GO:0005515` and were removed under the protein-binding policy, while `GO:0031369` captures the informative initiation-factor-binding activity.
- `PMID:22156057` supports the regulation-of-translational-initiation row by showing that eIF1 and eIF5 have opposite effects on start-codon-selection stringency in human cells.
- `PMID:10347211` cloned A121/SUI1 and showed that the human cDNA corrects the yeast `sui1` phenotype, so the older NAS/TAS eIF1 rows are sound.

Row decisions:

- Accepted the direct EIF1 molecular-function, 43S-PIC, 48S-PIC, translational-initiation, start-codon-stringency, and 40S-binding rows.
- Kept the PANTHER `GO:0003743`, `GO:0016282`, and `GO:0043024` IBAs after checking `EIF1-phylo.yaml`: EIF1 is itself a human seed at the `PTN000044132` eIF1 node.
- Kept the PANTHER `GO:0003723` RNA-binding row rather than pruning it: the root IBD is broad, but the seed set includes two short Arabidopsis eIF1/SUI1 proteins and human EIF1 contacts 18S rRNA and the scanning mRNA channel.
- Accepted the HDA `GO:0003723` and IDA `GO:0043614` rows, refined legacy `GO:0008135` to `GO:0003743`, and kept only ARBA `GO:0010468` as an over-broad electronic process call.
- The `PMID:12426392` abstract does not mention EIF1 and the cache has no full text. The nucleus IDA row stayed `UNDECIDED`; the cytoplasm IDA row was still changed to `TOO_GENERAL` because cytoplasm is entailed by the accepted 43S and 48S preinitiation-complex rows.

No production GO-CAM in `gocams/index.tsv` names EIF1. EIF1 participates in the larger translation preinitiation machinery rather than a standalone, family-sized module.
