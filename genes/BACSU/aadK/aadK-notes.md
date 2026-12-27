# Notes: aadK

Focused AMR batch review. UniProt accession: P17585. Source organism: Bacillus subtilis (strain 168).

- UniProt/CARD provenance: `DR   CARD; ARO:3002627; aadK; ARO:0001004; antibiotic inactivation.`
- ARO-to-GO candidate: GO:0034068 (aminoglycoside nucleotidyltransferase activity) from `projects/ANTIMICROBIAL_RESISTANCE/data/candidate_new_annotations.tsv` and `projects/ANTIMICROBIAL_RESISTANCE/aro2go.sssom.yaml`.
- This is a DRAFT focused review intended to cover the AMR annotation gap; it has not had a gene-specific deep-research pass.

## Deep research (2026-12-27)

`just deep-research-claude-code BACSU aadK` was run for this gene and its report is committed verbatim as
`aadK-deep-research-claude-code.md`. It is cited as a `references` entry with quoted findings and a
`reference_review`, and from `core_functions.supported_by`. It is recorded as **corroboration**, not as
a primary source: its account of the reaction, the narrow substrate and donor specificity, and the small deletion
phenotype all agree with the curated UniProt statements already cited.

It is explicit about reading depth — which references it read as abstracts, which only as search
extracts — and marks its own inferences; nothing asserted in this review rests on an item it flagged as
inference. Two contributions are worth keeping:

- It states the regiochemistry plainly: AadK transfers **AMP from ATP onto the 6-hydroxyl of the
  streptidine ring** of streptomycin.
- It warns against confusing *aadK* with the similarly named **aadA** products, which are ANT(3″)(9)
  enzymes modifying streptomycin **at a different position**. That is exactly the distinction the
  proposed `streptomycin 6-adenylyltransferase activity` term is meant to make expressible — GO already
  has `GO:0009012` for the 3″ reaction and `GO:0050300` for phosphorylation at the same O-6, so 6-O
  adenylylation is the obvious gap in an otherwise position-resolved set.
