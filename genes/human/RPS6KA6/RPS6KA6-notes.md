# RPS6KA6 notes

Automated Falcon/Perplexity deep research could not run in this workspace because those providers were unavailable; this review therefore used manual literature triage from the cached UniProt, GOA, PAINT, Reactome and PMID records.

## Evidence synthesis

- RPS6KA6 encodes RSK4, the atypical p90 RSK paralog. The cloning paper PMID:10644430 mapped a new RSK-family gene in an X-linked intellectual-disability deletion interval but only predicted a neuronal-development role from interval membership and RSK2 similarity.
- The direct RSK4 characterization paper showed that RSK4 is predominantly cytosolic, has two functional kinase domains and a C-terminal ERK docking site, and is constitutively active in most assayed cells [source: PMID:15632195 "RSK4 is a predominantly cytosolic protein with very low expression and several characteristics of the RSK family kinases, including the presence of two functional kinase domains and a C-terminal docking site for ERK"].
- The p53-pathway annotation rests on PMID:15042092, an abstract-only large-scale shRNA screen. The abstract reports "one known and five new modulators of p53-dependent proliferation arrest" but does not name RPS6KA6, so both the direct IMP and self-seeded PAINT `GO:0030330` rows were left unresolved.
- The mouse-orthology rows for embryonic development, ERK1/2-cascade regulation and mesoderm development could not be verified from cached human RSK4 evidence and were left unresolved.
- As for RSK1-3, PAINT placed `GO:0038202` above the p90 RSK/S6K split with p70 S6K/SCH9-like seeds; that inherited TORC1-signaling row was marked over-annotated.
