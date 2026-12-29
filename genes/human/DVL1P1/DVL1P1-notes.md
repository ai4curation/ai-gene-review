# DVL1P1 manual evidence notes

Manual review performed 2026-12-12 after the local deep-research provider was unavailable; evidence was read from the cached GOA, UniProt, PAINT, and PMID records.

- GO:0005515 protein binding rows are removed under the project protein-binding policy; the removals do not dispute the physical interaction evidence.
- PTHR10878 places DVL1P1 in PTHR10878:SF5 with human DVL1; the DVL1P1 leaf joins DVL1 after the Homo-Pan split and aligns to DVL1 at 96.7% identity across 571 positions.
- The DVL1P1 sequence retains the DVL domain architecture and is in scope for the DVL branch `frizzled binding`, `cytosol`, and `canonical Wnt signaling pathway` PAINT assertions if the locus encodes a protein.
- UniProt explicitly cautions that DVL1P1 is the product of a dubious gene prediction, and that assembly uncertainty makes all DVL1P1 functional assertions lower confidence than the three established human DVL paralogs.
- PMID:8644734 mapped the original chromosome 22 DVL-like cDNAs and suggested them as DiGeorge candidates; the abstract does not demonstrate a DVL1P1 role in heart development.
- The GO:0005737 cytoplasm row is too general for DVL1P1 because this review keeps the more specific GO:0005829 cytosol assertion, and GO:0016055 Wnt signaling pathway is too general because this review keeps the more specific GO:0060070 canonical Wnt signaling pathway assertion.
- GO:0035556 intracellular signal transduction is kept as a broad DVL-like DIX-domain signaling assertion because DVL1P1 retains the DVL domain architecture, while the dubious gene model keeps it out of core functions.
- GO:0045944 and GO:0060071 are marked as over-annotated because the bare ARBA predictions are not backed by DVL1P1-specific evidence, by a PANTHER node carrying those terms, or by the DIX-domain InterPro2GO row retained for broad intracellular signaling.
