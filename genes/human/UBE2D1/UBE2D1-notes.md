# UBE2D1 review notes

## 2026-12-23 review (AI, mTORC1 regulators batch, E2 set with UBE2N and UBE2W)

Sources read:
- `UBE2D1-uniprot.txt` (P51668): function (E6/E6-AP p53, PEX5, CHIP/TRAF6/TRIM63 autoubiquitination, no lysine specificity,
  IRF3 activation, CYP3A4), cytoplasm, SFT caution.
- Cached publications: PMID:8090726 and 8530467 (cloning, E6-AP; abstracts), PMID:18042044 (UbcH5a vs Ubc13-Uev1a with
  CHIP/TRAF6; abstract), PMID:18359941 (PEX5; abstract), PMID:19854139 (Ubc5 and IRF3; full text), PMID:21685362 (IDOL-UBE2D1;
  abstract), PMID:19103148 (CYP3A4/CHIP), PMID:15247280 (Topors), PMID:16275645 (FBX4; abstract does not name the E2),
  PMID:18845142 (Ro52; UBE2D1 cytoplasmic), PMID:22797923 (ZNRF1/2), PMID:23509263 (names UbcH5c, not D1), PMID:20061386
  (E3-free survey), PMID:35927303 (OTUB1-Raptor; abstract only, no PMC full text), and the interactome papers for partner names.
- Reactome event titles read from cached `reactome/` entries at HEAD (R-HSA-8852127 and 8852129 are not cached; titles left
  as fetched). Reactome rows not quoted.
- PANTHER not reachable; no phylo file. No IBA row overruled.

Decisions:
- Ubiquitin conjugating enzyme activity (10) ACCEPT. Ubiquitin-protein transferase activity (2 IDA, 2 Reactome TAS) MODIFY to
  GO:0061631.
- Ubiquitin protein ligase activity (GO:0061630, IDA, PMID:8530467) MODIFY to GO:0061631, with a PROBABLE WRONG_TERM source
  defect to GO_Central: the paper characterises UbcH5 enzymes as E2s working with E6-AP.
- Protein polyubiquitination (2) ACCEPT: UBE2D1 has no lysine preference, so the linkage-neutral term is right; protein
  ubiquitination TOO_GENERAL. K48-linked ubiquitination (IBA, IDA, IEA) KEEP_AS_NON_CORE (E3-dependent).
- Positive regulation of protein ubiquitination MODIFY to protein polyubiquitination (an E2 catalyses, it does not regulate).
- Ubiquitin-dependent protein catabolic process (3) ACCEPT; proteasome-mediated (OTUB1-Raptor IDA) KEEP_AS_NON_CORE with a
  full-text request.
- Cytosol (43) ACCEPT. Cytoplasm (3) KEEP_AS_NON_CORE (IBA is_active_in not entailed by located_in cytosol; others kept
  consistent). Nucleoplasm (20, Reactome only) KEEP_AS_NON_CORE: plausible but no localization assay.
- SMAD/BMP transcription and signalling rows (2) KEEP_AS_NON_CORE; ZNRF protein-containing complex KEEP_AS_NON_CORE.
- Negative regulation of TORC1 signaling UNDECIDED (abstract never mentions UBE2D1).
- Protein binding (84, almost all RING/TRIM E3s from Y2H screens, plus OTUB1, VCP, GNB2, MEOX2, ARRDC3, UBTD1) REMOVE.

Note: many UBE2D1 assays (PMID:23509263, 16275645) may have used other UBE2D paralogs; activity rows accepted, deferring
to curators, since the paralogs are near-identical and UBE2D1 activity is established independently.
