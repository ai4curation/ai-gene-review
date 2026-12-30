# RS4/Q4PMB3 review notes

## Research

- `just deep-research IXOSC Q4PMB3 --provider perplexity` failed because no usable API-keyed deep-research provider was available, so no provider research file was generated.
- `just fetch-gene-pmids IXOSC Q4PMB3` found no PMIDs in the seeded GOA rows.
- `just mod-description-deep-research IXOSC Q4PMB3` skipped IXOSC because no MOD provider is configured for this organism.
- I found no paper that directly assayed I. scapularis Q4PMB3/RS4 molecular activity, subunit incorporation, RNA binding, or role in cytoplasmic translation; the only accession-specific publication in UniProt is the Ribeiro et al. salivary gland EST catalog.

## PANTHER / PAINT

- `just phylo IXOSC Q4PMB3` was run against the shared PANTHER 19 sqlite database. Q4PMB3 is the I. scapularis leaf PTN008520821 in PTHR11581:SF0, "SMALL RIBOSOMAL SUBUNIT PROTEIN ES4".
- Q4PMB3 resolved as a PTHR11581 tree leaf, PTN008520821, before the PAINT-loss check, so the no-loss result is a verified negative rather than a non-leaf query artifact.
- `just paint-losses IXOSC Q4PMB3` reported no IRD or IKR loss on the Q4PMB3 lineage.
- The GO:0003735 structural constituent of ribosome IBA is placed at the PTHR11581 root, and all resolved seeds sit in the Eukaryota branch that contains Q4PMB3; the closest seed is the Drosophila ortholog at the Arthropoda node.
- The GO:0022627 cytosolic small ribosomal subunit IBA is placed at the PTHR11581 root, with all seeds in the Opisthokonts branch that contains Q4PMB3.
- The GO:0006412 translation IBA is placed at the PTHR11581 root from human RPS4X/RPS4Y seeds in a recent primate duplication clade. The term is correct but should be refined for Q4PMB3 to GO:0002181 cytoplasmic translation because the tick protein is a eukaryotic cytosolic small-ribosomal-subunit protein.

## Annotation decisions

- Modified GO:0003723 RNA binding to GO:0019843 rRNA binding because the S4 RNA-binding domain sits in an eukaryotic eS4-family small-subunit protein.
- Accepted GO:0003735 structural constituent of ribosome for both the PAINT and electronic rows.
- Modified GO:0005840 ribosome to GO:0022627 cytosolic small ribosomal subunit.
- Modified both generic GO:0006412 translation rows to GO:0002181 cytoplasmic translation.
- Accepted GO:0022627 cytosolic small ribosomal subunit for both the PAINT and TreeGrafter rows.
