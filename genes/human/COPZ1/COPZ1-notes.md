# COPZ1 review notes

## 2026-12-08

- `just deep-research-falcon human COPZ1 --fallback perplexity-lite` could not reach either external provider in this checkout (`falcon` and `perplexity` were unavailable through `deep-research-client`), so this review used the seeded UniProt/GOA records, cached publications, Reactome summaries and the local PTHR11043 PAINT slice.
- COPZ1 is the zeta-1 coatomer subunit. The GOA rows cover the expected COPI coat locations and retrograde/intra-Golgi traffic plus generic parents.
- The PTHR11043 PAINT rows all sit at the family root (`PTN000868165`), above the TSET branch. The human COPZ1 rows are still biologically sound; the family review asks PAINT to move the four IBD gains to the COPZ branch under `PTN000114000`.
- `PMID:33378371`, used by ComplexPortal for three NAS rows, is a full-text Drosophila KPC1/KPC2 and Amo-trafficking paper, not a COPI paper. The COPZ1 assertions are independently supported, so the row-level action remains `ACCEPT` with a `CHECK` source defect for the reference.
- The Reactome ER-membrane rows match the COPB1 precedent: a COPI vesicle can be tethered and uncoated at the ER, but the peripheral coatomer zeta subunit is not a stable ER-membrane component.
