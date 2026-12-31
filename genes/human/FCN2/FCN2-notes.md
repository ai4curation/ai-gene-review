# FCN2 (human, UniProt Q15485) — review notes

Curation journal for `FCN2-ai-review.yaml`. Status DRAFT. Reviewed 2026-12-22. All 47 GOA rows reviewed;
rows sharing a term share a verdict. No NEW rows.

## What the gene is

- Ficolin-2 (L-ficolin, P35, hucolin): liver-made serum lectin [source: PMID:8576206 "We report here a novel Ca(2+)-dependent and GlcNAc-binding lectin consisting of subunits of 35 kDa (P35) with a collagen-like sequence."].
- Activates the lectin pathway with MASPs [source: PMID:10679061 "The ficolin/P35-MASPs-sMAP complex that was bound to Salmonella typhimurium activated complement."], on lipoteichoic acid [source: PMID:14707097 "This report shows that L-ficolin specifically binds to lipoteichoic acid (LTA), a cell wall component found in all Gram-positive bacteria."], phosphocholine of pneumococcal teichoic acid [source: PMID:25344472 "Competition studies and direct interaction measurements by surface plasmon resonance identified PCho as a novel L-ficolin ligand."] and
  apoptotic cells [source: PMID:15804047 "We conclude that L-ficolin, in addition to MBL, recognizes apoptotic cells and activates complement via the lectin pathway."].
- Opsonin [source: PMID:8576206 "P35 enhanced phagocytosis of Salmonella typhimurium by neutrophils, suggesting an opsonic effect via the collagen region."].

## Sources read

- `FCN2-uniprot.txt`: FUNCTION, SUBUNIT, SUBCELLULAR LOCATION (secreted; pathogen surface), TISSUE SPECIFICITY
  (liver, plasma), DOMAIN.
- All 18 GOA PMIDs, in the working tree. Full text cached only for PMID:17215869 and PMID:19632990.
- Reactome cached R-HSA-166726, 166753, 166792 (titles filled); R-HSA-2855054 not cached, reactome.org blocked.
- QuickGO: GO:0070892 is_a GO:0038187; GO:2001065 mannan binding is under carbohydrate binding, not
  carbohydrate derivative binding; GO:0043394 proteoglycan binding is under GO:0097367.

## PubMed searches (MCP)

- `L-ficolin mannan binding specificity` → 33 hits; first six listed (12421953, 16189649, 21327568, 38749532,
  21226765, 14748705). Only 12421953 is cached and it says nothing about mannan. No evidence found for mannan
  or proteoglycan binding by ficolin-2, so those rows stay UNDECIDED with a full-text request on PMID:8576206.

## Decisions

- Lectin pathway (IBA + 3 IDA): ACCEPT. PRR activity (2 IDA) and LTA immune receptor activity (IDA): ACCEPT, core.
- Carbohydrate derivative binding (IBA, IDA): ACCEPT (no more specific binding term supported on its rows).
- Calcium-dependent protein binding to MASP-1 and MASP-2 (IPI): ACCEPT. Serine-type endopeptidase complex: ACCEPT.
- Extracellular region (7 rows), symbiont cell surface (IDA): ACCEPT.
- Cell surface (EXP, IEA) and external side of PM (ComplexPortal NAS): MODIFY → symbiont cell surface; the
  surfaces bound are bacterial.
- Proteolysis (ComplexPortal IDA): MARK_AS_OVER_ANNOTATED (MASPs cleave). Cell-surface PRR signalling
  (ComplexPortal NAS): MARK_AS_OVER_ANNOTATED (soluble lectin, no receptor signalling shown).
- Antigen binding (IBA, IDA), signaling receptor binding (IBA; CR1, CD91), ECM (IBA), opsonization and its
  positive regulation, defence responses to Gram-negative/positive bacteria, apoptotic cell recognition,
  exosome and blood microparticle (HDA): KEEP_AS_NON_CORE.
- Bare protein binding (9 IPI): REMOVE; partners PTX3 (x2), MASP-3, LRP1, CR1, FCN3 (x2), M. tuberculosis Ag85A
  and Ag85B. PMID:21490156's abstract is about M-ficolin/PTX3; not accused, removed on policy only.
- Mannan binding and proteoglycan binding (IDA, PMID:8576206): UNDECIDED; the abstract shows only GlcNAc binding.

## Limits

- No provider deep research; PANTHER data unreachable, so `just phylo` not run and no IBA overruled.
