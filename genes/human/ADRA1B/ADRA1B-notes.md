# ADRA1B (alpha-1B adrenergic receptor) — review notes

Reviewed 2026-12-23. Status DRAFT. 48 existing annotations, all reviewed.

## Sources used

- `ADRA1B-uniprot.txt` (UniProtKB P35368). Curated FUNCTION (Gq/G11 coupling and
  the phosphatidylinositol-calcium pathway, catecholamine ligands, the nuclear
  ADRA1B/ADRA1A heterooligomer, the CAVIN4 interaction) and SUBCELLULAR LOCATION
  with its Note.
- Cached publications: PMID:37563160 (full text — the alpha1A structure paper,
  which also engineers the alpha1B mutants behind this gene's IMP row),
  PMID:22120526 and PMID:18802028 (full text), PMID:24567387, PMID:1328250,
  PMID:2154750, PMID:10820200 (abstract-only).
- QuickGO REST for the ISS sources (rat P18841, mouse P97717) and for term
  ancestry (GO:0070374 under GO:0043410; GO:0031965 under GO:0005634).
- PubMed eutils for the uncached rodent source paper PMID:10493741 (Bergmann
  glia alpha1-receptor calcium signalling).

## Decisions worth recording

- **Core function**: alpha1-adrenergic receptor activity (GO:0004937) at the
  plasma membrane and nuclear membrane, through phospholipase C-activating GPCR
  signalling and a rise in cytosolic calcium.
- **GO:0007188 (adenylate cyclase-modulating GPCR signalling)
  MARK_AS_OVER_ANNOTATED.** The TAS rests on PMID:10820200, which measured a CRE
  *luciferase reporter*, not adenylate cyclase; in that study CRE activation was
  potentiated — not blocked — by PKC, MEK and PI3K inhibition, so the reporter
  is being driven by kinases downstream of Gq, and alpha1B's effects on all five
  reporters were small. Reading it as adenylate cyclase modulation over-reads
  the experiment. ADRA1D carries the same row and is treated the same way.
- **GO:0005634 nucleus → MODIFY to GO:0031965**; **GO:0043410 → MODIFY to
  GO:0070374** (ERK1/2-specific evidence). Same calls as ADRA1A.
- **GO:0006937, GO:0019229 and GO:0055117 kept as non-core, not TOO_GENERAL.**
  Unlike ADRA1A, this review asserts no more specific contraction or
  vasoconstriction term, so these InterPro-derived rows are the only statement
  of those claims and the broad term stands.
- **GO:0007186 TAS from PMID:2154750** (a chromosome-mapping paper) accepted: a
  TAS needs an author statement, and that paper states the adrenergic receptors
  are G protein-coupled; the claim is independently supported. Said so in the
  row's `reason` and in the reference review rather than faulting the curator.
- **GO:0005515 (CAVIN4) removed** under the protein-binding policy.
- **GO:0071880 left UNDECIDED** for the same reason as in ADRA1A (see Limits).

## Limits

- The PANTHER tree could not be fetched (PANTHER data unreachable), so the
  GO:0071880 IBA row from the beta-adrenergic-seeded node PTN001205212 is left
  UNDECIDED with a `propagation_review` rather than overruled. Unresolved; it
  wants `just phylo human ADRA1B` where the PANTHER release is available.
- PMID:1328250, PMID:2154750, PMID:10820200 and PMID:24567387 are abstract-only
  in the cache.
- reactome.org is unreachable; six Reactome titles were filled from the
  repository's committed cache, and R-HSA-390641, R-HSA-9617370 and
  R-HSA-9623384 still read "TODO: Fetch title".
- No `NEW` rows proposed.
