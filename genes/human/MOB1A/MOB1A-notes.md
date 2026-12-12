# MOB1A review notes

Provider deep research was unavailable for PTHR22599 in this checkout: OpenAI could not run because `OPENAI_API_KEY` was not set, and the documented Perplexity fallback failed because only the `claude_code` provider is installed. I reviewed MOB1A from the fetched GOA and UniProt records, the PANTHER PAINT slice for PTHR22599, the per-gene phylogenetic context, Reactome Hippo events, and cached primary papers.

MOB1A is the MOB1 paralog on PANTHER subfamily PTHR22599:SF30. Direct human evidence supports its role as a phosphorylation-regulated activator/adaptor for NDR-family kinases: Praskova et al. showed MST1/MST2 phosphorylation of MOBKL1A/MOBKL1B changes binding to NDR-family targets and enables LATS1 activation-loop phosphorylation; Chow et al. found that only human MOB1A and MOB1B among the human MOB paralogs interact with both LATS1 and LATS2 in vitro and in vivo.

The generic GO:0005515 rows were removed under the protein-binding policy. The recurrent Reactome cytosol rows were kept as non-core participant localizations: they place MOB1-containing LATS activation events in the cytosol but do not define additional molecular functions.
