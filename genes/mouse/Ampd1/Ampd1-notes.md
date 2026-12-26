# Ampd1 (mouse) review notes

- **`GO:0032263` GMP salvage marked as over-annotation, with a query filed.** AMP deaminase makes IMP
  and ammonia; the record assigns it step 1/1 of IMP biosynthesis via salvage, and GMP salvage is the
  HPRT reaction. The ISO row is keyed to PMID:29079593, which attributes the red-cell deamination step
  to **AMPD3**, not this muscle isoform. Filed to UniProt as `WRONG_TERM` `CHECK` (PROBABLE), with
  `GO:0032264` IMP salvage — already on the gene — as the candidate correction.

- **`GO:0032036` myosin heavy chain binding kept as non-core, with newly cached support.** PMID:2605218
  (non-catalytic C-terminal domain governing myosin binding; the enzyme decorates the A band) and
  PMID:1514575 (binding in contracting rat muscle; ~90% of the enzyme free at rest) were cached for
  this review, since the rat donor annotation's own publication is not available. Binding activates the
  enzyme but is a contraction-associated state, not where the activity resides.

- `GO:0009168` purine ribonucleoside monophosphate biosynthetic process is TOO_GENERAL rather than
  over-annotated here (unlike on Ada, whose product is a nucleoside): IMP *is* a purine ribonucleoside
  monophosphate, so the term is true but entailed by the accepted IMP biosynthesis rows.

- `GO:0033198` response to ATP left undecided: a rat transfer with no readable donor evidence; ATP acts
  on this enzyme as an allosteric effector and at the myosin-binding site, neither of which is what the
  term names.
