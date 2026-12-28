# Sequence and domain comparison of fission yeast Tam10 and human KNOP1

The two proteins share the SMAP domain. Its presence explains why human KNOP1 is a plausible comparator. Neither the shared signature nor the short pairwise alignment resolves one-to-one orthology, RNA binding or localization in fission yeast.

| Record | Protein length | Pfam | InterPro |
| --- | ---: | --- | --- |
| S. pombe Tam10, G2TRQ9 | 168 aa | PF15477 | IPR028124 |
| Human KNOP1, Q1ED39 | 458 aa | PF15477 | IPR028124 |

The archived alignment in `final_verdict.txt` has 28 matches in 50 paired positions (56.0%). Relative to all 80 alignment columns the same matches give 35.0%. Relative to the full Tam10 sequence they give 16.7%. That last denominator includes residues outside the alignment. The original analysis incorrectly treated it as aligned sequence identity and overlooked the shared domain.

## Record check

The Tam10 family entries are in `../tam10-uniprot.txt`. The human entry was checked on 2026-12-27 (UniProtKB Q1ED39, entry version 148). Its Pfam and InterPro entries describe the same domain. They count as one line of evidence.

```sh
rg '^DR   (Pfam|InterPro);' ../tam10-uniprot.txt
curl -fsSL 'https://rest.uniprot.org/unisave/Q1ED39?format=txt&versions=148' | rg '^DR   (Pfam|InterPro);'
```

Human KNOP1 also carries a nucleolar assignment. The domain comparison identifies no localization signal whose conservation would establish that compartment for Tam10. Endogenous imaging in fission yeast would test the transfer.
