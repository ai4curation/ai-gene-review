# PRKACB review notes

## 2026-12-23 review (AI, mTORC1 regulators batch)

Sources read:
- `PRKACB-uniprot.txt` (P22694): function, catalytic activity, cofactor, subunit, location, isoforms, disease.
- Cached publications: PMID:12420224 (c-MYC induces PRKACB; abstract), PMID:21423175 (praja2; abstract),
  PMID:21880142 (GPKOW), PMID:31112131 (PKA phosphorylates Raptor S791; full text, PRKACA/PRKACB double knockout),
  PMID:2342480 (C-gamma cloning), PMID:12198249, PMID:12475787, PMID:15569269, PMID:17306374 (GLP-1/K(ATP)),
  PMID:21399614, PMID:23533145, and interactome screens PMID:22939624, PMID:23455922, PMID:25416956, PMID:32296183,
  PMID:32814053. PMID:8830891 has no abstract in the cache (not quoted).
- Consistency: PRKACA review at HEAD (older; predates the cytoplasm policy).
- Reactome: titles filled where cached at HEAD; R-HSA-111925, 177275, 381713, 432232, 5610749, 8951727, 8963896,
  913996 are not cached and reactome.org is blocked, so their titles stay TODO.
- No PubMed searches beyond the cached set; no deep-research file.

Key findings:
- Core: cAMP-dependent protein kinase activity in the PKA holoenzyme, Gs-coupled GPCR signalling, cytosol and
  nucleus. Raptor S791 phosphorylation [PMID:31112131] kept non-core, as in PRKACA.

Decisions and differences from the PRKACA review:
- Potassium channel inhibitor activity (5 EXP rows) MARK_AS_OVER_ANNOTATED: the papers (4 reviews) show PKA
  phosphorylating SUR1, isoform unresolved; a kinase acting by phosphorylation is not a channel inhibitor. PRKACA
  kept these non-core.
- Protein serine kinase activity rows ACCEPT (correct reaction-level term, not an ancestor of GO:0004691); PRKACA
  modified them laterally.
- Adenylate cyclase-activating GPCR pathway (IBA) accepted as core; PRKACA kept it non-core.
- Cytoplasm rows TOO_GENERAL (cytosol asserted, same qualifier), per the cytoplasm policy.
- Six protein binding rows REMOVE (HSP90AB1 x2, APPBP2, PKIA, AVPI1, APP).

Limits: PANTHER tree unavailable; several papers abstract-only.
