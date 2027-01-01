# Which fly protein is the closest Drm sequence match?

Mosquito Q7PN68 and fly Drm Q9VQS6 match at 72 of 81 positions across their full lengths, including 22 of 23 positions in the first zinc finger (26–48). Seventeen of 21 positions match in the second, degenerate finger (55–75). All coordinates are one-based and inclusive.

| Fly protein | Accession | Length | Mosquito span | Fly span | Identical residues / alignment columns | Alignment score |
| --- | --- | ---: | --- | --- | ---: | ---: |
| Drm | Q9VQS6 | 81 | 1–81 | 1–81 | 72/81 | 431 |
| Odd | P23803 | 392 | 21–78 | 215–281 | 38/68 | 214.5 |
| Sob | Q9VQS7 | 578 | 21–78 | 390–456 | 35/68 | 201.5 |
| Bowl | Q9VQU9 | 744 | 18–78 | 230–299 | 37/71 | 212.5 |

Only the Drm comparison spans both proteins end to end. The best alignments to the three longer paralogs cover the region around the fingers and omit the mosquito N terminus. This comparison supports the choice of Drm as the donor. An ancestral node for a PAINT gain would require phylogenetic placement.

## Reproduce the comparison

Run `python compare_paralogs.py` from this directory using Biopython 1.85. The query is the adjacent review's UniProt flat file. The four fly sequences in `fly_paralogs.fasta` are the canonical UniProtKB records retrieved on 25 December 2026, with their sequence versions in the headers. The script reports the first optimal local alignment with BLOSUM62, gap-open score −10 and gap-extension score −0.5. Alignment columns include gaps. The Drm finger counts use direct positional comparison of the two 81-residue sequences. [Fly Drm](https://www.uniprot.org/uniprotkb/Q9VQS6/entry), [Odd](https://www.uniprot.org/uniprotkb/P23803/entry), [Sob](https://www.uniprot.org/uniprotkb/Q9VQS7/entry), [Bowl](https://www.uniprot.org/uniprotkb/Q9VQU9/entry).
