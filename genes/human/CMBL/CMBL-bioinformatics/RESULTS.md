# Conservation of the human CMBL active-site positions

PANTHER 19.0 places human CMBL (Q96DG6) in PTHR46812:SF1. The human C132, D179 and H212 positions map unambiguously to family alignment columns 176, 225 and 254, respectively (one-based). Mouse Cmbl (Q8R1G2) independently gives the same columns from positions 132, 179 and 212.

| Subfamily | Leaves | Residues in those columns |
| --- | ---: | --- |
| SF1 | 50 | 48 C/D/H, one C/–/– (A0A072VJG4), one G/D/H (A0A0A0KT04) |
| SF2 | 2 | S/D/H in chicken A0A8V0X0Y8 and anole A0A803TH21 |
| SF3 | 3 | C/D/H in chicken A0A8V0X6C8 and anole A0A803TEC8 and G1KAZ5 |

Chicken and green anole occur only in SF2 and SF3 in this tree. Within SF1, 29 leaves belong to 24 species in the Viridiplantae lineage. Of these, 27 retain C/D/H, including the green alga *Klebsormidium nitens* (KLENI). The other two are the SF1 exceptions listed above. The plant count uses the table’s organism codes, mapped to taxon IDs through the UniProt species list and filtered on the UniProt taxonomy lineage. [UniProt species list](https://ftp.uniprot.org/pub/databases/uniprot/current_release/knowledgebase/complete/docs/speclist.txt) · [Viridiplantae](https://www.uniprot.org/taxonomy/33090)

The dashes are gaps in the published alignment. Human C132S retained about 30% of wild-type olmesartan medoxomil hydrolysis at the low substrate concentration tested in Figure 4B. This result leaves the activity and natural substrates of the SF2 proteins open. D179 and H212 are predicted triad partners in human CMBL. [Ishizuka et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2852926/)

## Reproduce the comparison

The input is the tree, alignment and full-length sequences in the repository's PANTHER 19.0 release database, prepared by `just fetch-panther-release` at the repository root. From this directory run:

```sh
just extract | diff - aligned-sites.tsv
just extract PTHR46812 Q8R1G2 132 179 212 | diff - aligned-sites.tsv
```

The script embeds the anchor's aligned row in its full-length sequence using the repository's PantherRelease utilities. It requires each requested position to map to a unique column and reads that column in every tree leaf. The [per-leaf table](aligned-sites.tsv) preserves the PANTHER subfamily, organism code, accession, gene identifier and all three alignment characters. Gene names for the five SF2/SF3 members in the family review come from their UniProt entries.

## Verification

- [x] The extractor takes its database, family, anchor and residue positions as inputs and writes TSV to standard output.
- [x] Running the extraction again with the human anchor reproduced the committed table byte for byte.
- [x] Substituting the mouse anchor reproduced the same positions, columns and residues for all 55 leaves.
- [x] The table identifies each exception by accession and distinguishes gaps from amino acid substitutions.
