# Identifying the tick factors

On 2027-01-01 UniProt returned one *Ixodes scapularis* product for each of the families PTHR10804, PTHR44029 and PTHR13182. Reproduce the table from the repository root with PANTHER release 19.0 trees and full-length sequences installed.

```sh
set -o pipefail
uv run python modules/ixodes_pa2g4_release-source-analysis/compare.py |
  diff -u modules/ixodes_pa2g4_release-source-analysis/comparisons.tsv -
```

The UniProt search supplies the tick accessions, record names, InterPro signatures and sequences. For each tick sequence, the script aligns the entire sequence against the indicated PANTHER 19 reference sequence using BLOSUM62 and affine gap costs of 10 for opening and 0.5 for extension. The table gives the number of identical pairs, total residue pairs and both sequence lengths. This keeps the shorter tick DNAJC21 product and the longer yeast Arx1 visible in the comparison.

Each reference row gives the complete PANTHER leaf identifier. Its prefix identifies the organism (HUMAN, YEAST or IXOSC), followed by the database locus and UniProt accession. The reference gene symbol comes from a separate UniProt primary-gene-name lookup keyed by that accession. B7QL67 is the legacy tick leaf ISCW013536 and has no primary symbol in the lookup.

None of the three current tick accessions is an exact leaf in its PANTHER 19.0 tree. The annotation source columns record the PTN and the QuickGO rows that cite it in WITH/FROM. For LOC8041990, QuickGO returned no PTN. The PA2G4 signatures and direct alignments to human PA2G4 and yeast Arx1 support the family assignment.

For LOC8041807, the cytoplasm IEA from TreeGrafter (GO:0005737, GO_REF:0000118) cites PTN002541783, an internal chordate node. A future gene review can check that row's source attribution with TreeGrafter. The DNAJC21 and Jjj1 comparisons use the tick sequence directly. The tree supplies no tick branch position for either comparison.

For LOC8042917, the cited node is an older tick leaf, B7QL67, with 356 identities across 361 paired residues. The common ancestors, events and duplications in these rows describe paths from that reference leaf to human ZNF622 and to the yeast paralogs. Both yeast comparisons share an ancestral speciation followed by duplication on the yeast side. Rei1 is the protein assayed together with Jjj1.
