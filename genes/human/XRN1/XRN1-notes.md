# XRN1 curation notes

- 2026-11-29: `just deep-research-falcon human XRN1 --fallback perplexity-lite` failed because neither `falcon` nor `perplexity` was available. Manual research was recorded in `XRN1-deep-research-manual.md`.
- PTHR12341 PAINT fetched on 2026-11-29: the family root `PTN002643517` carries `GO:0004534`, `GO:0003723`, `GO:0000956`, and `GO:0005634`; child node `PTN004352441` carries `GO:0016075`. `just paint-losses human XRN1` reported no IRD/IKR loss.
- XRN1 and XRN2 are the only reviewed human PTHR12341 members in the fetched InterPro member table.
- The visible PMID:20368444 cache is abstract-only. It supports cytoplasmic RNA decay with transient polyadenylated intermediates after RNA-decay-machinery knockdown, but the abstract does not name rRNA; use caution for the `GO:0016075` row.
