# Verdict, QC flags, consistency & checklist

These controlled vocabularies are the schema enums used in a
`GoCamActivityReview`. Fill them per activity.

## Verdict — `GoCamClaimVerdictEnum`

Overall best-practice/evidence verdict for the activity (the forensic
claim-validation scale):

- **OK** — well supported and best-practice-compliant (correct MF specificity,
  correct `has input`/causal usage, adequate evidence).
- **UNCERTAIN** — defensible but imprecise or under-supported; needs a caveat.
- **WRONG** — contradicts the evidence or breaks a hard rule (reversed
  causality, a function on the wrong gene product, etc.).

**A binding-only activity is `UNCERTAIN`, not `WRONG`** (maintainer ruling,
2026-12-08). When the MF is a binding term that states no functional consequence (bare
`protein binding`, or a specific binding term such as `calcium ion binding` or
`protein kinase binding` used as the activity's only function) and the binding
itself is supported, the claim is under-specified rather than false: set
`verdict: UNCERTAIN`, add QC flag `BINDING_AS_FUNCTION`, and name the better MF
in the notes (see `molecular-function.md`). Use `WRONG` only when the binding is
itself contradicted, or the activity breaks another hard rule. Reviews merged
before the ruling are not retroactively defective; it applies to new and
revisited reviews.

No "probably fine" — every activity gets an explicit verdict, ideally with a
verbatim quote-back in `supporting_text`.

## QC flags — `GoCamQcFlagEnum`

Record every specific issue observed (multivalued):

| Flag | Meaning | Detail |
|---|---|---|
| `BINDING_AS_FUNCTION` | bare binding MF, no consequence | molecular-function.md |
| `GENERIC_MF` | generic term where a child applies | molecular-function.md |
| `WRONG_MF_TERM` | MF is wrong, not vague (fix may be a parent or a lateral term) | molecular-function.md |
| `HAS_INPUT_MISUSE` | wrong `has input` filler | has-input.md |
| `DIRECT_VS_INDIRECT_CAUSAL` | directness wrong for the mechanism | causal-relations.md |
| `INCORRECT_DIRECTIONALITY` | reversed subject→object edge | causal-relations.md |
| `WRONG_CAUSAL_SIGN` | positive edge where the evidence shows inhibition, or vice versa | causal-relations.md |
| `MISSING_LOCATION` | no `occurs_in` | — |
| `MISSING_PROCESS` | not tied to a process via `part_of` | — |
| `ORPHAN_ACTIVITY` | no causal edges | causal-relations.md |
| `MISSING_EVIDENCE` | no ECO code / reference | — |
| `COMPLEX_SUBUNIT_REPRESENTATION` | wrong subunit/complex attribution | complexes.md |
| `UNRESOLVED_COMPARTMENT` | `occurs_in` reaches no distinct compartment (e.g. chromatin) | compartments.md |
| `NONADJACENT_COMPARTMENTS` | causal edge skips a compartment (e.g. cytosol → extracellular) | compartments.md |

Use no flag rather than a near miss: `verdict` and `source_defects` already
carry the signal, and an inaccurate flag poisons flag queries.

## Consistency with the gene review — `GoCamConsistencyEnum`

How the activity relates to the gene's `genes/**/<gene>-ai-review.yaml` (join on
`gene_product` via `gocams/index.tsv`):

- `CONSISTENT` — matches an accepted core function in the review.
- `MORE_SPECIFIC` / `MORE_GENERAL` — a clean subsumption either way.
- `RELATED` — same area, neither match nor clean subsumption.
- `CONFLICT` — the review **removed / negated / over-annotated** this function.
  Consistency judges the activity's *function*; a wrong causal edge on a
  correct function is `CONSISTENT` plus `WRONG_CAUSAL_SIGN`, not `CONFLICT`.
- `NOT_IN_REVIEW` — function not represented in the review (a candidate gap).
- `NO_GENE_REVIEW` — no review exists yet for this gene product.

`CONFLICT` and `NOT_IN_REVIEW` are the signals worth surfacing.

## Start from the linter

Run `just gocam-lint <model_id>` before reviewing. It lists structural
anomalies (compartment crossings on direct edges, same-gene chains, duplicate
nodes, opposite-sign fan-out, transcription factors with direct edges, ligands
as receptor inputs, generic or binding MFs, orphans, parallel components) with
the QC flag each maps to. Every finding still needs checking against the
literature; see `docs/gocam_lint.md`.

## Pre-finalize checklist

- [ ] MF is the most specific correct term (not generic, not bare binding).
- [ ] `has input` names the substrate/target-gene/effector/cargo — not a ligand or raw DNA.
- [ ] Causal edges are direct/indirect as the mechanism warrants, pointing subject→object.
- [ ] `occurs_in` and `part_of` present where known.
- [ ] Each `just gocam-compartments` lead checked against the evidence, and either flagged with the missing step named or dismissed in `notes`.
- [ ] Every activity/edge has an ECO code + reference; claims have verbatim support.
- [ ] Complex activities attributed to the right subunit(s).
- [ ] `verdict`, any `qc_flags`, and `consistency` recorded for every activity.
