# RRAGB notes

## Manual literature notes

`just deep-research human RRAGB --provider perplexity` was unavailable in this
checkout, so the review used the cached GOA, UniProt, PAINT, Reactome and
PubMed records directly.

- RagA and RagB are the GTP-loaded branch of the Rag heterodimer. PMID:24095279
  describes Rag heterodimers as "RagA or B bound to RagC or D" and explains that
  loading RagA/B with GTP initiates amino acid signaling to mTORC1.
- Ragulator anchors Rag heterodimers to lysosomes and amino acids move mTORC1 to
  this Rag platform. PMID:20381137 reports that "amino acids induce the movement
  of mTORC1 to lysosomal membranes, where the Rag proteins reside."
- Human RagA/C structural work generalized the active state as RagA/B-GTP plus
  RagC/D-GDP. PMID:31601708 reports that only this nucleotide state permits
  mTORC1 association.
- GATOR1 is the negative GAP for RagA/B. PMID:23723238 reports that "GATOR1 has
  GTPase-activating protein (GAP) activity for RagA and RagB."

## Curation notes

- RRAGB has fewer unique direct rows than RRAGA, but the GOA file is dominated
  by the same Reactome cytosol projections and bare protein-binding rows. The
  Reactome cytosol rows were treated as over-annotation because the cached
  event texts do not make direct RRAGB cytosol localization claims.
- PAINT root-node rows for GTPase activity, GTP binding, lysosome, Rag complex
  and TORC1 regulation were retained. The broad PAINT
  `cellular response to starvation` row was refined to amino acid starvation.
- Generic GTPase-binding rows were kept as non-core interaction context because
  the core molecular role is heterodimeric Rag GTPase plus mTORC1 recruitment at
  Ragulator-positive lysosomes.
