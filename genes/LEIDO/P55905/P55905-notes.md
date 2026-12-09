# P55905 curation notes

- 2026-12-09: `just deep-research-falcon LEIDO P55905 --fallback perplexity-lite` did not produce provider research in this runtime: Falcon was unavailable, and the fallback provider could not run without `agentapi`. I recorded the manual synthesis in `P55905-deep-research-manual.md` instead of creating a provider-named file.
- `just fetch-gene-pmids LEIDO P55905` found no PMIDs in the seeded GOA rows. I fetched PMID:8479459 manually because it is cited from the P55905 UniProt record.
- `just paint-losses LEIDO P55905` reported: `PTHR43591: P55905 is not a leaf of this tree; losses not checked.` It also reported no IRD or IKR loss on this gene's lineage.
- Candidate IBA scope query, not an asserted PAINT defect: PTHR43591 has PAINT IBD rows for GO:0008425 and GO:0006744 at PTN001297884 that match the accepted P55905 activity and process, but local paint-losses reported that P55905 is not a leaf of the current PTHR43591 tree.
