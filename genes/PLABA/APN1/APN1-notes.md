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
- `PTHR21445` / `PTN001086974` is useful for AP endonuclease and base-excision
  repair, but it also propagated a nucleus row to P. berghei APN1. Because the
  direct P. berghei paper reports exclusive mitochondrial localization, the
  candidate PAINT follow-up is to remove the nuclear propagation from the
  mitochondrial Plasmodium APN1 branch.
- `just paint-losses PLABA APN1` reported that `A0A509ASK2` is not a leaf of the
  local PTHR21445 tree, so losses could not be checked. No IRD or IKR was found
  on the APN1 lineage.
