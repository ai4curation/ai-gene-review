# Def3 curation notes

- VectorBase/ANOGA review for the eukaryotic-pathogen vector lane. Def3 is a mosquito
  defensin-family gene, not pathogen content.
- `just fetch-gene ANOGA Def3` created four UniProt GOA rows: two extracellular-region
  rows, one InterPro2GO defense-response row, and one PMID:18353100 row to the narrower
  bacterial-defense process.
- Deep research was not regenerated after the Yob `deep-research-client` attempt showed
  that the configured client exposes only `claude_code`; this lane must not spawn
  sub-workers.
- `just fetch-gene-pmids ANOGA Def3` found no PMIDs beyond PMID:18353100, which is fully
  cached from PMC.
- `just mod-description-deep-research ANOGA Def3` correctly skipped ANOGA because no MOD
  description provider is configured for this organism.
- The key curation distinction is term strength. PMID:18353100 supports AgDef3 identity,
  a predicted signal peptide, and larvally enriched expression, but reports lack of
  detectable acute-phase up-regulation after adult or larval bacterial challenge and does
  not assay Def3 loss-of-function or mature-peptide antibacterial activity. The generic
  InterPro2GO `defense response` row is therefore acceptable, while the more specific
  `defense response to bacterium` row is over-annotated until direct AgDef3 microbial
  activity is shown.
- UniProt Q5TWR9 has no PANTHER family cross-reference; there is no candidate PAINT
  propagation request to record for this gene.
