# Conservation of the CEP44 microtubule-binding surface

All 31 PANTHER 19.0 leaves retain four or five basic residues at the five aligned human positions. Mouse preserves KRKRK, Monosiga has KRRRS, and both Paramecium copies have KRKQK. The human reference is Q9C0F1-1. PMID:32060285 tested the five-site mutant as a group. A match in charge supports a shared surface but does not establish a particular organelle or binding partner. The alignment tests neither the C-terminal POC1B interface nor rootletin binding.

| Accession | Organism | Length | Aligned residues at human 68, 72, 79, 82, 88 | Basic residues |
|---|---|---:|---|---:|
| A0A1L8HU32 | XENLA | 384 | KRKRK | 5 |
| A0A1Y1IC33 | KLENI | 575 | KRKRR | 5 |
| A0A286ZNS8 | PIG | 385 | KRKRK | 5 |
| A0A2I2YC76 | GORGO | 390 | KRKRK | 5 |
| A0A2K3E171 | CHLRE | 1161 | KRRRR | 5 |
| A0A2R6XF25 | MARPO | 497 | KRKRR | 5 |
| A0A3Q1MIR4 | BOVIN | 414 | KRKRK | 5 |
| A0A5F5XVT6 | FELCA | 399 | KRKRK | 5 |
| A0A6I8N363 | ORNAN | 413 | KRKRK | 5 |
| A0A7I4D2A1 | PHYPA | 541 | KRKRR | 5 |
| A0A8I3NTR9 | CANLF | 369 | KRKRK | 5 |
| A0A8V0XED1 | CHICK | 395 | KRKRK | 5 |
| A0A9J7LJK8 | BRAFL | 440 | KRKRK | 5 |
| A0A9L0TEV9 | HORSE | 389 | KRKRK | 5 |
| A0BDV7 | PARTE | 340 | KRKQK | 4 |
| A0DCT9 | PARTE | 315 | KRKQK | 4 |
| A2RVA7 | XENLA | 384 | KRKRK | 5 |
| A9UV36 | MONBE | 465 | KRRRS | 4 |
| D8T0K0 | SELML | 417 | KRKRR | 5 |
| D8TER3 | SELML | 380 | KRKRR | 5 |
| F4NTD4 | BATDJ | 611 | KRSRK | 4 |
| F6NJX7 | DANRE | 364 | MRKRK | 4 |
| F7C6L8 | MONDO | 481 | KRKRK | 5 |
| G1KED0 | ANOCA | 439 | KRKRK | 5 |
| H9ZDW7 | MACMU | 390 | KRKRK | 5 |
| K7CVB0 | PANTR | 390 | KRKRK | 5 |
| Q08DB0 | BOVIN | 385 | KRKRK | 5 |
| Q0P4I1 | XENTR | 385 | KRKRK | 5 |
| Q3B7T8 | RAT | 386 | KRKRK | 5 |
| Q5HZK1 | MOUSE | 386 | KRKRK | 5 |
| Q9C0F1 | HUMAN | 390 | KRKRK | 5 |

Reproduce with `uv run python genes/human/CEP44/CEP44-bioinformatics/compare_basic_surface.py` and PANTHER release 19.0. Coordinates are mapped back to the unaligned full-length human sequence. The curated membership export joins reviewed InterPro IPR033603 protein matches to the PTHR31477 subfamily accessions in the corresponding UniProt records. PAINT assertions come from the pinned IBD.gaf and include both annotated nodes.
