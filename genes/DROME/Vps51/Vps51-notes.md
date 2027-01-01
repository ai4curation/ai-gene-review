# Vps51 (CG15087) notes

Small N-terminal coiled-coil subunit of GARP and EARP (Ang2/Fat-free in other species).

- Co-purifies with the other GARP subunits on Arl5-GTP from fly head lysates [source: PMID:25795912 "Amongst the more abundant proteins that bound specifically to Arl5-GTP were the Drosophila orthologues of the four subunits of the GARP complex"].
- Rab4 effector together with Vps52/Vps53 in S2 cells [source: PMID:25453831 "Most striking were Vps51, Vps52, and Vps53, three subunits of the GARP tethering complex"].
- Shared EARP subunit [source: PMID:25799061 "The two complexes share the Ang2, Vps52 and Vps53 subunits"].
- No fly mutant phenotype or localization data for Vps51 itself found in the cached literature.

Decisions: GARP and EARP complex ACCEPT; ND MF row MODIFY to vesicle membrane tethering activity (contributes_to); generic IBA rows (membrane, Golgi organization, vacuolar transport, Golgi vesicle transport) kept as non-core.

Deep research: falcon completed (genes/DROME/Vps51/Vps51-deep-research-falcon.md) after the review was first committed; checked for consistency.
- Deep research (falcon) agrees: fly evidence for Vps51 is limited to co-purification with the other GARP subunits on Arl5-GTP; no Vps51 mutant phenotype is reported.

## ND literature-search citations (2026-11-06)

- existing_annotations[4], GO:0003674 molecular_function (ND, ACCEPT): may be stale. Fly papers identify Vps51 as a GTP-selective interactor of Arl5 (PMID:25795912, affinity purification from head lysate and Arl5-liposome purification from S2 cytosol) and of Rab4 (PMID:25453831, Rab-GTP affinity chromatography in S2 cells). This is fly literature identifying a small GTPase binding activity (complex-level co-purification; direct contact not mapped), so the ND may no longer hold. Action left unchanged pending curator review.

- 2026-12-13 resolution: ACCEPT kept (not stale). PMID:25795912 (Arl5-GTP affinity chromatography) and
  PMID:25453831 (proteome-wide Rab-GTP screen) co-purify the whole GARP complex; neither maps the GTPase
  contact to Vps51, and both papers' follow-up (GTP-specific blot, in vivo Golgi recruitment) used Vps52.
  FlyBase annotated GO:0031267 small GTPase binding (IPI, PMID:25453831) only on Vps52 and nothing on Vps51
  beyond complex membership (QuickGO check, 2026-12-13). Complex-level co-purification is not a Vps51 activity;
  nd_case INFERABLE.
