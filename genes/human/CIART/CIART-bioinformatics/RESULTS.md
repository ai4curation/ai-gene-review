# Conservation of the human CHRONO repression region

The comparison uses human Q8N365-1 residues 111–264, the CHRH3 reporter fragment from PMID:32252431. Each aligned human residue is mapped to its position in the complete sequence. Gaps count as missing coverage. Identical residues are exact amino acid matches.

152 of 154 human residues map unambiguously to alignment columns.

| Accession | Organism | Subfamily | Length | Aligned residues | Identical residues |
|---|---|---|---:|---:|---:|
| A0A1L8F4M4 | XENLA | PTHR35441:SF1 | 449 | 152 | 81 |
| A0A1L8FCD1 | XENLA | PTHR35441:SF1 | 436 | 152 | 81 |
| A0A8I3P2Z3 | CANLF | PTHR35441:SF1 | 385 | 152 | 136 |
| A0A8J0R8A1 | XENTR | PTHR35441:SF1 | 441 | 144 | 84 |
| A0A8V1ALE1 | CHICK | PTHR35441:SF1 | 343 | 95 | 66 |
| D3ZPV3 | RAT | PTHR35441:SF1 | 362 | 152 | 135 |
| E1BHD1 | BOVIN | PTHR35441:SF1 | 385 | 152 | 136 |
| F1SS75 | PIG | PTHR35441:SF1 | 453 | 152 | 135 |
| F6RTW2 | HORSE | PTHR35441:SF1 | 384 | 152 | 135 |
| F7AD95 | MONDO | PTHR35441:SF1 | 548 | 152 | 104 |
| F7FDH0 | MACMU | PTHR35441:SF1 | 385 | 152 | 149 |
| G3SC81 | GORGO | PTHR35441:SF1 | 385 | 152 | 151 |
| H2LBM5 | ORYLA | PTHR35441:SF1 | 330 | 135 | 62 |
| H2M398 | ORYLA | PTHR35441:SF1 | 424 | 147 | 82 |
| H2PZW5 | PANTR | PTHR35441:SF1 | 385 | 152 | 151 |
| H9G797 | ANOCA | PTHR35441:SF1 | 516 | 152 | 86 |
| M3WJS2 | FELCA | PTHR35441:SF1 | 385 | 152 | 136 |
| Q1LXW3 | DANRE | PTHR35441:SF1 | 358 | 139 | 71 |
| Q3TQ03 | MOUSE | PTHR35441:SF1 | 375 | 152 | 133 |
| Q8N365 | HUMAN | PTHR35441:SF1 | 385 | 152 | 152 |
| A0A3B3I2F7 | ORYLA | PTHR35441:SF2 | 339 | 145 | 62 |
| A0A8N7TC18 | DANRE | PTHR35441:SF2 | 379 | 145 | 62 |
| W5NCE4 | LEPOC | PTHR35441:SF2 | 379 | 145 | 64 |

Mouse preserves 133 of 152 scored human residues. The three SF2 fish proteins preserve 62 to 64. This region remains recognizable in both fish branches. Its conservation does not establish nuclear targeting or transcriptional repression in either fish copy.

Run `uv run python genes/human/CIART/CIART-bioinformatics/compare_region.py` from the repository root with the PANTHER 19.0 database installed. The reviewed-member export uses the InterPro IPR031373 reviewed-protein endpoint and the UniProt reviewed PTHR35441 search. Both returned Q3TQ03 and Q8N365. Subfamily assignments come from their UniProt PANTHER cross-references. The PAINT slice uses all PTHR35441 nodes in the pinned tree and the 2026-08-28 IBD.gaf.
