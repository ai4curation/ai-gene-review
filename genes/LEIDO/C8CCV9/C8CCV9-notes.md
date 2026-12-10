# C8CCV9 Curation Notes

- Seeded the *Leishmania donovani* C8CCV9 review with `just fetch-gene LEIDO
  C8CCV9`; the GOA snapshot contained eight rows and one PMID,
  PMID:21907739.
- `just fetch-gene-pmids LEIDO C8CCV9` confirmed that PMID:21907739 was already
  cached and did not re-fetch it. The cached record is abstract-only.
- `just deep-research-falcon LEIDO C8CCV9 --fallback perplexity-lite` failed
  because neither the Falcon nor Perplexity provider was available, so
  `C8CCV9-deep-research-manual.md` records the local manual evidence scan.
- The direct Biyani and Madhubala abstract is enough to separate the two
  possible ALO reactions: recombinant LdALO used D-arabinono-gamma-lactone, but
  L-gulono-gamma-lactone activity was not detected. That supports
  `GO:0003885` and contradicts the ARBA/EC-derived `GO:0050105`.
- UniProt places C8CCV9 in `PTHR43762:SF1`. The cached PTHR43762 review already
  records PAINT support for D-arabinono-1,4-lactone oxidase activity on the
  SF1/ALO branch, but *L. donovani* has no GO-Central IBA export because taxon
  5661 is absent from the PAINT reference-taxon set.
