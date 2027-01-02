# Bosd2 — curation notes (ALLERGENS backlog, mammalian inhalant cohort)

Bos d 2, major cattle dander lipocalin; probable pheromone carrier; ACCEPT odorant binding+extracellular; over-annotated generic small molecule binding; NEW pheromone binding.

## 2026-12-22 — re-review (second look, no prior history record)

Re-read every GOA row against the PANTHER 19.0 tree (`just phylo BOVIN Bosd2`), the
UniProt record and the primary structure paper.

- **Withdrew the proposed NEW `GO:0005550` pheromone binding.** Its whole basis was
  UniProt's FUNCTION line "Probable pheromone carrier.", which carries *no* evidence tag
  and cites no publication. No ligand has ever been identified for Bos d 2 and no binding
  assay has been published for it. The 1.8 A structure shows only
  [source: PMID:9891000 "There is a flat small cavity inside the Bos d 2 protein core suitable for ligand binding"],
  with no ligand bound. Core MF is now `GO:0005549` odorant binding.
- **Odorant binding IBA read on the tree.** IBD node PTN000152955 is a speciation node at
  Eutheria (30 leaves, 3 subfamilies: 23 rodent OBP1A-related, 5 Bos d 2, 2 probasin). The
  two seeds (rat P08937 Obp1f, mouse Q9D3H2 Obp1a) both lie in a Murinae branch two steps
  below the node and **Bos d 2 is outside that clade**, at 29% identity to the nearest
  seed. Kept ACCEPT: no evidence of loss or cavity degeneration, and the alternative
  (moving the node down) would strip the annotation on no evidence. The uncertainty is
  recorded in the row's `reason` and as the family review's UNRESOLVED verdict on that node.
- **`GO:0036094` relabelled** MARK_AS_OVER_ANNOTATED → KEEP_AS_NON_CORE: the term is true
  (the structure shows a real cavity), and `TOO_GENERAL` is not available because
  `GO:0005549` is *not* a GO descendant of `GO:0036094` (checked via QuickGO ancestors).
- Bos d 2 is the one protein of the seven-gene cohort with **no ligand data at all**;
  recorded as a BIOLOGY knowledge gap with a GC-MS/displacement experiment.
