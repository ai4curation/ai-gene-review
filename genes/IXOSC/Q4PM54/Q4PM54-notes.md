# RpL17/Q4PM54 review notes

## Literature triage

- `just deep-research IXOSC Q4PM54 --provider perplexity` failed because this checkout only exposed the `claude_code` deep-research provider.
- `just fetch-gene-pmids IXOSC Q4PM54` found no PMIDs in the seeded GOA rows.
- I found no paper that directly assayed I. scapularis RpL17/Q4PM54 molecular activity, subunit incorporation, or role in cytoplasmic translation; the only accession-specific publication in UniProt is the Ribeiro et al. salivary gland EST catalog.

## PANTHER and PAINT

- `just phylo IXOSC Q4PM54` was run against the shared PANTHER 19 sqlite database. Q4PM54 is the I. scapularis leaf PTN008521343 in PTHR11593:SF10, "60S RIBOSOMAL PROTEIN L17".
- `just paint-losses IXOSC Q4PM54` reported no IRD or IKR loss on the Q4PM54 lineage.
- The GO:0003735 structural constituent of ribosome IBA is placed at the PTHR11593 root, but all resolved seeds sit in the Eukaryota branch that contains Q4PM54; the closest seed is the Drosophila ortholog at the Arthropoda node.
- The GO:0022625 cytosolic large ribosomal subunit IBA is also placed at the PTHR11593 root, with resolved opisthokont seeds in the Opisthokonts branch that contains Q4PM54.
- The GO:0002181 cytoplasmic translation IBA is placed at the PTHR11593 root from the two duplicated budding-yeast RPL17 seeds, but those seeds are orthologs of Q4PM54 across later duplications and the tick protein is a full-length uL22 homolog with no PAINT loss on its lineage.

## Annotation decisions

- Accepted GO:0003735 structural constituent of ribosome, GO:0002181 cytoplasmic translation, and GO:0022625 cytosolic large ribosomal subunit for the PAINT and TreeGrafter/electronic rows.
- Marked the ARBA GO:0005737 cytoplasm row as too general because Q4PM54 is already assigned to the more specific cytosolic large ribosomal subunit.
- Modified InterPro2GO GO:0005840 ribosome, GO:0015934 large ribosomal subunit, and GO:0006412 translation to the accepted cytosolic large ribosomal subunit and cytoplasmic translation terms.
