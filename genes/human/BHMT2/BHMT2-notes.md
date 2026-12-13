# BHMT2 review notes

## 2026-12-09 family review

BHMT2 is the eutherian S-methylmethionine donor paralog in PTHR46120. PMID:18230605
purified recombinant human BHMT2 and showed that it is a zinc metalloenzyme
that remethylates homocysteine with SMM but cannot use glycine betaine.

Manual full-text read of PMID:18230605: "Although BHMT had no AdoMet-HMT activity, BHMT-2 exhibited some activity with this substrate."

The AdoMet result is real in vitro but weak relative to SMM, so the existing
S-adenosylmethionine metabolic process row is marked as over-annotation rather
than removed. The PAINT IRD at `PTN000472811` correctly blocks BHMT's
betaine-dependent GO:0047150 activity from the BHMT2 clade, while the
GO:0061627 IBD is correctly scoped to the BHMT2 branch.
