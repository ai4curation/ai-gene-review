# PTHR16500 ENT-domain comparison

The 85 aligned human ENT-domain positions contain 84 identities in mouse, 50 in Drosophila, 50 in Nematostella and 55 in Trichoplax. All four sequences cover all 85 positions. The conserved ENT fold supports common architecture. It supplies no compartment-specific signal that distinguishes the two nonbilaterian root daughters.

| Accession | Organism | PANTHER leaf | Identities | Occupied columns |
|---|---|---|---:|---:|
| Q7Z589 | HUMAN | PTN002497464 | 85 | 85 |
| Q8BMB0 | MOUSE | PTN000420878 | 84 | 85 |
| Q9VQ58 | DROME | PTN001046935 | 50 | 85 |
| A7RTD9 | NEMVE | PTN001046942 | 50 | 85 |
| B3S7M2 | TRIAD | PTN001046943 | 55 | 85 |

Load PTHR16500 from PANTHER 19.0 with PantherRelease. Construct FamilyAlignment(tree, alignment, sequences) and use embedding() on the Q7Z589 leaf to select columns unambiguously mapped to Swiss-Prot residues 16 through 100. At these columns count matching letters case-insensitively and count nongap letters in each member.
