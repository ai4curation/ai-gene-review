# WIN8 notes

Re-review, December 2026 (second look; the earlier review had no history record).

## What the second look changed

- Two `supported_by` quotes in the previous version were paraphrases of the UniProt
  catalytic-activity line rather than verbatim text, and `just validate-quotes` rejected
  them. Replaced with the real line.
- GOA has gained two IBA rows since the previous review (`GO:0004568` from PTN001097717
  and `GO:0050832` from PTN000502826). Both are reviewed; the `NEW` defence-response
  annotation the previous version proposed from the UniProt FUNCTION line is dropped,
  because GOA now carries that claim itself.
- `GO:0005975` carbohydrate metabolic process: the previous version proposed MODIFY to
  chitin catabolic process, which is already a row of its own. GO does not place chitin
  catabolism under `GO:0005975` at all (chitin is a carbohydrate *derivative*), so the
  specific row does not entail this one and TOO_GENERAL misfires; it is kept as
  KEEP_AS_NON_CORE. (A draft of this re-review called it MARK_AS_OVER_ANNOTATED; that
  cannot stand alongside keeping `GO:0000272`, which GO does place under `GO:0005975`.)
- `GO:0004568`: the previous version's MODIFY to endochitinase activity is also dropped,
  on both the InterPro and the new IBA row. InterPro2GO maps both GH19 signatures to
  `GO:0004568` rather than to the child, and the PAINT node's term stops there as well, so
  the endo claim would rest on the EC line — its own accepted row — rather than on this
  row's evidence.

## Evidence state

Nothing about the WIN8 protein has been measured. UniProt's `PE 2` is transcript level,
the FUNCTION and CATALYTIC ACTIVITY lines carry no experimental evidence tags, and the
only functional test of any poplar WIN protein is WIN6 expressed in tomato, which
retarded Colorado potato beetle development [source: PMID:16614898 "only 47% CPB neonates feeding on leaves containing >0.3% w/w WIN6 developed to 2nd instar while 93% of controls reached 2nd instar"]. The gene itself is defined by its wound induction
[source: PMID:2813366 "These clones, designated win6 (wound-inducible) and win8, are members of multigene families encoding proteins with a high degree of similarity to chitinases from bean, tobacco, and barley."].

## Residues and architecture

Checked reproducibly against maize chitinase A in
`genes/POPTR/WIN6.2B/WIN6.2B-bioinformatics/` (the analysis covers all four genes of the
batch). WIN8 retains the proton donor (Glu128), the second conserved Glu (Glu150) and
the remaining GH19 positions, and has an intact hevein-type chitin-binding core at
35-54. It carries Arg181 where chitinase A has the substrate-binding Ser103; the active
barley 26 kDa endochitinase differs at the same position, so this is divergence, not
inactivation.

Davis et al. note the architectural oddity that separates WIN8 from the WIN6 proteins
[source: PMID:1912489 "The predicted Win8 protein, by contrast, completely lacks a hinge region."]. Since the Gly-rich hinge is what fungal polyglycine hydrolases cleave in the
maize class IV chitinases, WIN8 may be resistant to that counter-defence; untested.

## Localisation: unresolved, deliberately

Two signals point different ways and no poplar WIN protein has been localised:

- Davis et al. predict a net charge of -15 to -17 [source: PMID:1912489 "Both Win6 and Win8 are expected to be highly acidic (with a calculated net charge of -15 to -17)"]. In tobacco
  the acidic isoforms are the secreted ones.
- WIN8 nevertheless ends `...GLLKMVGTM`, a C-terminal extension past the last cysteine of
  the catalytic domain, in the position of the seven-residue extension that is necessary
  and sufficient to sort tobacco chitinase A to the vacuole [source: PMID:1946457 "the C-terminal extension of tobacco chitinase A is necessary and sufficient for the vacuolar localization of chitinases"]. Tobacco's secreted acidic endochitinase Q has no such
  extension. Maize CHIB and ChitA, which UniProt records as secreted, end at the final
  cysteine.

This review therefore asserts no cellular component for WIN8 and records the conflict as
a knowledge gap, rather than reading either signal as a localisation.
