# TSLPI notes

- `just fetch-gene IXOSC TSLPI` did not resolve a UniProt entry by symbol, so
  the review was seeded with the reviewed I. scapularis TSLPI accession
  `F6KSY1`.
- UniProt F6KSY1 has no PANTHER family, so TSLPI has no IBA rows and no
  applicable PAINT candidate request.
- `just deep-research IXOSC TSLPI --provider perplexity --fallback
  perplexity-lite --timeout 600` could not run in this environment because the
  deep-research client exposed only the `claude_code` provider. The review was
  therefore built from the three full-text primary publications linked by the
  Swiss-Prot record.
- The direct molecular mechanism established by Schuijt et al. is binding of
  the secreted tick salivary protein to host MBL, which reduces MBL-ligand
  binding; the same paper also shows L-ficolin ligand binding is impaired.
  Borrelia protection and transmission effects are treated as downstream
  consequences of lectin-pathway complement inhibition, not as separate core
  activities of the tick gene product.
- The closest existing GO molecular-function term is `GO:0001848` complement
  binding. The review uses that term conservatively with `GO:0001869` negative
  regulation of complement activation, lectin pathway for the directly
  inhibited process.
