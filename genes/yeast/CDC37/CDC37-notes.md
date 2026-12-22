# CDC37 curation notes

## 2026-09-02 Update: fixed non-verbatim reference quotes

Audited the existing `CDC37-ai-review.yaml` for oversights. The biology/annotation
review itself is sound and well-supported (kinase-directed Hsp90 co-chaperone core
function, ACCEPT/MODIFY/KEEP_AS_NON_CORE calls all consistent with the literature),
but `just validate` / `ai-gene-review validate --verbose --terms` reported two
blocking ERRORs: the `references[].findings[].supporting_text` entries for
PMID:17242065 were not verbatim substrings of the cached publication text.

- The first finding quoted "Analysis of 65 Saccharomyces cerevisiae protein kinases
  showed that 51 had decreased abundance..." but the actual sentence in
  `publications/PMID_17242065.md` is "Analysis of 65 Saccharomyces cerevisiae
  protein kinases (approximately 50% of the kinome) **in a cdc37 mutant strain**
  showed that 51 had decreased abundance compared with levels in the wild-type
  strain." [PMID:17242065 "in a cdc37 mutant strain showed that 51 had decreased
  abundance compared with levels in the wild-type strain."] — trimmed the quote to
  a verbatim substring rather than paraphrasing across the omitted clause.
