# FAM20A and FAM20C at the metal-coordinating site

At match column 225, all 23 SF12 rows carry Q and all 22 SF11 rows carry E. Human FAM20A Q96MK3 Gln258 and FAM20C Q8IXL6 Glu306 both have unambiguous native coordinates at this column. In the other branches, SF14 has 30 D, SF22 has 13 E and two gaps, and SF25 has eight E. The comparison concerns the FAM20A/C switch. SF14 contains glycan kinases with a different substrate.

Reproduce using the repository’s [PANTHER release reader](../../../src/ai_gene_review/etl/panther_release.py) and [alignment helper](../../../src/ai_gene_review/etl/gene_phylo.py) with the PANTHER 19.0 SQLite release and family PTHR12450. Align the Q8IXL6 and Q96MK3 rows to their own release sequences with `FamilyAlignment.embedding`, use `column_of_position` on native positions 306 and 258, and count each subfamily’s aligned symbols at the resulting zero-based column 224.
