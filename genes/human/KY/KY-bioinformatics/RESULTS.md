# KY family records

Run each script from the repository root with the project Python environment. Each writes a TSV to standard output.

| Script | Sources and result |
| --- | --- |
| `family.py` | PANTHER 19.0 places 19 SF3, three SF6 and two SF7 proteins under PTN002923153. Zebrafish A0A8M9PSF2 is an SF4 member outside that node. All eight descendants of PTN005297801 belong to SF2, including both yeast Cyk3 donors. |
| `records.py` | GO’s UniProt location mappings identify the terms transferred to human KY. The mouse UniProt reference associates PMID:15385448 with the FLNC interaction. The ZFIN Ensembl cross-reference and UniProt record join the experimental zebrafish locus ENSDARG00000074036 to A0A8M9PSF2. |

The three branch rows in family.tsv reconstruct PTN002475869 and both daughters from the release tree. The 24-leaf daughter carries the two muscle gains. Its five-leaf sister is entirely SF4. Chicken, X. tropicalis and gar occur in both. Reciprocally retained copies can be mutual top sequence hits; assignment to SF4 does not by itself decide functional conservation.
