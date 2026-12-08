# MOB1B review notes

OpenAI family deep research was unavailable for PTHR22599 in this checkout because `OPENAI_API_KEY` was not set. I reviewed MOB1B from the fetched GOA and UniProt records, the PANTHER PAINT slice for PTHR22599, the per-gene phylogenetic context, Reactome Hippo events, and cached primary papers.

MOB1B is the MOB1 paralog on PANTHER subfamily PTHR22599:SF63. The same human MOB1 biochemical studies support MOB1B and MOB1A as LATS/NDR kinase activator proteins. Devroe et al. support human Mob2 activation of NDR1/NDR2 and Bichsel et al. support hMOB1 activation of NDR; Chow et al. independently distinguish hMOB1A/B as the human MOB proteins that interact with LATS1 and LATS2.

The GO_REF:0000052 HPA nucleoplasm, nucleolus, and cytosol rows were not converted into confident ACCEPT rows because no HPA evidence file was present to quote exact compartment-specific image evidence. Reactome supplies independent cytosol support for MOB1-containing Hippo events, so those event rows were kept separately and left row-distinct.
