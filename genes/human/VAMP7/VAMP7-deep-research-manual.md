# VAMP7 manual literature notes

`just deep-research human VAMP7 --provider perplexity` was attempted for the first
review round, but the local deep-research wrapper reported that the `perplexity`
provider was unavailable. The manual pass therefore kept the review grounded in
cached primary papers and the fetched UniProt/GOA/PAINT files rather than writing
a provider-style research artifact by hand.

The first-round review identified three additional VAMP7 papers that are relevant
to neuronal or microtubule-dependent VAMP7 vesicle pools:

- PMID:21835344, Hua et al. 2011, "v-SNARE composition distinguishes synaptic
  vesicle pools."
- PMID:24210904, Bal et al. 2013, "Reelin mobilizes a VAMP7-dependent synaptic
  vesicle pool and selectively augments spontaneous neurotransmission."
- PMID:22705394, Burgo et al. 2012, "A molecular network for the transport of
  the TI-VAMP/VAMP7 vesicles from cell center to periphery."

`just fetch-pmid` hit NCBI HTTP 429 rate limits for all three PMIDs on
2026-12-11, so this follow-up did not cache those PMIDs or use them as
row-level support.
