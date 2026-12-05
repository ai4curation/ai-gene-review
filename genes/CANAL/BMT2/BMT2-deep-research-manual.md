# RHD1/BMT2 manual deep research notes

- `just deep-research CANAL BMT2 --provider perplexity` failed before contacting
  the provider because the wrapper looked for a missing
  `templates/gene_research_go_focused.md` template. These notes summarize the
  two BMT2/RHD1 primary papers already seeded from GOA.
- The reviewed target is UniProt `Q59MA6`, entry `BMT2_CANAL`, current CGD
  symbol `RHD1`, synonyms `BMT2`, `IFQ3`, and `WRY7`. The first
  `just fetch-gene CANAL BMT2` call resolved the different Candida protein
  `Q59ZI0`, a 25S rRNA adenine methyltransferase also named `BMT2`; the
  review was reseeded from the correct accession with `--alias BMT2`.
- Mille et al. 2008 is abstract-only in `publications/PMID_18234669.md`.
  Its full text identifies CaBMT1-4, constructs the C. albicans deletion
  strains, analyzes phosphopeptidomannan by antibody, FACE and NMR, and
  concludes that CaBmt2 adds the first beta-mannose on the PPM acid-labile
  fraction.
- Courjol et al. 2016 is cached with full text as `PMID_26427558`. It shows
  that Bmt2 can redundantly replace the phospholipomannan-initiation enzyme
  Bmt5: bmt5 cells retain PLM beta-mannosylation in permissive 28 C / pH 6
  growth, whereas the bmt2 bmt5 double mutant loses detectable PLM
  beta-mannosylation under the same conditions.
- No direct Bmt2 subcellular-localization paper was found in the seeded papers.
  The Q59MA6 sequence has a single N-terminal transmembrane helix and topology
  consistent with a type-II membrane glycosyltransferase, but not enough
  evidence to choose a Golgi, ER or plasma-membrane GO term.
