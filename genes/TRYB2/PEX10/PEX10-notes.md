# PEX10 evidence notes

## 2026-12-17

- UniProt Q582V4 identifies Tb03.48O8.510 and Tb927.3.2410 as the same TREU927 locus. The 427 experiments of Krazy and Michels refer to the same gene in a different strain. [PMID:16388862](https://doi.org/10.1016/j.bbamcr.2005.11.002)
- The TrypTag record for Tb927.3.2410/Q582V4 reports glycosome with the 75% modifier for the C-terminal fusion (five fields), and weak cytoplasmic points for the N-terminal fusion (six fields). The separate 2016 GeneDB GO_REF does not name the tag orientation. [TrypTag locus record](https://tryptag.org/database/Tb927.3.2410.json) · [PMID:36804636](https://doi.org/10.1038/s41564-022-01295-6)
- Vertommen et al., supplementary workbook 2, Feuil1, row 25. Column A contains the accession `Tb03.48O8.510`. The description in B25 is a putative peroxisome assembly protein and C25 gives spectral count 3. The sheet lists proteins detected only in the bloodstream-form dataset. The workbook identifies the gene and detection stage. Glycosomal localization is independently resolved by the tagged-protein and membrane experiments. [Original workbook](https://ars.els-cdn.com/content/image/1-s2.0-S0166685107003441-mmc2.xls) · [PMID:18242729](https://doi.org/10.1016/j.molbiopara.2007.12.008) · [PMID:17188680](https://doi.org/10.1016/j.exppara.2006.11.004)
- The 11 deposited GOA rows include two PAINT annotations. Their PANTHER node is shared by PEX10 orthologs. Both have evidence in the parasite, and the glycosome membrane has direct experimental support. No request to extend PAINT to a missing taxon is needed for this T. brucei gene.

### Membrane hierarchy and proteomics supplement

- QuickGO returns one direct `is_a` edge from GO:0046860 (glycosome membrane) to GO:0005778 (peroxisomal membrane). Q582V4 carries SL-0203. The TbPEX13.1 (Q388D2) and TbPEX13.2 (Q38E51) records use SL-0128 at the more specific level. [QuickGO relationship](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0046860/paths/GO:0005778?relations=is_a)
- The heading of Vertommen workbook 2 is “Proteins only detected in bloodstream forms”. Its three columns identify the GeneDB accession, gene name and spectral count. The count of three in row 25 refers to the stage-specific detection list. Saveria et al. supply the independent organelle localization in procyclic cells. [Vertommen workbook 2](https://ars.els-cdn.com/content/image/1-s2.0-S0166685107003441-mmc2.xls) · [Saveria et al.](https://doi.org/10.1016/j.exppara.2006.11.004)
