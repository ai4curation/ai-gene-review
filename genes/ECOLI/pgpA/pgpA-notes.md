# pgpA (P18200, Escherichia coli K-12) curation notes

Reviewed as an exemplar for the module
`bacterial_phosphatidylglycerol_cardiolipin_biosynthesis`.

- Deep research: no provider API key was available in this session, so no
  `-deep-research-<provider>.md` file was generated. The review rests on the UniProt
  record (curated statements with ECO:0000269 evidence) and the cached publications
  cited in `pgpA-ai-review.yaml`. Most cached papers are abstract-only; experimental
  GOA rows whose full text was not visible were accepted only where the cached
  abstract and the curated UniProt statement agree with the claim.
- Broad parent terms (membrane, phospholipid biosynthesis, generic transferase or
  catalytic activity) are refined with MODIFY to the specific terms the gene already
  carries with direct evidence.
- GO:0032026 response to magnesium ion (IDA, PMID:21148555) appears to encode the
  Mg2+ cofactor requirement [source: file:ECOLI/pgpA/pgpA-uniprot.txt "Name=Mg(2+)"] (UniProt P18200 COFACTOR), not a cellular
  response; marked as over-annotated with a PROBABLE source defect.
- GO:0042577 lipid phosphatase activity is not an is_a ancestor of GO:0008962 in the
  current ontology, though the definitions nest; refined by MODIFY.
