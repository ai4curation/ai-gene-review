# Mature Aedes PBAN peptides in the primary peptidomics table

Three mature Q16N80 peptide sequences match the PK-1, PK-2 and PK-3 entries in Table 2 of Predel et al. The authors list CAPA peptides separately. UniProt feature PRO_0000339254 has no exact match among the table’s amidated peptides. The data establish processing of three products and leave the fourth unresolved. [Predel et al., Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC2853887/#T2)

| Precursor feature | Residues (inclusive) | Table 2 peptide | Observed m/z |
| --- | ---: | --- | ---: |
| PRO_0000339252 | 50–59 | PK-1 | 1118.59 |
| PRO_0000339254 | 113–126 | No match | |
| PRO_0000339255 | 130–147 | PK-2 | 1957.95 |
| PRO_0000339256 | 150–157 | PK-3 | 942.55 |

To reproduce the comparison, run `python compare_chains.py PMC2853887.1.xml` with the published JATS XML. The script extracts peptide feature intervals from the committed Q16N80 record, reads each sequence from the precursor and checks for an exact match after removing the table’s lowercase “a” amidation marker. [Primary article XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC2853887.1/PMC2853887.1.xml)
