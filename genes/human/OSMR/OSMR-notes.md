# OSMR (human, UniProt Q99650) — review notes

Reviewed 2026-12-23. Status DRAFT. All 44 GOA rows reviewed; rows sharing a term share a verdict.

## What the gene is

OSMRbeta, the shared signalling chain of the type II oncostatin M receptor (with gp130) and of the
interleukin-31 receptor (with IL31RA)
[source: file:human/OSMR/OSMR-uniprot.txt "Functions as a shared membrane-bound signal-transducing subunit in two distinct receptor complexes, the type II OSM receptor (heterodimer composed of OSMR and IL6ST) and the IL31 receptor complex (heterodimer composed of OSMR and IL31RA) which respectively bind OSM and IL31"]
[source: PMID:8999038 "We have cloned and characterized an alternative subunit (OSMRbeta) for an OSM receptor complex (a heterodimer of gp130 and OSMRbeta) that is activated by OSM but not by LIF."].

## Sources and limits

- `OSMR-uniprot.txt`: FUNCTION, SUBUNIT, INTERACTION, SUBCELLULAR LOCATION, ALTERNATIVE PRODUCTS,
  TISSUE SPECIFICITY, INDUCTION, the WSXWS and box 1 DOMAIN notes, and the DISEASE block (primary
  localized cutaneous amyloidosis).
- Cached publications for all 10 GOA PMIDs. Full text is cached for PMID:21912637, PMID:32296183 and
  PMID:39532904; the rest are abstract-only, which each `reference_review` states.
- Four Reactome events (R-HSA-448660, R-HSA-6783524, R-HSA-6783552, R-HSA-6784204) read with
  `git show` (reactome/ is outside the sparse checkout), so they are not quoted; titles were filled
  from the cached display names.
- QuickGO: term records and ancestor queries for GO:0005900, GO:0140370, GO:0043235, GO:0019221 and
  GO:0034097. Two calls rest on them: GO:0140370 is a descendant of GO:0043235 (so the receptor-complex
  IBA row is TOO_GENERAL against the asserted complex term) and GO:0019221 is a descendant of
  GO:0034097 (so the response-to-cytokine row is TOO_GENERAL).
- No PANTHER/phylo extract (PANTHER data unreachable), so no IBA row is overruled, including the
  ciliary neurotrophic factor receptor binding row, which is kept as non-core with the doubt recorded.
- No provider deep research.

## Decisions

- Core: oncostatin-M receptor activity (contributes_to) in the oncostatin-M-mediated signalling
  pathway as part of the type II receptor complex, and coreceptor activity in IL-31 signalling; plasma
  membrane.
- The three `GO:0005900` rows ACCEPT. GO defines GO:0005900 as gp130 with OSMR-beta, so the term fits
  OSMR as defined; only its label, "type I", is the reverse of the literature (which calls gp130-OSMR
  the type II receptor), and GO:0140370 "type II" is defined as gp130 with LIFR. An earlier draft
  repointed these rows to GO:0140370 by label; that would have put OSMR in the LIFR complex, so it was
  dropped. The label swap is filed against GOC in the gp130 GO-CAM reviews and raised as a suggested
  question here.
- The 12 bare `GO:0005515` rows REMOVE under the protein-binding policy, partners named (IL6ST, JAK1,
  LHX2, SLC10A6, SGTB, GPRC5D, UBQLN2, NDUFS1, NDUFS2, HSPA9, ATP5IF1).
- `GO:0016020` membrane, `GO:0034097` response to cytokine and `GO:0043235` signaling receptor complex
  TOO_GENERAL against the specific terms asserted here.
- `GO:0005127` ciliary neurotrophic factor receptor binding KEEP_AS_NON_CORE. The PAINT node is shared
  with LIFR, which does belong to the CNTF receptor, and OSMR is recorded only in the type II OSM and
  IL-31 receptors; but with the tree unreachable the node placement could not be checked, so the row is
  kept, with the doubt in `reason` and a suggested question rather than an overruling.
- `GO:0019838` growth factor binding, `GO:0016324` apical plasma membrane, `GO:0009897` external side,
  `GO:0002675` acute inflammatory response and `GO:0008284` proliferation KEEP_AS_NON_CORE.
- One source defect recorded (the type I/type II complex mix-up).
