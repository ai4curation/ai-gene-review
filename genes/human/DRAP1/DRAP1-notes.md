# DRAP1 review notes

## Scope

DRAP1 is human NC2-alpha, the histone-fold partner of DR1/NC2-beta in the
negative cofactor 2 complex. The direct mechanism is well constrained by the
1996 NC2 purification papers and the 2001 TBP-DNA-NC2 structure: NC2 binds the
TBP-promoter DNA complex and blocks TFIIA/TFIIB recruitment to Pol II
preinitiation complexes.

This makes `GO:0017055` the informative biological-process term. The older
`GO:0000122` rows are true and retained because they name negative Pol II
regulation explicitly, and the PANTHER
`GO:0006366` IBA on the NC2 branch is too directionless for a complex whose
role is repression of preinitiation-complex assembly rather than executing Pol
II transcription.

## Protein-binding rows

Most DRAP1 GOA rows are IntAct `GO:0005515` rows from proteome-scale binary or
affinity-capture screens. The row set includes the real DR1/NC2-beta partner,
but the review keeps the informative NC2 terms and removes the bare
`GO:0005515` rows under the repository protein-binding policy. The two
identical-protein-binding rows are treated differently: they record screen hits
from Rolland et al. and BFG-Y2H, while focused NC2 literature describes the
selected state as a DRAP1-DR1 heterodimer.

## PANTHER

The DRAP1/NC2-alpha branch is one of three ancient PTHR10252 histone-fold
branches. PANTHER places NC2-specific rows on `PTN000028883` and
`PTN000028884`; the human DRAP1 gene review keeps the NC2 complex and Pol II
general-transcription-factor rows but marks the `GO:0001046` sequence-specific
DNA-binding IBA as over-annotated because the human structure shows
sequence-independent NC2-DNA contacts, while TBP supplies TATA specificity. The
family review records that `GO:0016251` and `GO:0006366` should be watched
because the former has only the human DRAP1 seed and the latter is broader than
the curated NC2 mechanism.
