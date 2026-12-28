# FLACC1 orthologs in the PANTHER 19.0 alignment

The mouse and human release proteins share 234 identities across 379 paired positions. The release tree contains 20 SF42 leaves across 20 species. Human and mouse meet at the Euarchontoglires speciation node PTN000496251. The unpaired human C-terminal segment at residues 405–444 lies outside the region supported by the mouse alignment (FLACC1-phylo.yaml).

Load PTHR21707 using PantherRelease.tree() and PantherRelease.alignment(). For each leaf below AN0, pair its sequence with human AN13 column by column, keep columns containing letters in both sequences, and count exact matches. Each denominator therefore excludes gaps on either side.

| Node | Organism | UniProt accession | Identical | Paired |
|---|---|---|---:|---:|
| AN13 | HUMAN | Q96Q35 | 424 | 424 |
| AN14 | PANTR | A0A2J8N561 | 411 | 421 |
| AN15 | GORGO | A0A2I2Y9R6 | 411 | 421 |
| AN16 | MACMU | F7H3V8 | 392 | 424 |
| AN18 | MOUSE | Q8BVM7 | 234 | 379 |
| AN19 | RAT | Q6AY08 | 266 | 400 |
| AN22 | PIG | A0A8W4FAN4 | 249 | 391 |
| AN23 | HORSE | F6U6S0 | 321 | 420 |
| AN25 | FELCA | M3W2E0 | 317 | 418 |
| AN26 | CANLF | A0A8I3Q9F4 | 306 | 419 |
| AN27 | MONDO | F7BW03 | 202 | 417 |
| AN28 | ORNAN | A0A6I8N8D8 | 188 | 402 |
| AN30 | XENLA | A0A8J0TY16 | 94 | 396 |
| AN31 | XENTR | A0A8J0SY87 | 101 | 401 |
| AN32 | LEPOC | W5MXP2 | 109 | 411 |
| AN33 | CIOIN | F6U075 | 78 | 387 |
| AN34 | BRAFL | A0A9J7HKC0 | 88 | 422 |
| AN35 | STRPU | A0A7M7N212 | 74 | 410 |
| AN36 | NEMVE | A7RRM6 | 81 | 376 |
| AN37 | TRIAD | B3RRG8 | 72 | 393 |
