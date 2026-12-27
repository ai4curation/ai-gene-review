# uS4 in the PAO1 initiation complex

KT2440 Q88QL2 and PAO1 O52759 share 177 identities across 206 aligned positions (lengths 206 and 206).

In 7UNU the closest modeled heavy atoms of PAO1 uS4 and 16S Ribosomal RNA (chain A) are 2.2 Å apart. Of 70 uS4 positions within 5 Å, 63 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 uS4 and 30S ribosomal protein S5 (chain E) are 3.1 Å apart. Of 9 uS4 positions within 5 Å, 8 are identical in KT2440.

The calculation identifies chain D (O52759) in [PDB 7UNU](https://www.rcsb.org/structure/7UNU). It aligns the deposited PAO1 sequence to KT2440 Q88QL2 with BLOSUM62, computes minimum heavy-atom distances, and counts aligned residues contacting each partner within 5 Å. Run `python check_structure.py 7UNU.cif.gz` with Biopython and SciPy.

## PANTHER graft

The [PANTHER tree record for PTHR11831](https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11831) lists the graft at the end of the bacterial path PTN000216478 → PTN000216652 → PTN004312287 → PTN000216663 → PTN000216666 → PTN002274480. The terminal node has `persistent_id=PTN002274480`, `tree_node_type=LEAF` and `node_name=PSEAE|Gene_OrderedLocusName=PA4239|UniProtKB=O52759`. The PANTHER ID identifies the node. O52759 identifies the PAO1 uS4 sequence associated with that leaf.
