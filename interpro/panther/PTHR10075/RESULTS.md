# Which tree supplied the neuronal annotations on human MYOT?

The Swiss-Prot record and the InterPro membership export both classify human myotilin (Q9UBF9, 498 residues) and mouse Myot (Q9JIF9, 496 residues) in PTHR10075:SF23. In the release-19 gene tree, all 18 leaves descending from PTN004123273 belong to SF23. They include mouse Myot and rat Myot (M0RCF7). The human accession is absent from this branch.

| Protein | Release-19 leaf | Tree subfamily |
| --- | --- | --- |
| Mouse Myot, Q9JIF9 | PTN002552162 | PTHR10075:SF23 |
| Rat Myot, M0RCF7 | PTN002552164 | PTHR10075:SF23 |
| Human MYOT, Q9UBF9 | PTN002552158 | PTHR45080:SF31 |
| Rat Robo1, O55005 | PTN001313239 | PTHR45080:SF31 |

Human MYOT and rat Robo1 are the two leaves of PTN009176913. Their PANTHER alignment covers 208 residues, 42% of MYOT and 13% of Robo1, with 26.4% identity. Human myotilin contains two Ig-like domains and binds sarcomeric F-actin. Rat Robo1 is a 1,651-residue receptor with a signal peptide and a transmembrane helix. The local Ig-domain alignment does not establish whole-protein orthology. The appropriate rat comparator for the muscle evidence is M0RCF7. [Human myotilin](https://www.uniprot.org/uniprotkb/Q9UBF9/entry) · [Rat myotilin](https://www.uniprot.org/uniprotkb/M0RCF7/entry) · [Rat Robo1](https://www.uniprot.org/uniprotkb/O55005/entry) · [Myotilin structural study](https://pubmed.ncbi.nlm.nih.gov/33844684/)

The six human MYOT IBA rows trace to PTN002895062 (plasma membrane and homophilic cell-cell adhesion) and PTN002895063 (axon guidance receptor activity, axon, neuronal cell body and synapse organization). Both nodes belong to PTHR45080. They appear in the PTHR10075 PAINT export because the export follows member accessions. The release-19 PTHR10075 node report lists them under `other_tree_nodes`. The family review assesses the separate PTHR10075 gains upstream of the SF23 orthologs. A change to those gains alone would leave the six human imports in place. Curators should check the placement of PTN002552158 before transferring receptor-specific claims to human myotilin.

To reproduce the placements from the repository root, run `uv run python interpro/panther/PTHR10075/placement.py` with the release-19 database installed. The reviewed membership snapshot is in `PTHR10075-entries.csv`, the two sets of IBD rows are in `PTHR10075-paint.tsv`, and the alignment coverage is in `genes/human/MYOT/MYOT-phylo.yaml`.
