# STK11 (LKB1) review notes

## 2026-12-23 review (AI, mTORC1 regulators batch)

Sources read:
- `STK11-uniprot.txt` (Q15831): function, catalytic activities, cofactors, activity regulation (STRAD/MO25, NR4A1,
  AXIN1), subunit, locations, isoforms.
- Cached publications with full text: PMID:19892943 (LKB1-STRAD-MO25 structure), PMID:14517248 (MO25), PMID:24643070
  (hepatocyte polarity, ABCB11), PMID:25329316 (UVB/CDKN1A), PMID:27461402 (brown fat), PMID:19622832 (SIK1/anoikis),
  PMID:19274086, PMID:19513107, PMID:24362629.
- Abstract-only: PMID:14976552 (master kinase, 13 substrates), PMID:12805220 (STRAD), PMID:11430832 (p53, mitochondria),
  PMID:15733851 (SNRK), PMID:15731909 (Wnt/GSK-3beta), PMID:17216128 (WDR6), PMID:18311138 (mesenchymal TGFbeta),
  PMID:18854309 and PMID:23612973 (splice forms), PMID:22575644 (14-3-3), PMID:23878245 (ATM-LKB1-AMPK-TSC-mTORC1),
  PMID:9428765 (gene identification).
- Reactome titles from HEAD cache for R-HSA-200421, 3222006, 3222020, 380942, 6804756; R-HSA-380972, 6805035, 9625378
  not cached (left TODO; reactome.org blocked). PMID:26479318 title filled from the cached publication at HEAD.
- Related reviews at HEAD: CAB39 (MO25) and KLHL22. No STRADA review at HEAD. PRKAA1/PRKAA2 are being reviewed in
  parallel by another helper, so nothing was changed there.
- QuickGO used to trace the mouse Lkb1 (Q9WTK7) rows behind the Compara/ISS transfers (LRR domain binding = STK11IP IPI,
  PMID:11741830; protein dephosphorylation = ISS/ISO from this human row).

Decisions:
- Core: serine/threonine kinase activity (9 rows), serine kinase activity (2), protein phosphorylation (3),
  peptidyl-threonine phosphorylation, ATP binding (2), magnesium binding, protein kinase activator activity (3),
  activation of protein kinase activity, serine/threonine protein kinase complex, cytosol (5), negative regulation of
  TORC1 signaling (2) ACCEPT.
- 71 bare protein binding rows REMOVE (STRADA/STRADB/CAB39, HSP90AA1/AB1, CDC37, FKBP5, PRKAA2, MARK4, LATS1, MST1,
  COPS4, WDR6, TNIP2, YWHAZ, CDKN1A).
- Protein kinase activity (IEA), regulation of cell growth (2), signal transduction (IBA), cytoplasm (8) TOO_GENERAL.
- Protein dephosphorylation (IMP, PMID:15731909) UNDECIDED with a SUSPECTED source defect (CHECK): the abstract reports
  LKB1 activating GSK-3beta and increasing beta-catenin phosphorylation; LKB1 has no phosphatase activity; full text not
  available. The row has propagated to mouse Lkb1 by ISS/ISO.
- Everything else KEEP_AS_NON_CORE: nucleus (5), nucleoplasm (5), mitochondrion (2), late endosome (2), membrane (2),
  exosome, p53 binding, LRR domain binding, DNA damage response (3), response to ionizing radiation (2), UV-B response
  (2), autophagy, cell polarity (4), vesicle transport along microtubule (3), Wnt rows (2), TGFbeta rows (2), glucose
  rows (4), proliferation (3), negative regulation of cell growth (2), G1 to G0 (2), cell cycle, anoikis,
  autophosphorylation, p53 apoptosis rows (2), thermogenesis (2), axonogenesis, vasculature (2), intracellular complex.

mTORC1 link: LKB1 -> AMPK -> TSC2/raptor; negative regulation of TORC1 signaling accepted as core even though the last
step is executed by AMPK and TSC2 (reason records this).

Limits: PANTHER tree unavailable, so no IBA row was overruled; many key papers are abstract-only, so IDA rows for
magnesium, ATP and nuclear localisation were accepted on the curators' reading plus UniProt.
