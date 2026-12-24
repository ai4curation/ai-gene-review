# fabF curation notes

- UniProt accession Q88LL4 assigns FabF as KAS II in the type-II elongation
  cycle
  [file:PSEPK/fabF/fabF-uniprot.txt,
  "Involved in the type II fatty acid elongation cycle."].
- The exact 3-oxoacyl-ACP synthase activity, fatty-acid biosynthesis, and
  cytosolic location are accepted.
- Generic acyltransferase parent terms are replaced by the specific KAS
  molecular function.
- UniProt's detailed substrate-range description is rule-based; the division
  of labor with the second KAS-II paralog PP_3303 remains a target-specific
  question.

## Re-review, December 2026

Q88LL4 is 411/414 = 99.3% identical to Pput_3798 (*fabF1*) of *P. putida* F1
(Biopython PairwiseAligner, BLOSUM62, global), the protein [PMID:34181948] assigns
*E. coli* FabF activity: "These data indicate that P. putida F1 FabB and FabF2 both
have the activity of E. coli FabB, whereas FabF1 has the activity of E. coli FabF."
Deleting it collapses cis-vaccenate: "the ΔfabF1 strain showed a large decrease in
cis-vaccenic acid (C18:1), with a concomitant increase in palmitoleic acid (C16:1)"
[PMID:34181948].

So the *E. coli*-style division of labour does hold in KT2440, with FabB (Q88FC3,
99.5% identical to F1 Pput_1693) as KAS I. The second KAS-II-family protein PP_3303
is not a second FabF: it is the FabB-like, normally cryptic FabF2 counterpart, so the
two are not redundant and the open question about their division of labour is
answered in part.

Added `GO:1903966` monounsaturated fatty acid biosynthetic process as a NEW row
(ISS on PMID:34181948). Comparator check: both *E. coli* condensing enzymes carry
that exact term by IMP (FabF P0AAI5 from PMID:6988423, FabB P0A953 from
PMID:4901354), so it is the term GO uses for this role rather than GO:0006636, which
the KT2440 *fabB* review used. The same QuickGO query shape returns those rows and
20261 annotations to the term overall, so it can return a positive.

The catalytic triad is intact: C164/H304/H341, aligning to C164/H304/H341 of
*E. coli* FabF, with Cys164 annotated as an active site by UniProt.
