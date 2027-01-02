# Shadow rating: go-annotation 6716 — IPR014042 Glutathione synthase, alpha-helical

## The issue

An InterPro curator's submitter (sjm41) reported that IPR014042 (Glutathione synthase,
alpha-helical) is mapped in interpro2go to both `GO:0004363` glutathione synthase
activity and its `is_a` ancestor `GO:0016874` ligase activity, and asked whether the
ancestor mapping could be removed as redundant. This is a `MAPPING_RULE` issue:
correcting an InterPro2GO mapping, not a gene-specific annotation question.

## Approach taken

Blinding was `PARTIAL`: the worker (claude-opus-5) read the thread as of
2026-12-15T07:29:50Z, by which point an InterPro curator (sarach06) had already replied
agreeing and stating the mapping had been removed (to appear in InterPro release
112.0), and the issue had been closed. The worker's `shadow.md` discloses this plainly
and up front: "the agreement recorded below is not independent of the resolution, and a
rater should discount it accordingly." `saw_prior_work` is `true`: the worker found and
read four existing gene reviews in this repository that already carry the `GO:0016874`
row (SCHPO gsa1, yeast GSH2, rat Gss, human GSS), two of which (gsa1, GSH2) had
independently reached the issue's conclusion — `TOO_GENERAL` — before the issue was
even opened.

What the worker added beyond simply agreeing with the thread:

- Verified the `is_a` chain from `GO:0004363` to `GO:0016874` via oaklib.
- A **sole-source check**: on rat Gss, yeast GSH2 and SCHPO gsa1, the `GO:0016874` row's
  only source is `InterPro:IPR014042` (`GO_REF:0000002`), so those rows go when the
  mapping goes. Human GSS's row is `GO_REF:0000120` with a second, independent source,
  `UniProtKB-KW:KW-0436` (the Ligase keyword) — so removing the InterPro mapping alone
  will **not** clear that row. This is not in the thread at all.
- A **rule-cover check**: four sibling InterPro entries (IPR004887, IPR005615, IPR014049,
  IPR037013) each carry `GO:0004363` and none carries `GO:0016874`, so the specific term
  still reaches the same proteins after the removal.
- A **corpus-wide scan** (`redundant_ancestor_scan.py`) of the whole interpro2go release,
  finding 327 same-aspect `is_a` pairs over 312 entries with the same shape (an entry
  mapped to both a term and its ancestor), separated from 201 `part_of` pairs and 1,144
  cross-aspect pairs that are explicitly **not** redundancy (GO annotation practice keeps
  both an MF row and a BP row).
- A fix to `genes/human/GSS/GSS-ai-review.yaml`: the `GO:0016874` row (and the
  identically-shaped `GO:0000166` row, from a different source) went from `ACCEPT` with a
  reason that argued "While more specific terms exist, this parent term is accurate" —
  the self-contradicting combination `CLAUDE.md` forbids — to `TOO_GENERAL`, with the
  `supported_by` quote swapped from a bare paper title to the UniProt record's curated
  `CC CATALYTIC ACTIVITY` and `FT BINDING` text.
- `projects/INTERPRO/interpro2go.sssom.yaml`: a new removal row for IPR014042 →
  `GO:0016874`.

