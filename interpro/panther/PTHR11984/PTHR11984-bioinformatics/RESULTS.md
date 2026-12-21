# PTHR11984 (CONNEXIN): extracellular docking-cysteine survey

Script: `docking_cysteines.py` (this folder); output table: `docking_cysteines.tsv`.
Input: the PANTHER 19.0 release sqlite built by `just fetch-panther-release`
(`.cache/panther_release/PANTHER19.0.sqlite`, git-ignored), from which the script
reads all 497 family sequences and joins each leaf to its subfamily. Run with
`python3 -I docking_cysteines.py` from this folder.

## Question

PAINT asserts three terms at the PTHR11984 root node `PTN008334405`
(`Craniata-Tunicata`, 497 leaves, 37 subfamilies): `GO:0005243` gap junction
channel activity (33 seeds), `GO:0005922` connexin complex (17 seeds) and
`GO:0007267` cell-cell signaling (14 seeds). Every one of those seeds sits in the
vertebrate branch `PTN000240382`, one step below the node; the tunicate branch
`PTN000944654` (17 *Ciona intestinalis* leaves, all in `PTHR11984:SF53`
`GAP JUNCTION PROTEIN`) contributes no seed.

Seed spread alone cannot settle whether the root placement is too deep. This
survey asks instead whether the tunicate branch retains the sequence feature
that gap junction channel activity depends on: the six extracellular cysteines,
three in each extracellular loop, paired as three disulfide bonds that brace the
two loops against each other and hold the docking surface in shape. UniProt
marks none of the connexin 26 bonds `/interchain`: they are intrachain, between
E1 and E2 of one subunit, and connexon-connexon docking itself is non-covalent.

## Method

Exact cysteine spacing differs between connexin subfamilies, so the script
clusters rather than pattern-matches. A loop triplet is three cysteines spaced at
least two residues apart whose first and third lie within 14 residues; E1 is the
first such triplet and E2 the next one at least 60 residues after E1's third
cysteine (TM2 + cytoplasmic loop + TM3). The "canonical E1 window" is derived at
run time from whichever reference sequences the family contains, not written in.

The detector was checked against three human connexins whose extracellular
cysteines UniProt places (positions re-derived from sequence by the script, not
asserted):

| Reference | Length | E1 | spacing | E2 | spacing |
|---|---|---|---|---|---|
| `P17302` GJA1 / connexin 43 | 382 aa | 54, 61, 65 | x6/x3 | 187, 192, 198 | x4/x5 |
| `P29033` GJB2 / connexin 26 | 226 aa | 53, 60, 64 | x6/x3 | 169, 174, 180 | x4/x5 |
| `O75712` GJB3 / connexin 31 | 270 aa | 53, 60, 64 | x6/x3 | 164, 170, 176 | x5/x5 |

GJB3's E2 spacing (`x5/x5`) differs from GJA1's and GJB2's (`x4/x5`), which is
why a fixed regex is the wrong tool here: an earlier `C-x(4)-C-x(5)-C` pattern
missed all 18 `PTHR11984:SF65` beta-3 proteins. The derived canonical E1 start
window is residues 48-59.

## Findings (`docking_cysteines.tsv`)

**1. The docking architecture is family-wide: 468 of 497 sequences (94.2%) carry
both extracellular cysteine triplets.** Thirty-two of the 37 subfamilies are at
100%, and seven of the eight subfamilies that sit below a descendant PAINT node
are among them: `SF33` GAP JUNCTION ALPHA-1 PROTEIN (27/27), `SF46` GAP
JUNCTION BETA-2 PROTEIN (26/26), `SF13` GAP JUNCTION ALPHA-5 PROTEIN (23/23),
`SF19` GAP JUNCTION ALPHA-8 PROTEIN (23/23), `SF5` GAP JUNCTION DELTA-3 PROTEIN
(16/16), `SF42` GAP JUNCTION ALPHA-6 PROTEIN (2/2) and `SF113` GAP JUNCTION
PROTEIN (2/2). The eighth is `SF23` GAP JUNCTION BETA-6 PROTEIN at 12/13, whose
single exception is the chimpanzee `H2R0Q7`. The eight are the subfamilies named
in the `top_subfamilies` lists of the six non-root PAINT nodes in
`PTHR11984-tree-nodes.yaml`; `SF65` GAP JUNCTION BETA-3 PROTEIN is at 100%
(18/18) but carries no assertion at a descendant node.

