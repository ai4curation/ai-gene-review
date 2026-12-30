# SIR2 curation notes

## 2026-09-02 Update

Audited existing_annotations for oversights.

- **GO:0006303 (double-strand break repair via nonhomologous end joining), IMP,
  PMID:9501103**: was marked `REMOVE` with the reasoning "SIR2 is not a component
  of the NHEJ repair machinery... conflates recombination suppression with NHEJ
  repair." This is contradicted by the cited paper's own abstract, which reports
  a direct functional assay: "using an in vivo plasmid rejoining assay, we
  demonstrate that SIR2, SIR3 and SIR4, three genes shown previously to function
  in TPE, are essential for Ku-dependent DSB repair" [PMID:9501103 "using an in
  vivo plasmid rejoining assay, we demonstrate that SIR2, SIR3 and SIR4, three
  genes shown previously to function in TPE, are essential for Ku-dependent DSB
  repair"]. SIR2 is not part of the core catalytic NHEJ machinery (Ku70/80,
  Lig4/Dnl4), but the IMP evidence directly demonstrates it is genuinely required
  for efficient Ku-dependent end-joining in vivo. Changed action from
  `REMOVE` to `KEEP_AS_NON_CORE` to reflect this real, experimentally-demonstrated,
  secondary requirement rather than removing a genuine finding.

## 2026-09-04 Update: review follow-up

Addressing review feedback on PR #2942.

### Dropped the speculative mechanism from the NHEJ `reason`

The `reason` had claimed the end-joining requirement was "likely via its
chromatin/telomere maintenance role". The paper does not say this, and none of
the papers bearing on the actual candidate mechanism are cached, so no PMID can
be cited without guessing. The clause is removed and replaced with an explicit
statement that the mechanism is not established by the cached abstract. (For the
record only, not asserted in the YAML: the standard explanation in the field is
that loss of silencing derepresses HML/HMR, producing a pseudo-diploid a1/alpha2
state that represses NHEJ genes such as NEJ1 - i.e. an indirect transcriptional
effect rather than a direct chromatin one. This should be sourced properly before
it enters the review.)

### GO:0016740 `REMOVE` was wrong -- the review's own text conceded it

The prior `reason` argued SIR2 "is not a transferase", while simultaneously
admitting "the reaction formally involves transfer of the acetyl group to
ADP-ribose". The repo's own UniProt record settles it:

- `SIR2-uniprot.txt:7` -- `EC=2.3.1.286` (EC class 2.3 = acyltransferases)
- `SIR2-uniprot.txt:282-287` -- reaction `N(6)-acetyl-L-lysyl-[protein] + NAD(+)
  + H2O = 2''-O-acetyl-ADP-D-ribose + nicotinamide + L-lysyl-[protein]`
- `SIR2-uniprot.txt:442` -- keyword `Transferase`
- `SIR2-goa.tsv:15` -- the IEA cites `UniProtKB-KW:KW-0808`, i.e. that keyword

