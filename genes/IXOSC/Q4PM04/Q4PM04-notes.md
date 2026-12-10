# RpL18/Q4PM04 review notes

## Research

- `just deep-research IXOSC Q4PM04 --provider perplexity` failed because this checkout only exposed the `claude_code` deep-research provider.
- `just fetch-gene-pmids IXOSC Q4PM04` found no PMIDs in the seeded GOA rows.
- I found no paper that directly assayed I. scapularis RpL18/Q4PM04 molecular activity, subunit incorporation, or role in cytoplasmic translation; the only accession-specific publication in UniProt is the Ribeiro et al. salivary gland EST catalog.

## PANTHER / PAINT

- `just phylo IXOSC Q4PM04` was run against the shared PANTHER 19 sqlite database. Q4PM04 is the I. scapularis leaf PTN008508797 in PTHR10934:SF2, "LARGE RIBOSOMAL SUBUNIT PROTEIN EL18".
- `just paint-losses IXOSC Q4PM04` reported no IRD or IKR loss on the Q4PM04 lineage.
- The GO:0003735 structural constituent of ribosome IBA is placed at the PTHR10934 root, but all resolved seeds sit in the Eukaryota branch that contains Q4PM04; the closest seed is the Drosophila ortholog at the Arthropoda node.
- The GO:0022625 cytosolic large ribosomal subunit IBA is also placed at the PTHR10934 root, with resolved mammalian and fungal seeds in the Opisthokonts branch that contains Q4PM04.
- The GO:0002181 cytoplasmic translation IBA is placed at the PTHR10934 root from mammalian seeds, but Q4PM04 is a full-length eukaryotic eL18 homolog and no PAINT loss blocks the row.

## Annotation decisions

- Accepted GO:0003735 structural constituent of ribosome and GO:0022625 cytosolic large ribosomal subunit for both the PAINT and electronic rows.
- Kept the broad TreeGrafter GO:0003723 RNA binding row as non-core: it is compatible with an rRNA-associated ribosomal protein but not as informative as structural constituent of ribosome.
- Kept the broad ARBA/SubCell GO:0005737 cytoplasm row as non-core because cytoplasm is true for a cytosolic ribosomal protein but not a core cellular location for a protein-containing complex member.
- Marked InterPro2GO GO:0005840 ribosome and GO:0006412 translation as too general in the context of the accepted cytosolic large ribosomal subunit and cytoplasmic translation rows.
