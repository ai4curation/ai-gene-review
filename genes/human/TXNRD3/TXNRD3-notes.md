# TXNRD3 manual notes

Perplexity deep research was unavailable in this environment, so this review used the seeded UniProt/GOA records, the cached abstracts/full-text papers, and the PTHR42737 PAINT slice.

## Core function

TXNRD3, also called thioredoxin/glutathione reductase, is the testis-enriched mammalian TXNRD paralog with an N-terminal glutaredoxin domain. UniProt summarizes its activity as displaying thioredoxin reductase, glutaredoxin and glutathione reductase activities by similarity to mouse. PMID:10455115 is an early TR-isozyme paper that identified TR3/TXNRD3 in humans and mice [source: PMID:10455115 "Two mammalian TR isozymes (TR2 and TR3), in addition to that previously characterized (TR1), have now been identified in humans and mice."].

The strongest physiological paper is the 2022 mouse knockout/full-text study. Its abstract reports that mouse Txnrd3 knockout animals have reduced male fertility, sperm movement defects and altered sperm thiol redox status, and that proteomics found many TXNRD3-reduced substrates during sperm maturation [source: PMID:35753352 "Proteomic analyses further revealed a broad range of substrates reduced by TXNRD3 during sperm maturation"]. I used that paper as supportive orthologous evidence for redox control and spermatogenesis, but kept the process rows non-core where the human row rests on mouse physiology.

## Locations and high-throughput interactions

The local Human Protein Atlas record behind GO_REF:0000052 is not cached; the cytosol row is retained by curator deference because the PAINT cytosol node is seeded by TXNRD3 itself, while the more specific nucleoplasm row stays `UNDECIDED` because its corroborating evidence reaches nucleus rather than nucleoplasm. UniProt records cytoplasm, nucleus and microsome by similarity to mouse, but the endoplasmic-reticulum line has only a bare `ECO:0000250`; the by-similarity cytoplasm and nucleus calls support peripheral or broad-parent locations, while the bare ER row is over-annotation-grade for soluble TXNRD3.

The eight PMID:32296183 IPI rows all assert the bare GO:0005515 protein-binding placeholder with different partners. They were kept distinct and each partner stayed in `supporting_entities`, but the action for each is `REMOVE` under the repository protein-binding policy.
