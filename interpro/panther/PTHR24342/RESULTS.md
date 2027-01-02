# Cardiac MLCK placement and conservation of the kinase active site

The 21 reviewed proteins in the InterPro PTHR24342 member export include human Q32MK0, mouse Q3UIZ8, rat E9PT87 and zebrafish A8C984, all assigned to SF20. The Swiss-Prot record for the human protein identifies it as MYLK3. The display name of SF20 refers to smooth muscle. It cannot identify the isoform used in a cardiac or epithelial experiment.

In the pinned PANTHER 19.0 tree, all four cardiac proteins are in PTHR24347:SF394. The human leaf is PTN002556543. The three leaves of native PTHR24342:SF20 descend from PTN009091527 and represent medaka H2LGZ4, lancelet A0A9J7HQM5 and mosquito A0A453Z0J8. The six human IBA rows arise in PTHR24347. Its PAINT slice contains no IRD or IKR on the human lineage. The union of native nodes and reviewed member accessions returned seven PTHR24347 records in the PTHR24342 slice. Six node–term pairs match the human GOA IBA rows, including GO:0055003 (cardiac myofibril assembly) at PTN002804906. The seventh pair, GO:0004674 (protein serine/threonine kinase activity) at PTN000686485, is absent from the human GOA file. Each node assessment here concerns an assertion native to PTHR24342.

The conserved ATP-binding lysine and catalytic aspartate of human DAPK2 (Q9UIK4 sequence version 1, Lys52 and Asp149) map unambiguously to alignment columns 56 and 153, numbered from one. Of the 126 proteins, 118 match at both sites. These include 117 of the 123 leaves in the animal-rich daughter of the root and one of three in its alveolate–stramenopile daughter. The eight alternatives are listed below. A gap can reflect the sequence model or its alignment. A substitution calls the canonical mechanism into question. Neither observation measures enzyme activity.

| Release-19 leaf | Subfamily | Lys52 column | Asp149 column |
| --- | --- | --- | --- |
| A0A2A6BKP3 | SF14 | gap | D |
| B7PFN6 | SF14 | R | Q |
| A0A2I2ZTA2 | SF6 | K | gap |
| A0A6I8P746 | SF6 | gap | D |
| A0A9J7N201 | SF12 | gap | D |
| A0A1S4GKC2 | SF12 | D | N |
| Q8IID2 | SF14 | N | D |
| A0CRR0 | SF14 | A | L |

Run `uv run python interpro/panther/PTHR24342/placement.py` from the repository root with the pinned release database installed. The script reads the InterPro export, native tree, full-length sequences, match-column alignment, and the PAINT slice for the human leaf. Lys52 and Asp149 describe catalytic capacity. They do not resolve the kinase's substrate, cellular location or regulation by calcium and calmodulin.
