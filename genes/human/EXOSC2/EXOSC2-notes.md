# EXOSC2 notes

## 2026-11-29 manual review

Perplexity-lite deep research could not run in the retained offline runtime (`Provider 'perplexity' not available; Available: claude_code`), so this review used the seeded GOA rows, UniProt, PAINT, Reactome, and cached primary publications directly.

EXOSC2/RRP4 is one of the three KH/S1 cap subunits of the human nine-subunit Exo-9 RNA exosome core. UniProt records it as a non-catalytic Exo-9 component that contacts EXOSC4 and EXOSC7, while the human exosome literature establishes that the core binds and presents RNA but does not execute hydrolysis itself [source: PMID:20531386 "It consists of a nine-subunit catalytically inert core that serves a structural function and participates in substrate recognition."].

The TAS 3'-5' exonuclease and 7S RNA-binding rows trace to budding-yeast Rrp4. That paper is legitimate for the discovery of Rrp4 in 5.8S rRNA precursor processing [source: PMID:8600032 "Immunoprecipitated Rrp4p exhibited a 3'-->5' exoribonuclease activity in vitro"], but later human work assigns catalysis to DIS3, DIS3L and EXOSC10 rather than to the cap; the direct nuclease row should be retained only after correcting `enables` to `contributes_to`, and the 7S RNA-binding row is over-specific for the human scaffold.

PAINT PTHR21321 has no IRD/IKR on the EXOSC2 lineage. RNA-binding and Exo-9 membership propagate coherently to EXOSC2 and EXOSC3; four eukaryote-specific process IBDs at PTN000481223 sit too deep on the archaeal/eukaryotic RRP4 cap root and should move to PTN000481224, while GO:0071038 is a yeast TRAMP-dependent term that remains unsupported for the human cap ring and should be pruned to an as-yet-uncached fungal node.
