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

## SF0 leaves outside the synaptic gain

Subtract the descendant leaves of PTN000429274 from the leaves below the PTHR18861 root in PANTHER 19.0, then group the accessions by organism. All 17 belong to SF0.

Chlamydomonas reinhardtii has the following SF0 accessions outside the bilaterian gain at PTN000429274: A0A2K3DX16, A0A2K3DX23, A0A2K3E7E5.

Giardia intestinalis has the following SF0 accessions outside the bilaterian gain at PTN000429274: A0A644F3P9.

Leishmania major has the following SF0 accessions outside the bilaterian gain at PTN000429274: Q4Q0N7.

Monosiga brevicollis has the following SF0 accessions outside the bilaterian gain at PTN000429274: A9UQ74.

Paramecium tetraurelia has the following SF0 accessions outside the bilaterian gain at PTN000429274: A0BSC9, A0CFQ2, A0CFQ3, A0CFQ4, A0CFQ5, A0CGX1, A0DAF7, A0DAF8, A0EFE5.

Trichomonas vaginalis has the following SF0 accessions outside the bilaterian gain at PTN000429274: A2DHG8, A2EU45.

The [rat Erc1 UniProt record](https://www.uniprot.org/uniprotkb/Q811U3/entry) lists Q811U3-1 as neuronal ERC1b. Its tissue-specificity comment describes the additional nonneuronal ERC1a product without assigning it an isoform accession. A member exception on Q811U3 would also exclude the experimentally localized neuronal product.
