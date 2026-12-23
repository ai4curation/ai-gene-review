---
title: "ASSAY_EVIDENCE"
maturity: SCOPING
tags: [PIPELINE, EVALUATION]
index_group: CROSS_CUTTING
species: [human]
description: Record the assay behind a claim, including whether it can attribute the readout to this gene product.
manifest:
  artifacts:
    - href: https://claude.ai/artifact/DUpRCpKXa9bnjvBLg7L1Cc
      title: PARP1 assay explainer
---

# ASSAY_EVIDENCE

**Bottom line:** GO evidence codes say an experiment was done, not what the
experiment could show. [ASSAY_TO_FUNCTION](ASSAY_TO_FUNCTION.md) scores
readouts on two axes, proximity and convergence, but infers the assay after the
fact by regex over the paper text. This project proposes recording the assay
directly, per design, and adds a third axis: **attribution**, whether the design
can assign the readout to this gene product rather than to others that change
with it. A pilot LinkML schema and two worked examples (caspase-3, caspase-7 and
PARP1) are in [`assay_evidence.yaml`](ASSAY_EVIDENCE/assay_evidence.yaml) and
[`caspase_parp1.yaml`](ASSAY_EVIDENCE/examples/caspase_parp1.yaml). Nothing in
`gene_review.yaml` changes yet.

## Motivation

The GO-CAM review in PR #6680 (`gocams/62b4ffe300001804`, CASP3/CASP7 cleavage
of PARP1) cites PMID:16374543 for the PARP1 substrate edge. That paper is a
fractionation, western blot and immunofluorescence time course in
camptothecin-treated H-460 cells. It shows that caspase-3 and caspase-7
activation and PARP1 cleavage happen early and in the nucleus. It cannot show
which caspase cuts PARP1:

- both caspases are active in the same compartment at the same time;
- both cut PARP1 at the same site (Asp214) and make the same 89 kDa fragment;
- the design perturbs neither caspase on its own.

Every hypothesis about which caspase cuts predicts the same blot, so the data
are equally consistent with each. An assay discriminates between hypotheses only
if they predict different results.

The readout here is fairly proximal (cleavage of a direct substrate), and
ASSAY_TO_FUNCTION already classes it as `APOPTOSIS_CASPASE`. Neither axis
captures the problem. The problem is attribution, and it matters most for
molecular-function rows and GO-CAM `enabled_by` claims, where the whole point is
which gene product does the work.

## The three axes

| Axis | Question | Source |
|---|---|---|
| Proximity | Does the readout measure the gene product's own activity, or a downstream state? | ASSAY_TO_FUNCTION |
| Convergence | Is the readout specific to one process, or a hub many inputs move? | ASSAY_TO_FUNCTION |
| Attribution | Can the design separate this gene product from others that change with it? | this project |

Attribution fails in a few recurring shapes:

- **Co-active paralogs** with overlapping substrates (executioner caspases).
- **Isozymes an unfractionated assay cannot separate** (already named in the
  wrong-gene guidance in `CLAUDE.md`).
- **Sub-compartments an assay cannot resolve** (the organelle policy,
  `projects/ORGANELLES.md`).
- **Gene sets moved together**, which support a collective capability and not a
  role for any one member. The iModulon assay schema
  (`src/ai_gene_review/schema/imodulon_assay.yaml`, `AssayUnitEnum.GENE_SET`)
  already encodes this for one data source.

These are handled piecemeal today. One recorded field would let reviews and
validators treat them the same way.

## Pilot schema

[`ASSAY_EVIDENCE/assay_evidence.yaml`](ASSAY_EVIDENCE/assay_evidence.yaml) is a
project-local LinkML schema. One `AssayRecord` describes one experimental design
from one reference:

- `methods`: ECO terms, looked up rather than written from memory; ids must
  match `ECO:` plus seven digits, and the test pins each id to its label
- `system`: purified components, extract, cell line, organism, heterologous expression
- `perturbations`: stimulus, knockout, knockdown, point mutant, chimera,
  inhibitor, reconstitution, each with its `targets` and whether it is
  `selective` among the candidates
- `readouts`: each with an optional ASSAY_TO_FUNCTION `readout_class`,
  `proximity` and `convergence`
- `attributions`: one entry per gene product the design is cited for, each with
  a `status` (`RESOLVED`, `PARTIAL`, `UNRESOLVED`, `NOT_APPLICABLE`), the
  `co_varying` gene products the design does not separate, and the `basis`
- `claims`: what the design can and cannot support, each `SUPPORTED`,
  `NOT_SUPPORTED` or `NOT_ASSESSABLE`
- `evidence_depth`, ordered: `ABSTRACT_ONLY`, then `FULL_TEXT` (cached text
  including methods and figure legends), then `FIGURES_AND_SUPPLEMENT`
- `errata` published for the reference, and verbatim `supported_by` quotes

