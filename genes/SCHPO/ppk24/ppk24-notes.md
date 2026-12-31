# ppk24 (SPBC21.07c, mug29) — review notes

Fission yeast serine/threonine protein kinase, 461 aa, UniProt O94647. Reviewed for
`issues/go-annotation/6751`, which reports that `GO:0000086` G2/M transition of mitotic
cell cycle is wrongly propagated to this gene by IBA from PAINT node PTN008613667.

## What is actually known

Very little. The gene is one of the ~106 fission yeast protein kinases, is non-essential,
and has no published assay of its kinase activity, no identified substrate and no
identified partner. UniProt's only function statement is one sentence from a meiotic
deletion screen [source: file:SCHPO/ppk24/ppk24-uniprot.txt "FUNCTION: Has a role late in meiosis. {ECO:0000269|PubMed:16303567}."].
The screen that generated the `mug29` synonym deleted 175 meiotically upregulated genes;
its published report names seven genes, and ppk24 is not among the seven
[source: PMID:16303567 "we have deleted 175 meiotically upregulated genes and found seven genes not previously reported to be critical for meiotic events"].
A later knockout screen of 88 non-essential kinases scored ppk24 among five mutants with
"various meiotic defects", data not shown, and says the role is unknown
[source: PMID:23370392 "The role of Ppk24 in meiosis is not known and will be interesting to analyze in the future."].
Transcript is iron- and meiosis-regulated
[source: PMID:27466270 "novel putative genes of unknown function were identified, including hry1 + , ppk24 + , and mug30 +"].

The protein is mitochondrial. There is one direct observation, from the genome-wide
ORFeome GFP screen [source: PMID:16823372 "we determined the localization of 4,431 proteins"],
and UniProt records a predicted mitochondrial transit peptide and a `Flags: Precursor`
line. The kinase domain is intact: PROSITE places the domain at 120–416 with the
catalytic proton acceptor at 256 and the glycine-rich ATP loop at 126–134, and the
sequence carries the canonical `AHRDLKPEN` catalytic loop and `TDFGTSE` activation-segment
start. So this is a kinase with a fold, in an organelle, with no known target.

## Which PANTHER family, and why it matters here

The sources disagree. UniProt's own cross-reference and InterPro's member list both place
O94647 in **PTHR24346** (MAP/MICROTUBULE AFFINITY-REGULATING KINASE), subfamily SF76, which
is what the UniProt record shows
[source: file:SCHPO/ppk24/ppk24-uniprot.txt "PANTHER; PTHR24346:SF76; NON-SPECIFIC SERINE_THREONINE PROTEIN KINASE; 1."].
The PANTHER 19.0 release tree, however, carries this protein's leaf only in **PTHR24343**
(SERINE/THREONINE KINASE), as PTN000678892 in subfamily SF541, and the disputed node
PTN008613667 resolves to PTHR24343 as well. PAINT writes the identical IBD row into the
slices of five related families (PTHR24343, PTHR24345, PTHR24346, PTHR24348, PTHR44167),
so the same row is visible under whichever family a curator looks at.

The analysis below uses PTHR24343, because that is the tree the IBD actually propagates
through and the only one holding both the node and this protein's leaf. The family
assignment is recorded, not resolved: the repository's rule is not to re-point a family id
to the other source without establishing which placement is right, and nothing here
establishes that. It does not affect the verdict, since the node and the leaf sit in one
tree either way.

## The reported IBA, and why it is wrong

`GO:0000086` reaches ppk24 from PTN008613667 with three seeds: budding yeast HSL1
(SGD:S000001584) and human BRSK1 and BRSK2 (Q8TDC3, Q8IWQ3). The node is a speciation node
at Unikonts with 97 leaves in 42 species.

The decisive fact is where the seeds sit. All three are inside **one** branch below the
node, PTN008613668 (Opisthokonts, 53 leaves), two steps down. ppk24 is in the **sister**
branch, PTN009091695 (Opisthokonts, 41 leaves), nine steps below the node across three
duplications, and the tree therefore calls the seeds paralogs rather than orthologs
[source: file:SCHPO/ppk24/ppk24-phylo.yaml "They all sit in one branch below the node: their common ancestor is PTN008613668, a speciation node at Opisthokonts, covering 53 leaves, 2 steps below the PAINT node; ppk24 is outside that clade."].
The two branches are the products of one ancient duplication, PTN009091694, which predates
Opisthokonts. The IBD was placed one node above that duplication, so it propagates into
both daughter clades when the evidence only covers one.

