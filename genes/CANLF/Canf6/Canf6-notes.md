# Can f 6 (dog lipocalin allergen, UniProt H2B3G5) — curation notes
ALLERGENS backlog (alias Canf6). Secreted odorant-binding lipocalin; cross-reactive
with cat Fel d 4 and horse Equ c 1 [PMID:22515174]. Found in dog saliva [source: PMID:23464525 "while Can f 2 and Can f 6"]. IEDB: 5 epitopes, IgE+.
Curation: ACCEPT odorant binding + extracellular region (incl. IDA from saliva proteomics);
MARK_AS_OVER_ANNOTATED generic small molecule binding. Core: odorant binding lipocalin.

## 2026-12-22 — re-review (second look, no prior history record)

- **Direct ligand evidence added.** Janssen-Weets et al. assayed recombinant Can f 6
  (H2B3G5 in their methods) and found binding of the model odorant IBMP and other small
  ring structures
  [source: PMID:35991307 "Fel d 4 and Can f 6 also showed a high binding affinity to this compound and especially bound small rigid ring structures as 2-isobutyl-3-methoxypyrazine (IBMP), a model odorant used in several ligand-binding studies"].
  The authors' own caveat is recorded in the rows: 1-NPN binds Can f 6 weakly (Kd 34.9
  microM), the competition curves did not saturate and the Ki values are flagged imprecise.
- Added PMID:31525203 (second structure) for the **histidine cap** at the pocket entrance,
  in place of the tyrosine usual in the family — a concrete ligand-selectivity question.
- **Fixed both IDA rows.** The PMID:23464525 row quoted the fragment "while Can f 2 and
  Can f 6", which matched the cached text but asserted nothing; replaced with
  [source: PMID:23464525 "We show the presence of Can f 1, Can f 2, Can f 3 and Can f 6 in dog saliva by LC-MS/MS analysis."].
  The PMID:22515174 row had **no** `supported_by`; it now cites UniProt's ECO:0000269
  dander-expression line, with the nuance noted that UniProt tags that paper's
  SUBCELLULAR LOCATION as ECO:0000305 while tagging dander/saliva expression ECO:0000269.
  Not treated as a reason to doubt the IDA (CLAUDE.md: do not overrule curators from an
  abstract), and the location is independently established by PMID:23464525.
- Can f 6 is itself a seed of the extracellular PAINT node PTN001350062. Per CLAUDE.md that
  is expected and **not** circular; stated positively in the row.
