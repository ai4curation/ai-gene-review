# XGOAT2 notes

- Fetched with `just fetch-gene POPTR XGOAT2`.
- Curated against UniProt and PMID:30083810. Key decision: the experimental substrate is xyloglucan, so the GOA xylan O-acetyltransferase annotation is treated as a substrate-name mismatch and modified to the safer O-acetyltransferase parent while proposing a xyloglucan O-acetyltransferase term.

- Addressed PR #469 re-review on 2026-05-10: proposed xyloglucan O-acetyltransferase term justification now explicitly notes this as a candidate GO editorial term request.

## 2026-12-22 re-review (history-gap campaign, PTHR32285)

- Refetched UniProt and GOA. GOA gained two GO_Central IBA rows (GO:0005794 `is_active_in`,
  GO:0016413 `enables`, both from PAINT node PTN000792257, snapshot 20220925) that the first
  review predates; both reviewed here, none left PENDING. UniProt entry is live (reviewed,
  entry version refreshed 2026-11-04); no sequence change.
- `just phylo POPTR XGOAT2` run: both IBA rows descend from PTN000792257, a duplication node
  just inside Streptophyta; XGOAT2 sits inside the clade the seeds span, there is no PAINT loss
  on the path, and for the MF row the gene is itself one of the seeds (expected, not circular).
- Catalytic machinery checked residue by residue against the PANTHER 19.0 family alignment,
  anchored on ESK1/TBL29 (UniProtKB:Q9LY46, Ser216/Asp462/His465 plus the oxyanion-hole
  Arg219): all four poplar XGOATs retain all four positions. By contrast TBL38 and its
  Brassicaceae clade carry Leu at the Arg position, and TBL38 is a cell-wall acetylesterase
  rather than a Golgi acetyltransferase [source: PMID:38665206 "TBL38 displays pectin acetylesterase activity"].
- Substrate: the GOA `GO:1990538 xylan O-acetyltransferase activity` IDA row names the wrong
  polysaccharide. PMID:30083810 assays xyloglucan throughout and UniProt's own FUNCTION line
  says so, so the row is MODIFYed to the parent GO:0016413 and a `WRONG_TERM` source defect
  is filed against UniProt, with a GO term request for xyloglucan O-acetyltransferase activity.
- All four poplar enzymes were assayed in PMID:30083810; UniProt records separate kinetics
  for each, so the four are treated identically on substance and differ only in the kinetic
  constants quoted. Nothing in the literature distinguishes them functionally.
- Literature sweep (Europe PMC, symbol and family queries): no paper on a poplar XGOAT since
  2018. PMID:39204739 (2024 review, full text read) was added for family context and for the
  statement that the in planta role of xyloglucan acetylation is still unknown.
