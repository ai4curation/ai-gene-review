# RpL38/Q4PMD1 review notes

## Literature triage

- `just deep-research IXOSC Q4PMD1 --provider perplexity` failed because this checkout only exposed the `claude_code` deep-research provider.
- `just fetch-gene-pmids IXOSC Q4PMD1` found no PMIDs in the seeded GOA rows.
- I found no paper that directly assayed I. scapularis RpL38/Q4PMD1 molecular activity, subunit incorporation, protein-RNA complex assembly, or role in cytoplasmic translation; the only accession-specific publication in UniProt is the Ribeiro et al. salivary gland EST catalog.

## PANTHER and PAINT

- `just phylo IXOSC Q4PMD1` was run against the shared PANTHER 19 sqlite database. Q4PMD1 is the I. scapularis leaf PTN000860973 in PTHR10965:SF0, "LARGE RIBOSOMAL SUBUNIT PROTEIN EL38".
- `just paint-losses IXOSC Q4PMD1` reported no IRD or IKR loss on the Q4PMD1 lineage. The generated phylo file has `paint_slice: false` because no PTHR10965 paint.tsv slice is committed, but `paint-losses` still checked the pinned PAINT IBD.gaf snapshot directly.
- The GO:0003735 structural constituent of ribosome IBA is placed at the PTHR10965 root, but all resolved seeds sit in the Eukaryota branch that contains Q4PMD1; the closest seed is the Drosophila ortholog at the Arthropoda node.
- The GO:0022625 cytosolic large ribosomal subunit IBA is also placed at the PTHR10965 root, with resolved mammalian, fungal, and Plasmodium seeds in the Eukaryota branch that contains Q4PMD1.
- The GO:0002181 cytoplasmic translation IBA is placed at the PTHR10965 root from mammalian seeds in a Euarchontoglires branch outside Q4PMD1's clade, but those seeds are one-to-one orthologs of Q4PMD1 and the tick protein is a full-length eukaryotic eL38 homolog with no PAINT loss on its lineage.

## Annotation decisions

- Accepted GO:0003735 structural constituent of ribosome and GO:0022625 cytosolic large ribosomal subunit for both the PAINT and electronic rows.
- Accepted the PAINT GO:0002181 cytoplasmic translation row, because cytoplasmic translation is the direct process for a conserved eukaryotic cytosolic large-ribosomal-subunit protein.
- Modified InterPro2GO GO:0005840 ribosome and GO:0006412 translation to the accepted cytosolic large ribosomal subunit and cytoplasmic translation terms.
- Marked the TreeGrafter GO:0022618 protein-RNA complex assembly row as over-annotated: the terminal eL38 placement supports a cytosolic large-ribosomal-subunit structural protein, but not a direct assembly-factor role.
