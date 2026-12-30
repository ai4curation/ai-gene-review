# COPZ2 review notes

## 2026-12-08

- `just deep-research-falcon human COPZ2 --fallback perplexity-lite` could not reach either external provider in this checkout (`falcon` and `perplexity` were unavailable through `deep-research-client`), so this review used the seeded UniProt/GOA records, cached publications, Reactome summaries and the local PTHR11043 PAINT slice.
- COPZ2 is the zeta-2 coatomer isoform, incorporated into a gamma-1/zeta-2 COPI coatomer complex. Its GOA rows largely mirror COPZ1, with additional cis-Golgi and ERGIC membrane annotations reflecting its early-secretory enrichment.
- The PTHR11043 PAINT root includes TSET proteins, but human COPZ2 sits in the COPZ branch and should keep the COPI coat, retrograde Golgi-to-ER and intra-Golgi transport rows.
- `PMID:33378371`, used by ComplexPortal for three NAS rows, is a full-text Drosophila KPC1/KPC2 and Amo-trafficking paper, not a COPI paper. The COPZ2 assertions are independently supported, so the row-level action remains `ACCEPT` with a `CHECK` source defect for the reference.
