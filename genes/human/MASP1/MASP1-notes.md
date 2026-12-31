# MASP1 (human, UniProt P48740) — review notes

Curation journal for `MASP1-ai-review.yaml`. Status DRAFT. Reviewed 2026-12-22. All 52 GOA rows reviewed;
rows sharing a term share a verdict. No GOA row carries an isoform id, although the gene makes three
functionally different products.

## What the gene is

Three splice products share the CUB1-EGF-CUB2-CCP1-CCP2 heavy chain, which forms Ca2+-stabilised
head-to-tail homodimers and binds MBL2, ficolins and collectins [source: PMID:18596036 "The structure shows a head-to-tail homodimer mainly stabilized by hydrophobic interactions between the CUB(1) module of one monomer and the epidermal growth factor (EGF) module of its counterpart."]:

- MASP-1 (isoform P48740-1): serine protease that autoactivates and activates MASP-2; required for the lectin
  pathway in serum [source: PMID:22691502 "In normal human serum, MASP-2 activation strictly depends on MASP-1. MASP-1 activates MASP-2"] [source: PMID:22966085 "we find that the patient has a nonfunctional lectin pathway, which can be restored by MASP-1, implying that this component is crucial for complement activation"].
- MASP-3 (P48740-2): cleaved by MASP-1 [source: PMID:23386610 "MASP-3, which does not autoactivate, is also cleaved by MASP-1 quite efficiently"]; activated MASP-3 converts pro-factor D in resting blood [source: PMID:27535802 "activated MASP-3 is the exclusive pro-FD activator in resting blood"].
- MAP-1/MAp44: no protease domain; inhibits the lectin pathway [source: PMID:22854970 "is able to mediate a strong dose-dependent inhibitory effect on the lectin pathway activation"].

## Sources read

- `MASP1-uniprot.txt`: isoform-specific FUNCTION blocks, ACTIVITY REGULATION, SUBUNIT, SUBCELLULAR LOCATION
  (secreted; MASP-1 recruited to pathogen surfaces), TISSUE SPECIFICITY, PTM, DISEASE (3MC1), active site and
  Ca2+-binding features.
- `publications/PMID_*.md` for all 19 PMIDs cited by GOA rows. 17 were in the working tree; PMID:10946292 and
  PMID:17182967 were absent at HEAD and were written into `publications/` by the concurrent fetch during this
  review (both abstract-only). Only PMID:27535802 has full text cached; the rest are abstract-only, so
  curator-read IDA rows whose abstracts focus on other proteins (PMID:9087411 on MASP-2, PMID:22854970 on MAP-1)
  are deferred to rather than overruled.
- Reactome entries at HEAD for R-HSA-166721, 166726, 166753, 166792, 9758529 and 9957161 (materialized into
  `reactome/` from HEAD; titles filled from `display_name`). R-HSA-2203480, 2855054, 2855077, 2855125 and
  8852509 are not cached and reactome.org is blocked; their titles stay placeholders. All Reactome rows are
  extracellular-region location rows.
- QuickGO REST: ancestors (`is_a,part_of`) for GO:0001867, GO:0031638, GO:0004252, GO:0048306, GO:0106139
  (confirmed GO:0106139 is not under GO:0009986, so the cell-surface MODIFY is lateral; GO:0048306 is under
  GO:0005515). Annotation search for GO:0006957/GO:0045917/GO:0001869/GO:0031638 on P48740 (1 hit,
  GO:0031638 IDA) and mouse P98064 (5 hits, incl. GO:0006957 ISO); positive control: GO:0006957 in human
  returned 111 hits.

## PubMed searches (eutils via MCP)

- Metadata for PMID:10946292 and PMID:17182967 (before they were cached), then PMID:20038603 (Takahashi et al.
  2010, Masp1/3-/- mice: pro-factor D not activated; mouse, context only) and PMID:21258343 (Rooryck et al.
  2011, COLEC11 and MASP1 mutations cause 3MC syndrome). Neither of the last two is cached, so neither is quoted.
- `MASP-3 pro-factor D 3MC syndrome` → 0 hits.

## Decisions

- Lectin pathway (9 rows) and serine-type endopeptidase activity (4 rows): ACCEPT; core.
- Peptidase activity (2 IDA): MODIFY → GO:0004252; each paper shows protein-substrate cleavage by a
  C1-inhibitor-sensitive serine protease.
- Zymogen activation (IDA): ACCEPT (MASP-1 activates MASP-2 and MASP-3).
- Calcium-dependent protein binding (3 IPI + ARBA): ACCEPT; lectin binding assembles the initiation complex.
- Bare protein binding (6 IPI): REMOVE per policy; partners SERPING1 (inhibitor), FCN3, MBL2 (x2), COLEC11 (x2).
- Calcium ion binding (IDA, IEA) and protein homodimerization (IPI): KEEP_AS_NON_CORE (structural).
- Extracellular region (16 rows): ACCEPT. Symbiont cell surface (IDA): ACCEPT.
- Cell surface (EXP, IEA): MODIFY → GO:0106139; UniProt explains the location as pathogen surfaces.
- Nucleoplasm and cytosol (HPA IDA): MARK_AS_OVER_ANNOTATED; secreted hepatocyte protein.
- Proteolysis and complement activation (InterPro IEA): TOO_GENERAL.
- No NEW rows. An alternative-pathway process row for MASP-3 was considered but not added: the patient study
  (PMID:22966085) found a normal alternative pathway without MASP-1/3, while PMID:27535802 shows MASP-3 is the
  pro-factor D activator in normal blood. The MASP-3 activity is covered by the zymogen activation core function.
  A MAP-1 isoform row for negative regulation of the lectin pathway is raised as a suggested question.

## Limits

- No provider deep research; PANTHER data unreachable, so `just phylo` was not run and no IBA was overruled.
- Isoform attribution of rows is inferred from the papers; GOA rows carry no isoform.
