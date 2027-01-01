# FCN3 (human, UniProt O75636) — review notes

Curation journal for `FCN3-ai-review.yaml`. Status DRAFT. Reviewed 2026-12-22. All 46 GOA rows reviewed;
rows sharing a term share a verdict. No NEW rows.

## What the gene is

- Ficolin-3 (H-ficolin, Hakata antigen), serum lectin [source: PMID:9694814 "Purified Hakata antigen sustained lectin activity, showing affinity with GalNAc, GlcNAc, D-fucose as mono/oligosaccharide, and lipopolysaccharides from Salmonella typhimurium and Salmonella minnesota."]; weak on glycan arrays [source: PMID:20032467 "No significant binding of H-ficolin to any of the 377 glycans probed could be detected, providing further evidence for its poor lectin activity."].
- Lectin pathway initiator with MASPs [source: PMID:11907111 "These results indicate that H-ficolin is a second ficolin which is associated with MASPs and sMAP, and which activates the lectin pathway."] [source: PMID:26133042 "Moreover, recognition led to lectin complement pathway activation and enhanced fungal association with A549 cells."].
- Main serum partner of MASP-3 and MAP-1 [PMID:19939495; PMID:21035894].
- Lectin-independent anti-influenza activity [source: PMID:22851708 "Inhibition of IAV did not involve the calcium-dependent lectin activity of H-ficolin."].

## Sources read

- `FCN3-uniprot.txt`: FUNCTION, SUBUNIT, SUBCELLULAR LOCATION, TISSUE SPECIFICITY, DISEASE (FCN3D).
- All 15 GOA PMIDs, in the working tree. Full text cached for PMID:17215869, 22851708, 22854970 and 26133042.
  PMID:22851708 full text read for the C4 fixation (Fig. 10) and the viral M-RNA read-out (Fig. 6).
- Reactome cached R-HSA-166726, 166753, 166792 (titles filled); R-HSA-2855077 not cached, reactome.org blocked.
- QuickGO: definitions of GO:0045071, GO:0051607, GO:1902679, GO:0043654; GO:0030246 and GO:0097367 are separate
  branches (neither entails the other).

## PubMed searches (MCP)

- `ficolin-3 deficiency FCN3` → 29 hits (first five 31044336, 22226667, 18261799, 40340734, 19535802); none
  cached, none quoted. Disease statement in the description rests on the UniProt DISEASE line.

## Decisions

- Lectin pathway (IBA + 2 IDA): ACCEPT; complement activation (IDA, PMID:22851708): MODIFY → lectin pathway
  (C4 fixation by the H-ficolin/MASP-2 complex).
- PRR activity (IDA), carbohydrate binding (TAS), carbohydrate derivative binding (IBA, IDA): ACCEPT.
- Serine-type endopeptidase complex (IDA), symbiont cell surface (IDA), extracellular region (7 rows): ACCEPT.
- Cell surface (EXP, IEA) and external side of PM (ComplexPortal NAS): MODIFY → symbiont cell surface.
- Negative regulation of RNA biosynthetic process (IDA): MODIFY → negative regulation of viral genome replication
  (GO:0045071), with a PROBABLE WRONG_TERM source defect to UniProt; the RNA measured is viral.
- Proteolysis (ComplexPortal) and cell-surface PRR signalling (ComplexPortal NAS): MARK_AS_OVER_ANNOTATED.
- Antigen binding (IBA, IDA), signaling receptor binding (IBA), ECM (IBA), apoptotic cell recognition,
  anti-influenza rows (symbiont invasion IMP, defence response to virus IDA), opsonization regulation, blood
  microparticle (HDA): KEEP_AS_NON_CORE.
- Bare protein binding (14 IPI): REMOVE; partners MASP1 products (MASP-1, MASP-3, MAP-1; 7 rows), MASP-2, CR1,
  FCN2 (x2), FN1, M. tuberculosis Ag85A/Ag85B.

## Limits

- No provider deep research; PANTHER data unreachable, so `just phylo` not run and no IBA overruled.
