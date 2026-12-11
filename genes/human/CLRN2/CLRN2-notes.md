# CLRN2 curation notes

## Evidence triage

- `just fetch-gene human CLRN2` initially hit a UniProt rate limit; refetching with `--uniprot-id A0PK11` seeded a non-empty 20-row GOA file.
- A deep-research request with Falcon and a Perplexity fallback failed because neither provider was available in this runtime. I reviewed the cached UniProt record, GOA rows, the full-text CLRN2 paper (PMID:33496845), the HuRI full-text cache (PMID:32296183), CLRN1's existing review, and the cached PANTHER/PAINT files instead of inventing a provider-named deep-research file.
- PMID:33496845 is the central CLRN2 source. It identifies a homozygous human `c.494C>A` allele that affects p.Thr165 and splicing and segregates with nonsyndromic hearing loss, then shows that zebrafish and mouse clarin-2 loss disrupt sound-evoked responses and hair-bundle morphology.
- The same article says endogenous clarin-2 detection in the inner ear was unsuccessful under several fixation and antigen-retrieval conditions. The review therefore keeps the human stereocilium membrane row because UniProt curated it by similarity to mouse Clrn2, but it does not claim direct endogenous human CLRN2 imaging.
- CLRN2's twelve HuRI IntAct rows were reviewed one-for-one with their `WITH/FROM` partners. They are direct binary Y2H observations, but none currently explains the auditory hair-bundle phenotype, so the review removes the bare `GO:0005515` rows as uninformative while preserving each partner in the rationale.
- UniProt's FUNCTION line transfers mechanoelectrical-transduction involvement from mouse B2RVW2, but PMID:33496845 states that "whether the loss of short row stereocilia is a downstream consequence of defective MET activity or due to yet unknown structural changes in the stereocilia remains to be established"; this review therefore keeps the stereocilium organization/maintenance rows and records a molecular-function gap rather than proposing a direct MET term.
