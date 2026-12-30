# EXOSC3 notes

## 2026-11-29 manual review

Perplexity-lite deep research could not run in the retained offline runtime (`Provider 'perplexity' not available; Available: claude_code`), so this review used the seeded GOA rows, UniProt, PAINT, Reactome, and cached primary publications directly.

EXOSC3/RRP40 is one of the three KH/S1 cap subunits of the human nine-subunit Exo-9 RNA exosome core. UniProt records it as a non-catalytic Exo-9 component that contacts EXOSC5 and EXOSC9, while early human cloning work detected RRP40 in a large nuclear, nucleolar and cytoplasmic exosome complex [source: PMID:11110791 "We conclude that hRrp40p, hRrp41p, and hRrp46p represent novel components of the human exosome complex."].

The NAS 3'-5' exonuclease row follows immunoprecipitated human exosome activity before the field separated the inert Exo-9 scaffold from its catalytic DIS3/DIS3L/EXOSC10 subunits. The complex-level RNA exosome has 3'-5' exonuclease activity, but direct `enables` on EXOSC3 overshoots a non-catalytic cap subunit.

The AID and class-switch rows were kept as non-core. Basu et al. show that the RNA exosome associates with AID in activated B cells and that recombinant RNA exosome core can promote AID-dependent DNA deamination in vitro [source: PMID:21255825 "both the cellular RNA exosome complex and a recombinant RNA exosome core complex impart robust AID- and transcription-dependent DNA deamination of both strands of transcribed SHM substrates in vitro"], but immunoglobulin diversification is a specialized nuclear use of the core rather than its constitutive role.

PAINT PTHR21321 has no IRD/IKR on the EXOSC3 lineage. The CUT/PROMPT IBD is seeded by EXOSC3 itself and is accepted; the exact yeast TRAMP-dependent tRNA surveillance term is over-propagated to the human cap ring and needs narrowing to an as-yet-uncached fungal node.
