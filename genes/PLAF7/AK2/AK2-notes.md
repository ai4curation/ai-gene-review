# AK2 manual review notes

Deep research via `falcon --fallback perplexity-lite` was attempted, but neither
provider was available in this runtime and no provider report was written. The MOD
description helper was also run and skipped `PLAF7`, which has no configured MOD
provider. The review therefore uses the local UniProt record, the three cached
GOA-cited publications, and the existing `PTHR23359` PANTHER family review.

## Evidence synthesis

`PMID:18973776` and `PMID:22819813` are abstract-only in the cache. The first
abstract supports recombinant PfAK2 ATP:AMP kinase activity and
NMT-dependent myristoylation; the second supports the direct localization row by
stating that PfAK2 localizes to the parasitophorous vacuole membrane and depends
on N-myristoylation for that localization.

`PMID:25909331` is full text. The paper confirmed that full-length PfAK2-GFP is
membrane-bound and exposed to the parasitophorous vacuole rather than remaining
in the parasite cytosol. Its N-terminal mutagenesis showed that Gly2
N-myristoylation, Cys4, and the basic block from residues 21-30 contribute to
movement beyond the parasite plasma membrane. The first 37 amino acids of PfAK2
were sufficient to move GFP beyond the parasite plasma membrane, whereas adding
the Cys4 and lysine-rich PfAK2 motifs to the PfARF1 N-terminus sent the chimera
to the parasite plasma membrane but did not drive translocation across it, so
the exact sequence logic for this noncanonical route remains unresolved.

## Annotation decisions

| Term | Decision | Notes |
| --- | --- | --- |
| `GO:0004017 AMP kinase activity` | `ACCEPT` | Exact ATP + AMP = 2 ADP reaction, measured for recombinant PfAK2 and curated in UniProt as EC 2.7.4.3 / Rhea:12973. |
| `GO:0005524 ATP binding` | `KEEP_AS_NON_CORE` | True substrate binding implied by the exact reaction, but not the distinguishing core molecular function. |
| `GO:0019205 nucleobase-containing compound kinase activity` | `TOO_GENERAL` | True ancestor of AMP kinase activity; the IPR000850 InterPro2GO mapping is intentionally broad because the family includes UMP/CMP kinases. |
| `GO:0020005 symbiont-containing vacuole membrane` | `ACCEPT` | Both abstracts and the full-text topology experiments support PfAK2 on the vacuolar face of the PVM. |

## PANTHER and PAINT follow-up

`Q8IB06` belongs to `PTHR23359` in `PTHR23359-entries.csv`, and that family has
an experimentally grounded `GO:0004017` IBD at the root node `PTN000599576`.
PfAK2 has no current IBA row, consistent with the PLAF7 export gap. `just
paint-losses PLAF7 AK2` reported that Q8IB06 is not a leaf of the current cached
PANTHER tree, so the immediate PAINT request is to place PfAK2 itself under the
ATP:AMP adenylate-kinase branch before expecting any PANTHER node assertions to
propagate to it.
