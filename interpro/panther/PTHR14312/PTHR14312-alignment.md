# Coverage of the Dictyostelium DimB DNA-binding region

PANTHER 19.0 includes 63 leaves in PTHR14312, with no human leaf and no placement for P0CG43. UniProt reports a profile match for P0CG43 to SF1. A profile match alone does not place the human sequence under a PAINT gain.

The 64 columns of the Dictyostelium discoideum DimB bZIP domain are represented unevenly. The eight leaves on the root daughter PTN008555220 have 0–64 aligned residues and 0–9 identities to DimB across those columns. The other root daughter contains both experimental seeds. Even their 17-leaf common ancestor includes a leaf with zero coverage of those columns. A gap in the family alignment cannot establish loss of an activity.

The parent of PTN002682519 is PTN002306983 (24 leaves). Its other daughter, PTN009018207, contains seven leaves with 18–64 occupied DimB domain columns and 4–15 identities to DimB. These ranges overlap those in the 17-leaf seed clade.

| Node | Leaves | Aligned residues out of 64 (range) | Identities to DimB (range) |
| --- | ---: | ---: | ---: |
| PTN008555219 (root) | 63 | 0–64 | 0–64 |
| PTN008555220 | 8 | 0–64 | 0–9 |
| PTN004459225 | 55 | 0–64 | 0–64 |
| PTN002306983 (parent of the seed clade) | 24 | 0–64 | 0–64 |
| PTN009018207 (sister of the seed clade) | 7 | 18–64 | 4–15 |
| PTN002682519 (DimA/DimB common ancestor) | 17 | 0–64 | 0–64 |

Run `uv run python interpro/panther/PTHR14312/check_domain.py` from the repository root with the PANTHER 19 TreeGrafter cache installed. The script locates the exact 64-amino-acid DimB segment (Q54ER9, 113–176, UniProt sequence version 1) in its family alignment and counts occupancy and identity at the same columns in each leaf. [DimB domain record](https://www.uniprot.org/uniprotkb/Q54ER9/entry) · [PANTHER release](https://data.pantherdb.org/ftp/downloads/TreeGrafter/)
