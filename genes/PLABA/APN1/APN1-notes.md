# PLABA APN1 notes

## 2026-12-11

- `just fetch-gene PLABA APN1` seeded the P. berghei ANKA APN1 review for
  Swiss-Prot `A0A509ASK2`, PlasmoDB locus `PBANKA_1347400`, and PANTHER family
  `PTHR21445`.
- `PMID:33711786` is newly cached as abstract-only and has no PMC record. The
  abstract verifies that the paper directly localized Apn1 exclusively to
  P. berghei mitochondria and that deleting `APN1` did not detectably block
  blood growth, mosquito transmission, salivary gland sporozoite infectivity or
  liver-to-blood infection.
- P. berghei APN1 has not been directly assayed biochemically. UniProt infers
  AP-site endonuclease, 3'-phosphatase and Zn/Mn-cofactor functions from the
  characterized P. falciparum APN1 ortholog `Q8IE02`, so the PANTHER
  AP-endonuclease and base-excision repair rows are plausible but still
  inferred.
- `PMID:31386260` is newly cached as abstract-only and verifies that
  P. falciparum APN1 is a mitochondrial Zn/Mn-dependent AP endonuclease with
  3'-phosphatase activity. The abstract supports transfer of those two
  molecular functions to P. berghei APN1 but not transfer of the 3'-5'
  exonuclease or nucleotide-incision repair activities seen in other EndoIV
  homologs.
- `PTHR21445` / `PTN001086974` is useful for AP endonuclease and base-excision
  repair and plausibly supports 3'-phosphatase transfer, but it also propagated
  a nucleus row to P. berghei APN1 and chose the top-level
  `GO:0008081 phosphoric diester hydrolase activity` for the phosphatase. The
  candidate PAINT follow-ups are to narrow the nuclear propagation away from
  mitochondrial Plasmodium APN1 and to replace `GO:0008081` with the
  3'-phosphate-specific `GO:0046403 polynucleotide 3'-phosphatase activity`.
- `just paint-losses PLABA APN1` reported that `A0A509ASK2` is not a leaf of the
  local PTHR21445 tree, so losses could not be checked. No IRD or IKR was found
  on the APN1 lineage.
