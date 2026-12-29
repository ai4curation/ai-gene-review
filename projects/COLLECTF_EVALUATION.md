---
title: "CollecTF Evaluation"
# No collection: this evaluates literature curation/export; no dedicated collection exists.
maturity: SCOPING
tags: [EVALUATION, PIPELINE]
species: [PSEPK, PSEAE, ECOLI, SHEON, CAUVC]
genes: [PSEPK/hmgA, PSEPK/hexR, PSEPK/ptxS, PSEAE/ptxS]
# Explicit organism-qualified links distinguish same-symbol proteins across species.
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
[2014 database paper, PMID:24234444](https://pubmed.ncbi.nlm.nih.gov/24234444/) describes manual
curation of experimentally validated binding sites. The
[2016 pipeline paper, PMID:27114493](https://pubmed.ncbi.nlm.nih.gov/27114493/)
(DOI:10.1093/database/baw055) describes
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

A concrete trace lead: the cached
[HmgA UniProt record](../genes/PSEPK/hmgA/hmgA-uniprot.txt) contains all four
CollecTF-attributed `DR GO` lines but no `DR CollecTF` EXPREG cross-reference.
The [HexR](../genes/PSEPK/hexR/hexR-uniprot.txt) and
[PtxS](../genes/PSEPK/ptxS/ptxS-uniprot.txt) records have both. Compare this
asymmetry with source records and exports; it does not by itself locate the
error or prove that a historical CollecTF record was absent.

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

## Inventory scope: all cached organisms

The inventory and sampling frame cover **all tracked `genes/**/*-goa.tsv`
files**, selecting rows whose `ASSIGNED BY` field is exactly `CollecTF`.
The putida cases above are the starting evidence, not the population boundary.
A read-only count of commit `97bdbc8f1166d9527dbe2b1c7be34393ec92db66`
(counted 2026-12-11 UTC) finds:

| Organism directory | Gene directories with matching rows | CollecTF rows |
|---|---:|---:|
| PSEAE | 19 | 116 |
| PSEPK | 9 | 48 |
| ECOLI | 1 | 3 |
| SHEON | 1 | 1 |
| CAUVC | 1 | 1 |
| Total | 31 | 169 |

These are repository-cache counts, not a census of the live resource or a
count of independent experiments. Recompute them from tracked paths at the
evaluation's input revision and report reviewed subsets separately.
Include [PSEAE/ptxS](../genes/PSEAE/ptxS/ptxS-goa.tsv) (G3XD97) as a
cross-species identity-mapping check against PSEPK/ptxS (Q88HH7), preserving
each strain, accession and paper; this is a candidate control, not a newly
adjudicated annotation. Other available leads include PSEAE/ptxR,
ECOLI/narL, SHEON/omcA and CAUVC/imuA.

## Handoff: next agent's bounded first pass

- [ ] Produce the row-level inventory across all cached organisms above. Preserve
  accession, locus/aliases, strain, GO term/relation, ECO/evidence code,
  reference, WITH/FROM, annotation date and source record ID where available.
  Record the Git revision of the input and distinguish cached from current data.
- [ ] Reproduce hmgA's identity and full-text evidence check; compare the live
  CollecTF record, any available export, and current GOA rows for both HmgA
  and HmgR. Identify the earliest stage containing the wrong accession. Keep
  uncertain stages explicitly unresolved if historical exports are unavailable.
  In the follow-up gene-review PR, record the quote's full-text provenance using
  `supporting_text_fulltext` when the full text cannot be committed, or use the
  signed excerpt workflow, following the [SupportingText schema](../src/ai_gene_review/schema/gene_review.yaml).
  Run `just validate-quotes` and record remaining access/verification limits;
  `supporting_text_fulltext` is not matched against the cached publication, so
  moving a quote between fields alone is not evidence verification.
- [ ] Recheck putida HexR/PtxS and the PSEAE/ptxS identity-mapping control.
  Select an additional balanced sample across organisms, proteins,
  publications, GO aspects and export dates, including
  non-TF target proteins and annotations presently accepted by our reviews.
- [ ] Review TF activity, direct targets and regulation of pathways separately.
  A regulator of catabolic genes does not itself catalyse the pathway; the
  target enzyme does not acquire its regulator's DNA-binding activity.
- [ ] Record row-level verdicts with primary evidence and existing
  `source_defects` conventions. Separate confirmed wrong gene, unsupported
  specificity, incorrect sign, outdated term, evidence-code mapping and
  unresolved evidence. Do not reject rows solely because they come from CollecTF.
- [ ] Report denominators for rows, unique proteins, papers and source records;
  distinguish the full cached inventory from each organism and reviewed subset,
  and cluster repeated rows from one identity error. These seed examples cannot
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
