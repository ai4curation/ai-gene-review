# TIMM21 notes

## ND literature-search citations (2026-11-06)

- existing_annotations[22], GO:0003674 molecular_function (ND, GO_REF:0000015), currently ACCEPT: may be stale.
  The falcon deep-research report (TIMM21-deep-research-falcon.md) cites human-focused literature that
  describes a non-enzymatic molecular role for TIMM21: it is an accessory TIM23 subunit that, with ROMO1,
  defines the TIM23SORT form of the translocase and supports lateral insertion of inner-membrane proteins
  (Crameri et al. 2024, Mol Cell Biol, DOI:10.1080/10985549.2024.2353652; Reyes et al. 2018, EMBO Mol Med,
  DOI:10.15252/emmm.201708698). It also cites a human complexome study (Guerrero-Castillo et al. 2021,
  DOI:10.15252/embj.2021108648) and TIMM21 overexpression rescue in NARP cybrids (Aiyar et al. 2014,
  DOI:10.1038/ncomms6585). If these papers identify an MF for human TIMM21 (and not only complex
  membership), the ND is stale. A curator should check. The action was not changed.

### Resolution (2026-12-13)

- existing_annotations[22], GO:0003674 ND: kept ACCEPT, `nd_case: TRUE_GAP` (with an MF_DARK BIOLOGY
  knowledge gap). The candidate papers were cached and read: PMID:38828998 (Crameri 2024) and PMID:30190335
  (Reyes 2018) only restate that TIMM21 and ROMO1 are the sort-specific TIM23SORT subunits; PMID:34542926
  (complexome) reports co-migration ("TIMM21 was detected in a prominent complex at ∼1,300 kDa");
  PMID:25519239 (Aiyar 2014) shows overexpression improves NARP cybrid survival. Complex membership,
  co-migration and phenotype do not attribute a molecular activity to human TIMM21, so the MF ND is not stale.
