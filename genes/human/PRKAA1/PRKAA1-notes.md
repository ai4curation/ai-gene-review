# PRKAA1 review notes

## 2026-12-23 review (AI, mTORC1 regulators batch)

Reviewed together with its paralog PRKAA2: shared verdicts were decided once and applied to both, then
isoform-specific differences recorded (see below).

Sources read:
- `PRKAA1-uniprot.txt` (Q13131): function, catalytic activities, activity regulation, subunit, location, PTM.
- Cached publications (abstracts; full text where cached): PMID:8557660 (alpha1 vs alpha2), PMID:9693118 (alpha2,
  not alpha1, is nuclear), PMID:14651849 (TSC2), PMID:18439900 (Raptor), PMID:36732624 (WDR24, full text),
  PMID:37079666 (FNIP1, full text), PMID:37541260, PMID:24563466, PMID:38377992 (UFL1), PMID:31492851 and
  PMID:40233740 (ALDH7A1), PMID:32029622 (caspase-6), PMID:34077757 (CHKalpha2), PMID:22012985, PMID:26103054,
  PMID:25891078 (CAMKK-AMPK-ULK1 autophagy), PMID:21768291 (alpha1 nuclear translocation in Huntington's disease,
  full text), PMID:15866171 (p53), PMID:25412657, PMID:29480465, PMID:30478170 (structures), PMID:11165240,
  PMID:36016499 (full text), PMID:28386764, PMID:17028174, and titles of the interactome papers.
- Related reviews at HEAD: PRKAB1, PRKAB2 (ER-lumen Reactome row removed; complex accepted), PRKACB and NLK
  (conventions for kinase MF rows). STK11, TSC2 and RPTOR reviews exist at HEAD; PRKAG1 has none.
- QuickGO for term relations: GO:0004679 is_a GO:0004674; GO:0004712 is not an ancestor of GO:0004674;
  GO:1903749 is obsolete (phenotype term); GO:0061762 is_a GO:0007165.
- PANTHER tree not reachable: IBA rows kept as they stand (none disputed). No PubMed searches beyond the cache.

Key findings:
- Core: AMP-activated protein kinase activity [GO:0004679] in the AMPK heterotrimer [GO:0031588], cytosol; cellular
  response to glucose starvation and negative regulation of TORC1 signaling (TSC2, Raptor, WDR24 phosphorylation)
  [source: PMID:14651849 "Under energy starvation conditions, the AMP-activated protein kinase (AMPK) phosphorylates TSC2 and enhances its activity."]; positive regulation of autophagy via ULK1; negative regulation of lipid biosynthesis
  (ACC, HMGCR); CAMKK-AMPK signaling cascade [PMID:26103054].

Source defects recorded:
- GO:0004691 cAMP-dependent protein kinase activity (NAS PMID:8557660, UniProt 2002): AMP, not cAMP. REMOVE,
  CONFIRMED, repoint to GO:0004679.
- GO:0045542 positive regulation of cholesterol biosynthesis (NAS PMID:8557660): sign error; MODIFY to GO:0045541.
- GO:0046318 negative regulation of glucosylceramide biosynthesis (NAS PMID:11165240): paper is about de novo
  ceramide; MODIFY to GO:1900060 (PROBABLE, abstract only).
- GO:0043114 regulation of vascular permeability (IDA PMID:36016499): full text has no permeability assay;
  MARK_AS_OVER_ANNOTATED, CHECK.
- GO:0005788 ER lumen (Reactome R-HSA-9931292, PD-L1): AMPK is not luminal; REMOVE, as in PRKAB1/2.

Other decisions:
- Lipid biosynthetic process (mouse ISS/IEA) MODIFY to negative regulation of lipid biosynthetic process.
- Chromatin binding and protein-containing complex binding MARK_AS_OVER_ANNOTATED (recruitment, not a binding
  activity; uninformative). Tau protein binding (NAS review) MARK_AS_OVER_ANNOTATED; tau-protein kinase kept non-core.
- Motor behavior (IGI, Huntington's disease mice) MARK_AS_OVER_ANNOTATED; positive regulation of cell proliferation
  (rat IEA) MARK_AS_OVER_ANNOTATED; obsolete GO:1903749 MARK_AS_OVER_ANNOTATED.
- Cytoplasm rows TOO_GENERAL (cytosol accepted and a core-function location). 77 protein binding rows REMOVE, with
  partner named.
- Many rodent "response to X" rows kept non-core as contexts of activation.

Isoform-specific differences from PRKAA2:
- Nucleus and nucleoplasm are non-core for alpha1 (mainly cytoplasmic; nuclear only under stress or disease)
  [source: PMID:9693118 "By all three methods a significant proportion of alpha2, but not alpha1, is localized in the nucleus."] but accepted for alpha2.
- PRKAA1 carries the CAMKK-AMPK cascade rows, the ALDH7A1 membrane-recruitment rows, the UFL1/T cell rows and the
  Huntington's disease rows; these reflect what was studied, not proven isoform selectivity.

Limits: several papers abstract-only; PANTHER and Reactome sites not reachable (Reactome titles filled from the
HEAD cache). The Lkb1 prostate paper (PMID:18381428) abstract does not show the AMPK staining behind its IDA row.