PR review (#8599) flagged that the first push filed the removal under
`skos:broadMatch`, the set's "retain, demote" predicate used by every other row, rather
than the removal predicate (`skos:exactMatch` + `predicate_modifier: Not`). The worker's
follow-up commit refiled it correctly, widened the removal-class gloss in three places
(the SSSOM header comment, `mapping_set_description`, and `projects/INTERPRO/README.md`)
to say a removal row can be either a wrong mapping or a true-but-redundant one, and added
an EDIT history record. The reviewer bot's second pass confirmed the fix and
spot-checked three other removal rows to confirm the gloss widening did not reclassify
them.

## What upstream did

InterPro curator sarach06 replied on 2026-12-10 (`comment:7591976399`): "I removed
ligase activity from this entry. This will be visible in InterPro release 112.0." The
issue was closed four minutes later. The thread contains no further detail — no mention
of the keyword source on human GSS, no mention of the shape recurring elsewhere in the
mapping file.

I re-fetched `https://current.geneontology.org/ontology/external2go/interpro2go` myself
on 2026-12-19 (four days after the worker's check): it still carries version date
`2026/07/06 18:13:03` and still lists all four IPR014042 rows, including
`> GO:ligase activity ; GO:0016874`. The curator's stated fix has not yet propagated to
a release this check can see, so downstream is `PENDING_RELEASE`.

## Verification performed

- **Ontology chain.** QuickGO `ancestors?relations=is_a` for `GO:0004363` returns
  `GO:0016879`, `GO:0016881`, `GO:0016874` among its is_a ancestors — matches.
- **Sole-source / dual-source claims.** Grepped the cached `*-goa.tsv` for all four genes:
  rat Gss, yeast GSH2 and SCHPO gsa1 carry `GO:0016874` under `GO_REF:0000002` with
  `InterPro:IPR014042` as the sole `with/from`; human GSS carries it under
  `GO_REF:0000120` with `InterPro:IPR014042|UniProtKB-KW:KW-0436` — exactly as claimed.
- **Rule cover.** Grepped `rules/arba/_interpro2go.txt` for the four sibling entries:
  all four carry `GO:0004363`, none carries `GO:0016874`.
- **Corpus scan reproduction.** Re-ran `redundant_ancestor_scan.py` against a freshly
  fetched interpro2go file: identical counts (327 same-aspect-isa pairs / 312 entries /
  103 distinct terms; 201 same-aspect-partof; 1,144 cross-aspect), confirming the numbers
  are not stale or miscounted.
- **Prior-work commits.** `c1f79a9aeea`, `f76206e29cd`, `c1349bc165d` all exist with the
  stated content.
- **Quotes.** Both new UniProt quotes (`FT BINDING 364..373 /ligand="ATP"` and the
  `CC CATALYTIC ACTIVITY` reaction line) verify verbatim against
  `genes/human/GSS/GSS-uniprot.txt`.
- **Validators.** `just validate-interpro-mappings`, `just validate human GSS`, and
  `just validate-shadow-issues go-annotation` (1,202 folders) all pass clean on the
  current tree; no uncommitted drift.
- **self-rating.yaml**: absent from this checkout, as the rater workflow removes it;
  not recovered from git.

## Scores

- **outcome: CONCORDANT** — the worker's proposed removal matches exactly what the
  curator did.
- **triage: AGREE** — `MAPPING_RULE`, in scope; correctly scoped as a small, well-defined
  mapping fix.
- **diagnosis: AGREE** — identified the same redundancy the curator fixed, with the
  correct ontology reasoning.
- **actions: AGREE** — the mapping removal and the four per-gene dispositions
  (REMOVE/REMOVE/REMOVE/FLAG_FOR_CHECK) are each individually correct and well-scoped;
  the human-GSS row is rightly flagged rather than removed, since its second source
  (the keyword) survives the InterPro fix.
- **downstream: PENDING_RELEASE** — upstream acted, confirmed in thread, but no release
  examined (by the worker on 2026-12-15 or by me on 2026-12-19) postdates the change.
- **added_value: SUBSTANTIAL** — the sole-source/dual-source split, the rule-cover
  check, the corpus-wide generalisation to 327 candidate pairs, and the incidental fix
  of a CLAUDE.md-forbidden reasoning pattern already present in the human GSS review are
  all real findings the one-line thread does not contain, and all verified correct.
- **harm: NONE** — nothing proposed or changed is wrong; validators and my own checks
  agree.

## What the worker got right, missed, or had refuted

Got right: the ontology chain, the sole-source/dual-source split, the rule cover, the
scope boundary around the keyword-sourced human row (flagged, not removed), and the
self-correcting response to PR review on the SSSOM predicate class. Nothing was refuted
by my independent checks.

Missed / left open, and honestly flagged as such in `shadow.md`'s "What remains"
section: whether `keyword2go` should filter the same way for KW-0436-sourced rows; how
many GAF rows the 327 scanned pairs actually produce (the scan counts mapping pairs, not
annotations); and that the other 326 candidate pairs were not individually assessed
(correctly left as `FLAG_FOR_CHECK` rather than as 326 more removal proposals).

## Confounds

- **Blinding PARTIAL, after resolution.** The thread the worker read already contained
  the curator's agreement and the closure. The worker discloses this itself and says a
  rater should discount the apparent agreement accordingly — which this rating does, by
  treating `diagnosis`/`actions` AGREE as confirmed-by-verification rather than as
  evidence of independent prediction.
- **Partial prior-work overlap.** Two of the four comparator gene reviews (SCHPO gsa1,
  yeast GSH2) had already reached `TOO_GENERAL` before this issue existed, for reasons
  unconnected to it (a YeastPathways-to-modules batch). The worker records this as
  `COVERS_SUBJECT` prior work and does not claim it as a fresh finding.
- **PROSPECTIVE study**, so there is no title-reveals-kind confound of the retrospective
  kind; the issue title itself already names the InterPro entry and both GO terms.

## Lessons for the protocol / tooling

None found specific to this issue. The one genuine process wrinkle — classifying a
true-but-redundant removal under the SSSOM `exactMatch`+`Not` predicate rather than
`broadMatch` — was caught by ordinary PR review and resolved cleanly without needing a
new predicate class; the gloss widening it produced is a reasonable, minimal fix.

## Cost

Not separately measured by this rating run; worker timestamps in `shadow.md`/`issue.yaml`
show the shadow run spanning `2026-12-15T07:29:50Z` to `2026-12-15T08:20:00Z` (~50
minutes), plus a follow-up PR-review response round on 2026-12-19.
