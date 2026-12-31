# TAAR1 (trace amine-associated receptor 1) — review notes

Reviewed 2026-12-23. Status DRAFT. 46 existing annotations, all reviewed.

## Sources used

- `TAAR1-uniprot.txt` (UniProtKB Q96RJ0). The FUNCTION block is curated from
  nine papers with `ECO:0000269` evidence and sets out the ligand-dependent G
  protein coupling ligand by ligand; the SUBCELLULAR LOCATION block (endomembrane
  system, ER membrane, cell membrane, with the "localizes mainly
  intracellularly" note) is the basis of the location calls. Family membership
  from InterPro IPR009132 (TAAR_fam), IPR009133 (TAAR1), IPR050569 (TAAR) and
  PANTHER PTHR24249:SF415.
- Cached publications: PMID:11459929 (abstract), PMID:11723224 (abstract),
  PMID:15718104 (abstract), PMID:37935376 / PMID:37935377 / PMID:37963465
  (abstracts — the three 2023 structure papers), PMID:31399635 (full text),
  PMID:36100653 (full text), PMID:38168118 (full text), PMID:39083597 (full
  text), PMID:12719376 (abstract).
- QuickGO REST: annotation search by reference (`reference=PMID:12719376`) and
  the ontology ancestor service for GO:0001594.

## PubMed / database searches

- QuickGO ontology: GO:0001594 trace-amine receptor activity has GO:0008227
  G protein-coupled amine receptor activity among its ancestors, which is why
  the GO:0008227 row is TOO_GENERAL rather than accepted.
- QuickGO by reference for PMID:12719376 (see the source defect below).
- No provider deep research was run; there is no `-deep-research-*.md` file for
  this gene.

## Decisions worth recording

- **Core function**: trace-amine receptor activity (GO:0001594), acting through
  the adenylate cyclase-activating GPCR signalling pathway (GO:0007189), from
  the endomembrane system and ER membrane.
- **All three coupling pathways accepted.** GO:0007189 (Gs), GO:0007193 (Gi/o)
  and GO:0007200 (Gq/11) are not in conflict: UniProt's curated FUNCTION text,
  from the 2023 structure/signalling papers, assigns each to particular ligands
  (T1AM and beta-PEA to Gs, cadaverine to Gi/o, cyclohexylamine and isoamylamine
  to Gq/11, trimethylamine to all three). Each row's `reason` says so.
- **Location is the unusual part of this gene.** The ER membrane row
  (GO:0005789) is ACCEPTed rather than treated under the "ER: transit is not
  residence" rule, because the imaging in PMID:36100653 shows residence (most
  abundant colocalisation with calreticulin, Golgi-marker pattern indicating
  limited forward trafficking) and PMID:31399635 shows the receptor being
  activated intracellularly in dopamine neurons. The plasma membrane rows are
  kept as non-core: a surface pool exists and recruits G alpha s
  (PMID:36100653), but it is the minor pool.
- **GO:0016020 membrane** is TOO_GENERAL beside those specific membranes.
- **Three GO:0005515 rows removed** (RAMP1 O60894, RAMP2 O60895, RAMP3 O60896,
  all from the PMID:39083597 bead-array screen) under the protein-binding
  policy; partners named in each `reason`. UniProt records the same three
  interactions.
- **Source defect, PMID:12719376 → TAAR1 GO:0007189 (IDA, UniProt).** The
  cached abstract is entirely about XLalphas/ALEX polymorphisms and Gs
  hyperfunction in platelets and fibroblasts and names no trace amine receptor;
  QuickGO shows the same reference supporting GO:0007189 on three GNAS entries
  (P63092, P84996, Q5JWF2). Recorded as `WRONG_REFERENCE`, `CHECK`,
  `SUSPECTED` — a query, not a correction, because the full text was not read
  (CLAUDE.md's 2026-11-16 ruling). The row itself is ACCEPTed with the claim,
  which seven other direct-assay rows carry.

## Limits

- Three of the four 2023 structure papers (PMID:37935376, PMID:37935377,
  PMID:37963465) are abstract-only in the cache, so the ligand-by-ligand
  coupling detail is quoted from UniProt's curated FUNCTION text, which cites
  them, rather than from the papers themselves.
- PMID:11723224's abstract describes the **rat** receptor; UniProt cites it for
  the human protein, so the human rows that reference it were accepted on the
  curator's reading of the full text, with that stated in each `reason` and in
  the reference review.
- reactome.org is unreachable here. Three Reactome titles (R-HSA-379044,
  R-HSA-744886, R-HSA-744887) were filled from the repository's committed
  Reactome cache; R-HSA-391211 is in neither, so its title still reads
  "TODO: Fetch title".
- The PANTHER tree was not fetched (PANTHER data is blocked), so the two IBA
  rows were judged from their node and seed lists plus the gene's own direct
  evidence. Neither is overruled, so no tree citation was required.
