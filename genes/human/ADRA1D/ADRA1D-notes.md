# ADRA1D (alpha-1D adrenergic receptor) — review notes

Reviewed 2026-12-23. Status DRAFT. 85 existing annotations, all reviewed.

## Sources used

- `ADRA1D-uniprot.txt` (UniProtKB P25100): curated FUNCTION (Gq coupling,
  catecholamine ligands, PMID:7746284), SUBUNIT (FLNA via filamin repeat 21),
  SUBCELLULAR LOCATION (Cell membrane, multi-pass), PTM (palmitoylation by
  ZDHHC21) and the family statement (ADRA1D sub-subfamily).
- Cached publications: PMID:18468998, PMID:26617989, PMID:26460884 (full text);
  PMID:7746284, PMID:16533813, PMID:21115837, PMID:24550280, PMID:27382054,
  PMID:14645668, PMID:1656955, PMID:10820200, PMID:10860850 (abstract-only);
  PMID:36115835 (full text).
- UniProt REST (`/uniprotkb/<acc>.json`) to put a gene symbol on every
  protein-binding partner accession, rather than naming partners from memory.
- QuickGO REST for the ISS source (mouse P97714) and term ancestry.

## Decisions worth recording

- **Core function**: alpha1-adrenergic receptor activity (GO:0004937) at the
  plasma membrane, through phospholipase C-activating GPCR signalling and a rise
  in cytosolic calcium, driving vasoconstriction.
- **52 bare GO:0005515 rows removed**, each naming its partner: the syntrophins
  (SNTA1, SNTB1, SNTB2 and the mouse orthologs), scribble, GOPC, LIN7A, CASK,
  DLG1, filamin A, and the 27 PDZ proteins scored in the PMID:36115835
  fragmentomics screen (GRID2IP, LIN7A, CASK, MPDZ, DLG4, APBA1, TJP1, DLG1,
  SNTA1, SNTB1, IL16, SCRIB, DLG2, PDZK1, FRMPD2, MAGI2, NHERF4, LNX2, PATJ,
  LNX1, DLG3, MAGI1, APBA2, GRIP2, GOPC, WHRN, GRIP1). The scaffold biology is
  unusually important for this gene — without syntrophin and scribble the
  receptor is retained in the ER and non-functional, and syntrophin knockout
  abolishes its blood-pressure effect — so each `reason` says where that
  biology is recorded instead (the plasma membrane and vasoconstriction rows,
  and the partners' own annotations).
- **GO:0042802 identical protein binding kept as non-core** (three rows): the
  obligate homodimer is what lets the receptor leave the ER and carry different
  PDZ partners on its two protomers.
- **GO:0007188 MARK_AS_OVER_ANNOTATED**, as in ADRA1B, and more clearly so here:
  alpha1D activated none of the five reporters in PMID:10820200.
- **PMID:1656955 nomenclature.** The 1991 clone the paper calls "alpha 1A" is
  the gene now named ADRA1D. The TAS rows on it are correctly attached; said so
  in the `reason` and reference review rather than filing a wrong-gene defect.
- **GO:0071880 left UNDECIDED** for the same reason as in the other two alpha1
  reviews (see Limits).

## Limits

- The PANTHER tree could not be fetched (PANTHER data unreachable), so the
  GO:0071880 IBA row from the beta-adrenergic-seeded node PTN001205212 is left
  UNDECIDED with a `propagation_review`. Unresolved.
- Most of the interaction and pharmacology papers are abstract-only in the
  cache; each affected `reason` says so.
- reactome.org is unreachable; six Reactome titles were filled from the
  repository's committed cache, and R-HSA-390641, R-HSA-9617370 and
  R-HSA-9623384 still read "TODO: Fetch title".
- PMID:8024574, one of the catecholamine-binding papers UniProt cites, is not in
  the publication cache and is not cited by any annotation row; it is recorded
  in the reference review only.
- No `NEW` rows proposed. A case could be made for an endoplasmic-reticulum
  retention or a protein-complex term for the signalosome, but the evidence is
  about what happens when the scaffold is missing, which is not a location or
  activity claim about the wild-type receptor.
