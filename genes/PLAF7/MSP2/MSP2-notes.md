# MSP2 notes

MSP2/MSA-2 (P50498, PF3D7_0206800) is a 272 aa P. falciparum 3D7 merozoite
surface protein. It has a signal peptide, a mature chain predicted as residues
21-246, and a C-terminal propeptide removed on GPI anchoring. UniProt has no
PANTHER cross-reference for P50498, so there is no PTN node from which PAINT
could propagate plasma-membrane or external-side localization.

Deep research was attempted with the Falcon recipe and a Perplexity-lite
fallback, but neither external provider was available in this environment. The
review is therefore manual, based on cached GOA/UniProt records, cached PubMed
records, and the open PMC manuscript of Zhang et al. 2008.

## Literature

- Smythe et al. 1988 cloned Ag513, the 45 kDa merozoite surface antigen that
  became MSP2, from an integral-membrane antigen preparation and noted
  glucosamine and myristic-acid labeling consistent with a GPI anchor
  [PMID:3293051, "Clone Ag513 corresponds to a Mr 45,000 merozoite surface
  antigen"].
- Gerold et al. 1996 confirmed the GPI anchors of MSP1 and MSP2 biochemically
  by metabolic labeling plus enzymatic and chemical treatments [PMID:8992312,
  "the identity of these GPI-anchors is confirmed by labelling with tritiated
  precursors"].
- Wickham et al. 2003 showed that the MSP2 promoter could drive heterologous
  FC27-family MSP2 in 3D7 parasites and that endogenous 3D7-family and
  transgenic FC27-family proteins were both on the merozoite surface
  [PMID:12850259, "co-express both 3D7 and FC27 allelic forms of MSP-2 at the
  merozoite surface"].
- Boyle et al. 2014 found that GPI-anchored MSP2 and MSP4 enter newly invaded
  erythrocytes without detectable processing; MSP2 is then degraded within
  10 min, whereas MSP4 persists for hours [PMID:24218484, "GPI-anchored
  proteins MSP2 and MSP4 are carried into the erythrocyte without detectable
  processing"].
- Boyle et al. also found that anti-MSP2 antibodies were carried into invaded
  erythrocytes for about 20 h and did not inhibit parasite development, arguing
  against treating MSP2 itself as an experimentally established adhesin
  [PMID:24218484, "anti-MSP2 antibodies did not inhibit invasion"].
- Zhang et al. 2008 showed that recombinant MSP2 is mostly intrinsically
  disordered and that it associates with lipid micelles primarily through the
  conserved N-terminal region, not through the C-terminal GPI-anchored region.

## Curation decisions

- The plasma-membrane rows are true and were accepted. GO has no merozoite
  plasma-membrane child that would be more appropriate for this parasite-stage
  location.
- The generic `GO:0016020 membrane` rows were refined to
  `GO:0005886 plasma membrane`, because both the old direct evidence and the
  InterPro MSA2-family signature point to a GPI-anchored merozoite surface
  protein.
- The review adds `GO:0009897 external side of plasma membrane` for the mature
  GPI-anchored surface pool.
- `InterPro:IPR001136` maps the MSA2 family to `GO:0007155 cell adhesion`, but
  the cited MSP2 literature leaves the protein's precise role unresolved and
  does not identify a receptor or direct adhesion activity. The row is marked
  over-annotated, and the review records a candidate InterPro2GO mapping defect.

## PANTHER and PAINT follow-up

MSP2 is one of the Plasmodium-specific, no-PANTHER families seen in the
VEuPathDB survey. A useful upstream request would be to add a PANTHER family for
the MSA2/MSP2 proteins or otherwise classify `InterPro:IPR001136` / Pfam
`PF00985`; after classification, the plausible PAINT seed is external-side
merozoite plasma-membrane localization for the GPI-anchored mature proteins. The
current literature does not justify seeding cell adhesion from this family.
