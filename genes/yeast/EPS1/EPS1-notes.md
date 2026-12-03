# EPS1 curation notes

## 2026-10-01 current-GOA / IBA review

- Refreshed EPS1 from current UniProt/GOA before editing. Current GOA has 15
  live rows after the header; the refresh materialized three additional
  partner-specific `GO:0005515 protein binding` rows from PMID:16002399 and a
  broad ARBA `GO:0005783 endoplasmic reticulum` row.
- Checked the current PAINT export cached in `.cache/panther/IBD.gaf`. All
  three EPS1 IBA rows descend from `PANTHER:PTN005231188`, which carries
  `GO:0003756 protein disulfide isomerase activity`, `GO:0005783 endoplasmic
  reticulum`, and `GO:0006457 protein folding`.
- The IBA rows are consistent with Eps1's placement in `PTHR45672` and with
  direct yeast evidence for an ER-membrane PDI-family ERAD factor. I retained
  all three and recorded `NO_FAILURE_CORE` propagation reviews against the
  PAINT node rather than treating the individual source genes as pairwise
  donors.
- The refreshed GOA no longer emits the earlier ARBA cytoplasm and endomembrane
  rows, the broad UniProt keyword `GO:0016853 isomerase activity`, or the
  obsolete direct `GO:0051082 unfolded protein binding` row. I preserved all
  four as retired rows.
- All current `GO:0005515 protein binding` rows from PMID:16002399 were
  changed to `REMOVE`. The interactions with PDI/chaperone partners are
  biologically meaningful, but the root protein-binding term adds no specific
  molecular-function information.
- Fetched full text for PMID:25437863 after the literature search surfaced the
  2014 Eps1p structural paper. The structures support retaining PDI-family
  chemistry with a noncanonical-mechanism caveat; they do not justify an
  additional GO row.

## 2026-10-05 PR #3748 reviewer follow-up

- Changed the broad `GO:0006457 protein folding` IBA from `ACCEPT` to
  `KEEP_AS_NON_CORE` and marked the PAINT propagation as `NO_FAILURE_NON_CORE`;
  the row is defensible for a membrane ER quality-control chaperone but
  overstates the core process if read as generic oxidative protein folding.
- Changed `GO:0019153 glutathione-dependent protein disulfide reductase
  activity` from `REMOVE` to `UNDECIDED`. The cached PMID:16002399 abstract
  says the reductive activities were measured in an earlier paper, while the
  Eps1p-specific "undetectable" result visible in the cache refers to oxidative
  refolding rather than to the glutathione-dependent reductase assay behind the
  SGD IDA row.
- Moved the core molecular function to the more specific `GO:0044183 protein
  folding chaperone`, updated stale `GO:0036503` labels to `ERAD quality
  control pathway`, and kept EPS1's core biological process focused on
  substrate-specific ERAD rather than broad `GO:0006457 protein folding`.
- Recorded the tension in PMID:11157982: its CXXC genetic result supports
  retaining SGD's PDI-activity IMP row, but its broad PDI-paralog deletion
  assays showed no significant effect on ER-associated degradation, so EPS1's
  ERAD evidence still rests on the Pma1-D378N substrate-recognition work.

## 2026-12-03 PR #3748 reviewer follow-up (PR Shepherd)

Addresses 🟡 1-3 and 🔵 4 of the second review.

- **🟡 1: `GO:0044183` is no longer asserted anywhere.** It was the sole core
  molecular function while its only anchor was `proposed_replacement_terms` on
  a `retired: true` row — no annotation route — and it contradicted the
  completed unfolded-protein-binding audit, which records this protein as
  `| EPS1 | S. cerevisiae | P40557 | 15 | OVER_ANNOTATED | ER QC factor |` and
  groups it with the ER quality-control sensors whose decision rule is REMOVE
  or MARK_AS_OVER_ANNOTATED with no replacement. The CPR6/CPR7 carve-out that
  does yield `GO:0044183` needs a direct chaperone-activity IDA plus a curated
  `GO:0042026` protein refolding IDA; EPS1 has neither. The in-PR evidence
  points the same way: PMID:16002399 reports Eps1p oxidative refolding
  undetectable, its one chaperone sentence is abstract-only and never names the
  assay (so it cannot separate foldase from holdase, which is exactly what
  `GO:0044183` turns on), and PMID:25437863 finds the Trx2 Cys-X-X-Cys buried
  with a trans proline. Route (b) of the review was taken: the retired
  `GO:0051082` row is now `MARK_AS_OVER_ANNOTATED` with no replacement, and the
  foldase/holdase/sensor question moved to `suggested_questions`. The audit's
  earmarked "misfolded protein sensor activity" NTR was considered and not
  proposed here — requesting a term for a whole frozen class is a project-level
  decision, not a per-gene one, and that is said in the question.
- **🟡 1 and 🟡 2 together: the core molecular function is now
  `GO:0003756`**, which is what the live rows support (IBA, IEA, IMP) and what
  the reviewer twice said belongs there. The core-function description states
  the narrow reading explicitly: the Trx1 CPHC motif is catalytically competent
  by structure [PMID:25437863, "These features are major contributors to the
  dithiol/disulfide exchange mechanism, and their presence suggests that the
  Eps1p Trx1 domain is catalytically active."], Cys60 of that motif is
  specifically required to engage substrate, and no isomerase or oxidase
  turnover has been measured for Eps1 on a native folding substrate
  [file:yeast/EPS1/EPS1-deep-research-falcon.md, "Evidence supports a
  **noncanonical PDI-family role in substrate recognition/ERAD targeting**,
  with limited direct evidence for broad oxidase/isomerase activity on native
  folding substrates"]. The three `GO:0003756` `ACCEPT` reasons were rewritten
  so none of them now hedges toward non-core while the action says core.
- **🟡 3: the three Falcon `supporting_text` values are verbatim.** They had
  been paraphrases narrating what the report concludes, which carries no
  evidence and was invisible to this branch's validator (it predates
  `local_source_text.py`, so `file:` quotes got no check at all). The report's
  own sentences are quoted instead, including the one the reviewer pointed at,
  which cuts toward this review's reading rather than away from it.
- **🔵 4: `GO:0035437` adopted.** The `GO:0006621` MODIFY now proposes both
  `GO:0036503` (the degradation arm) and `GO:0035437 maintenance of protein
  localization in endoplasmic reticulum` (the retention arm), which keeps the
  real retention result — [PMID:10545109, "In an eps1 mutant, both mutant and
  wild-type Pma1 molecules are allowed to travel to the plasma membrane;
  however, normal retention of resident ER proteins Shr3 and Kar2 is not
  perturbed."] — instead of collapsing the row onto a term the gene already
  carries from PMID:12881414. `GO:0035437` states ER retention without the
  lumenal implication that makes `GO:0006621` wrong for a polytopic membrane
  substrate; verified live and non-obsolete via OLS.
- **🔵 5 (branch `CONFLICTING`) not addressed here.** Merging `main` into the
  branch is outside the actions available for a CHANGES_REQUESTED PR in this
  pass; the conflict is in `EPS1-ai-review.yaml` and the two shared
  `IBA_REVIEW` progress files, and the YAML side needs a decision about main's
  `GO:0051082` handling, which is the subject of 🟡 1 above.