The reporter's framing differs slightly from the tree's, and the difference strengthens
their case rather than weakening it. They write that the inferring genes "are pombe cdr1/2
orthologs". That is true of the *seeds*: cdr1 (P07334) is in the seed clade with HSL1,
GIN4 and KCC4, and it keeps a real, experimentally supported positive-regulation
annotation (`GO:0010971`, IMP and two IGI). cdr2 is not in this tree region at all — it
sits under PTN002804299 in a different part of the family. What ppk24 is, by the tree, is
not a cdr at all: it is a member of the SKS1/PTK/HAL5 group on the other side of the
duplication. An independent kinome comparison reached the same split by hand, pairing
cdr1 and cdr2 with KCC4/GIN4/HSL1 under CAMKL while placing ppk24 with HAL5/KKQ8 in a
separate, unpaired group
[source: PMID:17784954 "| (HAL5, KKQ8) | (SPCC70.05c (ppk37, Lethal), SPBC21.07c (ppk24)) | CAD25086.1 | |"],
[source: PMID:17784954 "| CAMKL | KCC4, GIN4, HSL1 | SPAC644.06c (cdr1), SPAC57A10.02 (cdr2) | | Viable (Sc, Sp) |"].

The sister clade's own characterised members do something else entirely. The *S.
cerevisiae* members are the polyamine-transport kinases PTK1/POT1 and PTK2/STK2
[source: PMID:7488221 "we cloned a gene (POT1) which restored the spermine uptake of this mutant and the sensitivity of the growth to spermine"],
[source: PMID:9154797 "simultaneous disruption of STK1 and STK2 virtually abolished high-affinity spermidine transport"],
plus SKS1, VHS1 and KSP1; the fission yeast members are ppk24, ppk37/SPCC70.05c, ksp1 and
ran1/pat1. Across all 41 leaves of that clade, QuickGO holds no experimental annotation to
`GO:0000086` or to any descendant of it. Only 3 of the 41 carry any experimental
cell-cycle annotation at all, five between them: PTK2 and VHS1 at G1/S, both by IGI from
one multicopy-suppressor screen, so from suppression rather than participation, and ran1
at G1/S by IMP and EXP plus the negative regulation of the mitotic-to-meiotic switch.
G1/S is the wrong transition, and the switch is not a mitotic transition at all
(`issues/go-annotation/6751/analysis/sister_clade_cell_cycle.tsv`). The seed clade, by
contrast, holds 14 experimental cell-cycle annotations on 9 of its 53 members, including
the three seeds' own.

And the reporter's phenotype claim checks out in the primary data. The genome-wide
deletion screen that defined the 513 fission yeast cell-cycle genes by cell length
[source: PMID:23697806 "These three categories totalled 513 genes required for cell cycle progression, and we conclude that 10 per cent of fission yeast genes are required directly or indirectly for progression through interphase or cytokinesis (513/4843)."]
scored `ppk24Δ` as a normal cell, while `cdr1Δ` and `cdr2Δ` are in the elongated class
(`issues/go-annotation/6751/analysis/deletion_phenotypes.tsv`: ppk24 `FYPO:0002177` viable
vegetative cell with normal cell morphology; cdr1 and cdr2 `FYPO:0001492` viable elongated
vegetative cell, and `FYPO:0003481` elongated upon mitotic entry). A G2/M delay in fission
yeast shows up as cell elongation at division, because the cell keeps growing while
division is held; that is the whole basis of the screen. ppk24 does not have it.

The two sides therefore agree: the seeds' clade inherited a G2/M function, ppk24's clade
did not, and the IBD is one duplication too deep.

## What the fix should be

A move, not a pruning. The seeds' own common ancestor PTN008613668 is exactly the clade
that holds every piece of experimental evidence, so moving the IBD there removes the
claim from all 41 leaves of the sister clade and from the three Amoebozoa leaves of the
node's other branch, and keeps it on all 53 leaves that descend from the seeds' ancestor,
cdr1 included. Of the 92 gene products that currently receive this IBA, 50 are in the
seed clade and keep it, and 42 lose it
(`issues/go-annotation/6751/analysis/node_branches.tsv`). A leaf-level IKR on ppk24 alone
would fix the reported row and leave the other 41 wrong ones in place.

## Not proposed

ppk24's meiotic role is real enough to be in UniProt but is not annotatable here. The 2005
screen does not name it among its seven genes, and the 2013 screen's observation is
"data not shown" with the role explicitly unknown. PomBase curators have had both papers
for a decade and have annotated only `GO:0023052` signaling by NAS, which is a deliberate
restraint, not a gap. Recorded as a knowledge gap instead.