Sirtuins are not hydrolytic deacetylases; they consume NAD+ and transfer the
acetyl group onto ADP-ribose. So the term is correct but uninformatively generic.
Changed `REMOVE` to `KEEP_AS_NON_CORE`. The entry's existing `supporting_text`
[PMID:10811920 "members of the SIR2 family catalyze an NAD-nicotinamide exchange
reaction that requires the presence of acetylated lysines"] supports the transfer
chemistry, so it was already inconsistent with the `REMOVE`.

### Replaced title-only quotes for PMID:9501103

Three `supported_by` entries quoted the paper's title rather than a result. All
three now quote the abstract body:

- GO:0006974 (DNA damage response, IBA) -- "As is the case for Ku-deficient
  strains, residual repair operating in the absence of the SIR gene products
  ensues through an error-prone DNA repair pathway that results in terminal
  deletions."
- GO:0031509 (subtelomeric heterochromatin formation, IBA and IMP) -- "SIR2, SIR3
  and SIR4, three genes shown previously to function in TPE". Note this is the
  paper reporting SIR2's TPE role as *previously established*, not as its own
  result; the IMP's `reason` now says so explicitly. `full_text_available` is
  false, so per CLAUDE.md the SGD curator's experimental call still stands.

### Stale companion documents -- NOT fixed here, needs a maintainer decision

Four files in this folder still record the retracted `REMOVE` decisions and now
contradict the review:

- `SIR2-ANNOTATION-ACTIONS.tsv:51` -- GO:0006303 `REMOVE`
- `SIR2-CURATION-SUMMARY.md:62,66` -- GO:0016740 and GO:0006303 under
  "mechanistically incorrect"
- `README-CURATION.md:207,209` -- "Remove GO:0016740", "Remove GO:0006303"
- `CURATION-REVIEW-FINAL.md:140-152` -- including "PMID:9501103 discusses
  telomeric silencing and recombination suppression, not NHEJ repair
  participation", which is exactly the claim the cited abstract disproves

These are ad-hoc curation artifacts outside the schema-defined file set
(`*-ai-review.yaml`, `*-notes.md`, ...), and the right fix is arguably to delete
them rather than maintain a parallel record that can drift out of sync with the
review. That is a maintainer call, so they are left untouched and flagged on the
PR instead.

### Scope of these passes

Both passes were targeted (the NHEJ decision, then the review's specific
findings). The remaining annotation actions were not systematically
re-adjudicated, so no blanket claim is made about them.

## 2026-09-08 Update: round-3 review follow-up (PR #2942)

Addressed the two in-scope self-consistency suggestions from the round-2 review:

- GO:0006303 `summary` said the NHEJ requirement is "a secondary consequence of
  its silencing/chromatin role". The `/chromatin` clause pointed back at the
  direct-chromatin mechanism that the `reason` explicitly declines to assert, so
  the two conflicted. Trimmed to "a secondary consequence of its silencing
  function" - true under either candidate mechanism and now consistent with the
  `reason`.
- GO:0016740 `summary` called it a "Generic parent term". Whether GO:0016740 is
  actually an ancestor of the NAD-dependent deacetylase terms is an unverified
  ontology-ancestry claim (GO tends to classify protein deacetylase activity
  under hydrolase). Dropped "parent"; "Generic term" says what is meant without
  depending on the ontology placement.

### Items NOT fixed here - outside this pass's permitted edit set

This pass was permitted to edit only `SIR2-ai-review.yaml` and `SIR2-notes.md`.
The two remaining blocking items both require editing other files and are left
for a maintainer decision:

- `generate_sir2_review.py` still hardcodes the retracted `REMOVE` decisions for
  GO:0016740 (`:179-184`) and GO:0006303 (`:511-516`) and the title-only
  PMID:9501103 quote, and writes `SIR2-ai-review.yaml` wholesale to a hardcoded
  `/Users/cjm/...` path (`:822-823`). It is not wired into CI or any justfile
  target, so there is no live break, but running it (as `README-CURATION.md:124-128`
  advertises) would revert this PR. Recommended fix: delete the one-off scaffold
  and drop the "can be run to regenerate" line, since the review file is now
  hand-curated. Left untouched here per edit scope.
- The four stale companion docs (`SIR2-ANNOTATION-ACTIONS.tsv`,
  `SIR2-CURATION-SUMMARY.md`, `README-CURATION.md`, `CURATION-REVIEW-FINAL.md`)
  remain as recorded above; the GO:0016740 change makes two of them stale on a
  second count. Same maintainer call (delete vs. maintain).

## 2026-09-09 Update: round-4 review follow-up (PR #2942)

### GO:0006281 `DNA repair` -- rationale was falsified by this PR's own NHEJ fix

The round-3 review flagged a contradiction introduced by this PR: GO:0006281 was
`MARK_AS_OVER_ANNOTATED` on the grounds that "SIR2 is not a DNA repair enzyme...
This is recombination suppression, not DNA repair", while the GO:0006303 block
accepts IMP evidence that SIR2 *is* genuinely required for Ku-dependent
end-joining repair.

Checked the ancestry rather than assuming it. QuickGO
(`/ontology/go/terms/GO:0006303/ancestors?relations=is_a,part_of`) returns both
`GO:0006302` and `GO:0006281` among the ancestors of `GO:0006303`, so this is a
true-path-rule problem and not merely a prose inconsistency: accepting the NHEJ
child entails the DNA-repair parent.

Rewrote the GO:0006281 block to argue *altitude* rather than *falsity*, and
changed the action `MARK_AS_OVER_ANNOTATED` -> `KEEP_AS_NON_CORE`, matching how
the other correct-but-generic IEA rows on this gene are handled (GO:0016740
transferase activity, GO:0006974 DNA damage response). Added the PMID:9501103
plasmid-rejoining quote to `supported_by` so the retained term is grounded in the
same experimental row that grounds the child term. The existing PMID:12923057
hyperrecombination quote is kept.

Note the provenance symmetry the review pointed out: GO:0006281 is the same kind
of keyword-derived row (IEA, GO_REF:0000043, UniProtKB-KW:KW-0234) that this
review already accepted for GO:0016740 on the strength of its UniProt keyword
chain, and it now additionally has experimental grounding on the target itself.

### `generate_sir2_review.py` -- stale decisions synced

The script writes `SIR2-ai-review.yaml` wholesale, so running it (as
`README-CURATION.md` advertises) would have reverted this PR. It is not wired
into CI and its output path is still hardcoded to `/Users/cjm/...`, so nothing
was breaking today, but the documented regeneration path silently undid the fix.
Updated the three now-stale dict entries in place so the script's decisions match
the curated YAML:

- GO:0006303 -- `REMOVE` -> `KEEP_AS_NON_CORE`, with the abstract-body quote
  replacing the title-only one
- GO:0016740 -- `REMOVE` -> `KEEP_AS_NON_CORE`, with the EC 2.3.1.286 rationale
- GO:0006281 -- `MARK_AS_OVER_ANNOTATED` -> `KEEP_AS_NON_CORE`, per the change
  above

This is the narrower of the two fixes the review offered (update the dicts vs.
delete the scaffold and drop the README claim). Deleting the script is still the
better long-term answer -- a wholesale generator alongside a hand-curated YAML
will drift again -- but that requires editing `README-CURATION.md`, which is
outside this pass's permitted edit set. Flagged on the PR instead.

### Still NOT fixed -- outside this pass's edit scope

The four stale companion docs are unchanged, for the third round running. This
pass was permitted to edit `*-ai-review.yaml`, `*-notes.md`, and tooling scripts
only; `SIR2-ANNOTATION-ACTIONS.tsv`, `SIR2-CURATION-SUMMARY.md`,
`README-CURATION.md`, and `CURATION-REVIEW-FINAL.md` are none of those. The
maintainer call (delete vs. maintain) is still open.

## 2026-09-10 Update: round-5 review follow-up (PR #2942)

### `generate_sir2_review.py` -- deleted

The round-4 review rejected the previous pass's narrower fix: syncing three dict
entries left the script *looking* reconciled while remaining structurally
divergent, which is worse than an obviously stale scaffold. Verified the
divergence directly rather than taking the review's word for it -- the script
holds **58** annotation dicts against **67** `existing_annotations` in the
curated YAML, missing eight of the nine `GO:0005515` rows and one of the two
`GO:0005634` rows. Re-running it would therefore have deleted nine GOA-backed
annotations (and broken `validate-goa`), on top of restoring the title-only
PMID:9501103 quotes, the superseded GO:0031509 IMP `reason`, and dropping the
`reference_review` on PMID:23307867.

A wholesale generator cannot be kept in sync by hand alongside a YAML that has
now been hand-edited across five rounds, so the scaffold was deleted rather than
patched again. `SIR2-ai-review.yaml` is maintained by hand and checked with
`just validate yeast SIR2`. The "can be run to regenerate" claim in
`README-CURATION.md` (the thing that made the stale script dangerous) was
replaced with a note recording the removal and the reason.

### GO:0006281 wording

`summary` said "generic parent term". GO:0006281 is a *grand*parent of GO:0006303
(via GO:0006302), as the block's own `reason` already states, so "parent" was
imprecise. Changed to "generic term", matching how the GO:0016740 block already
phrases the same point; the `reason` now says "generic ancestor".

### Still NOT fixed -- maintainer decision

`SIR2-ANNOTATION-ACTIONS.tsv`, `SIR2-CURATION-SUMMARY.md`, and
`CURATION-REVIEW-FINAL.md` still record the retracted `REMOVE` decisions for
GO:0016740 and GO:0006303, and `CURATION-REVIEW-FINAL.md:352` still lists the
now-deleted generator. These are historical curation artifacts, not curation
records the schema validates, so whether to delete them or keep them as a
dated historical record is a maintainer call, not an automated one.

## 2026-09-29 Update: IBA re-review

The seven SIR2 IBA rows were traced against the current local PAINT cache:

- `GO:0005634` nucleus now points through the broad sirtuin nuclear IBD at
  `PANTHER:PTN008492176`.
- `GO:0003714`, `GO:0006974`, `GO:0031509`, `GO:0032041`, `GO:0046969`, and
  `GO:0046970` all point through the eukaryotic Sir2/SIRT1-family node
  `PANTHER:PTN000872222`.

No IBA failure was found. The molecular-function and subtelomeric-silencing
transfers are core, while the broad `DNA damage response` transfer is defensible
but non-core because the direct SIR2 phenotypes sit downstream of chromatin
silencing. In-target SGD evidence appears among the PAINT seeds for the H3K14,
nuclear-localization, H3K9, H4K16, DNA-damage-response, and
subtelomeric-heterochromatin nodes; direct SIR2 literature also supports the
transcriptional corepressor assignment.

The 2026 search also recovered the 2024 Cucinotta/Tsukiyama full-text preprint
on quiescent rDNA architecture, cached as PMID:39713455. It strengthens the
picture of Sir2 as an rDNA chromatin organizer in quiescence but does not imply
a new GO process assertion beyond the existing rDNA heterochromatin and
chromatin-organization rows.

## 2026-10-01 Update: current-GOA refresh

Forced a current GOA refresh and resolved all 73 live source rows. Seven older
GOA rows no longer appear in the live feed and are preserved as `retired: true`
rather than silently dropped: six UniProt-keyword GO_REF:0000043 rows and one
old aggregate `GO:0005515` row from PMID:16554755.

**Correction (2026-12-30, from PR review).** That seventh retirement was
described here, and in the 2026-10-01 history record, as a *Cdc14*-binding row.
It is not. In the pre-refresh feed (`b5d260ac0f:genes/yeast/SIR2/SIR2-goa.tsv`)
PMID:16554755 carried two `GO:0005515` rows, with partners `UniProtKB:P11978`
(Sir4) and `UniProtKB:P47035` (Net1). Cdc14 is `Q00684` and never appeared on a
PMID:16554755 row. "Aggregate" is right — the two partner rows did collapse into
one review row, which predates this PR — but the partners were Sir4 and Net1.
The 2026-10-01 history record is append-only and keeps its wording; the
correction is recorded in a new record beside it.

Worth recording while correcting this, because the term-level
`retired_rows_by_term` accounting cannot see it: **all seven** `P47035`/Net1
partner rows went from the feed in this refresh (7 → 0), across PMID:15282295,
16429126, 16554755, 17043313, 20489023, 21179020 and 37968396. Sir4
(`P11978`) went 7 → 6. So the Net1 interactor disappeared from SIR2's GOA
entirely, not just from the one retired row.

The current PTHR11085 IBA placements are unchanged from the 2026-09-29 PAINT
check: `GO:0005634` nucleus propagates through `PANTHER:PTN008492176`, while
`GO:0003714`, `GO:0006974`, `GO:0031509`, `GO:0032041`, `GO:0046969`, and
`GO:0046970` all propagate through `PANTHER:PTN000872222`. The refreshed
`supporting_entities` continue to include PANTHER ancestral nodes plus extant
experimentally grounded descendants, including valid SIR2 self-seeds.

The 13 newly seeded rows all came from current SGD and pathway-model sources.
The two `GO:0005677` chromatin-silencing complex rows and the `GO:0030869`
RENT-complex row were accepted because they capture Sir2-Sir4 and RENT complex
membership. Four exact `GO:0005515` Cdc14-binding rows were removed because
they are generic protein-interaction assertions and are better represented by
complex or partner-specific curation than by bare protein binding.

The YeastPathways RCA imports split cleanly by what the modeled Sir2 reaction
actually asserts. The two `GO:0017136` NAD-dependent histone-deacetylase rows
were accepted as correct molecular-function assertions, but the two cytosol rows
were removed because Sir2's active chromatin pools are nuclear/nucleolar. The
NAD biosynthesis and NAD salvage process rows were also removed: the SGD pathway
model correctly places Sir2 as the NAD-consuming deacetylase that releases
nicotinamide into the PNC V cycle, but QuickGO shows the NAD-biosynthesis branch
is otherwise annotated to Pnc1 rather than to the NAD-consuming SIR2/HST/SIRT
sirtuins, so the process RCA rows are GO-CAM import spillover.

### Provenance for the Pnc1 comparator check (retrieved 2026-12-09)

The comparator claim above is load-bearing for the `GO:0009435` and `GO:0034355`
`REMOVE` actions, so the query and its result are recorded here rather than left
as an unsourced assertion. Note that `genes/yeast/PNC1/PNC1-goa.tsv` in this
repository does **not** contain these two rows, so the check cannot be
reproduced from the local snapshot; it has to be run against the live service.

Query shape (QuickGO annotation search, one call per gene product):

```
https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO:0009435,GO:0034355&geneProductId=UniProtKB:<ACC>
```

| Gene | Accession | Taxon | GO:0009435 | GO:0034355 |
|---|---|---|---|---|
| PNC1 | P53184 | 559292 | RCA, GO_REF:0000123, assigned by SGD | RCA, GO_REF:0000123, assigned by SGD |
| SIR2 | P06700 | 559292 | present (the row under review) | present (the row under review) |
| HST1 | P53685 | 559292 | absent | absent |
| HST2 | P53686 | 559292 | absent | absent |
| HST3 | P53687 | 559292 | absent | absent |
| HST4 | P53688 | 559292 | absent | absent |
| SIRT1 | Q96EB6 | 9606 | absent | absent |
| SIRT6 | Q8N6T7 | 9606 | absent | absent |

So the gene named in the two `reason` fields is correct: it is Pnc1, the
nicotinamidase, that carries the pair, and the row really is an SGD RCA
(`GO_REF:0000123`). The salvage enzymes downstream of Pnc1 (Npt1, Nma1, Nma2,
Qns1) were not the holders of the comparator rows and are not claimed to be.

Two guards were run so that a malformed query could not produce a confident
false absence. Each term was first queried on its own to confirm the call shape
returns hits at all (`GO:0009435` 196039 annotations, `GO:0034355` 20341), and
each accession was resolved back to its symbol and taxon through the same
endpoint, giving the Gene/Accession/Taxon columns above. A negative result is
the fragile one here, since it is the absence on Hst1-Hst4 and SIRT1/SIRT6 that
licenses reading the Sir2 rows as spillover.

What the comparator does and does not establish: it shows that GOA usage
reserves this process branch for the NAD-producing enzymes, which corroborates
the removal but does not by itself prove it. The decisive argument remains the
participation test in the same `reason` fields — Sir2 liberates nicotinamide,
the salvage pathway's input, and catalyses none of the NAD+-forming steps, so
it is the substrate producer rather than a participant in `GO:0009435` or
`GO:0034355`.

A 2026 search also found PMID:42049784, "Sir proteins impede, but do not
prevent, access to silent chromatin in living Saccharomyces cerevisiae". The
paper further supports a dynamic view of Sir-protein chromatin occupancy and
does not require an action change beyond the existing Sir-complex chromatin
silencing annotations.
