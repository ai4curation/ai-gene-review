# PLABA SEY1 notes

`SEY1_PLABA` (`A0A509AN59`; `PBANKA_1026600`) is the reviewed
Plasmodium berghei ANKA homolog of the Sey1/RHD3/atlastin family. UniProt
places the 913 aa protein in PANTHER family `PTHR45923`, subfamily
`PTHR45923:SF2`, predicts an N-terminal GB1/RHD3-type G domain at residues
33-288, predicts a GTP-binding site at residues 43-50, and predicts two
C-terminal transmembrane helices that put the N-terminal GTPase/stalk region
and short C-terminal tail on the cytosolic face of the ER membrane.

`just deep-research-falcon PLABA SEY1 --fallback perplexity-lite` failed on
2026-12-10 because neither provider was available to the wrapper in this
environment. This review therefore uses the SEY1 Swiss-Prot record, the seeded
QuickGO rows, the PANTHER family assignment, and the cached full text of
PMID:27484902.

## Primary literature

Sun et al. 2016 identify `PBANKA_1026600` as PbSEY1 by homology to yeast Sey1p
and human atlastins. They note that the GTPase motifs are conserved and that
PbSEY1 has a longer predicted stalk than yeast Sey1p [source: PMID:27484902 "Most residues in these signature motifs are identical between ScSey1p and PbSEY1"]. Their direct functional assay is a heterologous rescue: codon
optimized PbSEY1 rescued the abnormal long, unbranched ER tubules of
ATL2/ATL3-null COS-7 cells [source: PMID:27484902 "a majority of the mutant cells exhibited normal tubular ER network"]. The same paper directly tests PbYOP1
membrane bending and yeast rescue, but it does not directly assay PbSEY1 GTP
hydrolysis, GTP binding, liposome fusion, or Plasmodium parasite ER
morphology.

## PANTHER and PAINT

The PANTHER/InterPro family cache places PbSEY1 in `PTHR45923:SF2`, the
reviewed SEY1 subfamily. The current QuickGO row for ER membrane fusion is a
TreeGrafter row from `PTN001702532`, and the current molecular-function rows
are combined-IEA rows from the same PANTHER node plus UniRule/InterPro
sources.

`just paint-losses PLABA SEY1` reports:

> PTHR45923: A0A509AN59 is not a leaf of this tree; losses not checked.

No IRD or IKR loss blocks the conserved SEY1 functions, but this P. berghei
protein is not yet a terminal leaf in the PAINT tree even though it is already
classified in `PTHR45923:SF2` by PANTHER/InterPro. The candidate PAINT
follow-up is to add `A0A509AN59` as a PLABA SEY1 leaf and propagate the
conserved GTPase activity, GTP binding, ER membrane, and ER membrane fusion
assertions if they remain supported on the SEY1 branch.
