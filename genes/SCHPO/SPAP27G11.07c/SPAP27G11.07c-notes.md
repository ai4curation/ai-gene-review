# SPAP27G11.07c (Bud32) review notes

Fission yeast Bud32, 238 residues, UniProt Q9P7N1. Reviewed on 2027-01-02 for
`issues/go-annotation/6747`, which disputes the `GO:0004674` protein serine/threonine kinase
activity IBA from PTN000258657. No provider deep-research report was generated; the papers
were found by PubMed searches for Bud32, TP53RK/PRPK and KEOPS and read directly.

## Kinase or ATPase

Evidence that Bud32 is a protein kinase comes from the isolated protein.

- Yeast Bud32 phosphorylates itself and casein, but needs manganese
  [source: PMID:9305753 "Mn2+ or, less effectively, Co2+ are required for piD261 catalytic activity, which is conversely undetectable in the presence of Mg2+"].
- The Sulfolobus protein does the same
  [source: PMID:21527241 "Recombinantly-expressed SsoPK5 exhibited protein kinase activity"].
- Human TP53RK phosphorylates p53
  [source: PMID:11546806 "PRPK was shown to bind to p53 and to phosphorylate p53 at Ser-15"].
  A later review doubts this [source: PMID:34614169 "which was most likely an in vitro artifact"].
- Yeast Grx4 is the best candidate for a real substrate
  [source: PMID:19021767 "showing that it is actually a physiological substrate of the kinase"].
  In *Cryptococcus*, a 2025 study explains the effect of Bud32 on Grx4 through iron-sulfur
  cluster assembly [source: PMID:40787456 "Bud32 potentially influences the activities of Grx4, Cir1, and HapX through the modulation of Fe-S cluster assembly machinery"].

Inside the complex the picture changes.

- Archaeal KEOPS [source: PMID:23945934 "As a part of the KEOPS complex, Bud32 does not exhibit a significant protein kinase activity."]
- Budding yeast KEOPS [source: PMID:36416748 "catalytically dead Bud32, but not catalytically dead Kae1, largely eliminated the ATPase/GTPase activity of KEOPS"]
- Structure [source: PMID:39639027 "Bud32 is an ATPase that transfers phosphate to water rather than to a protein substrate side chain"]

Phenotypes of active-site mutants do not separate the two activities. The catalytic aspartate
is needed for both (PMID:25735745).

## Fission yeast evidence

The only study of this gene found is a suppressor screen. It isolated bud32-G147R as a
suppressor of mis17-S353P. The authors suggest that Mis17 might be a target of the complex but did not
test it [source: PMID:30967422 "Mis17 might be a phosphorylation target of the EKC/KEOPS complex"].
No process term is proposed from it: suppression by loss of KEOPS does not show that Bud32
acts at centromeres.

## Terms not proposed

`GO:0061711` tRNA N(6)-L-threonylcarbamoyladenine synthase activity with `contributes_to` is
used in our fly Tcs5 review. No Bud32 protein in the family carries it in QuickGO, and ATP
hydrolysis activity states this subunit's own activity, so it was not added here.
