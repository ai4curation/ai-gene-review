# PRKAA2 review notes

## 2026-12-23 review (AI, mTORC1 regulators batch)

Reviewed together with its paralog PRKAA1: shared verdicts were decided once and applied to both, then
isoform-specific differences recorded (see below).

Sources read:
- `PRKAA2-uniprot.txt` (P54646): function, catalytic activities, activity regulation, subunit, location, PTM.
- Cached publications: PMID:7959015 (human alpha2 cloning), PMID:9693118 (alpha2 complexes more AMP-dependent and
  partly nuclear), PMID:14651849, PMID:18439900, PMID:36732624, PMID:37079666, PMID:24563466, PMID:37541260,
  PMID:28552616 (ACSS2, full text), PMID:32029622, PMID:34077757, PMID:12802337 (AdipoR), PMID:34887495 (CTRP5,
  full text), PMID:25126726 (FLCN/ULK1, full text), PMID:29657085 (SC4, alpha2-selective activator), PMID:25412657,
  PMID:21768291, PMID:22797923 (ZNRF2, abstract only), PMID:15866171, and titles of the interactome papers.
- Related reviews at HEAD: PRKAB1, PRKAB2, PRKACB, NLK; QuickGO for term relations (as in PRKAA1 notes).
- PANTHER tree not reachable: IBA rows kept (none disputed).

Key findings:
- Core: AMP-activated protein kinase activity [GO:0004679] in the AMPK heterotrimer [GO:0031588], in cytosol and
  nucleus; cellular response to glucose starvation, negative regulation of TORC1 signaling, positive regulation of
  (macro)autophagy [source: PMID:25126726 "PRKAA2/AMPK (protein kinase, AMP-activated, α 2 catalytic subunit) interacts with and phosphorylates ULK1 to enhance autophagy."], negative regulation of lipid biosynthesis [PMID:7959015].

Source defects recorded:
- GO:0004712 protein serine/threonine/tyrosine kinase activity (IDA PMID:22797923, MGI): AMPK has no tyrosine
  kinase activity; MODIFY to GO:0004674, defect CHECK/PROBABLE (abstract does not mention AMPK). GO's comment on
  GO:0106310 points curators to GO:0004712 for dual Ser/Thr kinases, a likely cause; worth raising with GO.
- GO:0005788 ER lumen (Reactome R-HSA-9931292): REMOVE, as in PRKAA1/PRKAB1/PRKAB2.

Other decisions: lipid biosynthetic process MODIFY to negative regulation; chromatin binding
MARK_AS_OVER_ANNOTATED; cytoplasm rows TOO_GENERAL; signal transduction TOO_GENERAL (adiponectin pathway kept);
137 protein binding rows REMOVE (mostly HuRI and HI-II-14 screens), partner named.

Isoform-specific differences from PRKAA1:
- Nucleus and nucleoplasm ACCEPT (core location) for alpha2 [source: PMID:9693118 "By all three methods a significant proportion of alpha2, but not alpha1, is localized in the nucleus."]; non-core for alpha1.
- Alpha2 complexes depend more on AMP [source: PMID:9693118 "AMPK complexes containing the alpha2 rather than the alpha1 isoform have a greater dependence on AMP"] and are selectively activated by SC4 in muscle [PMID:29657085].
- PRKAA2 alone carries stress granule, regulation of macroautophagy (VPS34 complexes, mouse), ACSS2 and
  adiponectin-pathway rows; PRKAA2 lacks the CAMKK-AMPK cascade rows although UniProt records CAMKK2
  phosphorylation of Thr-172 (curation gap, no NEW row added).

Limits: several papers abstract-only; PANTHER and Reactome sites not reachable.
