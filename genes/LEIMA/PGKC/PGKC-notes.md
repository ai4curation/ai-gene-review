# PGKC curation notes

## Workflow

- `just fetch-gene LEIMA PGKC` created the P50312 review stub with four UniProt
  GOA rows: two phosphoglycerate kinase activity rows, one glycolysis row and
  one glycosome row.
- `just fetch-gene-pmids LEIMA PGKC` found no PMIDs already present on the
  GOA-seeded rows.
- `just fetch-pmid 9497041` cached the McKoy et al. abstract for the L. major
  PGK gene B/gene C characterization paper.
- `just deep-research-perplexity-lite LEIMA PGKC` failed locally because
  `agentapi` was missing and the only configured provider was `claude_code`;
  no provider-authored deep-research file was created.
- `just phylo LEIMA PGKC` could not run because
  `.cache/panther_release/PANTHER19.0.sqlite` is absent from this checkout.
- `just paint-losses LEIMA PGKC` reported that `P50312` is not a leaf of the
  local PTHR11406 tree and found no IRD or IKR loss on the lineage.

## Evidence synthesis

- PMID:9497041 is abstract-only in the cache, but the abstract directly reports
  that the L. major PGK gene C product is the glycosomal gPGK isoenzyme and
  that gPGK activity was detected.
- UniProt P50312 records the same EC 2.7.2.3/RHEA phosphoglycerate kinase
  reaction, glycolysis pathway membership and glycosome localization.
- The review did not add separate `GO:0005524` ATP binding or `GO:0000287`
  magnesium ion binding rows. ATP/ADP use is already part of the accepted
  phosphoglycerate kinase core function, and Mg(2+) is captured as a UniProt
  cofactor for that reaction rather than as an additional missing MF row.
- The curated PTHR11406 family review records family-wide support for
  phosphoglycerate kinase activity and glycolytic process; the PAINT snapshot
  places both terms at the PTHR11406 root. Because `P50312` did not resolve as a
  PANTHER 19 tree leaf, the review records a candidate PAINT/GO-Central
  question rather than asserting a verified inheritance path.
