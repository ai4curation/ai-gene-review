# G5K manual deep-research fallback

`just deep-research LEIDO G5K --provider perplexity` failed in this checkout because the installed provider list only offered `claude_code`. This file records the manual literature synthesis used for the review instead of overwriting or fabricating an external `G5K-deep-research-perplexity.md` provider report.

## Primary L. donovani evidence

Sienkiewicz, Ong and Fairlamb 2018 (PMID:29777624) is the defining *L. donovani* G5K paper. It cloned and purified recombinant LdG5K, detected kinase activity on L-glutamate with ATP as phosphate donor, and ruled out aspartate as an alternative substrate. The same paper measured an apparent 105 kDa native mass for the 29 kDa recombinant enzyme, consistent with a tetramer; showed that proline allosterically inhibits the enzyme without forcing the higher-order oligomerization seen for the PUA-domain-containing *E. coli* ProB; and attempted gene replacement. The failed null-mutant recovery suggested essentiality, but the authors explicitly treated that as inconclusive and left open another structural or enzymatic role.

## PANTHER and IBA gap

The UniProt record places A0A0R6Y3I5 in PTHR43654:SF3. The reviewed PTHR43654 family assessment finds glutamate 5-kinase activity and L-proline biosynthesis to be family-wide outside a handful of isopentenyl phosphate kinase exceptions, and its local PAINT slice records IBD rows at PTN000115542 for `GO:0005829`, `GO:0004349`, and `GO:0055129`. GO_REF:0000118 and GO_REF:0000120 already deliver PANTHER/TreeGrafter-derived cytosol, glutamate 5-kinase activity and L-proline biosynthetic process annotations to A0A0R6Y3I5; the only missing output is a GO-Central IBA evidence-code row, so the IBA absence should be treated as a CHECK-level scope query unless this accession is shown to be in GO-Central's IBA reference set.