**2. The tunicate branch retains the docking cysteines, so the root placement is
supported by sequence and not only by its vertebrate seeds.** Of the 17 *Ciona*
proteins in `PTHR11984:SF53` GAP JUNCTION PROTEIN, **15 carry an E1 triplet
inside the canonical window and 10 carry both triplets**. The retained E1
triplets sit at the same positions as the human references, residue for residue
(`H2XQL4` is the member carrying both triplets, at 53, 60 and 64 in E1 and 169,
174 and 180 in E2, and is the exemplar the family review cites):
`F7AX69` and `H2XJX2` at 53, 60, 64 (identical to GJB2 and GJB3), `F6QCF4`,
`F6WH66` and `H2XK19` at 52, 59, 63. Of the seven *Ciona* proteins without both
triplets, five have the canonical E1 and no E2 triplet, one (`H2XKC5`, 190 aa)
has a triplet only at 161, and one (`F6WH30`, 157 aa) has three cysteines in
total and is shorter than a single connexin fold, so it is likely a partial gene
model rather than a diverged protein. The tunicate branch is therefore a
connexin branch that has kept the ancestral E1 loop, not a branch that lost the
fold; placing the three general terms at the Craniata-Tunicata ancestor is
consistent with its sequence.

**3. One subfamily has lost the canonical six across every species sampled:
`PTHR11984:SF1` GAP JUNCTION EPSILON-1 PROTEIN-RELATED, 0 of 19 members carry
even an E1 triplet** (0/19 both, 0/19 canonical E1). The subfamily spans 19
species with closely matched lengths (189-244 aa, median 205 aa) and includes
human `A6NN92`, mouse `Q9CX92`, rat `G3V7K4`, dog `A0A8I3NT53`, cattle
`A0A3Q1MKQ5`, pig `A0A286ZJA1`, horse `F7BZP1`, cat `A0A337SPI7`, chimpanzee
`A0A2I3SPF3`, gorilla `A0A2I2Z2W5`, opossum `F6SMX3`, platypus `F6Y0C0`, anole
`A0A803TUC5`, *Xenopus tropicalis* `A0A803KD34`, *X. laevis* `A0A8J0V5S5`
(`gje1.L`), zebrafish `A0A8M9P965` and `U3JA75`, medaka `A0A3B3HZS4` and gar
`W5LW25`. Human `A6NN92` has only seven cysteines in all (13, 53, 64, 98, 105,
148, 161): two sit at the E1 loop, 11 residues apart, where the other connexins
have three within 12. The TSV records the cysteine count rather than the
positions; these are read off the PANTHER 19.0 sequence for `A6NN92` (205 aa),
the same sequence the script scores. The consistent length and the consistent
extracellular-loop cysteine complement across 19 species make this an ancestral
feature of the subfamily rather than a set of truncated models; total cysteine
counts in `SF1` vary from 6 to 9.

**4. The remaining three sequences without both triplets are scattered single
members of otherwise complete subfamilies.** Twenty-nine sequences lack both
triplets: 19 are the `SF1` subfamily of finding 3 and 7 are the *Ciona* proteins
of finding 2, leaving `H2R0Q7` (chimpanzee `SF23`, 228 aa against 12 complete
sibling beta-6 proteins), `W5NL32` (gar `SF105`, 237 aa) and `A0A3B3H5Y2`
(medaka `SF109`, 223 aa, 6 cysteines in all). `H2R0Q7` and `A0A3B3H5Y2` have a
canonical E1 triplet and no E2 triplet; `W5NL32` carries its only triplet at 156,
161 and 167, outside the canonical E1 window, so its E1 is non-canonical as well.
Each has complete siblings in its own subfamily, so none is evidence of a
clade-level loss.

## What this does and does not show

It shows that the connexin docking architecture is present in both branches
below the root node, including the tunicate branch that seeds no PAINT
assertion. It does not measure channel activity, and the absence of an E2
triplet in a single protein is as easily a gene-model artifact as a real loss.
Finding 3 is the exception: a 0/19 result across 19 species with matched lengths
is a property of the subfamily, and is the one result here that bears on whether
a term asserted at the root should reach every descendant.
