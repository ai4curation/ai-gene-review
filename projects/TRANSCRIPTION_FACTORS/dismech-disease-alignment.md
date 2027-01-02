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

**Agreed since then:** dismech now uses GO:0000981 as its floor and gives the partner of a
coactivator or corepressor its own node. Here, that partner goes in `substrates`. None of
the 152 human coregulator core functions recorded one; six now do.

## Where the partner goes

A coactivator or corepressor does not choose its genes. It acts on a transcription factor,
which does. So the partner is the coregulator's input, and the three resources record it
like this:

| | Coregulator's partner | Transcription factor's target genes |
|---|---|---|
| Gene review | `core_functions[].substrates`, as `UniProtKB:` | Not recorded |
| Module | `function.targets` on the coregulator's annoton | `function.targets` on the transcription factor's annoton |
| GO-CAM | `has input` on the coregulator's activity | `has input` on the transcription factor's activity |
| dismech | A separate node for the partner, with the partner's own activity | `genes:` on the RNA node |

- List a partner only when a source shows the coregulator acting on it. Two or three
  well-supported partners are enough for a protein with dozens, such as EP300.
- Use the accession of the DNA-binding protein, not of the complex or the promoter.
- A dimer partner of a transcription factor is not its substrate. TCF12 is not a substrate
  of TWIST1.

| Gene | Partner added | Support |
|---|---|---|
| CIITA | RFX5 | PMID:10938133 |
| RFXANK | RFX5 | UniProt subunit text; PMID:10938133 |
| RFXAP | RFX5 | PMID:20732328, already cited |
| CREBBP | CREB1, ALX1 | UniProt function text; PMID:12929931, already cited |
| EP300 | STAT3, HIF1A | PMID:18782771; UniProt subunit text |
| MRTFA | SRF | UniProt function text and PMID:12397177, already cited |

**Modules.** 7 of 71 coregulator annotons name a target. Five name the transcription
factor, as in `hif_oxygen_sensing`. Two name DNA and should be checked:
`beta_catenin_coactivator` in `wnt_signaling` ("TCF/LEF-bound Wnt target promoters") and
`fri_coactivator` in `vernalization_flc_silencing` ("FLC promoter (via SUF4)").

**The RFX-CIITA step now has a module.** `modules/rfx_ciita_mhc_class_ii_transcription.yaml`
models what `mhc_class_ii_antigen_presentation` leaves out on purpose: the RFX complex binding
the X box (RFX5 as the DNA-binding subunit, RFXAP and RFXANK as the partners it needs), NF-Y and
the X2-box factor binding cooperatively beside it, and CIITA recruited by contacts with those
bound factors. CIITA's annoton records RFX5 in `function.targets`, the module counterpart of the
`substrates` entry in its gene review, so the same partner is stated in both places and in the
dismech entry. TWIST1 and its partners still have no module.

RFX5 has since been reviewed (41 rows: 21 ACCEPT, 10 REMOVE of bare protein binding, 4 TOO_GENERAL,
3 MODIFY, 3 proposed), so the module validator now reports no warnings and the two records agree on
`GO:0000981`. Three findings went beyond what the module covers. RFX5 acts in the opposite direction
at the COL1A2 promoter, where it binds HDAC2 and mSin3B. The same enhanceosome serves **MHC class
I**, with NLRC5 in CIITA's place and depending on RFX5 for promoter occupancy, so the module's scope
note should say that the class I arm is a sibling module rather than out of scope. And RFX5 is the one
RFX family member shown to bind a nucleosome directly, which is a different activity from the
sequence-specific binding the module asserts. The last two came from an OpenScientist report that
arrived after the review was finished and was reconciled against it; each claim was traced to its own
paper and cached before anything was annotated, as `genes/human/RFX5/RFX5-notes.md` records.

## Why the two should agree

A gene review says what the normal protein does. A dismech entry says what goes wrong. A
reader should be able to go from one to the other on the same activity term. dismech
curators are asked to take the term from `core_functions`, so a missing or vague core
function here turns into a missing or vague mechanism there.

| Question | Rule here | What dismech does with it |
|---|---|---|
| Is it a transcription factor, a coregulator or general machinery? | The three classes in the [synthesized guidelines](tf-synthesized-guidelines.md) | Uses the same class; never binds GO:0003700 to a coregulator |
| Activator or repressor? | GO:0001228 or GO:0001227 only on direct evidence; otherwise GO:0000981 with the process terms | Same, plus a `modifier` for the change in disease |
| Which transcription factor does a coregulator act on? | `substrates` of the coregulator | Gives the partner its own node |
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
| TWIST1 | Core function covers E-box regulation only. TWIST1 also inhibits the RUNX2 protein (PMID:15030764), which dismech models as its own step. Decide whether that is a second core function (GO:0140416, with RUNX2 as substrate). |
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

- Done: partner rule agreed and applied to the six pilot coactivators
- Done: module for the RFX-CIITA step at MHC class II promoters
- Done: review RFX5, then reconcile the late OpenScientist report into it
- Todo: decide whether the NLRC5/MHC class I arm is a sibling module or belongs in the RFX-CIITA one (#11806)
- Todo: add partners to the other 146 human coregulator core functions, starting with those dismech uses
- Todo: name the transcription factor in the 64 module annotons that have no target, and check the two that name DNA
- Todo: settle the TP53 and TWIST1 core functions and review SKI
- Todo: review the ten genes in the table, checking each dismech entry against the result
- Todo: re-run the dismech audit and update the counts above
