# P14700 notes

## 2026-12-11 review

- `just fetch-gene LEIMA P14700` created one GOA row: an IEA
  `GO:0016020` membrane annotation from `UniProtKB-SubCell:SL-0162`.
- `just deep-research-falcon LEIMA P14700 --fallback perplexity-lite` failed
  because the configured Falcon and Perplexity providers were unavailable in
  this checkout; `P14700-deep-research-manual.md` records the fallback manual
  synthesis instead.
- Wallis and McMaster 1987 identified clone 39 as one of two *L. major*
  genomic expression-library clones isolated with antibodies raised against
  *L. major* membranes; the abstract states that clone 39 encoded a
  10-amino-acid repeat and hybridized to a single 7.5-kb RNA [PMID:3502718].
- Wallis, Russell and McMaster 1994 extended the clone-39 result to Lm39 and
  reported that synthetic Lm39-repeat antibodies localized proteins to the
  endoplasmic reticulum and cytoplasmic membranous structures by
  immunoelectron microscopy [PMID:8119372].
- UniProt P14700 is only a 53-residue fragment and has no InterPro/PANTHER
  family. There is therefore no candidate PAINT request: no PANTHER node exists
  for Lm39 propagation in *L. major* or the zero-IBA TriTrypDB taxa.
- The generic UniProt `Membrane` row is over-annotated. The 1987
  membrane-antiserum expression-library screen discovered clone 39 but did not
  localize it, and the 1994 anti-repeat-peptide immunoEM abstract places
  Lm39-repeat proteins at the ER and other membrane-bounded cytoplasmic
  structures without resolving membrane topology.
