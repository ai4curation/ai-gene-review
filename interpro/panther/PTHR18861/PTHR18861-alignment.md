# ERC and SPD-5 sequence comparison

Human ERC2, rat Erc2 and mouse Erc2 end in DDEEGIWA. Each rodent ortholog matches human ERC2 at 888 of 896 columns occupied in both sequences.

PANTHER 19.0 contains 77 leaves. The bilaterian PAINT node covers 60. Of the 31 SF0 leaves, 14 descend from that node. The two SF4 leaves are the Caenorhabditis branch within it.

| Organism | UniProt accession | Subfamily | Identical / paired columns vs human ERC2 | Full-length C terminus |
|---|---|---|---:|---|
| HUMAN | O15083 | SF3 | 896/896 | DDEEGIWA |
| RAT | Q8K3M6 | SF3 | 888/896 | DDEEGIWA |
| MOUSE | Q6PH08 | SF3 | 888/896 | DDEEGIWA |
| HUMAN | Q8IUD2 | SF1 | 652/878 | VNALEESS |
| MOUSE | Q99MI1 | SF1 | 651/881 | VNALEESS |
| RAT | Q811U3 | SF1 | 653/883 | DEEEGIWA |
| DROME | A0A0B4K7K9 | SF0 | 230/840 | AGFLKSFF |
| CAEEL | P91349 | SF4 | 92/774 | AVKEIRKK |

To reproduce, load PTHR18861 with ai_gene_review.etl.panther_release.PantherRelease. Resolve each accession with tree.find_leaf("UniProtKB:" + accession). Compare alignment rows case-insensitively at columns with a letter in both rows. Read the last eight residues from sequences(family) by leaf long ID. Canonical reference sequences do not enumerate alternative ERC1 C termini.
