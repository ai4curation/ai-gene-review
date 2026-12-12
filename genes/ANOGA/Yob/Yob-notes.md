# Yob curation notes

- VectorBase/ANOGA review for the eukaryotic-pathogen vector lane. Yob is a mosquito
  sex-determination gene, not a pathogen-clade gene.
- `just fetch-gene ANOGA Yob` created three UniProt GOA rows, all backed by
  PMID:27365445.
- Deep research was attempted with `just deep-research-falcon ANOGA Yob --fallback
  perplexity-lite`, but `deep-research-client` reported that neither `falcon` nor
  `perplexity` was available in this runtime. The only advertised provider was
  `claude_code`, which was not used because this VectorBase lane is running with no
  sub-workers.
- `just fetch-gene-pmids ANOGA Yob` found no PMIDs beyond the GOA-backed
  PMID:27365445.
- `just mod-description-deep-research ANOGA Yob` correctly skipped ANOGA because no MOD
  description provider is configured for this organism.
- Manual PubMed/PMC spot checks found later Yob and Anopheles sex-determination papers,
  including stable ectopic Yob-expression work and SOA dosage-compensation work, but the
  three existing GO rows are already directly supported by the 2016 Science discovery
  paper's abstract.
- UniProt P0DP77 has no PANTHER family cross-reference; there is no candidate PAINT
  propagation request to record for this gene.
