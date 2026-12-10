---
title: "CollecTF Evaluation"
maturity: SCOPING
tags: [EVALUATION, PIPELINE]
species: [PSEPK]
genes: [PSEPK/hmgA, PSEPK/hexR, PSEPK/ptxS]
autolink_gene_symbols: false
index_group: CROSS_CUTTING
description: Evaluate CollecTF-assigned GO annotations, beginning with regulator-versus-target identity errors in P. putida.
---

# CollecTF Evaluation

**Status: project stub for handoff.** Existing *P. putida* reviews provide a
confirmed wrong-gene seed case and supported controls. A systematic CollecTF
audit, current source/export comparison, and error-rate estimate remain to be
done. This page assembles prior work; it does not change any gene annotations.

## Resource and evaluation question

[CollecTF](https://www.collectf.org/) is a bacterial transcription-factor
binding-site resource developed by the Erill group at UMBC. Its
[2014 database paper](https://academic.oup.com/nar/article/42/D1/D156/1051934) describes manual
curation of experimentally validated binding sites. The
[2016 pipeline paper](https://doi.org/10.1093/database/baw055) describes
automatic generation of GO annotations from curated experimental evidence and
regulatory information, with GPAD export to GOA. That is the published pipeline
description, not a verification of the current implementation.

The evaluation should distinguish **source curation**, **protein/target
identifier mapping**, **GO/ECO generation and export**, and **downstream import
or ontology changes**. `ASSIGNED BY = CollecTF` identifies the provenance of a
GOA assertion; it does not identify an individual curator or establish which
stage introduced an error. Experimental evidence codes do not guarantee that
the evidence was attached to the correct gene product.

This follows the source-specific project pattern used by
[Affinage](AFFINAGE_EVALUATION.md) and
[eggNOG-mapper](EGGNOG_MAPPER_EVALUATION.md), but evaluates a literature-curation
and annotation-export resource rather than an ML predictor.

## Starting evidence: hmgA carries HmgR annotations

The existing [hmgA review](../genes/PSEPK/hmgA/hmgA-ai-review.yaml) records four
CollecTF rows as `REMOVE`, each with a `WRONG_GENE_PRODUCT` source defect,
`confidence: CONFIRMED`, and `requested_change: REPOINT`:

- Annotated protein: **HmgA, UniProtKB:Q88E47, PP_4621**, homogentisate
  1,2-dioxygenase, an enzyme of homogentisate catabolism.
- Correct regulator identified by the review: **HmgR, UniProtKB:Q88E46,
  PP_4622**, the adjacent, divergently transcribed repressor of the hmg operon.
- Reference: **PMID:15262943**, Arias-Barrau et al. (2004),
  [full article, PMC451635](https://pmc.ncbi.nlm.nih.gov/articles/PMC451635/).
- All four [cached GOA rows](../genes/PSEPK/hmgA/hmgA-goa.tsv) name CollecTF as
  assigning resource, taxon 160488, and annotation date **20170328**. This is
  the annotation date, not a source-snapshot retrieval date.

| GO annotation incorrectly assigned to HmgA | Evidence / ECO | Existing assessment |
|---|---|---|
| GO:0000976 — transcription cis-regulatory region binding | IPI / ECO:0005631 | HmgR binds the Phmg promoter; HmgA is the regulated enzyme. |
| GO:0001217 — DNA-binding transcription repressor activity | IPI / ECO:0005631 | The repressor is HmgR. |
| GO:0032993 — protein-DNA complex | IPI / ECO:0005631 | The promoter-bound regulator is HmgR. |
| GO:0045892 — negative regulation of DNA-templated transcription | IDA / ECO:0001204 | Repression of hmgABC is attributed to HmgR. |

The three IPI rows have `WITH/FROM = RefSeq:NC_002947.3`; the IDA row has no
WITH/FROM value. The review reports checking the full paper's gel-retardation
and DNase I footprinting experiments and quotes: “HmgR protects a region in
the Phmg promoter”. This is **one wrong-gene case producing four incorrect
rows**, not four independent discoveries.

Evidence-depth caveat for the handoff: the local
[publication cache](../publications/PMID_15262943.md) is abstract-only
(`full_text_available: false`). Full-text verification is recorded in the
existing review; this stub has not independently repeated it. The earlier
[hmgA notes](../genes/PSEPK/hmgA/hmgA-notes.md) preserve an earlier, more
tentative assessment. Reproduce the full-text check and verify current
accession/strain mappings before submitting an upstream correction.

The biological misassignment is recorded as confirmed, while its **technical
cause remains `UNKNOWN`**. A regulator-versus-target mapping error is a lead
to investigate, not a demonstrated exporter bug. The review's observation
that HmgR lacked the corresponding CollecTF rows also needs a fresh source
check. Do not mechanically move all four rows without checking the current
GO terms, relations, and evidence for each assertion.

## Reuse the putida TF work and supported controls

Start from the [P. putida project](P_PUTIDA.md),
[bacterial regulon evidence plan](TRANSCRIPTION_FACTORS/bacterial-regulon-evidence.md),
[TF census and calibration](P_PUTIDA/tf_census/README.md), and
[first full-review batch](P_PUTIDA/batches/tf_carbon_utilization_01.md)
([PR #6208](https://github.com/ai4curation/ai-gene-review/pull/6208)).
These separate TF identity, regulatory relationships, and expression-module
membership. The [iModulon integration](P_PUTIDA/tf_census/imodulon/README.md)
provides contextual leads; membership alone does not demonstrate direct
binding, repression, or pathway regulation.

Include supported annotations as controls rather than selecting only errors:

| Existing review | CollecTF-linked evidence | What the review supports |
|---|---|---|
| [HexR, Q88P32](../genes/PSEPK/hexR/hexR-ai-review.yaml) | PMID:19506074; EXPREG_000011f0 | ACCEPT for repressor activity and protein-DNA complex; refine broad cis-regulatory binding to sequence-specific binding (GO:0000987). |
| [PtxS, Q88HH7](../genes/PSEPK/ptxS/ptxS-ai-review.yaml) | PMID:20581202; EXPREG_000011c0 | ACCEPT for repressor activity and protein-DNA complex; refine broad cis-regulatory binding to sequence-specific binding (GO:0000987). |

Both have CollecTF IPI rows dated 20170328 for GO:0000976, GO:0001217 and
GO:0032993. Their [HexR](../genes/PSEPK/hexR/hexR-regulatory-evidence.yaml) and
[PtxS](../genes/PSEPK/ptxS/ptxS-regulatory-evidence.yaml) regulatory sidecars
preserve targets, sign, directness, conditions and primary evidence. UniProt
and CollecTF citing the same experiment are not independent experimental
replicates. Correct-but-broad annotations are refinements, not wrong-gene
errors; membership in a functional protein-DNA complex is not inherently an
over-annotation.

## Handoff: next agent's bounded first pass

- [ ] Inventory CollecTF-assigned rows in the existing PSEPK caches. Preserve
  accession, locus/aliases, strain, GO term/relation, ECO/evidence code,
  reference, WITH/FROM, annotation date and source record ID where available.
  Record the Git revision of the input and distinguish cached from current data.
- [ ] Reproduce hmgA's identity and full-text evidence check; compare the live
  CollecTF record, any available export, and current GOA rows for both HmgA
  and HmgR. Identify the earliest stage containing the wrong accession. Keep
  uncertain stages explicitly unresolved if historical exports are unavailable.
- [ ] Recheck HexR and PtxS as positive controls. Select an additional balanced
  sample across proteins, publications, GO aspects and export dates, including
  non-TF target proteins and annotations presently accepted by our reviews.
- [ ] Review TF activity, direct targets and regulation of pathways separately.
  A regulator of catabolic genes does not itself catalyse the pathway; the
  target enzyme does not acquire its regulator's DNA-binding activity.
- [ ] Record row-level verdicts with primary evidence and existing
  `source_defects` conventions. Separate confirmed wrong gene, unsupported
  specificity, incorrect sign, outdated term, evidence-code mapping and
  unresolved evidence. Do not reject rows solely because they come from CollecTF.
- [ ] Report denominators for rows, unique proteins, papers and source records;
  cluster repeated rows from one identity error. These seed examples cannot
  establish a resource-wide error rate.
- [ ] Prepare a reproducible findings table and a proposed upstream correction
  bundle identifying the responsible pipeline stage where established. Draft
  the bundle for review; contacting maintainers is a separate step.

Expected first deliverable: an inventory, a documented hmgA trace, reviewed
controls, and a prioritized list of additional cases, with evidence-access
limitations and technical hypotheses clearly separated from confirmed findings.

Reuse the [regulatory evidence format](P_PUTIDA/tf_census/regulatory-evidence.md)
and [LinkML schema](P_PUTIDA/tf_census/regulatory-evidence.schema.yaml) where
appropriate. Any new reusable record format must also be authored in LinkML,
with validation for both complete records and snippets. Preserve cached GOA,
UniProt, publication and provider-generated research files verbatim; place
corrections in notes/reviews and retain separately versioned new source snapshots.
