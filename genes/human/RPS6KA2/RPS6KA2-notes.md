# RPS6KA2 notes

Automated Falcon/Perplexity deep research could not run in this workspace because those providers were unavailable; this review therefore used manual literature triage from the cached UniProt, GOA, PAINT, Reactome and PMID records.

## Evidence synthesis

- RPS6KA2 encodes the p90 RSK3 paralog. The original RSK3 cloning paper showed growth-factor-stimulated kinase activity and serum-stimulated nuclear translocation [source: PMID:7623830 "Growth factors, serum, and phorbol ester stimulated autophosphorylation of recombinant RSK3 and its kinase activity"] [source: PMID:7623830 "endogenous RSK3 undergoes serum-stimulated nuclear translocation"].
- PAINT `GO:0004711` at PTN001219146 is compatible with this placement, but the `GO:0038202` TORC1-signaling IBA is inherited from an Opisthokont node seeded by p70 S6K/SCH9-like kinases rather than by p90 RSK3 evidence.
- PMID:16810323 studies `S6K2` as ribosomal protein S6 kinase beta-2, RPS6KB2, in a PKCepsilon-B-Raf-S6K2 complex. The two IntAct `GO:0005515` rows that attach BRAF and PRKCE from that paper to RPS6KA2 are therefore wrong-gene rows as well as bare-protein-binding rows.
- The ovarian-cancer paper PMID:16878154 supports RPS6KA2 effects on proliferation, apoptosis and G1 arrest after re-expression in ovarian cancer lines, but those are interpreted as context-specific perturbation outputs of a tumor-suppressor candidate rather than the defining molecular function.
- Mouse-derived spindle and meiotic-spindle localization rows could not be verified from a cached human RPS6KA2 source and were left unresolved.
