# Vps50 (CG4996, Vps54L, syndetin ortholog) notes

- Identified as a Rab4/Rab14 interactor that co-purifies with Vps51-53; distantly related to Vps54; named Vps54L/GARPII [source: PMID:25453831 "These results suggest that the GARP complex exists in a second version in which Vps54 is replaced by CG4996"] [source: PMID:25453831 "GFP-tagged CG4996 colocalized with Rab4 in S2 cells and interacted with GARP subunits by coprecipitation"].
- Mammalian ortholog syndetin defines EARP [source: PMID:25799061 "EARP contains an uncharacterized protein, syndetin, in place of the Vps54 subunit of GARP"]; EARP binds syntaxin 6 and functions in Tf recycling [source: PMID:25799061 "Depletion of syndetin or syntaxin 6 delays recycling of internalized transferrin to the cell surface."].
- Syndetin is NOT needed for retrograde endosome-to-TGN transport [source: PMID:25799061 "These experiments thus demonstrated that, unlike GARP, the Syndetin-containing complex is not involved in retrograde transport from endosomes to the TGN."].

Decisions: GARP complex rows (IDA/NAS from PMID:25453831, which called it GARPII) MODIFY -> EARP complex; retrograde endosome-to-Golgi MARK_AS_OVER_ANNOTATED; endocytic recycling ACCEPT.

Deep research: falcon completed (genes/DROME/Vps50/Vps50-deep-research-falcon.md) after the review was first committed; checked for consistency.
- Deep research (falcon) adds fly in vivo data: CRISPR Vps50 nulls are viable and male fertile but reduce adult c4da dendrite regrowth after pruning, milder than Vps54 loss and without TGN sterol accumulation [source: file:DROME/Vps50/Vps50-deep-research-falcon.md "Vps50-mutant neurons did **not** show the corresponding filipin-detected sterol accumulation, and mutant males remained fertile, unlike Vps54-mutant males"] (O'Brien et al. 2022, doi:10.1083/jcb.202112108; not in GOA). Worm EARP sorts dense-core vesicle cargo.

## ND literature-search citations (2026-11-06)

- existing_annotations[3], GO:0003674 molecular_function (ND, ACCEPT): may be stale. PMID:25453831 (Gillingham et al. 2014) recovered CG4996/Vps50 by Rab-GTP affinity chromatography from Drosophila S2 cell lysate as a Rab4 (and Rab14) interactor, and GFP-CG4996 co-precipitated Vps52 and Vps53 in S2 cells. That is fly literature identifying a binding activity (small GTPase/Rab binding) for this gene product, so the ND may no longer hold. Action left unchanged pending curator review.

- 2026-12-13 resolution: ACCEPT kept (not stale). PMID:25453831 recovers CG4996 only as part of the Vps51-53
  complex in a proteome-wide Rab-GTP affinity screen, plus co-IP with Vps52/Vps53 (complex membership); the
  GTP-specific validation used Vps52 (CG7371). FlyBase curated this paper for Vps50 in January 2016 and made
  the MF ND in March 2016, giving GO:0031267 small GTPase binding IPI from the paper only to Vps52 (QuickGO
  check, 2026-12-13). No Vps50-specific activity is identified; nd_case INFERABLE.
