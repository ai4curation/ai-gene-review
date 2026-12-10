# RRAGD notes

## Manual literature notes

`just deep-research human RRAGD --provider perplexity` was unavailable in this
checkout, so the review used the cached GOA, UniProt, PAINT, Reactome and
PubMed records directly.

- RRAGD is a RagC/D-branch paralog that pairs with RagA or RagB. PMID:11073942
  reports that "Rag A was associated with both Rag C and Rag D."
- RagC/D GDP loading is required for the Rag heterodimer to engage mTORC1.
  PMID:24095279 reports that "RagC/D must be GDP bound for the interaction to
  occur" and that FLCN/FNIP1/FNIP2 have GAP activity for RagC/D.
- RagA/C structural data support the broader RagA/B plus RagC/D active-state
  model. PMID:31601708 reports that only the RagA/B-GTP plus RagC/D-GDP state
  permits mTORC1 association.
- RagC/D-containing heterodimers are also part of the Rag platform that recruits
  MiT/TFE transcription factors to mTORC1; PMID:36608670 reports that amino
  acids promote TFE3 and MITF recruitment to the lysosomal surface through the
  Rag GTPases.

## Curation notes

- RRAGD has the same PAINT root-node support as the other human RRAGs; these
  rows were kept except for the broad starvation parent, which was refined to
  amino acid starvation.
- Direct Reactome rows for RRAGA ubiquitination by RNF152 do not establish a
  direct RRAGD cytosol location, so the repeated Reactome cytosol rows were
  marked as over-annotations.
- The HPA/ARBA nucleoplasm rows could not be verified from a cached
  nucleoplasm-specific source, so both are left undecided rather than supported
  by broad nucleus text or UniProt's GO cross-reference.
