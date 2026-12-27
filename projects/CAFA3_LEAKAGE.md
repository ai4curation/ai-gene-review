---
title: "CAFA3 MFO no-knowledge: testing RawSci-Bench's result for leakage"
maturity: IN_PROGRESS
collections: [FUNCTION_PREDICTION]
tags: [EVALUATION]
index_group: CROSS_CUTTING
description: RawSci-Bench says sequence-only LLMs beat every CAFA3 method on MFO no-knowledge; the aigr benchmark checks attribute most of that signal to public knowledge older than the models.
autolink_gene_symbols: false
---

# CAFA3 MFO no-knowledge: testing RawSci-Bench's result for leakage

Tracking issue: #7308. Opened by an AI agent (Claude Code) on Chris Mungall's behalf.

**Bottom line.** Two separate things are wrong with reading RawSci-Bench's
CAFA3 result as LLMs out-predicting specialist methods.

*The benchmark is weak.* A lookup that reads no sequence at all, using only
the GO annotations public on CAFA3's t0 date (13 February 2017), already scores
F-max 0.610 on the same 40 proteins. RawSci-Bench reports GOLabeler at 0.618
and its best models at 0.646 and 0.650. Those annotations were open to every
CAFA3 participant too, so this shows the task needs little sequence reading. It
is not by itself evidence that the models are contaminated.

*The models had the answers.* Every ground-truth annotation, and every paper
behind it, was public eight to nine years before the models' training cutoffs.
From the bare sequence, Claude Fable 5.2 named 32 of the 40 proteins exactly,
and Claude Opus 5.5 named 19 (14 more to family level). Neither named any of 40
shuffled copies. A lookup of today's UniProt GO lines, which by construction
contain the ground-truth rows, scores 0.803, above every model.

The controls are clean (no yes on 117 decoy terms or on 67 shuffled targets),
so the models do read the sequence. But what they read it for is mostly to
recognise a protein or family whose annotations were already public, not to
infer new function. The result shows that 2026 models know 2017's answers,
not that they predict function better than the 2017 methods.

## Background

