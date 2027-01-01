# PTHR46375 source records

Run the five Python scripts from the repository root with the project environment. Each tabular source records database data or measurements from the alignment. Literature findings are cited to their publications.

- `family.py > interpro/panther/PTHR46375/family.tsv` reads the PANTHER 19.0 SQLite release. The source node is located by its stable PTN identifier. The human KBTBD13 alignment row is embedded in the full release protein sequence before mapping Cys367 and Arg408. Both positions have unambiguous mappings. Leaf rows report the accession, organism, subfamily, node, clade, paired columns, identical residues and aligned sites. The site comparisons cover the vertebrate representatives discussed in the review.
- `members.py > interpro/panther/PTHR46375/members.tsv` checks UniProt accessions, gene names and current family assignments. It follows a merged accession when UniProt specifies a successor. Deleted records are reported explicitly.
- `mappings.py > interpro/panther/PTHR46375/mappings.tsv` selects the cited SL-0086, SL-0251 and UPA00143 lines from the GO cross-reference tables.
- `interactions.py` regenerates both gene-specific IntAct tables. It matches positive experiments by publication and both participants, retaining isoforms, species, assay and interaction accession.
- `reactome.py` regenerates both gene-specific Reactome tables by walking input, output and catalyst entities to the target accession. A path through an adaptor set establishes inclusion in the pathway model; it does not demonstrate a direct interaction between the adaptor and the neddylation enzymes.

The release node PTN000697629 has 12 amniote leaves. The release node for the KLHL42 PAINT gains, PTN002915601, has 15 leaves and belongs to PTHR45972 in that release. The current UniProt record assigns human KLHL42 to PTHR46375:SF4. These placements and the underlying experiments are evaluated separately.
