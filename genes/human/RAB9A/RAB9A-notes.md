# RAB9A notes

## 2026-11-22 ORGANELLES lysosome batch 2

- Two lysosome (GO:0005764) rows (IBA is_active_in, MGI IDA PMID:15078902) moved ACCEPT -> KEEP_AS_NON_CORE.
- PMID:15078902 (Seaman 2004, full text cached, read): the only Rab9 data are GFP-rab9 stably
  expressed in HeLaM cells, compared with mVPS26 ("very little overlap"), without a lysosome or late
  endosome marker. The lysosome is stated only in background citing a review
  [source: PMID:15078902 "rabs 7 and 9 are present on late endosomes (and some lysosomes) (Pfeffer, 2003)"].
  Recorded a WRONG_EVIDENCE_CODE CHECK (PROBABLE) source defect against MGI; candidate replacement
  reference PMID:20937701. The late endosome IDA from the same paper rests on the same sentence
  (out of scope; reason annotated, action unchanged).
- Readable human line: PMID:20937701 (Yoshimura 2010, full text cached)
  [source: PMID:20937701 "As expected, Rab9 was present on LAMP1-positive lysosomes defined by the marker LAMP1"];
  EGFP-Rab9A in HeLa; Rab9 depletion clusters lysosomes perinuclearly. One tagged line plus a
  positioning phenotype: root, not a sub-compartment.
- The activity (MPR retrieval late endosome -> TGN) acts at late endosomes, so non-core;
  WRONG_QUALIFIER CHECK on the IBA. Same IBD (PTN000635769) and same call as RAB9B.
- Cycling recruitment of a prenylated RAB is not tethering: no GO:0098574 row.

### Review follow-up (2026-11-22)

- The lysosome reason now says why GO:0005765 is declined: compartment identity (LAMP1 does not separate late endosome from lysosome), not membrane versus lumen, is the weak link.

## 2026-11-24 ORGANELLES endosome batch 2

GO:0005770 late endosome rows (IBA, IEA, IDA PMID:15078902) checked under rule 11; all stay ACCEPT
(core). No GO:0005768 root row exists.

- RAB9 is itself one of rule 11's late endosome markers, so the check was on the lines that defined
  it: [source: PMID:8440258 "The majority of rab9 appears to be located on the surface of late endosomes."]
  (cached for this batch, abstract-only; PMC413253 exists but was not read; the abstract does not
  state the species). The same abstract and PMID:8164745 measure the activity at late endosomes
  (cell-free MPR transport from late endosomes to the TGN; selective targeting onto late endosome
  membranes with nucleotide exchange). UniProt's human item is tagged ECO:0000269 to PMID:16176980
  and PMID:34793709 (both abstract-only here).
- IBA: PAINT IBD at PTN000635769 (PTHR47981) is seeded by the Rab7 lineage, RAB7B and RAB9A; the
  RAB9A seed is the MGI IDA. is_active_in fits, since the activity is shown at late endosomes.
- IDA PMID:15078902: as for the lysosome IDA, the cached full text shows GFP-rab9 compared only
  with mVPS26 and states the late endosome only in a background sentence citing a review. The claim
  holds, so the action matches the other rows; a WRONG_EVIDENCE_CODE CHECK (MGI, PROBABLE) names
  PMID:8440258 as a candidate replacement reference.
- No GO:0031902 or cytoplasmic-side row: a prenylated GTPase in a GDI cycle is not tethered.