- The second finding quoted "Results from pulse-labeling studies..." but the actual
  text reads "Results from **our** pulse-labeling studies showed that Cdc37 protects
  nascent kinase chains from rapid degradation shortly after synthesis."
  [PMID:17242065 "Results from our pulse-labeling studies showed that Cdc37 protects
  nascent kinase chains from rapid degradation shortly after synthesis."] — added
  the missing word "our" to restore the exact quote.

No changes were made to any `action`, term id, or the `description`/`core_functions`
content — this is a citation-accuracy fix only. Confirmed `validate --verbose --terms`
now passes (0 errors) and `validate-goa` passes.

## 2026-09-03 Update: completed the verbatim-quote pass (PR review follow-up)

Review feedback on PR #2931 correctly noted that the first pass fixed only the two
quotes that errored, leaving the same paraphrase-by-elision defect elsewhere in the
same `references:` block, and that one of the applied fixes trimmed away the
evidence it was meant to carry. Four further citation-accuracy edits, no changes to
any `action`, term id, `description`, or `core_functions`:

- `references[PMID:17220467].findings[0]` quoted "Levels of the MAPKs Hog1p and
  Slt2p in cells are reduced in a cdc37-S14A mutant, and downstream responses…",
  silently dropping "(Mpk1p)" and "consequently". This only warned rather than
  errored because `full_text_available: false` downgrades abstract-only caches, but
  the abstract *is* cached and the quote was checkably wrong. Replaced with the
  exact text [PMID:17220467 "levels of the MAPKs Hog1p and Slt2p (Mpk1p) in cells
  are reduced in a cdc37-S14A mutant, and consequently downstream responses mediated
  by Hog1p and Slt2p are compromised."] — the same string already used verbatim in
  the `supported_by` block for GO:0000165.
- `references[PMID:17242065].findings[0]` had been trimmed to "in a cdc37 mutant
  strain showed that 51 had decreased abundance compared with levels in the
  wild-type strain." — verbatim, but with the grammatical subject removed, so "51"
  had no denominator and the quote no longer supported the statement "Cdc37 broadly
  stabilizes the yeast kinome". `PMID_17242065.md` has `full_text_available: true`,
  and the Results section states the same finding as a self-contained sentence, so
  used that instead [PMID:17242065 "Of the 65 kinases assayed, 51 displayed reduced
  steady-state levels by at least twofold in the cdc37S14A mutant strain compared
  with the wild type."]. This restores the 51-of-65 (~50% of the kinome) figure and
  avoids the line-break artifact in the abstract's "protein kinases ( \napproximately
  50% of the kinome)".
- Two terminal-period truncations in `supported_by` quotes for PMID:17220467, where
  a period had been substituted for the truncated remainder of the sentence:
  GO:0071474 (`cellular hyperosmotic response`, IMP) now quotes the whole sentence
  [PMID:17220467 "Mutation of the phosphorylation site Ser14 in Cdc37p renders cells
  sensitive to osmotic stress and cell wall perturbation by calcofluor white."], and
  GO:0038066 (`p38MAPK cascade`, IPI) drops the added period [PMID:17220467 "Hog1p
  and Slt2p both interact in a complex with Cdc37p in vivo"], the source continuing
  ", something that has not been reported previously."

`just validate yeast CDC37` now reports ✓ Valid with a single warning, down from two:
the supporting-text warning for PMID:17220467 is gone. The remaining warning
(`existing_annotations[4].review.propagation_review` missing structured metadata on
an IBA/MODIFY annotation) is pre-existing and out of scope for a citation-accuracy
PR.

## 2026-10-01 Update: current GOA and PAINT alignment

- Forced a current GOA and UniProt refresh. `CDC37-goa.tsv` is 19 lines, which is
  1 header line plus 18 annotation rows, and those 18 rows map one-to-one onto the
  18 live review signatures. (An earlier version of this note read the 19 lines as
  19 annotations and explained the gap as the live `PMID:15766533` `GO:0005515` row
  collapsing two Hsp90 supporting entities into one signature. That was wrong: the
  row appears exactly once, with the single `WITH/FROM` entity `UniProtKB:P02829`,
  and no collapse takes place.)
- Current PTHR12800 PAINT retains `GO:0006457` protein folding,
  `GO:0031072` heat shock protein binding, and `GO:0050821` protein
  stabilization on `PTN000980613`, adds `GO:1990565` HSP90-CDC37 chaperone
  complex to that node, and no longer carries the older `GO:0005737` cytoplasm,
  `GO:0051082` unfolded protein binding, or `GO:0051087` protein-folding
  chaperone binding assertions.
- Accepted the new `GO:1990565` complex-membership IBA and the live SGD
  `PMID:9242486` `GO:0140597` protein carrier activity row. The latter is now
  the best replacement for both stale `GO:0051082` rows.
- Marked the old UniProt keyword `GO:0051301`, stale IntAct
  `PMID:16554755` and `PMID:19536198` `GO:0005515` rows, and the three
  stale/obsolete IBA rows as retired historical assertions.
- Searched 2025-2026 PubMed and the web for yeast CDC37/Cdc37 literature.
  `PMID:40902971` adds a phosphosite-mutant Cdc37 code collection and stress
  phenotyping resource but does not require a new GO assertion beyond the
  existing stress-response pathway rows.

## 2026-12-22 — PR review follow-up (shepherd)

- **`GO:0140597` over `GO:0044183`/`GO:0140309`, argued explicitly.** Both
  `GO:0051082` MODIFY reasons now say why the replacement is better and not only
  that SGD uses it. The short version: SGD repointed the identical `PMID:9242486`
  IDA to `GO:0140597` on 2026-05-06 (`CDC37-goa.tsv`), postdating the
  `projects/UNFOLDED_PROTEIN_BINDING.md` audit; `GO:0044183` protein folding
  chaperone asserts foldase activity that this very experiment excludes (Cdc37
  holds denatured beta-galactosidase "without reactivating it"), and the project
  page's `GO:0044183` carve-out is conditioned on a curator-asserted `GO:0042026`
  protein refolding IDA that CDC37 does not carry (0 occurrences in
  `CDC37-goa.tsv`); `GO:0140309` unfolded protein holdase activity fits the holding
  behaviour but not the kinase-specific hand-off to Hsp90.
- **Follow-up for a status PR (do not fix from a content PR).**
  `projects/UNFOLDED_PROTEIN_BINDING.md:591` still records
  `| CDC37 | S. cerevisiae | P06101 | 23 | OVER_ANNOTATED | HSP90 co-chaperone |`.
  That verdict predates SGD's repointing and now contradicts this review and live
  GOA. It should become `MODIFY → GO:0140597` in a separate status PR, with a note
  that the HSP90-co-chaperone decision rule at `:116-117` has a third outcome
  (carrier activity) besides OVER_ANNOTATED and the `GO:0044183` carve-out.
- **`GO:0031072` is not a descendant of `GO:0051087`.** Checked live (QuickGO):
  `GO:0031072` ancestors are `GO:0005515`, `GO:0005488`, `GO:0003674` only, so the
  two are siblings under protein binding. The "more specific" wording in the
  `GO:0051087` MODIFY reason is dropped and the replacement is stated as the lateral
  correction it is; the PAINT-based rationale is unchanged and still carries the row.
- **`GO:0140597` label settled against a live service.** QuickGO and OLS both return
  **protein carrier activity**, non-obsolete, molecular_function. So
  `cache/ontologies/go.tsv` is right and `cache/go/terms.csv` ("protein carrier
  chaperone", fetched 2026-05-08) is the stale one. The labels in this review are
  correct as written; the cache split is corpus-wide and belongs to a cache refresh
  PR, not here.
- **`CDC37-ai-review.html` restored from `main`** and dropped from the diff, per the
  rule against staging re-rendered copies of still-tracked HTML.
