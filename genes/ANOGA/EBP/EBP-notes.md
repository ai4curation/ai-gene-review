# EBP curation notes

- VectorBase/ANOGA review for the eukaryotic-pathogen vector lane. EBP is an Anopheles
  midgut receptor that is exploited by Plasmodium ookinetes, not a parasite gene.
- `just fetch-gene ANOGA EBP` created two plasma-membrane GOA rows, one experimental
  PMID:24474798 row and one UniProt-SubCell IEA row.
- Deep research was not regenerated after the Yob `deep-research-client` attempt showed
  that the configured client exposes only `claude_code`; this lane must not spawn
  sub-workers.
- `just fetch-gene-pmids ANOGA EBP` found no PMIDs beyond PMID:24474798. The publication
  cache is abstract-only because PMC blocked XML and HTML retrieval, but the abstract
  supports the EBP Plasmodium-receptor role.
- `just mod-description-deep-research ANOGA EBP` correctly skipped ANOGA because no MOD
  description provider is configured for this organism.
- The native mosquito function and ligand of EBP remain unknown. Bare `GO:0005515`
  protein binding would add little; a future precise term for Plasmodium ookinete
  enolase receptor activity would fit the infection biology better.
- UniProt Q7QDY3 has no PANTHER family cross-reference; there is no candidate PAINT
  propagation request to record for this gene.
