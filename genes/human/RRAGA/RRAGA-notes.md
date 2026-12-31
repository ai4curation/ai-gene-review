# RRAGA notes

## Manual literature notes

`just deep-research human RRAGA --provider perplexity` was unavailable in this
checkout, so the review used the cached GOA, UniProt, PAINT, Reactome and
PubMed records directly.

- RagA and RagB form one side of the obligate amino-acid-sensing Rag
  heterodimer; RagC and RagD form the other side. PMID:24095279 summarizes this
  family organization: "obligate heterodimers, which consist of RagA or B bound
  to RagC or D."
- The core cellular mechanism is lysosomal mTORC1 recruitment in response to
  amino acids. PMID:20381137 reports that "amino acids induce the movement of
  mTORC1 to lysosomal membranes, where the Rag proteins reside" and identifies
  Ragulator as the lysosomal recruiter for the Rag GTPases.
- The active nucleotide configuration for the heterodimer is RagA/B bound to GTP
  and RagC/D bound to GDP. PMID:31601708 reports that only this active nucleotide
  state permits association with mTORC1.
- GATOR1 and RNF152 negatively regulate the RagA/B branch. PMID:23723238
  reports that "GATOR1 has GTPase-activating protein (GAP) activity for RagA
  and RagB"; PMID:25936802 reports that RNF152 ubiquitinates RagA and that loss
  of RNF152 hyperactivates mTORC1 during amino acid starvation.

## Curation notes

- Bare `GO:0005515` protein-binding rows were removed by the project policy.
  Mechanistically informative adaptor and heterodimerization rows were kept.
- PAINT places a broad `cellular response to starvation` term on the
  PTHR11259 root. In human RRAGs the direct evidence is the amino acid branch of
  mTORC1 signaling, so the PAINT row was refined to
  `cellular response to amino acid starvation`.
- The early RRAGA/FIP-1 literature supports cytoplasmic and broad nuclear
  observations, but not the nucleoplasm subcompartment directly from cached
  text; the nucleoplasm row remains undecided.
- The GATOR1 complex row is not a RRAGA localization or membership claim.
  GATOR1 is a GAP for RagA/B, recruited by ubiquitinated RagA, so that row is
  removed rather than kept as a complex component.
