# PHYA (P14712) curation notes

Session 2026-10-05/06 (phytochrome_photomorphogenesis module curation).

- Existing review had no PENDING rows; one UNDECIDED (GO:0009409 response to cold, IEP, PMID:23708772).
- PMID:23708772 is a PIF-focused review (Jeong & Choi 2013, Mol Cells); the cached copy is abstract-only and the Europe PMC full-text XML for PMC3887866 could not be retrieved. The abstract says the review compared "responses to various stimuli" for PIFs; the same reference yields heat/cold/auxin/ABA IEP rows for PIF1.
- Changed UNDECIDED -> MARK_AS_OVER_ANNOTATED: an IEP based on expression meta-analysis does not establish PHYA participation in a cold response.

## 2026-12-04: re-review of REMOVE actions

- GO:0005886 plasma membrane (ISM, AtSubP) is now MARK_AS_OVER_ANNOTATED, not REMOVE. The removal said that nothing places PHYA at the plasma membrane, but one study reports it for a complex with phototropin 1 [source: PMID:22773817 "Split-YFP revealed a similar interaction between Arabidopsis phytochrome A and phototropin 1 at the plasma membrane."]. Only the abstract was read; the full text is in PubMed Central (PMC3409733) but could not be retrieved for this review. The chloroplast prediction stays REMOVE.
