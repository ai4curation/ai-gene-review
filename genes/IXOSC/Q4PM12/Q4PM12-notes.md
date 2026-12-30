# RpL36/Q4PM12 review notes

## Literature triage

- `just deep-research IXOSC Q4PM12 --provider perplexity` failed because this checkout only exposed the `claude_code` deep-research provider.
- `just fetch-gene-pmids IXOSC Q4PM12` found no PMIDs in the seeded GOA rows.
- `just mod-description-deep-research IXOSC Q4PM12` skipped IXOSC because no MOD provider is configured for this organism.
- I found no paper that directly assayed I. scapularis RpL36/Q4PM12 molecular activity, subunit incorporation, or role in cytoplasmic translation; the only accession-specific publication in UniProt is the Ribeiro et al. salivary gland EST catalog.

## PANTHER and PAINT

- `gene_phylo` was run for IXOSC Q4PM12 against the shared PANTHER 19 sqlite database. Q4PM12 is the I. scapularis leaf PTN008494050 in PTHR10114:SF0, "LARGE RIBOSOMAL SUBUNIT PROTEIN EL36".
- `just paint-losses IXOSC Q4PM12` reported no IRD or IKR loss on the Q4PM12 lineage. The generated phylo file has `paint_slice: false` because no PTHR10114 paint.tsv slice is committed, but `paint-losses` still checked the pinned PAINT IBD.gaf snapshot directly.
- The GO:0003735 structural constituent of ribosome IBA is placed at the PTHR10114 root. The resolved seeds span both branches below the root, the Drosophila seed is the closest seed and joins Q4PM12 at the Arthropoda node, and every seed is orthologous to Q4PM12 across later duplications.
- The GO:0022625 cytosolic large ribosomal subunit IBA is also placed at the PTHR10114 root, with resolved animal, fungal, and Plasmodium seeds across both root branches.
- The GO:0002181 cytoplasmic translation IBA is placed at the PTHR10114 root from human and budding-yeast seeds in the Opisthokonts branch that contains Q4PM12.

## Annotation decisions

- Accepted GO:0003735 structural constituent of ribosome and GO:0022625 cytosolic large ribosomal subunit for the PAINT rows.
- Accepted GO:0002181 cytoplasmic translation for the PAINT row, because cytoplasmic translation is the direct process for a conserved eukaryotic cytosolic large-ribosomal-subunit protein.
- Accepted the InterPro2GO GO:0003735 row and modified the InterPro2GO GO:0005840 ribosome and GO:0006412 translation rows to the accepted cytosolic large ribosomal subunit and cytoplasmic translation terms.
- Kept the UniProtKB-SubCell GO:0005829 cytosol row as non-core because it is compatible with eL36 acting in cytosolic ribosomes but less specific than the accepted cytosolic large ribosomal subunit complex annotation.
- Marked both GO:0005737 cytoplasm rows as too general because Q4PM12 has more specific cytosolic and cytosolic large-ribosomal-subunit annotations.
