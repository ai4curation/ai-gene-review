# What the UniProt rules matched on Uap1

In UniProt 2026_04, Candida albicans SC5314 A0A1D8PNG6 carries FunFam 3.90.550.10:FF:000072, which describes a UDP-N-acetylglucosamine diphosphorylase family. Each rule below matched exactly one alternative in entry version 36. Alternative numbers follow the order in the UniProt REST rule record, counting from 1. The target has CGD identifier CAL0000180804.

| Rule | Output | Matching alternative | Conditions in that alternative |
| --- | --- | --- | --- |
| ARBA00088797 | GO:0003977, UDP-GlcNAc diphosphorylase activity | 2 of 2 | FunFam 3.90.550.10:FF:000072 and Eukaryota |
| ARBA00089017 | GO:0052630, UDP-GalNAc diphosphorylase activity | 1 of 1 | FunFam 3.90.550.10:FF:000072 and Eukaryota |
| ARBA00085151 | GO:0019276, obsolete UDP-GalNAc metabolic process | 2 of 2 | FunFam 3.90.550.10:FF:000072 and Eukaryota |
| ARBA00029007 | GO:0009791, post-embryonic development | 106 of 106 | FunFam 3.90.550.10:FF:000072 alone |
| ARBA00028277 | GO:0048608, reproductive structure development | 75 of 75 | FunFam 3.90.550.10:FF:000072 alone |

The two epimer-specific activity rules matched identical features in this protein. Neither alternative includes a condition that tests which sugar phosphate the enzyme accepts. Both developmental predictions matched the family alone, without a taxonomic or developmental condition. These statements describe the rule logic, not the provenance of its training examples.

QuickGO defines post-embryonic development as beginning at the completion of embryonic development. Reproductive structure development concerns the maturation of somatic reproductive structures and includes fungal sorus development (GO:0099121). Thus a fungal taxon alone does not exclude the latter term. QuickGO records the obsoletion of GO:0019276 with a consider suggestion for GO:0019277 on 2026-08-19. This suggestion concerns biosynthesis and requires evidence for UDP-GalNAc as a product.

Run `python3 check_rules.py` to retrieve the exact rule alternatives, target signatures, QuickGO term definitions and obsoletion history from UniProt and QuickGO. Results above were obtained on 2026-12-20. The script prints source URLs, the UniProt release and the matching conditions.