Gene products, references and ECO terms are CURIEs with patterns, so a bare
symbol or a malformed PMID fails validation.

**Proximity and convergence belong to a readout in a design, not to a readout
class.** The same PARP1 cleavage immunoblot is `PHENOTYPIC`/`HIGH` in a dying
cell, where any upstream insult moves it, and `MOLECULAR`/`LOW` in a reaction
holding one purified caspase. The ASSAY_TO_FUNCTION catalog value is a default
for its class; the value recorded on the design wins. The enums carry the
catalog's lower-case spellings as aliases.

**Abstract-only records.** An `ABSTRACT_ONLY` record marks a claim
`NOT_SUPPORTED` only when no control the recorder could not see would change
the answer, and says why in `reason`. Otherwise the claim is `NOT_ASSESSABLE`.
This follows the rule against overruling curators who read the full text.

A design that only watches an untouched system after a stimulus records the
stimulus and no gene-directed perturbation. That alone is a strong hint that
attribution among co-active gene products is unresolved.

## Worked examples

[`ASSAY_EVIDENCE/examples/caspase_parp1.yaml`](ASSAY_EVIDENCE/examples/caspase_parp1.yaml)
records two designs that are both cited for "caspase cleaves PARP1":

| | PMID:16374543 | PMID:31586028 |
|---|---|---|
| Read | abstract only | full text (cached text, no figure images) |
| System | H-460 cells + camptothecin | caspase-7 knockout cell extract with FLAG-PARP1 |
| Perturbation | the drug only | one recombinant caspase per reaction; exosite mutant; N-terminal-domain competitor |
| Readout | caspase processing and PARP1 fragment | PARP1 cleavage versus enzyme concentration |
| Readout class | `APOPTOSIS_CASPASE` (phenotypic, high) | `IN_VITRO_ENZYME` (molecular, low) |
| Attribution | `UNRESOLVED` for CASP3 and for CASP7 | `RESOLVED` for CASP7 |
| Supports | activation, nuclear location and timing | CASP7 cleaves PARP1, about 32-fold better than CASP3, through its exosite |
| Does not support | which caspase cuts PARP1 | which caspase acts in a dying cell |

The second design separates the caspases because each reaction holds one
defined enzyme on a substrate extract that lacks endogenous caspase-7, and the
exosite mutant and competitor change only the caspase-7 arm. It still does not
show what happens in an apoptotic cell, so the record says so as a
`NOT_SUPPORTED` claim.

The first record is abstract-only, yet its two attribution claims are
`NOT_SUPPORTED` rather than `NOT_ASSESSABLE`. That holds because no unseen
control could separate the caspases: a pan-caspase or DEVD-class inhibitor
blocks both, and a knockout or defined-enzyme arm would be a different design.
The record's `basis` says so. Its PubMed erratum is recorded with
`content_checked: false`.

## Validation

```bash
uv run linkml-validate -s projects/ASSAY_EVIDENCE/assay_evidence.yaml \
  -C AssayEvidenceCollection projects/ASSAY_EVIDENCE/examples/caspase_parp1.yaml
uv run pytest tests/test_assay_evidence_pilot.py
uv run python -m ai_gene_review.validation.quote_check \
  projects/ASSAY_EVIDENCE/examples/caspase_parp1.yaml
```

All three pass. The six quotes verify against the cached publications.

## Plan

1. **Pilot.** Record designs for a small set where attribution is the known
   issue: executioner caspases, other co-active paralog pairs, and isozymes
   measured together. Note for each whether the attribution status would change
   the review action.
2. **Decide where the record lives.** Options are a sidecar file per gene or
   GO-CAM review, or an optional `assay` slot on `supported_by` entries and
   findings in `gene_review.yaml`. The second is a schema change and needs a
   maintainer decision.
3. **Validator.** Warn when an accepted molecular-function row or GO-CAM
   `enabled_by` claim rests only on designs whose attribution is `UNRESOLVED`.
4. **Join to ASSAY_TO_FUNCTION.** Use recorded `readout_class` values instead
   of regex matches, which closes that project's "weak link" caveat. Take
   proximity and convergence from the design, falling back to the catalog
   default only where the design leaves them blank.

## Open questions

- Is per-gene-product attribution enough, or does it need to be per claim? The
  pilot records one attribution per gene product, which covers co-active
  paralogs. One design can still resolve CASP7 against CASP3 and not reach the
  cellular context; the pilot records that as a claim verdict.
- How far should a reviewer record designs from abstract-only papers? The pilot
  records only what the abstract states, and uses `NOT_SUPPORTED` only where no
  unseen control could change the verdict.
- Should identifier fields reuse `gene_review.yaml`'s ECO-bound enums instead of
  patterns, once the record moves into the main schema?
- Is ECO enough for `methods`, or do some designs need OBI terms?
