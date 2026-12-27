# ZDHHC3 review notes

## 2026-12-23 review (AI, mTORC1-linked enzymes batch)

Sources read:
- `ZDHHC3-uniprot.txt` (Q9NYG2): function, catalytic activities (palmitoyl, myristoyl, stearoyl), subunit,
  Golgi location, autopalmitoylation.
- Cached publications: PMID:16647879, PMID:19001095, PMID:19946888, PMID:21926431, PMID:22240897, PMID:26535572
  (abstract-only); PMID:23034182, PMID:27613864, PMID:35893977, PMID:38169466 (full text); PMID:23793055 (DHHC3
  oligomerization, abstract, cached at HEAD).
- Reactome R-HSA-9694341 (Spike palmitoylation; title filled from the HEAD cache).
- No deep-research file; no PubMed searches beyond the cached set. PANTHER tree not reachable.

Key findings:
- Core: Golgi-membrane protein-cysteine S-palmitoyltransferase (GO:0019706), peptidyl-L-cysteine S-palmitoylation,
  autoacylated intermediate on C157 [PMID:35893977]; class I DHHC preferring soluble substrates [PMID:23034182].
- Substrates: Galpha q/s/i2 [PMID:19001095], SNAP25/CSP [PMID:21926431], DR4 [PMID:22240897], D2R [PMID:26535572],
  PRCD [PMID:27613864], TLR9 [PMID:38169466].
- mTORC1 link: only that LAMTOR1 co-purifies with DHHC3 [PMID:35893977]. UniProt's "May also palmitoylate LAMTOR1,
  promoting its localization to lysosomal membranes" goes beyond what that paper tests (no LAMTOR1 palmitoylation or
  localization assay). Not filed as a source defect (UniProt hedges with "May"); noted in reference_review and as a
  suggested question.

Decisions:
- Generic palmitoyltransferase activity rows TOO_GENERAL (protein-cysteine S-palmitoyltransferase accepted).
- Myristoyl/stearoyl transferase rows KEEP_AS_NON_CORE (loose acyl-chain selectivity; secondary activity).
- ER IBA (PTN000525256) UNDECIDED: all direct data place ZDHHC3 in the Golgi; tree not readable.
- Photoreceptor outer segment localization (IDA/IMP, PMID:27613864) MARK_AS_OVER_ANNOTATED: the paper perturbs PRCD,
  not ZDHHC3; ZDHHC3 was only co-overexpressed in cultured cells.
- Membrane HDA and protein localization to membrane TAS TOO_GENERAL.
- Signalling and localization outcomes (GPCR, TRAIL, TLR9, GABAergic, PM targeting) KEEP_AS_NON_CORE.
