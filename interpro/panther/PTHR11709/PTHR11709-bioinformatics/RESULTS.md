# PTHR11709 (multi-copper oxidase): C-terminal membrane anchors below PAINT node PTN000194708

Script: `membrane_anchor_survey.py` (this folder); output table: `member_anchors.tsv`.

## Question

PAINT asserts `GO:0005886` (`plasma membrane`) at node `PTN000194708` (`Bilateria`) from a
single seed, human hephaestin (`UniProtKB:Q9BQS7`), whose leaf sits 16 steps below the node
(`PTHR11709-tree-nodes.yaml`). The node covers **105 leaves in 7 subfamilies**, among them
`PTHR11709:SF226` (`CERULOPLASMIN`), which contains human `CP` (`UniProtKB:P00450`) — a
secreted plasma protein. This survey asks whether the structural feature that would place a
multicopper oxidase *in* the plasma membrane, a C-terminal transmembrane anchor, is shared
across the clade below the node or is confined to particular subfamilies.

## Method

For every leaf below the node, 19-residue windows of the PANTHER 19.0 sequence are scored by
mean Kyte-Doolittle hydrophobicity. A C-terminal anchor is called when the most hydrophobic
window of the whole protein lies in its last 12% **and** scores >= 1.6. The same scan over the
first 40 residues is reported separately as `nterm_kd`, so a secreted protein whose only
hydrophobic stretch is its signal peptide is not counted as anchored.

**Controls.** The method is checked against three human proteins whose topology is established
independently: hephaestin (`Q9BQS7`, single-pass membrane) scores a peak of 2.91 at residue
1108 of 1158 and is called anchored; ceruloplasmin (`P00450`, secreted) peaks at 1.79 at
residue **1**, its signal peptide, and is called not anchored; HEPHL1 (`Q6MZM0`) peaks at 3.17
at residue 1115 of 1159 and is called anchored. All three calls match the known biology.

**Limitations.** This is a hydrophobicity scan, not a topology predictor: it does not model
orientation or signal-anchor cleavage, and a GPI anchor — added after a C-terminal signal is
cleaved — can present as a weak C-terminal peak, so GPI-anchored proteins may be
misclassified in either direction. Membership and sequences are PANTHER 19.0's, so a
truncated gene model is scored as the model stands and not as the real protein.

## Findings (`member_anchors.tsv`)

All 105 leaves had a sequence in the release. **47 of 105 are anchored**, so the term
propagates to 58 leaves with no C-terminal anchor. Of those 58, **48 have their most
hydrophobic window inside the first 40 residues** — their only hydrophobic stretch is the
secretion signal, the positive signature of a secreted protein rather than merely a failure to
find an anchor.

The split falls along subfamily lines:

| subfamily | name | anchored | length (min-max, median) |
|---|---|---|---|
| `PTHR11709:SF221` | HEPHAESTIN | **14/14** | 1157-1212, 1163 |
| `PTHR11709:SF233` | FERROXIDASE HEPHL1 | **18/22** | 1094-1162, 1157 |
| `PTHR11709:SF394` | FI03373P-RELATED | 13/34 | 360-1601, 690 |
| `PTHR11709:SF314` | CERULOPLASMIN | 1/5 | 1041-1068, 1043 |
| `PTHR11709:SF504` | PLASTOCYANIN-LIKE DOMAIN-CONTAINING | 1/6 | 871-1194, 1090 |
| `PTHR11709:SF226` | CERULOPLASMIN | **0/20** | 905-1409, 1069 |
| `PTHR11709:SF232` | STRAW, ISOFORM G | 0/4 | 282-784, 736 |

1. **The seed's own subfamily is unanimous, and the ceruloplasmin subfamily is unanimous the
   other way.** Every one of the 14 `SF221` hephaestins carries a C-terminal anchor; not one of
   the 20 `SF226` ceruloplasmins does. These are the two largest vertebrate subfamilies under
   the node, and they disagree completely on the feature the term asserts.

2. **`SF233`'s four exceptions look like truncated models, not unanchored proteins.** The 18
   anchored `SF233` members have a median length of 1159, matching human HEPHL1's 1159; the
   four scored unanchored are 1094, 1119, 1122 and 1123 residues, and each has its hydrophobic
   peak at residue 1-18. A model that stops 35-65 residues short of its paralogs' length has
   lost the region where the anchor sits, so `18/22` is most likely an undercount of a feature
   conserved across the subfamily. This reading cuts against the survey's own headline number
   and is stated for that reason.

3. **`SF221` + `SF233` together are 32/36 anchored**, and those two subfamilies are exactly the
   membership of node `PTN002619510` (`Euteleostomi`), which is 6 steps below `PTN000194708`
   and already carries the family's `GO:0004322` (`ferroxidase activity`) assertion.

## Interpretation

The clade below `PTN000194708` is split close to evenly on transmembrane anchoring, and the split
is not noise: it tracks subfamily identity, with the seed's own subfamily at one extreme and a
20-member subfamily of secreted ferroxidases at the other.

That is not sufficient to fault the node, and this survey does not. A GPI anchor reaches the
plasma membrane without leaving a transmembrane helix, because the C-terminal hydrophobic signal
that directs its attachment is cleaved; GPI-anchored ceruloplasmin is documented in mammals, and
the human CP gene review accepts `GO:0005886` for this product on GPI-associated evidence. A scan
of this kind therefore cannot tell a protein with no membrane association from a GPI-anchored one,
which is the distinction the node turns on. The 58 unanchored leaves are consistent with either.

What the survey does establish is narrower and still worth recording: the *transmembrane* route
into the membrane is confined to `SF221` and `SF233`, and the anchored membership corresponds to
node `PTN002619510`. Deciding the node would need GPI evidence across `SF226` and the other
unanchored subfamilies. The family review records the node as unresolved on these grounds.
