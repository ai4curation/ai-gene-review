# Identification of the tick stalk exchange factors

The table includes all five *Ixodes scapularis* UniProt entries in the Mrt4, Yvh1 and P0 PANTHER families returned on 2027-01-01. The script checks the UniProt release header (2026_04) and the local PANTHER manifest (19.0). QuickGO is a live lookup. From the repository root, with the PANTHER trees and full leaf sequences installed, compare a fresh run with the recorded table:

```sh
set -o pipefail
uv run python modules/ixodes_stalk_exchange-source-analysis/compare.py |
  diff -u modules/ixodes_stalk_exchange-source-analysis/placements.tsv -
```

The script looks up each current accession with `tree.find_leaf` in its family tree. All five lack an exact accession leaf in release 19.0 (a dash in `accession_leaf`). The `annotation_source_node` column records the PTN in QuickGO WITH/FROM. Each PTN-bearing row in this retrieval has evidence code IEA. The adjacent provenance column gives its provider and GO reference. The yeast and human common ancestors and events compare **that annotation source node** with each comparator leaf.

For Mrt4 the annotation source is an internal protostome node, PTN002911851. For both products of GeneID 115324442 the source is PTN002912053 (Hexapoda-Crustacea). Neither comparison establishes the tick protein's position in the tree. IPR033867 supports the Mrt4 family assignment and IPR016278 supports DUSP12 family membership for both products.

For P0, the annotation source is the *Ixodes* leaf B7PRG2 (ISCW007303). The script compares the entire current sequence with the release FASTA sequence at that leaf. The named RpLP0 product A0ACM8DGK0 matches across all 319 residues. Q4PMB4 has the same length and annotation source, but its sequence differs. The module uses A0ACM8DGK0 and leaves the locus relationship of Q4PMB4 open.
