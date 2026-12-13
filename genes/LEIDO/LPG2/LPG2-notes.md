# LPG2 notes

- Fetched `LEIDO/LPG2` from UniProt/QuickGO, seeding two GOA rows:
  `GO:0016020 membrane` from UniProtKB-SubCell and
  `GO:0036522 symbiont-mediated suppression of host protein localization to
  phagocytic vesicle` from PMID:25063865.
- The configured Falcon research path with `perplexity-lite` fallback was
  unavailable, so the review uses `LPG2-deep-research-manual.md` as a manual
  synthesis of cached primary literature.
- Additional LPG2 literature cached for this review:
  - PMID:7569927, the original functional-complementation cloning of
    *L. donovani* `LPG2`.
  - PMID:9013638, the *L. donovani* sealed-microsome GDP-Man uptake and Golgi
    immunoelectron-microscopy paper.
  - PMID:10684651, LPG2 substrate specificity, GDP-sugar/GMP antiport and
    hexameric LPG2-complex evidence.
  - PMID:15542612, purified LPG2-HIS reconstituted into GDP-Man-transporting
    liposomes.
  - PMID:28465349, the *L. major* genetic-metabolic-complementation paper
    establishing a GDP-Fuc requirement.
  - PMID:36394313, the expanded *L. major* `lpg2` and `fut1` proteomic survey.
  - PMID:19328787, LdBob `lpg2` virulence and phagolysosomal-fusion phenotypes.
  - PMID:25063865, the paper cited on the existing Syt XI host-process IMP row.
- Direct functional rows added: `GO:0005458 GDP-mannose transmembrane
  transporter activity` and `GO:1990570 GDP-mannose transmembrane transport`
  from the purified-protein liposome assay, `GO:0005457 GDP-fucose
  transmembrane transporter activity` as a non-core secondary biochemical
  activity with a genus-level GDP-Fuc requirement but still-unknown native
  acceptor, `GO:0015297 antiporter activity` from GMP exchange, and
  `GO:0000139 Golgi membrane` from the active tagged LPG2 Golgi localization
  plus transmembrane topology. GDP-Ara uptake has similar assay support but no
  exact GO term, so the review proposes a new
  GDP-arabinose-specific transporter term.
- A 2026-12-11 live QuickGO search for `GDP-mannose import into Golgi lumen` and
  `GDP-mannose` returned `GO:1990570 GDP-mannose transmembrane transport` but
  no import-into-Golgi-lumen child analogous to
  `GO:0036085 GDP-fucose import into Golgi lumen`.
- The seeded host-process IMP was marked `MARK_AS_OVER_ANNOTATED`. Its cached
  abstract supports LPG-dependent Syt XI exclusion from Leishmania vacuoles,
  while LPG2 is the upstream Golgi GDP-Man transporter required to synthesize
  phosphoglycan-bearing LPG.
