# Metal-coordinating positions in the EIN2 lineage of PTHR11706

**Question.** Do poplar EIN2.1 and EIN2.2 keep the residues that NRAMP transporters use to
coordinate the transported metal?

**Method.** `nramp_metal_site.py` reads the PANTHER 19.0 family alignment and tree
(`just fetch-panther-release`) and tabulates the columns of the TM1 `DPGN` and TM6 `MPH`
motifs, anchored on human SLC11A2 (P49281). In the bacterial transporter DraNramp the
corresponding residues D56, N59 and M230 coordinate Mn2+ (PMID:37039477).

## Reviewed proteins

| Protein | Accession | Subfamily | TM1 motif | TM6 motif |
|---|---|---|---|---|
| human SLC11A2 | P49281 | SF40 | DPGN | MPH |
| Arabidopsis EIN2 | Q9S814 | SF75 | DPGK | VPH |
| poplar EIN2.1 | A0A3N7G677 | SF75 | DPGK | MPH |
| poplar EIN2.2 | A0A2K2A1B1 | SF75 | DPGK | MPH |
| poplar NRAMP1 | B9N9Y7 | SF54 | DPGN | MPH |
| poplar NRAMP2 | B9GNS0 | SF104 | DPGN | MPH |
| poplar NRAMP3.1 | B9NAE4 | SF109 | DPGN | MPH |
| poplar NRAMP3.2 | A0A2K1ZPK4 | SF109 | DPGN | MPH |
| poplar NRAMP6.1 | A0A2K2BF92 | SF77 | DPGN | MPH |
| poplar NRAMP6.2 | U5GKY6 | SF77 | DPGN | MPH |
| poplar NRAMP7.1 | A0A2K2AIF4 | SF77 | DPGN | MPH |
| poplar NRAMP7.2 | B9H7I1 | SF77 | DPGN | MPH |

The DPGN asparagine is N89 of P49281; the aligned residue is K37 in Q9S814, A0A3N7G677 and
A0A2K2A1B1.

## The asparagine column on the EIN2 lineage

| Node | Taxon | Leaves | Lys | Asn | Gap |
|---|---|---|---|---|---|
| PTN000917413 | Viridiplantae | 80 | 71 | 6 | 3 |
| PTN002270269 | Embryophyta | 79 | 71 | 5 | 3 |
| PTN000194559 | Magnoliophyta | 74 | 71 | 0 | 3 |

- Every angiosperm EIN2-lineage leaf with a residue in this column has lysine (71 of 71).
- The six leaves that keep asparagine are from Selaginella, Physcomitrium, Marchantia and
  Chlamydomonas.
- No leaf outside PTN000917413 has lysine here.
- The angiosperm node covers 7 PANTHER subfamilies: SF75 (48 leaves), SF93 (8), SF106 (5),
  SF107 (5), SF87 (3), SF96 (3) and SF83 (2). SF75 alone is not the whole clade.

### Subfamilies under PTN000194559

| Subfamily | PANTHER name | Leaves | Length (min/median/max) | Asn column |
|---|---|---|---|---|
| SF75 | ETHYLENE-INSENSITIVE PROTEIN 2 | 48 | 426 / 1291 / 1352 | 45 Lys, 3 gaps |
| SF93 | NATURAL RESISTANCE-ASSOCIATED MACROPHAGE PROTEIN, EXPRESSED | 8 | 1228 / 1239 / 1299 | 8 Lys |
| SF106 | ETHYLENE-INSENSITIVE PROTEIN 2 | 5 | 1200 / 1209 / 1214 | 5 Lys |
| SF107 | ETHYLENE-INSENSITIVE PROTEIN 2 | 5 | 477 / 487 / 487 | 5 Lys |
| SF87 | ETHYLENE-INSENSITIVE PROTEIN 2 | 3 | 466 / 476 / 553 | 3 Lys |
| SF96 | NRAMP FAMILY PROTEIN | 3 | 1155 / 1158 / 1178 | 3 Lys |
| SF83 | ETHYLENE-INSENSITIVE PROTEIN 2 | 2 | 486 / 526 / 526 | 2 Lys |

Two markers disagree about which of these are EIN2 proteins, and they disagree in both
directions:

- **Length** marks SF93 and SF96 as EIN2-like (1155-1299 aa) despite their NRAMP-style
  PANTHER names, and marks SF107, SF87 and SF83 as transporter-length (466-553 aa) despite
  PANTHER naming all three ETHYLENE-INSENSITIVE PROTEIN 2.
- **The asparagine column** is uniform: every leaf of all seven subfamilies that has a
  residue there carries lysine, the short subfamilies included. The only three exceptions
  are gaps, all inside SF75. SF75 itself also has at least one short member (426 aa), so shortness is not confined to the three uniformly short subfamilies.

So neither the subfamily name nor the length is a reliable guide here, while the residue
column is consistent across the whole clade. The short EIN2-named entries are most simply
read as partial or truncated gene models of clade members rather than as transporters, but
this analysis does not establish that, and none of them has been assayed.

## Orthology of the poplar transporters

- NRAMP6.1 and NRAMP7.2 join rice NRAMP5 (Q8H4H5) at a Mesangiosperma speciation node
  (PTN004292283). They join Arabidopsis NRAMP6 and NRAMP1 only at an older duplication
  (PTN004292277), so the shared number "6" does not indicate orthology.
- NRAMP1 joins Arabidopsis NRAMP1 and NRAMP6 at a eurosids speciation node (PTN004292409).
- NRAMP2 joins Arabidopsis NRAMP2 at a eurosids speciation node (PTN004292559).

## Limits

One coordinating residue is replaced and the other two positions are largely kept. This is
consistent with the lack of detected transport by heterologously expressed EIN2, but it is not
an assay: it does not prove that no EIN2 protein moves or senses a metal.

## A note on the TM6 methionine

Arabidopsis EIN2 carries `VPH` where the transporters carry `MPH`, so it appears to have also
replaced the residue aligned with DraNramp M230, which both poplar EIN2 proteins keep. This is
reported here as an alignment-column observation only. It is deliberately **not** recorded as a
`residue_claim` in the Arabidopsis review: the native sequence positions could not be established
reliably from the cached flat files, and the gene-level residue validator rejected the positions
first tried. Establishing them needs the position read off each protein's own sequence.
