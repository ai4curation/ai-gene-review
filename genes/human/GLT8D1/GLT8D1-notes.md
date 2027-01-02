# GLT8D1 notes

Human HGNC:24870 / UniProt Q68CQ7 was checked before review. The canonical product is 371 residues; Q68CQ7-2 is 259 residues. Its declared replacement at216–259 and deletion260–371 reproduce the independently fetched short sequence. No natural short-product function is inferred from engineered truncations.

All six incoming contexts are reviewed individually: four ACCEPT, one MODIFY and one UNDECIDED; zero NEW. The membrane HDA remains unresolved because the source table is inaccessible.

[PMID:38066107: construct and product-detection limits are recorded in the source guide.] [PMID:35198895: UDP release is distinguished from a detected transfer product.] [PMID:34746377: WT and variant localization are kept separate.]

The inherited glucose-transfer assertion is retained on its actual ancestral placement. The core uses the directly product-resolved galactose reaction; retained glucose inference remains a potential additional specificity, without asserting distinct physiological roles. The independent Golgi is_active_in qualifier remains distinct from located_in.

No generated provider report was made. [Primary-source guide](GLT8D1-source-guide.md) and [literal evidence](GLT8D1-review-evidence.json) document access and scope. Cache flags will be checked against genuine native acquisition; private originals do not turn an abstract-only normal cache into full text.

## Review follow-up, 2026-11-07

The current actions supersede the earlier tally: four ACCEPT, one MODIFY and one TOO_GENERAL; zero NEW. The membrane claim is resolved by accepted Golgi-membrane placement; the original HDA target table remains unverified. GO:0035250 now names the experimentally resolved UDP donor without choosing a linkage. Source-cache availability flags have been checked against the fetched files; separate original-paper access remains documented in the source guide. The sequence notation above means replacement at 216–259 and deletion of 260–371.

## Second review follow-up, 2026-11-07

The current actions supersede the preceding tallies: three ACCEPT, one KEEP_AS_NON_CORE, one MODIFY and one TOO_GENERAL; zero NEW. GO:0046527 is retained as non-core. Its reason now records the requested assay limitation explicitly. The other five decisions and the core section are unchanged.


## PANTHER 19.0 IBA phylogenetic audit (2026-12-15)

- **Tree placement (`GLT8D1-phylo.yaml`)**: Human `GLT8D1` (`UniProtKB:Q68CQ7`) is leaf `PTN002492649` in `PTHR13778:SF3` (`GLYCOSYLTRANSFERASE 8 DOMAIN-CONTAINING PROTEIN 1`), 16 steps (`1` chordate duplication `PTN000349748`, path length `2.415`) below the `LUCA` family root `PTN004435860` (`494` leaves in `70` species across `30` subfamilies) and 15 steps (path length `1.947`) below the `Eukaryota` speciation node `PTN001012071`.
- **`GO:0005794` (`Golgi apparatus`, `is_active_in`, `ACCEPT`, `NO_FAILURE_CORE`)**: `PTN001012071` (`Eukaryota`) is spanned across both primary branches by self-seed `UniProtKB:Q68CQ7` (Golgi colocalization in HEK293T cells, PMID:34746377) and 5 *Arabidopsis* `GATL` Golgi glycosyltransferases (`AT3G62660`, `AT1G13250`, `AT1G02720`, `AT3G50760`, `AT1G70090`; `26-31%` identity over `274-283` aligned columns).
- **`GO:0046527` (`glucosyltransferase activity`, `MARK_AS_OVER_ANNOTATED`, `PROPAGATION_BAD` / `FUNCTIONAL_DIVERGENCE`)**: Asserted at `LUCA` root `PTN004435860` solely from 3 Enterobacteriaceae LPS glucosyltransferase seeds (`UniProtKB:P19817`, `UniProtKB:P27128`, `UniProtKB:P27129` under `PTN000349876`, `18-20%` identity over `235-249` aligned columns), marked `SUPPORTS_SOURCE_BUT_NOT_TARGET` because GT8 sugar-donor specificity diverges across subfamilies (plant GATL galacturonosyltransferases, soluble human GLT8D1 `52-371` UDP-galactosyltransferase in PMID:38066107); with propagation rejected and full-length UDP-glucose assays measuring only UDP release without an identified glucosylated product (PMID:35198895), the row is marked `MARK_AS_OVER_ANNOTATED` (superseding the earlier `KEEP_AS_NON_CORE` tally: three `ACCEPT`, one `MODIFY`, one `TOO_GENERAL`, one `MARK_AS_OVER_ANNOTATED`; zero `NEW`).
