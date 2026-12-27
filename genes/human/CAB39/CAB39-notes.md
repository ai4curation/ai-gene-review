# CAB39 review notes

## 2026-11-28

`just deep-research-falcon human CAB39 --fallback perplexity-lite` failed before
retrieval because the wrapper could not see the `falcon` or `perplexity`
providers. This review therefore uses the deterministic GOA/UniProt/PANTHER
seed plus cached primary literature and Reactome records only.

Manual evidence triage:

- PMID:14517248 and PMID:19892943 directly support the core
  LKB1-STRAD-MO25alpha trimer: MO25alpha binds STRADalpha and, in the
  heterotrimer, stabilizes the LKB1 activation loop and cytoplasmic complex.
- PMID:21423148 extends the same MO25 scaffold to SPAK/OSR1 and
  MST3/MST4/YSK1 protein kinases, which supports the broader
  protein-serine/threonine-kinase activator role but makes the
  hypotonic-response and transmembrane-transport process rows downstream and
  non-core.
- PMID:23434407 gives abstract-level structural support for the MST4-MO25
  interaction and activation mechanism.
- PMID:14676191, PMID:19513107, PMID:26479318, PMID:32707033, PMID:33961781,
  PMID:34591612, PMID:35271311 and PMID:40205054 are consistent with the
  STK11/STRAD/CAB39 complex or its interactors; high-throughput singleton
  interactome rows to non-kinase partners were treated as uninformative bare
  protein-binding rows unless another source showed a functional kinase or
  scaffold relationship.
- The Reactome neutrophil granule rows conflict with CAB39's soluble cytosolic
  LKB1/STE20-kinase scaffold function and are treated as over-propagated
  compartment assertions. The HDA exosome rows could not be tied to a
CAB39-specific passage in the local publication cache and are left
undecided.
