# Vps53 (CG3338) notes

Large helical-rod subunit shared by GARP and EARP.

- Co-purifies with GARP subunits on Arl5-GTP and Rab4-GTP [source: PMID:25795912 "Amongst the more abundant proteins that bound specifically to Arl5-GTP were the Drosophila orthologues of the four subunits of the GARP complex"].
- Co-IPs with CG4996/Vps50 in S2 cells; human VPS53 relocated to endosomes by Rab4 [source: PMID:25453831 "We also examined a GARP subunit (Vps53) in mammalian cells and found that it could be relocated to endosomes by overexpression of Rab4"].
- EARP shares Vps53 [source: PMID:25799061 "The two complexes share the Ang2, Vps52 and Vps53 subunits"].

Decisions: same convention as Vps51/Vps52 (GARP ACCEPT, NEW EARP complex, ND -> vesicle membrane tethering activity).

Deep research: falcon completed (genes/DROME/Vps53/Vps53-deep-research-falcon.md) after the review was first committed; checked for consistency.
- Deep research (falcon) notes that endogenous fly Vps53 has not been imaged and fly evidence is biochemical (Arl5 affinity purification).

## ND literature-search citations (2026-11-06)

- existing_annotations[5], GO:0003674 molecular_function (ND, ACCEPT): may be stale. Fly papers identify Vps53 as a GTP-selective interactor of Arl5 (PMID:25795912) and of Rab4 (PMID:25453831), and CG3338-Myc co-precipitated with GFP-CG4996 in S2 cells. This is fly literature identifying a small GTPase binding activity (complex-level co-purification; direct contact not mapped), so the ND may no longer hold. Action left unchanged pending curator review.

- 2026-12-13 resolution: ACCEPT kept (not stale). PMID:25795912 (Arl5-GTP affinity chromatography) and
  PMID:25453831 (proteome-wide Rab-GTP screen) co-purify the whole GARP complex; neither maps the GTPase
  contact to Vps53, and both papers' follow-up (GTP-specific blot, in vivo Golgi recruitment) used Vps52.
  FlyBase annotated GO:0031267 small GTPase binding (IPI, PMID:25453831) only on Vps52 and nothing on Vps53
  beyond complex membership (QuickGO check, 2026-12-13). Complex-level co-purification is not a Vps53 activity;
  nd_case INFERABLE.
