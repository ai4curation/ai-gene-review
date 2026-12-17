# PLABA ENO notes

## Scope

`ENO` (`A0A509AQ68`, `PBANKA_1214300`) is P. berghei enolase. It is a member of
PANTHER `PTHR11902:SF1`, but `just paint-losses PLABA ENO` reports that
`A0A509AQ68` is not a PAINT tree leaf, so the sound PAINT IBD root node
`PTN000224401` for `GO:0004634` phosphopyruvate hydratase activity,
`GO:0006096` glycolytic process and `GO:0000015` phosphopyruvate hydratase
complex has no IBA row to export to this protein. This is distinct from the
GOA `PANTHER:PTN000935132` supporting entity, which comes from the combined
GO_REF:0000120 automated HMM/EC/InterPro/UniPathway pipeline rather than from
the cached PAINT IBD table.

Deep research could not be generated in this checkout: the Falcon provider was
not registered locally and the `perplexity-lite` fallback also resolved to an
unavailable `perplexity` provider. The review therefore uses the cached PMID
abstracts, the curated Swiss-Prot record and the existing PTHR11902 family
review.

## Cached publications

- `PMID:21949403` is abstract-only in the cache. Its abstract directly states
  that enolase lines the ookinete surface, that anti-enolase antibody inhibits
  P. berghei and P. falciparum oocyst development, and that the DKSLVK motif on
  surface enolase captures mammalian plasminogen from the blood meal.
- `PMID:24474798` is abstract-only in the cache. Its abstract identifies
  Anopheles EBP as a receptor for SM1 and ookinete surface enolase and shows
  that the EBP route is required for SM1-sensitive P. berghei clones but not
  every parasite clone.

No methods or results text from these papers was quoted because neither
full text is cached.

## Annotation decisions

| Term | Decision | Rationale |
| --- | --- | --- |
| `GO:0000015` phosphopyruvate hydratase complex | `ACCEPT` | PTHR11902 scopes the enolase dimeric complex to the whole family. |
| `GO:0000287` magnesium ion binding | `ACCEPT` | Mg2+ is the conserved enolase cofactor curated by UniProt by similarity. |
| `GO:0004634` phosphopyruvate hydratase activity | `ACCEPT` | The InterPro, EC, ISS and PANTHER sources all support the conserved enolase reaction. |
| `GO:0006096` glycolytic process | `ACCEPT` | Enolase catalyzes the penultimate glycolytic reaction and PTHR11902 scopes this process family-wide. |
| `GO:0009986` cell surface | `ACCEPT` | Both cached abstracts support ookinete surface exposure. |
| `GO:0046789` host cell surface receptor binding | `NEW` | EBP is a mosquito midgut receptor that binds ookinete surface enolase. |
| `GO:0044650` adhesion of symbiont to host cell | `NEW` | ENO is the ookinete surface ligand that directly engages Anopheles EBP during the EBP-dependent midgut-adhesion route. |
| `GO:0005829` cytosol | `NEW` | P. berghei ENO sits in the cytosolic SF1 enolase subfamily. |
| `GO:0005634` nucleus | `KEEP_AS_NON_CORE` | UniProt curates direct nuclear localization, but this is peripheral to glycolysis and ookinete invasion. |
| `GO:0005773` vacuole | `MODIFY -> GO:0020020` | The row's own by-similarity evidence resolves the location to the P. falciparum food vacuole. |
| `GO:0005856` cytoskeleton | `MODIFY -> GO:0015629` | The row's own by-similarity evidence resolves the location to the P. falciparum actin cytoskeleton. |
| `GO:0005886` plasma membrane | `MODIFY -> GO:0009898` | The row's own by-similarity evidence names a cytoplasmic-side peripheral plasma-membrane pool. |
| `GO:0005737` cytoplasm | `TOO_GENERAL` | Cytosol and vacuole are more informative descendants for a eukaryotic review. |

## PAINT follow-up

PTHR11902 already has a sound root node for the conserved enolase terms, and
`A0A509AQ68` is already assigned to `PTHR11902:SF1` in the InterPro member
table. The candidate GO/PANTHER follow-up is to include the P. berghei ENO leaf
in the PAINT reference set so those existing root assertions can propagate.

## Follow-up

- Revisit the P. berghei ENO nucleus, surface-display and EBP-binding decisions
  if Falcon or Perplexity can retrieve full text for the two currently
  abstract-only ENO papers.
