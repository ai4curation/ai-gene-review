# PLAF7 Sir2B notes

## Evidence used

- `just fetch-gene PLAF7 Sir2B` produced the GOA, UniProt, PMID:19402747 cache,
  and initialized review file. PMID:19402747 was not present on `origin/main`
  before fetching, so the fetched publication is a new owned cache file for this
  review.
- `just paint-losses PLAF7 Sir2B` reported no IRD or IKR losses on the Q8IKW2
  lineage.
- `just deep-research-falcon PLAF7 Sir2B --fallback perplexity-lite` failed in
  this sparse checkout because Falcon could not find
  `templates/gene_research_go_focused.md`, and the fallback reported that the
  `perplexity` provider was unavailable. I continued manually from the fetched
  full-text paper and the Swiss-Prot record.

## Annotation decisions

- The GeneDB `GO:0006355` IDA row is supported but broad. Tonkin et al.
  disrupted `PfSir2B`, found var genes that were silent in 3D7 but derepressed
  in the mutant, and showed breakdown of mutually exclusive var expression. I
  therefore modify it to `GO:0045892` negative regulation of DNA-templated
  transcription rather than keeping the directionless parent.
- The `GO:0034979` IEA row is an inferred Rhea/EC assertion. No paper directly
  assayed recombinant PfSir2B deacetylation, but Q8IKW2 has the SIRTUIN
  ProSite profile, a curated EC 2.3.1.286 reaction, and conservation of
  catalytic and zinc-binding residues, so the exact sirtuin deacetylase
  activity is the best supported core molecular function.
- The InterPro2GO `GO:0070403` NAD+ binding row is kept as non-core. NAD+ is
  the deacetylase cosubstrate and UniProt maps several NAD(+)-binding residues
  by similarity, but cofactor binding is less informative than the reaction.

## PANTHER/PAINT

Sir2B has a PANTHER family assignment to `PTHR36911` and subfamily
`PTHR36911:SF3`, but the fetched GOA has no IBA row. That matches the
PlasmoDB-wide export issue documented by the eukaryotic-pathogen survey. If
P. falciparum resumes PAINT export, this branch is a candidate for review
because the Swiss-Prot record already curates a ProSite-supported sirtuin
deacetylase reaction on Q8IKW2.
