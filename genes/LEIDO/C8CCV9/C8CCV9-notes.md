# C8CCV9 Curation Notes

- Seeded the *Leishmania donovani* C8CCV9 review with `just fetch-gene LEIDO
  C8CCV9`; the GOA snapshot contained eight rows and one PMID,
  PMID:21907739.
- `just fetch-gene-pmids LEIDO C8CCV9` cached PMID:21907739 as an
  abstract-only record.
- `just deep-research-falcon LEIDO C8CCV9 --fallback perplexity-lite` failed
  because neither the Falcon nor Perplexity provider was available, so
  `C8CCV9-deep-research-manual.md` records the local manual evidence scan.
- The direct Biyani and Madhubala abstract is enough to separate the two
  possible ALO reactions: recombinant LdALO used D-arabinono-gamma-lactone, but
  L-gulono-gamma-lactone activity was not detected. That supports
  `GO:0003885` and contradicts the ARBA/EC-derived `GO:0050105`.
- Checked the closest kinetoplastid ALO/GAL enzymology after AI review noted
  that L-galactono-gamma-lactone had not been considered: PMID:16087875 reports
  that T. brucei TbALO uses both L-galactono-gamma-lactone and
  D-arabinono-gamma-lactone, and PMID:17627608 reports the same substrate pair
  for T. cruzi TcGAL. The abstract-only LdALO paper does not say whether
  Biyani and Madhubala assayed L-galactono-gamma-lactone, so the native
  L. donovani substrate remains open.
- Considered `GO:0070485` dehydro-D-arabinono-1,4-lactone biosynthetic process
  and did not add it because that term reflects the fungal D-erythroascorbate
  pathway, while the LdALO product in L. donovani is unresolved.
- UniProt places C8CCV9 in `PTHR43762:SF1`. The cached PTHR43762 review already
  records PAINT support for D-arabinono-1,4-lactone oxidase activity on the
  SF1/ALO branch, but *L. donovani* has no GO-Central IBA export because taxon
  5661 is absent from the PAINT reference-taxon set.