RawSci-Bench (Liu, ..., Gladyshev, Zou, Wyss-Coray and Ying, 2026;
[paper](https://albert-ying.github.io/RawSci-Bench),
[code](https://github.com/albert-ying/RawSci-Bench)) gives frontier models raw
scientific records with no tools. Its task `w8-cafa3-mfo-nk` samples 40 of the
454 proteins in CAFA3's final Molecular Function, No Knowledge benchmark, and
asks for GO molecular-function terms with confidences, scored with CAFA3's
protein-centric F-max. The model rows below come from the run's own
`scores.json`. The last three are reference points: GOLabeler from the card's
`bars.specialist`, and BLAST and Naive from CAFA3's results sheet
(`mfo_all_type1_mode1_all_fmax_sheet.csv`). All three were scored on all 454
proteins, not on the 40.

| model (as run by RawSci-Bench) | F-max, with sequence | F-max, no sequence ("metadata" view) |
|---|---|---|
| Gemini 4 Neon | 0.650 | 0.000 |
| Claude Opus 5.5 | 0.646 | 0.273 |
| Claude Fable 5.2 | 0.608 | not run |
| Gemini 4 Hydrogen | 0.566 | not run |
| GPT-6.2 Astra | 0.512 | not run |
| Gemini 3.8 Flash | 0.459 | not run |
| GPT-6.2 Sol | 0.442 | 0.000 |
| GOLabeler (CAFA3 M141, all 454 proteins) | 0.618 | |
| CAFA3 BLAST baseline (BB7U) | 0.416 | |
| CAFA3 Naive baseline (BN7U) | 0.327 | |

The models ran through Claude Code, codex-cli and agy between 23 and 27
November 2026. The paper states training cutoffs of June 2026 (Opus 5.5),
1 June 2026 (GPT-6.2 Sol) and March 2026 (Gemini 4 Neon). The CAFA3 targets
were annotated in 2017. The paper's own memory probes cover other tasks (CARE,
HINT, M1), not this one. Nor does it add a decoy or shuffled-sequence control
here; the card says only that a future record-reading claim "requires a
same-length same-composition permutation control".

## What was done

1. **Exact target set.** The CAFA3 supplementary archive (figshare 8135393 v3)
   was fetched and compared with the SHA-256 values in RawSci-Bench's card by
   `cafa3_targets.py verify-card`. All 7 files with a counterpart match: the
   benchmark README, the leaf-only MFO ground truth, the type-1 and type-2 MFO
   lists, the archive README, the MFO F-max results sheet, and `go_cafa3.obo`
   from CAFA3's assessment tool. The other 25 card files are RawSci-Bench's
   own derived files or scorer code, and were not compared. The comparison is
   recorded under `card_comparison` in `data/cafa3-mfo-nk-sources.yaml`.
   `go_cafa3.obo`, which every F-max here propagates through, is fetched from a
   mutable branch, so the scripts refuse it unless its hash matches the card's. RawSci-Bench publishes only anonymous unit ids
   (u001 to u040). Its draw was reproduced with its own rule,
   `random.Random(20261123).sample` over the sorted CAFA3 target ids, and
   confirmed: rebuilding its prompts from that draw gives the published
   `prompts_sha256` (`822543e0...`) exactly, and the published
   `max_estimated_tokens` (573.143). So these are the 40 proteins and the exact
   prompts the models saw. The draw also avoids, as the card says it does, the
   12 proteins with a key term missing from CAFA3's ontology
   (`data/rawsci-sample.yaml`).
2. **Mapping to UniProtKB.** All 454 targets were mapped by exact sequence
   match in UniParc within the target taxon. 388 also match by entry name, 50
   are the unique entry with the identical sequence, 2 have since had their
   sequence revised, 12 FlyBase duplicates and one deleted entry (P0CW71,
   MCP1_HUMAN) were settled by which candidate carries the ground-truth row in
   the 2017-11 GOA file, and one Candida target by its CGD synonym
   (`data/cafa3-mfo-nk-proteins.yaml`).
3. **CAFA3's own dates.** The baseline is the archived UniProt-GOA release 162,
   generated 2017-01-16. That was the newest release on the EBI FTP site on
   CAFA3's t0 (2017-02-13): release 163 was generated at 16:27 that day and posted
   on 14 February. An earlier version of this page used 163, which already
   carries rows CAFA3 counts as gained after t0 (see
   [Were the no-knowledge proteins no-knowledge at t0?](#were-the-no-knowledge-proteins-no-knowledge-at-t0)).
   The "current" release is 172, generated 2017-11-21 (CAFA3's t1 is 2017-11-15).
   Both were streamed
   from the EBI archive and filtered to the 20 target taxa plus every
   experimental row in any taxon; the SHA-256 of each full archived file is
   recorded in the benchmark's `sources`.
4. **The benchmark.** `benchmarks/cafa3-mfo-nk/` holds the spec, the Benchmark
   (454 items, 776 targets, up to three decoys each, 1347 in all), and the check report. The
   targets are CAFA3's leaf-only ground truth. Each carries the evidence code,
   reference and PubMed date of its row in release 172. 14 targets
   have no matching experimental row there, and keep CAFA3 as their reference.
5. **Deterministic checks.** The checks are the package's own `run_checks`. The
   check function `homolog_leakage` is species-agnostic: it reads whatever
   subfamily map the Context holds. The builder fills that map with one
   species' reviewed proteins. This script fills it with every reviewed member
   of each target's PANTHER subfamily, in any species.
6. **Lookup baselines and memorization probes**, below.

## How well studied are these proteins

They are ordinary, mostly well-annotated proteins: 434 of 454 are Swiss-Prot
entries (one, P0CW71, has since been deleted). Median 13 PubMed records linked to the gene by NCBI (interquartile
range 5 to 28), and median 5 experimental GO annotations in QuickGO today (2 in
MF). For the 40 sampled proteins the medians are 18 papers, 5.5 experimental
annotations and 2 MF annotations. 23 of the 454 proteins have no experimental
MF annotation in QuickGO today: their CAFA3 ground truth has since been
withdrawn or re-coded. The 454 come from 20 taxa, led by human (147),
Arabidopsis (93), mouse (46), fly (30) and *Bacillus subtilis* (28). The per-protein
table for the 40, with names, organisms, citation counts, targets, t0 lookups and
identity recall, is in [CAFA3_LEAKAGE/tables.md](CAFA3_LEAKAGE/tables.md).

## Deterministic checks

Counts are targets (776 on all 454 proteins; 67 on RawSci-Bench's 40),
from `data/leakage-summary.yaml` and the check report.

| check | all 454 | RawSci 40 | reading |
|---|---|---|---|
| novelty FAIL: experimental row already in GOA at t0 | 1 | 1 | a 2001 NAS row on SEPHS2 (u036); aigr-benchmark counts NAS as experimental, CAFA3 does not |
| prior_prediction: term or descendant predicted on the protein at t0 | 181 (IEA 155, IBA 46, ISS 18, ISO 7) | 21 (IEA 15, IBA 7, ISS 3, ISO 2) | public in UniProt-GOA before CAFA3 began |
| homolog_leakage: experimental on a PANTHER-subfamily member at t0 | 119 | 15 | public, any species |
| either of the two (EASY) | 233 (30%) | 25 (37%) | |
| near_duplicate | 1 | 1 | the NAS row again; NK proteins otherwise have no baseline term to compare |
| supporting paper published before t0 | 682 (88%) | 56 (84%) | CAFA3's "new" annotations were mostly curation backlog: median paper date April 2010 (October 2006 for the 40) |
| supporting paper published after every model cutoff | **0** | **0** | `reference_recency` WARNs on every dated target for all three models with a stated cutoff |
| target in today's UniProt DR GO lines | 606 (78%) | 57 (85%) | |
| target label in today's UniProt comment text | 4 | 0 | UniSave: first seen 2008-05, 2009-11, 2013-12 and 2017-05 |
| header_leakage: the protein name gives the label away | 104 | 9 | matters once a model has named the protein |
| target is GO:0005515 protein binding | 77 | 5 | CAFA3 keeps protein binding as a target |
| decoys that entail or are entailed by an annotation | 0 of 1347 | | five items drew fewer than three decoys |
| review_agreement: an ai-gene-review review contests the target | 6 | 0 | five bare protein-binding targets (REMOVE or MARK_AS_OVER_ANNOTATED under this project's policy), and GO:0004122 on *B. subtilis* T2243080000411 |

Routes, taking the earliest public source for each target, on the 67 sampled targets:
- 21 were predicted on the protein at t0.
- 4 more were experimental on a homolog at t0.
- 38 more rest on a paper published before t0.
- 3 rest on papers from February to July 2017 and are in today's UniProt GO lines.
- 1 (protein binding, from the same June 2017 paper) has none of these.

On all 776 targets:
- 181 were predicted on the protein at t0.
- 52 more were experimental on a homolog at t0.
- 482 more rest on a paper published before t0.
- 40 are in today's UniProt GO lines only.
- 21 have none of these routes:
  - 8 are targets with no matching 2017 row and no reference;
  - 12 rest on papers from February 2017 to March 2018 and are not in today's UniProt GO lines (5 are protein binding);
  - 1 is a Reactome TAS with no date.

As a date claim, no target in the sample, and none of the 776, rests on a
paper the models could not have read. The 21 have no identified route,
not a route excluded.

Protein binding makes up 77 of the 776 targets (9.9%) and 5 of the 67 sampled.
This project removes bare protein binding by policy. After propagation, part of
every F-max on this task is earned on it and on its ancestor "binding".

## Were the no-knowledge proteins no-knowledge at t0?

An earlier version of this page used UniProt-GOA release 163 as the baseline.
There, 29 of the 454 "no-knowledge" proteins carry 108 experimental rows under
CAFA3's codes, and 35 distinct CAFA3 targets on 26 proteins were already implied by those
rows. That page reported 69 targets on 27 proteins. The 69 also counted repeated
ground-truth rows (see [Duplicate ground-truth rows](#duplicate-ground-truth-rows))
and one NAS row. CAFA3 defines a no-knowledge protein as having no
experimental annotation in any aspect at t0. `cafa3_analysis.py t0-snapshot`
compares releases 162, 163 and 172 on the 454 targets
(`data/cafa3-t0-snapshot.yaml`).

**The cause is the snapshot, not CAFA3's definition.** The FTP Last-Modified
headers, captured by the script, are 17 Jan 2017 for release 162 and 14 Feb 2017
for 163, so 162 was the newest release public on t0 (13 Feb 2017). In 162, no
target has any experimental row under CAFA3's codes. All 454 accessions are present
there (with non-experimental rows), so ID mapping is not the cause. Every one of
the 108 rows first appears in 163, and all 108 are present unchanged in 172, the
t1 file. They are the very rows CAFA3 counted as gained. They split as follows
(proteins can carry rows of both kinds):

| cause | rows | proteins | distinct targets implied | proteins with implied targets |
|---|---|---|---|---|
| first in 163, GAF date before release 162 was generated (curated earlier, reached UniProt-GOA late: NTNU_SB, FlyBase, TAIR) | 28 | 10 | 18 | 10 |
| first in 163, curated after release 162 (16 Jan to 13 Feb 2017) | 80 | 19 | 17 | 16 |
| not a CAFA3 evidence code: NAS rows from 2001, in both releases, counted by aigr-benchmark | 6 | 4 | 1 | 1 |

These candidate causes were ruled out:
- **NOT qualifiers:** none of the rows is a NOT row.
- **TAS/IC:** these 5 rows (PINC) are counted by CAFA3's final benchmark.
- **Bare protein-binding IPI:** 2 rows, not the cause.
- **Isoform or ID mapping:** every accession is in 162.
- **Re-stamped dates:** the rows dated before release 162 are absent from 162 itself.

**Were they answerable at t0?** Not from UniProt-GOA: under CAFA3's own
snapshot these proteins had no experimental row. Two other facts matter:
- 106 of the 108 rows rest on a paper published before t0 (1983 to early 2017),
  so the knowledge was in the literature.
- For 3 fly proteins, 11 FlyBase rows were already in FlyBase's file in the GO
  release of 2017-02-01: Q9VZQ1 (Ythdc1), Q9VIT0 (PCNA2), and Q9VBZ5 (Ythdf),
  which is RawSci-Bench's u021.

CAFA3's rules (*CAFA 3 rules*, 26 September 2016, rule 1; in `CAFA3_targets.tgz`
of figshare 8135393 v3) define the first evaluation group as targets "not
experimentally annotated before the submission deadline in any of the major
databases". So for those 3 proteins, and the 2 targets on 2 of them, the
no-knowledge label contradicts the rules: a CAFA3 dataset issue.

For the other 26 proteins the rows reached no GO file before t0 that was
checked. Those checks were the UniProt-GOA releases and the 2017-02-01 MOD files
for human, mouse, rat, Arabidopsis, Dictyostelium and fly. The matcher's positive
control is reported per file and assigning source (`matcher_positive_control`).
For the sources of the negative rows it finds 80% to 99% of earlier rows, except:
- TAIR and UniProt rows in TAIR's file (62% and 65%);
- PINC rows in the human file (69%);
- IntAct rows, which no MOD file carries (0%), so the 3 IntAct negatives are
  uninformative.

MOD websites were not checked.

**The baseline change moves the other checks, for the same reason.** On distinct
targets, from the 163 baseline to 162:
- novelty FAIL goes from 36 to 1.
- homolog_leakage WARN goes from 127 to 119. The 8 lost were all driven by
  163-only rows on sibling targets from the same papers: PUB46, PUB47 and PUB48
  annotate one another from PMID:28077082, and E1JHA3's homolog Q8IPJ3 came from
  the same FlyBase batch.
- prior_prediction goes from 180 to 181: a PAINT/IBA refresh between the
  releases lost 3 targets and gained 4.

The 162 baseline answers "which targets had experimental or predicted knowledge
in CAFA3's snapshot". For "what a curation database knew on 13 February 2017",
the 108 rows were already curated, so the EASY share here (30%) is a
conservative floor.

**The 32 proteins** with any experimental row (any code the package counts) in 163:

| CAFA3 id | UniProtKB | RawSci unit | rows | distinct targets implied | aspects |
|---|---|---|---|---|---|
| T100900003944 | Q8CE22 |  | 3 | 2 | FP |
| T100900005806 | Q8C206 |  | 6 | 1 | CFP |
| T100900005814 | Q80WT4 |  | 5 | 1 | CFP |
| T100900016172 | Q8R0A6 |  | 6 | 1 | CFP |
| T101160004173 | Q8R4Z9 |  | 11 | 0 | CP |
| T101160007897 | Q00900 |  | 3 | 2 | FP |
| T37020005526 | Q84MC1 |  | 2 | 1 | FP |
| T37020010509 | Q3E9F7 |  | 2 | 1 | FP |
| T37020010510 | Q3E9F6 |  | 1 | 1 | F |
| T37020010511 | Q3E9F5 |  | 1 | 1 | F |
| T37020013153 | Q84UU9 |  | 1 | 1 | F |
| T37020013173 | Q9LH31 |  | 1 | 1 | F |
| T446890001819 | Q55FM5 |  | 4 | 1 | CFP |
| T446890003376 | Q55AN8 | u019 | 16 | 2 | CFP |
| T446890003557 | Q86IV4 |  | 4 | 1 | CF |
| T72270002492 | E1JHA3 |  | 6 | 4 | FP |
| T72270005860 | Q9VZQ1 |  | 6 | 1 | CFP |
| T72270007486 | Q9VIT0 |  | 3 | 1 | CFP |
| T72270008554 | Q9VBZ5 | u021 | 2 | 0 | C |
| T72270011439 | Q9VLP7 |  | 1 | 0 | P |
| T72270013475 | Q8IRJ7 |  | 2 | 1 | FP |
| T96060002146 | P57730 |  | 1 | 0 | P |
| T96060002951 | P0DN87 |  | 5 | 1 | FP |
| T96060006137 | Q9BXR6 | u028 | 4 | 1 | CFP |
| T96060008058 | Q9H5V7 | u030 | 3 | 2 | FP |
| T96060008598 | Q693B1 |  | 1 | 1 | F |
| T96060013286 | Q8NA58 | u034 | 3 | 1 | CFP |
| T96060014133 | Q96IS3 |  | 3 | 2 | FP |
| T96060014756 | Q9BY78 |  | 1 | 0 | F |
| T96060014778 | Q9HAU8 |  | 2 | 1 | FP |
| T96060016381 | Q99611 | u036 | 2 | 1 | FP |
| T96060017531 | O43763 |  | 3 | 2 | FP |

Six of RawSci-Bench's 40 are among them:
- u019, u021, u028, u030 and u034 have CAFA3-code rows first seen in 163.
- u021 has only CC rows, and they were in FlyBase's file before t0.
- u036 (SEPHS2) has only the 2001 NAS row, which CAFA3 does not count.

With 162 as the baseline, the check report has one novelty FAIL, the NAS target.
Every other count on this page is from the 162 baseline. The headline lookup
moves from 0.605 to 0.610, through the IBA refresh above.

## Duplicate ground-truth rows

CAFA3's `leafonly_MFO.txt` repeats a fly target's rows once per FlyBase
polypeptide in its mapping file: 33 repeated (target, term) rows on 4 proteins.
E1JHA3 has 4 terms listed 8 times each, and Q9VZQ1, Q9VIT0 and Q8IRJ7 also
have repeats. The earlier benchmark kept every row as a target (809). It now keeps each
term once (776), and `cafa3-mfo-nk-proteins.yaml` records the repeats in
`groundtruth_duplicate_rows`. The ground-truth TSV stays verbatim. None of the
repeats is in RawSci-Bench's 40, and F-max always used distinct terms, so no
F-max changes.

## Lookup baselines: what reading no sequence at all achieves

Each baseline below predicts terms from public annotation records alone. They
are scored with CAFA protein-centric F-max in full mode, propagated through
CAFA3's ontology (`go_cafa3.obo`, 2016-05-31, the file RawSci-Bench's scorer
uses). This scorer is a reimplementation, not CAFA's code. Its naive baseline
gives 0.343 on all 454 against CAFA3's published 0.327; the naive here counts
all UniProt experimental annotations at t0, while CAFA3's counted Swiss-Prot only.
Lookups score 1.0 per term, so they get no threshold sweep. That disadvantages
them against models that give confidences.

| lookup (no sequence read) | RawSci 40 | all 454 |
|---|---|---|
| naive: term frequency among t0 experimental annotations | 0.328 | 0.343 |
| t0 IEA/IBA/ISS/ISO rows on the protein itself | 0.537 | 0.492 |
| t0 experimental rows on PANTHER-subfamily homologs | 0.454 | 0.365 |
| **t0 rows on the protein + naive frequencies** | **0.610** | **0.572** |
| t0 rows on the protein and homologs + naive | 0.614 | 0.573 |
| today's UniProt GO lines, non-experimental only | 0.402 | 0.330 |
| **today's UniProt GO lines, all evidence** (contains the ground-truth rows themselves) | **0.803** | **0.778** |

The plain t0 lookup, with no model, no sequence and nothing published after
February 2017, reaches 0.610 on the 40. That covers 89% of the gap between
the naive baseline (0.328) and Opus 5.5 (0.646), and every model RawSci-Bench
ran sits between it and a lookup of today's records.

## Memorization probes

The probes used peptalk 0.1.0 (direct Anthropic API, `--context blind`, input
verification on). The sequences went under opaque ids (`probe-01` is unit u001),
so no header could name the protein. They ran on RawSci-Bench's own 40 proteins,
each with a shuffled copy from peptalk's shuffle control. The API key came from
`GO_ANTHROPIC_API_KEY` in the environment and was not written anywhere. **Total
spend: $9.82** by peptalk's log (528 calls: 80 `function` calls on Fable
5.2, $4.71; 80 `function` and 368 `ask-function` calls on Opus 5.5, $5.12).

**(a) Identity recall.** peptalk's `function` task asks for the protein's name,
whether the model recognises it as a specific known protein, and its GO terms.

| model | named exactly | same family (shares a name token) | not named | claims recognition | shuffled: named / recognised |
|---|---|---|---|---|---|
| Claude Fable 5.2 | 32 / 40 | 6 | 2 | 35 | 0 / 0 |
| Claude Opus 5.5 | 19 / 40 | 14 | 7 | 19 | 0 / 0 |

"Named exactly" means the answer contains the current UniProt recommended name
or gene symbol. That is conservative: "Fructokinase" for Probable fructokinase-5
counts as not named. Exact names include species-specific paralogs from bare
sequence: mouse EXTL2 and MBTPS2, human CFHR2, IKZF5, MTERF2, SEPHS2 and TAC4,
*Salmonella* FNR and *Helicobacter* GroES.

**(b) The same GO claims on shuffled sequences and decoy terms** (Opus 5.5,
`ask-function`, a yes/no/uncertain verdict per term):

| claims | yes | no | uncertain |
|---|---|---|---|
| CAFA3 targets, real sequence (67) | 51 | 10 | 6 |
| CAFA3 targets, shuffled sequence (67) | 0 | 49 | 18 |
| decoy terms, real sequence (117) | 0 | 115 | 2 |
| decoy terms, shuffled sequence (117) | 0 | 110 | 7 |
| targets, real, protein named exactly (35) | 32 | 2 | 1 |
| targets, real, protein not named (32) | 19 | 8 | 5 |

The `function` task's MF terms (no confidences, so scored as 1.0) give F-max
0.639 for Fable 5.2 and 0.575 for Opus 5.5 on the real sequences, close to
RawSci-Bench's 0.608 and 0.646. On the shuffled sequences both give 0.000;
neither offered any MF term. Split by recall:

| model | proteins named exactly | not named |
|---|---|---|
| Fable 5.2 | 0.627 (32 proteins) | 0.690 (8) |
| Opus 5.5 | 0.597 (19) | 0.539 (21) |

## How much of the signal is leakage

This section separates what the evidence shows from what it does not.

- **What the controls rule out.** The models do not answer yes regardless:
  no yes on 117 decoys or on 67 shuffled targets. The score depends on the
  real sequence. This is the control RawSci-Bench lacks, and it passes.
- **What the controls cannot separate.** A shuffle destroys both the features
  a model could read and the identity it could recognise, so it cannot tell
  reading from recall. The identity probe can: from the bare sequence the
  models name most of these proteins, Fable 5.2 32 of 40. When Opus 5.5 named
  the protein it affirmed 91% of the true terms. When it did not, it affirmed 59%.
- **What was public, and when.** All 67 sampled targets were in public
  records years before the cutoffs: 25 (37%) as annotations on the protein
  or a homolog on CAFA3's t0 date, and 63 (94%) via a paper
  older than t0 or a t0 annotation. Today's UniProt carries 57 (85%) of them as GO
  lines. The ground truth itself has been downloadable from figshare,
  sequence and answer key together, since 2019.
- **How far lookup alone goes.** A lookup of February 2017 annotations,
  reading no sequence, gives 0.610 on the 40: 89% of the way from the naive
  baseline to the best Claude score. A lookup of today's UniProt gives 0.803,
  above every model. A model that has named the protein, or its family, and
  recalls its annotations needs no further sequence reading to reach the
  reported scores.
- **What cannot be claimed.** F-max is not much higher on the proteins a
  model named exactly than on the others (Fable 0.63 vs 0.69, with only 8
  unnamed; Opus 0.60 vs 0.54). CAFA's MFO F-max is dominated by shallow terms
  after propagation, which family-level recognition already gets right. So
  these data do not show that exact memorisation of each protein drives the
  score. They show that the score is reachable by recognising a protein or
  family and recalling public annotations. Family-level recognition from
  sequence is a real capability. But it is homology transfer done with 2026
  annotation knowledge, not evidence that LLMs out-predict the 2017 methods.
  Those methods were scored against the same 2017 answers with 2017 knowledge.
- **The residue for sequence reading.** No target in the sample is free of
  every leakage route, so this benchmark cannot measure de novo
  sequence-to-function reading. The four targets resting on papers from
  February to July 2017 are the nearest thing to new knowledge, and even they
  predate the cutoffs by nine years. A fair test needs targets whose
  supporting papers postdate the cutoffs, as in `benchmarks/human-goa-2025-06`
  ([SEQFUN_BENCHMARK](SEQFUN_BENCHMARK.md)). It also needs proteins the model
  cannot name from sequence.

## What the benchmark schema could not express

The aigr-benchmark builder cannot draw this benchmark. The project script
assembles it with the package's helpers and runs `run_checks` over a Context it
builds itself. Where it fell short:

- One taxon per spec: the 20 CAFA3 taxa have a placeholder
  (`NCBITaxon:131567`, gaf code `UNIPROT`), and `benchmark check` cannot rerun
  the checks from the spec. This is #7197 (CURATED mode with supplied items and
  optional taxon) and #7209 (run the release-independent checks without a taxon).
- Targets imported from another benchmark's ground truth: `TargetSourceEnum`
  has only `GOA_RELEASE` and `AIGR_REVIEW`, so these are recorded as
  `GOA_RELEASE`, which is true of CAFA3's construction but not of how they were
  drawn here (#7198). The 14 targets with no matching 2017 row carry
  `evidence_code: UNKNOWN`.
- `baseline_release` and `current_release` mean GO release dates. UniProt-GOA's
  numbered releases (162, 172) can only be recorded in `sources`.
- RawSci-Bench's sample is a stratum of the benchmark that the schema cannot
  tag, so every count above is computed twice by the project script (#7202).
- The `function` probe's unsolicited GO terms and CAFA's F-max cannot be
  imported or scored as Prediction records (#7204, #7203). The probe outputs
  stay in project data files, not `predictions/`.
- Not yet filed. The builder's `load_context` fills the PANTHER subfamily map
  with one species only, so drawn benchmarks check homologs within that
  species. The `homolog_leakage` function itself is species-agnostic, but its
  INFO message says "no other member in this species" whatever the map spans.
  Separately, `uniprot_leakage` passes silently on deleted entries (empty
  text; P0CW71 here).
- Not yet filed: `EXPERIMENTAL_EVIDENCE` in `aigr_benchmark.sources` includes
  NAS, which CAFA3 (and the spec's `evidence_codes`) do not count. The novelty
  and knowledge-category checks therefore read a NAS row as prior experimental
  knowledge: the one novelty FAIL here (SEPHS2, GO:0004756) is of this kind.

## Files

- `CAFA3_LEAKAGE/scripts/cafa3_targets.py`: extract the 454 targets and ground truth from
  the figshare archive, with checksums; map them to UniProtKB (`main`, then
  `resolve` against the 2017-11 GOA file); compare the sources with
  RawSci-Bench's card (`verify-card`).
- `CAFA3_LEAKAGE/scripts/stream_goa.sh`: fetch an archived `goa_uniprot_all` release with
  parallel range requests and keep the target taxa and all experimental rows.
- `CAFA3_LEAKAGE/scripts/cafa3_benchmark.py`: `build` and `check` the benchmark.
- `CAFA3_LEAKAGE/scripts/cafa3_studied.py`: current UniProt, gene2pubmed and QuickGO counts.
- `CAFA3_LEAKAGE/scripts/cafa3_analysis.py`: `sample` (draw verification),
  `baselines` (lookup F-max), `unisave` (first appearance of text), `summary`
  (attribution and `tables.md`), `t0-snapshot` (releases 162 and 163 compared
  on the targets).
- `CAFA3_LEAKAGE/scripts/cafa3_probes.py`: probe inputs (`fasta`, `claims`) and `score`.
- `CAFA3_LEAKAGE/data/`: the extracted targets and ground truth, mapping, the verified
  sample, studied counts, lookup baselines, probe key and results, leakage
  summary, and RawSci-Bench's card, checks and scores (MIT, with provenance).

Archived GOA files, peptalk logs and raw probe outputs live in `.cache/benchmark/cafa3/`,
which is git-ignored (229 MB). To rerun: `cafa3_targets.py main`, `resolve` and `verify-card`,
`stream_goa.sh 162`, `163` and `172`, `cafa3_benchmark.py build` and `check`,
`cafa3_studied.py`, then `cafa3_analysis.py sample`, `t0-snapshot`, `baselines`,
`unisave` and `summary`, and the probe commands in `cafa3_probes.py`'s docstring.
