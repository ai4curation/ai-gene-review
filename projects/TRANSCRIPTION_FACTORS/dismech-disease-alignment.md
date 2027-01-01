---
title: "Transcriptional regulators: aligning gene reviews with dismech diseases"
species: [human]
tags: [EVALUATION]
---

# Transcriptional regulators: aligning gene reviews with dismech diseases

Part of [TRANSCRIPTION_FACTORS](../TRANSCRIPTION_FACTORS.md). The disease side is the
dismech project
[TRANSCRIPTIONAL_REGULATORS](https://github.com/monarch-initiative/dismech/blob/main/projects/TRANSCRIPTIONAL_REGULATORS.md).

**Bottom line (2027-01-01):** dismech holds 506 germline disease-gene pairs whose gene is
a transcription factor, coregulator or chromatin regulator. For 189 of them the gene has
no core function here to compare with. That is 149 genes, and 148 of them have no human
review at all. Where both sides state an activity, they use the same term in 70 pairs, and
dismech uses a broader term in 64, mostly GO:0003700 in place of GO:0000981.

No gene review was changed for this page.

## Why the two should agree

A gene review says what the normal protein does. A dismech entry says what goes wrong. A
reader should be able to go from one to the other on the same activity term. dismech
curators are asked to take the term from `core_functions`, so a missing or vague core
function here turns into a missing or vague mechanism there.

| Question | Rule here | What dismech does with it |
|---|---|---|
| Is it a transcription factor, a coregulator or general machinery? | The three classes in the [synthesized guidelines](tf-synthesized-guidelines.md) | Uses the same class; never binds GO:0003700 to a coregulator |
| Activator or repressor? | GO:0001228 or GO:0001227 only on direct evidence; otherwise GO:0000981 with the process terms | Same, plus a `modifier` for the change in disease |
| Subunit of a complex? | Own activity in `molecular_function`, shared activity in `contributes_to_molecular_function`, complex in `in_complex` | No "contributes to" relation, so the shared activity goes on a separate node for the complex |
| Is a GO coregulator annotation enough? | No; it needs a core function | Uses the review's answer over the annotation |

The last row matters in practice. For 41 genes that dismech records as causal or as
cancer drivers, GO annotates a transcription-regulator activity but the review's core
function names none.

These points do not run the other way. A disease entry is not evidence for a GO
annotation: quote the paper behind it, and apply the participation test as usual.

## Core functions to check

| Gene | Why |
|---|---|
| TP53 | The review accepts many GO:0000981, GO:0001228 and GO:0003700 rows, but both core functions name only GO:0000976, binding to regulatory DNA. dismech states transcription factor activity. |
| SKI | On the curated human list of DNA-binding factors, and GO has a direct-assay repressor row (PMID:17469184). The dismech Shprintzen-Goldberg entry treats it as a SMAD corepressor. No human review yet. |
| BCL11B, CAMTA1 | Core function stops at GO:0003700. Confirm whether the evidence supports GO:0000981. |
| IRF9 | Core function names DNA binding, because STAT2 supplies the activation domain. This looks deliberate; dismech should follow it. |

## Genes to review next

None of these has a human review. They are ordered by the number of dismech entries that
would gain a comparison.

| Gene | Class | dismech entries |
|---|---|---|
| HOXD13 | Transcription factor | Synpolydactyly 1; brachydactyly D; brachydactyly E1; brachydactyly-syndactyly |
| NR5A1 | Transcription factor | Three disorders of sex development |
| PAX3 | Transcription factor | Waardenburg spectrum; craniofacial-deafness-hand; preaxial brachydactyly with webbed fingers |
| SOX3 | Transcription factor | 46,XX testicular DSD; growth hormone deficiency; septo-optic dysplasia |
| THAP11 | Transcription factor | Cobalamin disorders (two entries); dominant cerebellar ataxia |
| ZIC3 | Transcription factor | Visceral heterotaxy (two entries); congenital heart disease |
| SETD2 | Chromatin | Luscan-Lumish; Rabin-Pappas; intellectual disability 70 |
| KMT2D | Chromatin | Kabuki; congenital heart disease |
| MECP2 | Coregulator or chromatin reader, to be decided | MECP2 duplication; severe neonatal encephalopathy |
| NIPBL | Cohesin loader, to be decided | Cornelia de Lange (two entries) |

Genes with one entry that test the coregulator rules: CITED2, MYOCD, NR0B1, NSD1 and
ZFPM2. NR0B1 belongs to the nuclear receptor family but is annotated as a corepressor.
TCF12, the partner of TWIST1, is a transcription factor and needs its dimer described.

The full list is `aigr_leads.tsv` in the
[dismech project folder](https://github.com/monarch-initiative/dismech/tree/main/projects/TRANSCRIPTIONAL_REGULATORS/results).

## Plan

- Todo: settle the TP53 core function and review SKI
- Todo: review the ten genes in the table, checking each dismech entry against the result
- Todo: re-run the dismech audit and update the counts above
