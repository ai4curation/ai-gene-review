# CAB39L review notes

## 2026-11-28

`just deep-research-falcon human CAB39L --fallback perplexity-lite` failed before
retrieval because the wrapper could not see the `falcon` or `perplexity`
providers. This review therefore uses the deterministic GOA/UniProt/PANTHER
seed plus cached primary literature and Reactome records only.

CAB39L/MO25beta has sparse direct GOA: three high-throughput protein-binding
rows, two Reactome cytosol rows and one PAINT IBA row. PMID:14517248 provides
the key direct evidence, showing that MO25beta, like MO25alpha, forms active
equimolar LKB1-STRAD-MO25 complexes. The high-throughput MX1, SCML2 and SPRED1
interactions do not identify a specific molecular function for CAB39L and are
handled under the bare-protein-binding policy.
