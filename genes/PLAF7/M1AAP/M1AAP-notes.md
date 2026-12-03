# M1AAP curation notes

- `just fetch-gene PLAF7 M1AAP` created the O96935 GOA/UniProt seed, fetched the
  missing publication caches for PMID:9879894, PMID:12166515, PMID:20591164,
  PMID:21659511 and PMID:33536500, and confirmed that no IBA rows are exported
  for this PLAF7 gene.
- `just paint-losses PLAF7 M1AAP` reported no IRD or IKR losses on the M1AAP
  lineage. M1AAP belongs to PANTHER family PTHR46322, but that fetched family
  metadata is a transient lookup and is intentionally not committed in this
  content PR.
- Two attempts to run `just deep-research-perplexity PLAF7 M1AAP` did not write
  a provider research file. The first attempt exposed that the sparse checkout
  needed `templates/`; after adding that path, the second reported that the
  `perplexity` provider was unavailable and only `claude_code` was configured.
- PMID:9879894, PMID:12166515, PMID:17895246 and PMID:21659511 are abstract-only
  in the local publication cache. Supporting quotes from those records are
  therefore limited to their abstracts.
- The key localization tension is real and spans several primary reports.
  PMID:20591164 routes the p120 precursor through the ER/Golgi and
  parasitophorous vacuole with only marginal p68 delivery to the food vacuole;
  PMID:21659511 reports food-vacuole and nuclear pools; and PMID:33536500
  combines fractionation, endogenous immunofluorescence and live-cell
  fluorogenic substrates to favor a cytosolic location for most functional
  M1AAP.
