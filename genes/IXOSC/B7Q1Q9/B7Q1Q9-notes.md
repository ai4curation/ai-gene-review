# B7Q1Q9 / T2AG review notes

## Research

- `just deep-research IXOSC B7Q1Q9 --provider perplexity` failed because this
  checkout only exposed the `claude_code` deep-research provider.
- `just fetch-gene-pmids IXOSC B7Q1Q9` found no PMIDs in the seeded
  `B7Q1Q9-ai-review.yaml`.
- I found no paper that directly assayed I. scapularis B7Q1Q9 localization,
  TFIIA-complex membership, TBP binding, or RNA polymerase II
  transcription-initiation activity. UniProt has only the 2008 Ixodes Wikel
  genome-submission reference on the B7Q1Q9 entry.
- PMIDs 7724559 and 7958899 were already present in the shared publication
  cache and provide direct human TFIIA-gamma evidence for recombinant TFIIA
  reconstitution, DNA-TBP-TFIIA complex formation, TBP interaction, Pol II
  transcription activity, and conservation with yeast Toa2.

## PANTHER / PAINT

- `just phylo IXOSC B7Q1Q9` was run against the shared PANTHER 19 sqlite
  database. B7Q1Q9 is the I. scapularis leaf PTN000861030 in PTHR10966:SF0,
  "TRANSCRIPTION INITIATION FACTOR IIA SUBUNIT 2".
- `just paint-losses IXOSC B7Q1Q9` reported no IRD or IKR loss on the B7Q1Q9
  lineage.
- The GO:0005672 transcription factor TFIIA complex, GO:0016251 RNA polymerase
  II general transcription initiation factor activity, GO:0017025 TBP-class
  protein binding, and GO:0051123 RNA polymerase II preinitiation complex
  assembly IBAs are all placed at the Eukaryota PTHR10966 root. The B7Q1Q9 leaf
  is eight steps below that root with no duplication on the path.
- The nearest seed for the TFIIA-complex and TBP-binding rows is Drosophila
  TfIIA-S in the arthropod branch; the human GTF2A2 seed is 80% identical over
  102 aligned columns spanning 86% of the Ixodes sequence.

## Annotation decisions

- Accepted all four PAINT rows as core homology transfers for a conserved
  TFIIA-gamma subunit.
- Accepted the InterPro2GO GO:0005672 transcription factor TFIIA complex and
  GO:0006367 transcription initiation at RNA polymerase II promoter rows
  because the TFIIA small-subunit signatures identify the same conserved
  general transcription factor role.
- Accepted the broad UniProt SubCell GO:0005634 nucleus row as the expected
  core localization of a general transcription factor subunit; no more specific
  nuclear subcompartment is supported for the tick protein.
