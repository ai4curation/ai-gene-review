# ARO3 (YDR035W, P14843) notes

Pathway context: DAHP synthase, step 1 of shikimate pathway (EC 2.5.1.54); Phe-inhibited isozyme.

- Two isozymes ARO3/ARO4, redundant [source: PMID:1348717 "Mutations in both genes are necessary to cause aromatic amino acid (aa) auxotrophy, since one isoenzyme alone is sufficient to produce enough DAHP for normal growth of the cells."].
- ARO3 = Phe-dependent isozyme; cloned with ~50x overproduction [source: PMID:2880280 "Gene ARO3, coding for the phenylalanine-dependent isozyme of DAHP synthase was cloned"] [source: PMID:2880280 "DAHP synthase levels of about 50-fold the wild-type level were observed"].
- Feedback specificity determined by Ser (Aro3) vs Gly226 (Aro4) [source: PMID:12540830 "An exchange of glycine to serine and vice versa leads to a complete change in the regulation pattern."].
- Mitochondrion HDA (proteomics, PMID:14576278, PMID:16823961) marked over-annotated (abundant cytosolic enzyme, no MTS). Nucleus HDA (Huh GFP) kept non-core.
- Module note: class I (AroG/F/H-like, PTHR21225) DAHPS; plants and many bacteria use class II (AroGII/DAHP_synth_2) enzymes - family varies by taxon.


## 2026-12-13 IBA propagation audit (Batch L)
- Generated `ARO3-phylo.yaml` (PANTHER 19.0, `PTHR21225`, LUCA root `PTN000476971`) and promoted review from `DRAFT` to `COMPLETE`.
- Added `reference_review` for `ARO3-deep-research-sgd.md` (`VERIFIED`).
- `GO:0003849` (9 resolved seeds including self-seed `SGD:S000002442` and nearest one-to-one ortholog *C. albicans* `CAL0000176586` at 70.5% identity) and `GO:0009073` (3 resolved seeds) retained `ACCEPT` (`NO_FAILURE_CORE`).
- Reclassified all three `GO:0005737` (`cytoplasm`: `HDA` [PMID:14562095], `IBA` seeded by *E. coli* `P00887`/`P0AB91` at tree distance 2.764, and `IEA` `SL-0086`) rows from `ACCEPT` to `TOO_GENERAL` (`TERM_SCOPING_PROBLEM` / `GRANULARITY_MISMATCH`), as `GO:0005829` (`cytosol`) is already accepted.
