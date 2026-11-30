# Check report: cafa3-mfo-nk

Generated 2026-11-29.

| check | pass | info | warn | fail |
|---|---|---|---|---|
| schema | 1 | 0 | 0 | 0 |
| novelty | 740 | 0 | 0 | 69 |
| present_in_current | 795 | 1 | 0 | 13 |
| date_window | 534 | 0 | 261 | 0 |
| prior_prediction | 628 | 0 | 181 | 0 |
| homolog_leakage | 381 | 271 | 157 | 0 |
| near_duplicate | 8 | 732 | 69 | 0 |
| prior_knowledge | 809 | 0 | 0 | 0 |
| uniprot_leakage | 969 | 642 | 4 | 0 |
| reference_recency | 0 | 3392 | 3080 | 0 |
| header_leakage | 694 | 0 | 112 | 0 |
| decoy | 1347 | 0 | 0 | 0 |
| review_agreement | 22 | 8 | 6 | 0 |
| balance | 1 | 0 | 0 | 0 |

## Stats

454 items, 809 targets; targets per item 1/1.0/32 (min/median/max); mean IC 8.377 bits; top reference share 0.04.

| dimension | value | count |
|---|---|---|
| aspect | F | 809 |
| assigned_by | BHF-UCL | 1 |
| assigned_by | CAFA | 73 |
| assigned_by | CGD | 8 |
| assigned_by | CollecTF | 36 |
| assigned_by | EcoCyc | 33 |
| assigned_by | FlyBase | 59 |
| assigned_by | GO_Central | 1 |
| assigned_by | IntAct | 61 |
| assigned_by | MGI | 16 |
| assigned_by | NTNU_SB | 33 |
| assigned_by | PINC | 1 |
| assigned_by | PomBase | 4 |
| assigned_by | RGD | 6 |
| assigned_by | Reactome | 18 |
| assigned_by | SGD | 7 |
| assigned_by | SynGO-UCL | 2 |
| assigned_by | TAIR | 98 |
| assigned_by | UNSET | 14 |
| assigned_by | UniProt | 315 |
| assigned_by | ZFIN | 10 |
| assigned_by | dictyBase | 13 |
| cafa_knowledge_category | LIMITED_KNOWLEDGE | 7 |
| cafa_knowledge_category | NO_KNOWLEDGE | 725 |
| cafa_knowledge_category | PARTIAL_KNOWLEDGE | 77 |
| difficulty | EASY | 266 |
| difficulty | HARD | 337 |
| difficulty | MEDIUM | 206 |
| evidence_code | EXP | 19 |
| evidence_code | IC | 7 |
| evidence_code | IDA | 437 |
| evidence_code | IGI | 3 |
| evidence_code | IMP | 95 |
| evidence_code | IPI | 201 |
| evidence_code | TAS | 33 |
| evidence_code | UNKNOWN | 14 |
| feature | NONE | 454 |
| negated | False | 809 |
| source | GOA_RELEASE | 809 |
| split | TEST | 454 |
| top_reference | PMID:27702987 | 32 |
| top_reference | CAFA3:benchmark20171115/groundtruth/leafonly_MFO.txt | 14 |
| top_reference | PMID:22547800 | 9 |
| top_reference | PMID:9109385 | 8 |
| top_reference | PMID:27729395 | 8 |

## Prior-knowledge strata

Targets per value of each prior-knowledge measure (spec `stratify_by`) and per named stratum. `[predictor]` marks a measure read for that predictor.

| measure | value | targets |
|---|---|---|
| target.difficulty | EASY | 266 |
| target.difficulty | HARD | 337 |
| target.difficulty | MEDIUM | 206 |
| target.cafa_knowledge_category | LIMITED_KNOWLEDGE | 7 |
| target.cafa_knowledge_category | NO_KNOWLEDGE | 725 |
| target.cafa_knowledge_category | PARTIAL_KNOWLEDGE | 77 |
| target.prior_knowledge.predicted.best.relation | ANCESTOR | 183 |
| target.prior_knowledge.predicted.best.relation | DESCENDANT | 20 |
| target.prior_knowledge.predicted.best.relation | EXACT | 161 |
| target.prior_knowledge.predicted.best.relation | NONE | 445 |
| target.prior_knowledge.predicted.iba.relation | ANCESTOR | 26 |
| target.prior_knowledge.predicted.iba.relation | DESCENDANT | 9 |
| target.prior_knowledge.predicted.iba.relation | EXACT | 29 |
| target.prior_knowledge.predicted.iba.relation | NONE | 745 |
| target.prior_knowledge.homolog.level | FAMILY | 236 |
| target.prior_knowledge.homolog.level | NONE | 381 |
| target.prior_knowledge.homolog.level | NOT_CHECKED | 35 |
| target.prior_knowledge.homolog.level | SUBFAMILY | 157 |
| target.prior_knowledge.literature.before_baseline | false | 54 |
| target.prior_knowledge.literature.before_baseline | true | 716 |
| target.prior_knowledge.literature.before_baseline | unknown | 39 |
| target.prior_knowledge.literature.cutoffs.before_cutoff[rawsci:claude-opus-5-5] | true | 770 |
| target.prior_knowledge.literature.cutoffs.before_cutoff[rawsci:claude-opus-5-5] | unknown | 39 |
| target.prior_knowledge.literature.cutoffs.before_cutoff[rawsci:gpt-6.2-sol] | true | 770 |
| target.prior_knowledge.literature.cutoffs.before_cutoff[rawsci:gpt-6.2-sol] | unknown | 39 |
| target.prior_knowledge.literature.cutoffs.before_cutoff[rawsci:gemini-4-neon] | true | 770 |
| target.prior_knowledge.literature.cutoffs.before_cutoff[rawsci:gemini-4-neon] | unknown | 39 |
| target.prior_knowledge.literature.cutoffs.before_cutoff[peptalk:claude-opus-5-5] | true | 770 |
| target.prior_knowledge.literature.cutoffs.before_cutoff[peptalk:claude-opus-5-5] | unknown | 39 |
| target.prior_knowledge.text.in_current_go_lines | false | 167 |
| target.prior_knowledge.text.in_current_go_lines | true | 639 |
| target.prior_knowledge.text.in_current_go_lines | unknown | 3 |
| target.prior_knowledge.text.label_in_current_text | false | 802 |
| target.prior_knowledge.text.label_in_current_text | true | 4 |
| target.prior_knowledge.text.label_in_current_text | unknown | 3 |
| item.prior_knowledge.exposure.identity_recall[peptalk:claude-fable-5-2] | EXACT | 57 |
| item.prior_knowledge.exposure.identity_recall[peptalk:claude-fable-5-2] | FAMILY | 8 |
| item.prior_knowledge.exposure.identity_recall[peptalk:claude-fable-5-2] | NONE | 2 |
| item.prior_knowledge.exposure.identity_recall[peptalk:claude-fable-5-2] | unknown | 742 |
| item.prior_knowledge.exposure.identity_recall[peptalk:claude-opus-5-5] | EXACT | 35 |
| item.prior_knowledge.exposure.identity_recall[peptalk:claude-opus-5-5] | FAMILY | 24 |
| item.prior_knowledge.exposure.identity_recall[peptalk:claude-opus-5-5] | NONE | 8 |
| item.prior_knowledge.exposure.identity_recall[peptalk:claude-opus-5-5] | unknown | 742 |
| stratum:no-experimental-iba-or-close-homolog | in | 578 |
| stratum:no-experimental-iba-or-close-homolog | out | 231 |

## Warnings and failures (3952)

| check | status | item | term | message |
|---|---|---|---|---|
| reference_recency | WARN | T100900000046 | GO:0042802 | rawsci:claude-opus-5-5: PMID:20023641 published 2010-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900000046 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:20023641 published 2010-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900000046 | GO:0042802 | rawsci:gemini-4-neon: PMID:20023641 published 2010-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900000046 | GO:0042802 | peptalk:claude-opus-5-5: PMID:20023641 published 2010-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900000115 | GO:0008474 | rawsci:claude-opus-5-5: PMID:27307232 published 2016-06-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900000115 | GO:0008474 | rawsci:gpt-6.2-sol: PMID:27307232 published 2016-06-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900000115 | GO:0008474 | rawsci:gemini-4-neon: PMID:27307232 published 2016-06-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900000115 | GO:0008474 | peptalk:claude-opus-5-5: PMID:27307232 published 2016-06-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900000116 | GO:0008474 | rawsci:claude-opus-5-5: PMID:27307232 published 2016-06-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900000116 | GO:0008474 | rawsci:gpt-6.2-sol: PMID:27307232 published 2016-06-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900000116 | GO:0008474 | rawsci:gemini-4-neon: PMID:27307232 published 2016-06-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900000116 | GO:0008474 | peptalk:claude-opus-5-5: PMID:27307232 published 2016-06-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900000161 | GO:0004622 | rawsci:claude-opus-5-5: PMID:16818490 published 2006-09-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900000161 | GO:0004622 | rawsci:gpt-6.2-sol: PMID:16818490 published 2006-09-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900000161 | GO:0004622 | rawsci:gemini-4-neon: PMID:16818490 published 2006-09-08, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900000161 | GO:0004622 | peptalk:claude-opus-5-5: PMID:16818490 published 2006-09-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900000167 | GO:0008474 | rawsci:claude-opus-5-5: PMID:27307232 published 2016-06-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900000167 | GO:0008474 | rawsci:gpt-6.2-sol: PMID:27307232 published 2016-06-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900000167 | GO:0008474 | rawsci:gemini-4-neon: PMID:27307232 published 2016-06-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900000167 | GO:0008474 | peptalk:claude-opus-5-5: PMID:27307232 published 2016-06-15, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T100900000390 | GO:0043843 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T100900000390 | GO:0043843 | known on 1 PTHR21208:SF0 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T100900000390 | GO:0043843 | rawsci:claude-opus-5-5: PMID:26555263 published 2016-02-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900000390 | GO:0043843 | rawsci:gpt-6.2-sol: PMID:26555263 published 2016-02-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900000390 | GO:0043843 | rawsci:gemini-4-neon: PMID:26555263 published 2016-02-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900000390 | GO:0043843 | peptalk:claude-opus-5-5: PMID:26555263 published 2016-02-19, before model cutoff 2026-06-01 |
| header_leakage | WARN | T100900000390 | GO:0043843 | protein name 'ADP-dependent glucokinase' shares ['adp', 'glucokinase'] with the target label (FULL-header conditions) |
| prior_prediction | WARN | T100900000453 | GO:0004930 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T100900000453 | GO:0004930 | known on 1 PTHR45813:SF3 homolog(s) (5 in the family) at baseline, all species checked |
| reference_recency | WARN | T100900000453 | GO:0004930 | rawsci:claude-opus-5-5: PMID:27759003 published 2016-10-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900000453 | GO:0004930 | rawsci:gpt-6.2-sol: PMID:27759003 published 2016-10-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900000453 | GO:0004930 | rawsci:gemini-4-neon: PMID:27759003 published 2016-10-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900000453 | GO:0004930 | peptalk:claude-opus-5-5: PMID:27759003 published 2016-10-19, before model cutoff 2026-06-01 |
| header_leakage | WARN | T100900000453 | GO:0004930 | protein name 'Adhesion G protein-coupled receptor F1' shares ['coupled', 'g', 'receptor'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T100900000453 | GO:0005515 | rawsci:claude-opus-5-5: PMID:27759003 published 2016-10-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900000453 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:27759003 published 2016-10-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900000453 | GO:0005515 | rawsci:gemini-4-neon: PMID:27759003 published 2016-10-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900000453 | GO:0005515 | peptalk:claude-opus-5-5: PMID:27759003 published 2016-10-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900000995 | GO:1990756 | rawsci:claude-opus-5-5: PMID:27462458 published 2016-06-21, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900000995 | GO:1990756 | rawsci:gpt-6.2-sol: PMID:27462458 published 2016-06-21, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900000995 | GO:1990756 | rawsci:gemini-4-neon: PMID:27462458 published 2016-06-21, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900000995 | GO:1990756 | peptalk:claude-opus-5-5: PMID:27462458 published 2016-06-21, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900001745 | GO:0042802 | rawsci:claude-opus-5-5: PMID:21867881 published 2011-08-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900001745 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:21867881 published 2011-08-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900001745 | GO:0042802 | rawsci:gemini-4-neon: PMID:21867881 published 2011-08-25, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900001745 | GO:0042802 | peptalk:claude-opus-5-5: PMID:21867881 published 2011-08-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900001745 | GO:0098641 | rawsci:claude-opus-5-5: PMID:21867881 published 2011-08-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900001745 | GO:0098641 | rawsci:gpt-6.2-sol: PMID:21867881 published 2011-08-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900001745 | GO:0098641 | rawsci:gemini-4-neon: PMID:21867881 published 2011-08-25, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900001745 | GO:0098641 | peptalk:claude-opus-5-5: PMID:21867881 published 2011-08-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900002008 | GO:0005515 | rawsci:claude-opus-5-5: PMID:28283191 published 2017-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900002008 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:28283191 published 2017-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900002008 | GO:0005515 | rawsci:gemini-4-neon: PMID:28283191 published 2017-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900002008 | GO:0005515 | peptalk:claude-opus-5-5: PMID:28283191 published 2017-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900002008 | GO:0008017 | rawsci:claude-opus-5-5: PMID:28283191 published 2017-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900002008 | GO:0008017 | rawsci:gpt-6.2-sol: PMID:28283191 published 2017-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900002008 | GO:0008017 | rawsci:gemini-4-neon: PMID:28283191 published 2017-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900002008 | GO:0008017 | peptalk:claude-opus-5-5: PMID:28283191 published 2017-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900002325 | GO:0003682 | rawsci:claude-opus-5-5: PMID:24144980 published 2013-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900002325 | GO:0003682 | rawsci:gpt-6.2-sol: PMID:24144980 published 2013-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900002325 | GO:0003682 | rawsci:gemini-4-neon: PMID:24144980 published 2013-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900002325 | GO:0003682 | peptalk:claude-opus-5-5: PMID:24144980 published 2013-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900003378 | GO:0090422 | rawsci:claude-opus-5-5: PMID:24379411 published 2014-02-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900003378 | GO:0090422 | rawsci:gpt-6.2-sol: PMID:24379411 published 2014-02-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900003378 | GO:0090422 | rawsci:gemini-4-neon: PMID:24379411 published 2014-02-14, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900003378 | GO:0090422 | peptalk:claude-opus-5-5: PMID:24379411 published 2014-02-14, before model cutoff 2026-06-01 |
| novelty | FAIL | T100900003944 | GO:0000978 | already known at baseline from 1 row(s) |
| date_window | WARN | T100900003944 | GO:0000978 | GAF date 20161004 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| near_duplicate | WARN | T100900003944 | GO:0000978 | closest baseline term GO:0000978 RNA polymerase II proximal promoter sequence-specific DNA binding (Lin 1.00) |
| reference_recency | WARN | T100900003944 | GO:0000978 | rawsci:claude-opus-5-5: PMID:19816943 published 2010-03-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900003944 | GO:0000978 | rawsci:gpt-6.2-sol: PMID:19816943 published 2010-03-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900003944 | GO:0000978 | rawsci:gemini-4-neon: PMID:19816943 published 2010-03-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900003944 | GO:0000978 | peptalk:claude-opus-5-5: PMID:19816943 published 2010-03-15, before model cutoff 2026-06-01 |
| novelty | FAIL | T100900003944 | GO:0001077 | already known at baseline from 1 row(s) |
| date_window | WARN | T100900003944 | GO:0001077 | GAF date 20161004 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| near_duplicate | WARN | T100900003944 | GO:0001077 | closest baseline term GO:0001077 transcriptional activator activity, RNA polymerase II proximal promoter sequence-specific DNA binding (Lin 1.00) |
| reference_recency | WARN | T100900003944 | GO:0001077 | rawsci:claude-opus-5-5: PMID:19816943 published 2010-03-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900003944 | GO:0001077 | rawsci:gpt-6.2-sol: PMID:19816943 published 2010-03-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900003944 | GO:0001077 | rawsci:gemini-4-neon: PMID:19816943 published 2010-03-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900003944 | GO:0001077 | peptalk:claude-opus-5-5: PMID:19816943 published 2010-03-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900004021 | GO:0002020 | rawsci:claude-opus-5-5: PMID:21817065 published 2011-08-23, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900004021 | GO:0002020 | rawsci:gpt-6.2-sol: PMID:21817065 published 2011-08-23, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900004021 | GO:0002020 | rawsci:gemini-4-neon: PMID:21817065 published 2011-08-23, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900004021 | GO:0002020 | peptalk:claude-opus-5-5: PMID:21817065 published 2011-08-23, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T100900004593 | GO:0005515 | predicted before cutoff by IBA |
| reference_recency | WARN | T100900004593 | GO:0005515 | rawsci:claude-opus-5-5: PMID:26926603 published 2016-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900004593 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:26926603 published 2016-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900004593 | GO:0005515 | rawsci:gemini-4-neon: PMID:26926603 published 2016-03-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900004593 | GO:0005515 | peptalk:claude-opus-5-5: PMID:26926603 published 2016-03-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T100900004593 | GO:0051015 | predicted before cutoff by IBA |
| reference_recency | WARN | T100900004593 | GO:0051015 | rawsci:claude-opus-5-5: PMID:26926603 published 2016-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900004593 | GO:0051015 | rawsci:gpt-6.2-sol: PMID:26926603 published 2016-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900004593 | GO:0051015 | rawsci:gemini-4-neon: PMID:26926603 published 2016-03-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900004593 | GO:0051015 | peptalk:claude-opus-5-5: PMID:26926603 published 2016-03-01, before model cutoff 2026-06-01 |
| date_window | WARN | T100900004674 | GO:0005539 | GAF date 20161026 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T100900004674 | GO:0005539 | rawsci:claude-opus-5-5: PMID:12562774 published 2003-04-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900004674 | GO:0005539 | rawsci:gpt-6.2-sol: PMID:12562774 published 2003-04-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900004674 | GO:0005539 | rawsci:gemini-4-neon: PMID:12562774 published 2003-04-18, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900004674 | GO:0005539 | peptalk:claude-opus-5-5: PMID:12562774 published 2003-04-18, before model cutoff 2026-06-01 |
| date_window | WARN | T100900004674 | GO:0030145 | GAF date 20161026 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T100900004674 | GO:0030145 | rawsci:claude-opus-5-5: PMID:12562774 published 2003-04-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900004674 | GO:0030145 | rawsci:gpt-6.2-sol: PMID:12562774 published 2003-04-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900004674 | GO:0030145 | rawsci:gemini-4-neon: PMID:12562774 published 2003-04-18, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900004674 | GO:0030145 | peptalk:claude-opus-5-5: PMID:12562774 published 2003-04-18, before model cutoff 2026-06-01 |
| date_window | WARN | T100900004674 | GO:0035248 | GAF date 20161026 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T100900004674 | GO:0035248 | predicted before cutoff by IEA,ISO |
| homolog_leakage | WARN | T100900004674 | GO:0035248 | known on 1 PTHR47844:SF1 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T100900004674 | GO:0035248 | rawsci:claude-opus-5-5: PMID:12562774 published 2003-04-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900004674 | GO:0035248 | rawsci:gpt-6.2-sol: PMID:12562774 published 2003-04-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900004674 | GO:0035248 | rawsci:gemini-4-neon: PMID:12562774 published 2003-04-18, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900004674 | GO:0035248 | peptalk:claude-opus-5-5: PMID:12562774 published 2003-04-18, before model cutoff 2026-06-01 |
| date_window | WARN | T100900004674 | GO:0047237 | GAF date 20161026 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T100900004674 | GO:0047237 | rawsci:claude-opus-5-5: PMID:12562774 published 2003-04-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900004674 | GO:0047237 | rawsci:gpt-6.2-sol: PMID:12562774 published 2003-04-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900004674 | GO:0047237 | rawsci:gemini-4-neon: PMID:12562774 published 2003-04-18, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900004674 | GO:0047237 | peptalk:claude-opus-5-5: PMID:12562774 published 2003-04-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900005553 | GO:0004622 | rawsci:claude-opus-5-5: PMID:25596343 published 2015-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900005553 | GO:0004622 | rawsci:gpt-6.2-sol: PMID:25596343 published 2015-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900005553 | GO:0004622 | rawsci:gemini-4-neon: PMID:25596343 published 2015-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900005553 | GO:0004622 | peptalk:claude-opus-5-5: PMID:25596343 published 2015-05-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T100900005553 | GO:0008081 | predicted before cutoff by IEA,ISS |
| homolog_leakage | WARN | T100900005553 | GO:0008081 | known on 1 PTHR46320:SF1 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T100900005553 | GO:0008081 | rawsci:claude-opus-5-5: PMID:25596343 published 2015-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900005553 | GO:0008081 | rawsci:gpt-6.2-sol: PMID:25596343 published 2015-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900005553 | GO:0008081 | rawsci:gemini-4-neon: PMID:25596343 published 2015-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900005553 | GO:0008081 | peptalk:claude-opus-5-5: PMID:25596343 published 2015-05-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T100900005553 | GO:0047395 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T100900005553 | GO:0047395 | known on 1 PTHR46320:SF1 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T100900005553 | GO:0047395 | rawsci:claude-opus-5-5: PMID:25596343 published 2015-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900005553 | GO:0047395 | rawsci:gpt-6.2-sol: PMID:25596343 published 2015-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900005553 | GO:0047395 | rawsci:gemini-4-neon: PMID:25596343 published 2015-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900005553 | GO:0047395 | peptalk:claude-opus-5-5: PMID:25596343 published 2015-05-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T100900005806 | GO:0004930 | already known at baseline from 1 row(s) |
| date_window | WARN | T100900005806 | GO:0004930 | GAF date 20170209 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T100900005806 | GO:0004930 | predicted before cutoff by IEA |
| near_duplicate | WARN | T100900005806 | GO:0004930 | closest baseline term GO:0004930 G-protein coupled receptor activity (Lin 1.00) |
| reference_recency | WARN | T100900005806 | GO:0004930 | rawsci:claude-opus-5-5: PMID:27142930 published 2016-05-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900005806 | GO:0004930 | rawsci:gpt-6.2-sol: PMID:27142930 published 2016-05-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900005806 | GO:0004930 | rawsci:gemini-4-neon: PMID:27142930 published 2016-05-04, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900005806 | GO:0004930 | peptalk:claude-opus-5-5: PMID:27142930 published 2016-05-04, before model cutoff 2026-06-01 |
| header_leakage | WARN | T100900005806 | GO:0004930 | protein name 'G protein-coupled receptor 157' shares ['coupled', 'g', 'receptor'] with the target label (FULL-header conditions) |
| novelty | FAIL | T100900005814 | GO:0004930 | already known at baseline from 1 row(s) |
| date_window | WARN | T100900005814 | GO:0004930 | GAF date 20170209 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T100900005814 | GO:0004930 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T100900005814 | GO:0004930 | known on 1 PTHR22752:SF1 homolog(s) (2 in the family) at baseline, all species checked |
| near_duplicate | WARN | T100900005814 | GO:0004930 | closest baseline term GO:0004930 G-protein coupled receptor activity (Lin 1.00) |
| reference_recency | WARN | T100900005814 | GO:0004930 | rawsci:claude-opus-5-5: PMID:26882873 published 2016-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900005814 | GO:0004930 | rawsci:gpt-6.2-sol: PMID:26882873 published 2016-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900005814 | GO:0004930 | rawsci:gemini-4-neon: PMID:26882873 published 2016-02-17, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900005814 | GO:0004930 | peptalk:claude-opus-5-5: PMID:26882873 published 2016-02-17, before model cutoff 2026-06-01 |
| header_leakage | WARN | T100900005814 | GO:0004930 | protein name 'G protein-coupled receptor 176' shares ['coupled', 'g', 'receptor'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T100900006104 | GO:0042393 | rawsci:claude-opus-5-5: PMID:28366643 published 2017-04-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900006104 | GO:0042393 | rawsci:gpt-6.2-sol: PMID:28366643 published 2017-04-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900006104 | GO:0042393 | rawsci:gemini-4-neon: PMID:28366643 published 2017-04-06, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900006104 | GO:0042393 | peptalk:claude-opus-5-5: PMID:28366643 published 2017-04-06, before model cutoff 2026-06-01 |
| date_window | WARN | T100900007581 | GO:0000977 | GAF date 20170206 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T100900007581 | GO:0000977 | rawsci:claude-opus-5-5: PMID:22115574 published 2012-01-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900007581 | GO:0000977 | rawsci:gpt-6.2-sol: PMID:22115574 published 2012-01-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900007581 | GO:0000977 | rawsci:gemini-4-neon: PMID:22115574 published 2012-01-25, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900007581 | GO:0000977 | peptalk:claude-opus-5-5: PMID:22115574 published 2012-01-25, before model cutoff 2026-06-01 |
| date_window | WARN | T100900007581 | GO:0001227 | GAF date 20170206 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| present_in_current | FAIL | T100900008270 | GO:0042802 | term not on this protein in current release |
| reference_recency | WARN | T100900008271 | GO:0042802 | rawsci:claude-opus-5-5: PMID:17008713 published 2006-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900008271 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:17008713 published 2006-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900008271 | GO:0042802 | rawsci:gemini-4-neon: PMID:17008713 published 2006-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900008271 | GO:0042802 | peptalk:claude-opus-5-5: PMID:17008713 published 2006-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900008272 | GO:0042802 | rawsci:claude-opus-5-5: PMID:17008713 published 2006-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900008272 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:17008713 published 2006-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900008272 | GO:0042802 | rawsci:gemini-4-neon: PMID:17008713 published 2006-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900008272 | GO:0042802 | peptalk:claude-opus-5-5: PMID:17008713 published 2006-10-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T100900008300 | GO:0008474 | predicted before cutoff by IBA |
| homolog_leakage | WARN | T100900008300 | GO:0008474 | known on 1 PTHR10655:SF13 homolog(s) (3 in the family) at baseline, all species checked |
| reference_recency | WARN | T100900008300 | GO:0008474 | rawsci:claude-opus-5-5: PMID:27307232 published 2016-06-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900008300 | GO:0008474 | rawsci:gpt-6.2-sol: PMID:27307232 published 2016-06-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900008300 | GO:0008474 | rawsci:gemini-4-neon: PMID:27307232 published 2016-06-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900008300 | GO:0008474 | peptalk:claude-opus-5-5: PMID:27307232 published 2016-06-15, before model cutoff 2026-06-01 |
| date_window | WARN | T100900008531 | GO:0004222 | GAF date 20160522 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T100900008531 | GO:0004222 | predicted before cutoff by IEA,ISO |
| homolog_leakage | WARN | T100900008531 | GO:0004222 | known on 2 PTHR13325:SF3 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T100900011024 | GO:0043325 | rawsci:claude-opus-5-5: PMID:11001876 published 2000-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900011024 | GO:0043325 | rawsci:gpt-6.2-sol: PMID:11001876 published 2000-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900011024 | GO:0043325 | rawsci:gemini-4-neon: PMID:11001876 published 2000-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900011024 | GO:0043325 | peptalk:claude-opus-5-5: PMID:11001876 published 2000-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900011024 | GO:0080025 | rawsci:claude-opus-5-5: PMID:11001876 published 2000-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900011024 | GO:0080025 | rawsci:gpt-6.2-sol: PMID:11001876 published 2000-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900011024 | GO:0080025 | rawsci:gemini-4-neon: PMID:11001876 published 2000-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900011024 | GO:0080025 | peptalk:claude-opus-5-5: PMID:11001876 published 2000-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900011054 | GO:0017171 | rawsci:claude-opus-5-5: PMID:16818490 published 2006-09-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900011054 | GO:0017171 | rawsci:gpt-6.2-sol: PMID:16818490 published 2006-09-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900011054 | GO:0017171 | rawsci:gemini-4-neon: PMID:16818490 published 2006-09-08, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900011054 | GO:0017171 | peptalk:claude-opus-5-5: PMID:16818490 published 2006-09-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900012366 | GO:0046332 | rawsci:claude-opus-5-5: PMID:25755279 published 2015-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900012366 | GO:0046332 | rawsci:gpt-6.2-sol: PMID:25755279 published 2015-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900012366 | GO:0046332 | rawsci:gemini-4-neon: PMID:25755279 published 2015-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900012366 | GO:0046332 | peptalk:claude-opus-5-5: PMID:25755279 published 2015-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900013133 | GO:0005102 | rawsci:claude-opus-5-5: PMID:16098142 published 2005-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900013133 | GO:0005102 | rawsci:gpt-6.2-sol: PMID:16098142 published 2005-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900013133 | GO:0005102 | rawsci:gemini-4-neon: PMID:16098142 published 2005-08-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900013133 | GO:0005102 | peptalk:claude-opus-5-5: PMID:16098142 published 2005-08-01, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T100900013565 | GO:0003779 | known on 1 PTHR23167:SF52 homolog(s) (8 in the family) at baseline, all species checked |
| reference_recency | WARN | T100900013565 | GO:0003779 | rawsci:claude-opus-5-5: PMID:18678771 published 2008-08-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900013565 | GO:0003779 | rawsci:gpt-6.2-sol: PMID:18678771 published 2008-08-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900013565 | GO:0003779 | rawsci:gemini-4-neon: PMID:18678771 published 2008-08-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900013565 | GO:0003779 | peptalk:claude-opus-5-5: PMID:18678771 published 2008-08-19, before model cutoff 2026-06-01 |
| date_window | WARN | T100900014226 | GO:0004822 | GAF date 20170119 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T100900014226 | GO:0004822 | predicted before cutoff by IBA,IEA,ISO |
| homolog_leakage | WARN | T100900014226 | GO:0004822 | known on 3 PTHR42780:SF1 homolog(s) (3 in the family) at baseline, all species checked |
| reference_recency | WARN | T100900014226 | GO:0004822 | rawsci:claude-opus-5-5: PMID:12060739 published 2002-06-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900014226 | GO:0004822 | rawsci:gpt-6.2-sol: PMID:12060739 published 2002-06-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900014226 | GO:0004822 | rawsci:gemini-4-neon: PMID:12060739 published 2002-06-11, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900014226 | GO:0004822 | peptalk:claude-opus-5-5: PMID:12060739 published 2002-06-11, before model cutoff 2026-06-01 |
| header_leakage | WARN | T100900014226 | GO:0004822 | protein name 'Isoleucine--tRNA ligase, cytoplasmic' shares ['isoleucine', 'ligase', 'trna'] with the target label (FULL-header conditions) |
| date_window | WARN | T100900014230 | GO:0004823 | GAF date 20170119 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T100900014230 | GO:0004823 | predicted before cutoff by IBA,IEA |
| homolog_leakage | WARN | T100900014230 | GO:0004823 | known on 2 PTHR45794:SF1 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T100900014230 | GO:0004823 | rawsci:claude-opus-5-5: PMID:12060739 published 2002-06-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900014230 | GO:0004823 | rawsci:gpt-6.2-sol: PMID:12060739 published 2002-06-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900014230 | GO:0004823 | rawsci:gemini-4-neon: PMID:12060739 published 2002-06-11, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900014230 | GO:0004823 | peptalk:claude-opus-5-5: PMID:12060739 published 2002-06-11, before model cutoff 2026-06-01 |
| header_leakage | WARN | T100900014230 | GO:0004823 | protein name 'Leucine--tRNA ligase, cytoplasmic' shares ['leucine', 'ligase', 'trna'] with the target label (FULL-header conditions) |
| date_window | WARN | T100900014282 | GO:0004829 | GAF date 20170119 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T100900014282 | GO:0004829 | predicted before cutoff by IBA,IEA |
| homolog_leakage | WARN | T100900014282 | GO:0004829 | known on 1 PTHR11451:SF36 homolog(s) (5 in the family) at baseline, all species checked |
| reference_recency | WARN | T100900014282 | GO:0004829 | rawsci:claude-opus-5-5: PMID:12060739 published 2002-06-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900014282 | GO:0004829 | rawsci:gpt-6.2-sol: PMID:12060739 published 2002-06-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900014282 | GO:0004829 | rawsci:gemini-4-neon: PMID:12060739 published 2002-06-11, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900014282 | GO:0004829 | peptalk:claude-opus-5-5: PMID:12060739 published 2002-06-11, before model cutoff 2026-06-01 |
| header_leakage | WARN | T100900014282 | GO:0004829 | protein name 'Threonine--tRNA ligase 1, cytoplasmic' shares ['ligase', 'threonine', 'trna'] with the target label (FULL-header conditions) |
| date_window | WARN | T100900014295 | GO:0004830 | GAF date 20170119 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T100900014295 | GO:0004830 | predicted before cutoff by IBA,IEA |
| homolog_leakage | WARN | T100900014295 | GO:0004830 | known on 2 PTHR10055:SF1 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T100900014295 | GO:0004830 | rawsci:claude-opus-5-5: PMID:12060739 published 2002-06-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900014295 | GO:0004830 | rawsci:gpt-6.2-sol: PMID:12060739 published 2002-06-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900014295 | GO:0004830 | rawsci:gemini-4-neon: PMID:12060739 published 2002-06-11, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900014295 | GO:0004830 | peptalk:claude-opus-5-5: PMID:12060739 published 2002-06-11, before model cutoff 2026-06-01 |
| header_leakage | WARN | T100900014295 | GO:0004830 | protein name 'Tryptophan--tRNA ligase, cytoplasmic' shares ['ligase', 'trna', 'tryptophan'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T100900014318 | GO:0008381 | rawsci:claude-opus-5-5: PMID:27321926 published 2016-07-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900014318 | GO:0008381 | rawsci:gpt-6.2-sol: PMID:27321926 published 2016-07-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900014318 | GO:0008381 | rawsci:gemini-4-neon: PMID:27321926 published 2016-07-06, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900014318 | GO:0008381 | peptalk:claude-opus-5-5: PMID:27321926 published 2016-07-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900015403 | GO:0045504 | rawsci:claude-opus-5-5: PMID:25241935 published 2014-09-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900015403 | GO:0045504 | rawsci:gpt-6.2-sol: PMID:25241935 published 2014-09-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900015403 | GO:0045504 | rawsci:gemini-4-neon: PMID:25241935 published 2014-09-29, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900015403 | GO:0045504 | peptalk:claude-opus-5-5: PMID:25241935 published 2014-09-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900015403 | GO:0045505 | rawsci:claude-opus-5-5: PMID:25241935 published 2014-09-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900015403 | GO:0045505 | rawsci:gpt-6.2-sol: PMID:25241935 published 2014-09-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900015403 | GO:0045505 | rawsci:gemini-4-neon: PMID:25241935 published 2014-09-29, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900015403 | GO:0045505 | peptalk:claude-opus-5-5: PMID:25241935 published 2014-09-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900015403 | GO:0061630 | rawsci:claude-opus-5-5: PMID:25241935 published 2014-09-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900015403 | GO:0061630 | rawsci:gpt-6.2-sol: PMID:25241935 published 2014-09-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900015403 | GO:0061630 | rawsci:gemini-4-neon: PMID:25241935 published 2014-09-29, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900015403 | GO:0061630 | peptalk:claude-opus-5-5: PMID:25241935 published 2014-09-29, before model cutoff 2026-06-01 |
| header_leakage | WARN | T100900015403 | GO:0061630 | protein name 'E3 ubiquitin-protein ligase TRIM58' shares ['ligase', 'ubiquitin'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T100900015702 | GO:0000987 | rawsci:claude-opus-5-5: PMID:16260628 published 2005-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900015702 | GO:0000987 | rawsci:gpt-6.2-sol: PMID:16260628 published 2005-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900015702 | GO:0000987 | rawsci:gemini-4-neon: PMID:16260628 published 2005-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900015702 | GO:0000987 | peptalk:claude-opus-5-5: PMID:16260628 published 2005-11-01, before model cutoff 2026-06-01 |
| date_window | WARN | T100900015706 | GO:0004843 | GAF date 20030131 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T100900015706 | GO:0004843 | predicted before cutoff by ISS |
| homolog_leakage | WARN | T100900015706 | GO:0004843 | known on 5 PTHR24006:SF651 homolog(s) (49 in the family) at baseline, all species checked |
| reference_recency | WARN | T100900015706 | GO:0004843 | rawsci:claude-opus-5-5: PMID:8995226 published 1997-01-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900015706 | GO:0004843 | rawsci:gpt-6.2-sol: PMID:8995226 published 1997-01-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900015706 | GO:0004843 | rawsci:gemini-4-neon: PMID:8995226 published 1997-01-03, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900015706 | GO:0004843 | peptalk:claude-opus-5-5: PMID:8995226 published 1997-01-03, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T100900015791 | GO:0101005 | predicted before cutoff by IEA,ISO,ISS |
| homolog_leakage | WARN | T100900015791 | GO:0101005 | known on 1 PTHR24006:SF647 homolog(s) (54 in the family) at baseline, all species checked |
| reference_recency | WARN | T100900015791 | GO:0101005 | rawsci:claude-opus-5-5: PMID:26811477 published 2016-02-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900015791 | GO:0101005 | rawsci:gpt-6.2-sol: PMID:26811477 published 2016-02-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900015791 | GO:0101005 | rawsci:gemini-4-neon: PMID:26811477 published 2016-02-09, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900015791 | GO:0101005 | peptalk:claude-opus-5-5: PMID:26811477 published 2016-02-09, before model cutoff 2026-06-01 |
| novelty | FAIL | T100900016172 | GO:0042802 | already known at baseline from 1 row(s) |
| date_window | WARN | T100900016172 | GO:0042802 | GAF date 20170208 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| near_duplicate | WARN | T100900016172 | GO:0042802 | closest baseline term GO:0042802 identical protein binding (Lin 1.00) |
| reference_recency | WARN | T100900016172 | GO:0042802 | rawsci:claude-opus-5-5: PMID:28052263 published 2017-01-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016172 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:28052263 published 2017-01-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016172 | GO:0042802 | rawsci:gemini-4-neon: PMID:28052263 published 2017-01-03, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900016172 | GO:0042802 | peptalk:claude-opus-5-5: PMID:28052263 published 2017-01-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016292 | GO:0005515 | rawsci:claude-opus-5-5: PMID:24954904 published 2014-07-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016292 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:24954904 published 2014-07-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016292 | GO:0005515 | rawsci:gemini-4-neon: PMID:24954904 published 2014-07-17, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900016292 | GO:0005515 | peptalk:claude-opus-5-5: PMID:24954904 published 2014-07-17, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T100900016292 | GO:0032266 | predicted before cutoff by IEA,ISO,ISS |
| reference_recency | WARN | T100900016292 | GO:0032266 | rawsci:claude-opus-5-5: PMID:24954904 published 2014-07-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016292 | GO:0032266 | rawsci:gpt-6.2-sol: PMID:24954904 published 2014-07-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016292 | GO:0032266 | rawsci:gemini-4-neon: PMID:24954904 published 2014-07-17, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900016292 | GO:0032266 | peptalk:claude-opus-5-5: PMID:24954904 published 2014-07-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016520 | GO:0005515 | rawsci:claude-opus-5-5: PMID:26644582 published 2015-12-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016520 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:26644582 published 2015-12-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016520 | GO:0005515 | rawsci:gemini-4-neon: PMID:26644582 published 2015-12-22, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900016520 | GO:0005515 | peptalk:claude-opus-5-5: PMID:26644582 published 2015-12-22, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T100900016520 | GO:0016409 | predicted before cutoff by IEA,ISO |
| reference_recency | WARN | T100900016520 | GO:0016409 | rawsci:claude-opus-5-5: PMID:26644582 published 2015-12-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016520 | GO:0016409 | rawsci:gpt-6.2-sol: PMID:26644582 published 2015-12-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016520 | GO:0016409 | rawsci:gemini-4-neon: PMID:26644582 published 2015-12-22, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900016520 | GO:0016409 | peptalk:claude-opus-5-5: PMID:26644582 published 2015-12-22, before model cutoff 2026-06-01 |
| header_leakage | WARN | T100900016520 | GO:0016409 | protein name 'Palmitoyltransferase ZDHHC16' shares ['palmitoyltransferase'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T100900016557 | GO:0000977 | rawsci:claude-opus-5-5: PMID:20231359 published 2010-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016557 | GO:0000977 | rawsci:gpt-6.2-sol: PMID:20231359 published 2010-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016557 | GO:0000977 | rawsci:gemini-4-neon: PMID:20231359 published 2010-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900016557 | GO:0000977 | peptalk:claude-opus-5-5: PMID:20231359 published 2010-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016557 | GO:0001227 | rawsci:claude-opus-5-5: PMID:20231359 published 2010-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016557 | GO:0001227 | rawsci:gpt-6.2-sol: PMID:20231359 published 2010-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016557 | GO:0001227 | rawsci:gemini-4-neon: PMID:20231359 published 2010-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900016557 | GO:0001227 | peptalk:claude-opus-5-5: PMID:20231359 published 2010-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016626 | GO:0001228 | rawsci:claude-opus-5-5: PMID:20303951 published 2010-06-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016626 | GO:0001228 | rawsci:gpt-6.2-sol: PMID:20303951 published 2010-06-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016626 | GO:0001228 | rawsci:gemini-4-neon: PMID:20303951 published 2010-06-10, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900016626 | GO:0001228 | peptalk:claude-opus-5-5: PMID:20303951 published 2010-06-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016626 | GO:0043565 | rawsci:claude-opus-5-5: PMID:20303951 published 2010-06-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016626 | GO:0043565 | rawsci:gpt-6.2-sol: PMID:20303951 published 2010-06-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016626 | GO:0043565 | rawsci:gemini-4-neon: PMID:20303951 published 2010-06-10, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900016626 | GO:0043565 | peptalk:claude-opus-5-5: PMID:20303951 published 2010-06-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016706 | GO:0000978 | rawsci:claude-opus-5-5: PMID:15539151 published 2004-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016706 | GO:0000978 | rawsci:gpt-6.2-sol: PMID:15539151 published 2004-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016706 | GO:0000978 | rawsci:gemini-4-neon: PMID:15539151 published 2004-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900016706 | GO:0000978 | peptalk:claude-opus-5-5: PMID:15539151 published 2004-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016706 | GO:0001078 | rawsci:claude-opus-5-5: PMID:15539151 published 2004-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016706 | GO:0001078 | rawsci:gpt-6.2-sol: PMID:15539151 published 2004-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T100900016706 | GO:0001078 | rawsci:gemini-4-neon: PMID:15539151 published 2004-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T100900016706 | GO:0001078 | peptalk:claude-opus-5-5: PMID:15539151 published 2004-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160000079 | GO:0008474 | rawsci:claude-opus-5-5: PMID:27307232 published 2016-06-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160000079 | GO:0008474 | rawsci:gpt-6.2-sol: PMID:27307232 published 2016-06-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160000079 | GO:0008474 | rawsci:gemini-4-neon: PMID:27307232 published 2016-06-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160000079 | GO:0008474 | peptalk:claude-opus-5-5: PMID:27307232 published 2016-06-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160002799 | GO:0001228 | rawsci:claude-opus-5-5: PMID:10894151 published 2000-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160002799 | GO:0001228 | rawsci:gpt-6.2-sol: PMID:10894151 published 2000-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160002799 | GO:0001228 | rawsci:gemini-4-neon: PMID:10894151 published 2000-07-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160002799 | GO:0001228 | peptalk:claude-opus-5-5: PMID:10894151 published 2000-07-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T101160002799 | GO:0043565 | predicted before cutoff by IBA |
| reference_recency | WARN | T101160002799 | GO:0043565 | rawsci:claude-opus-5-5: PMID:10894151 published 2000-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160002799 | GO:0043565 | rawsci:gpt-6.2-sol: PMID:10894151 published 2000-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160002799 | GO:0043565 | rawsci:gemini-4-neon: PMID:10894151 published 2000-07-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160002799 | GO:0043565 | peptalk:claude-opus-5-5: PMID:10894151 published 2000-07-01, before model cutoff 2026-06-01 |
| date_window | WARN | T101160003016 | GO:0000166 | GAF date 20160926 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T101160003016 | GO:0000166 | rawsci:claude-opus-5-5: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160003016 | GO:0000166 | rawsci:gpt-6.2-sol: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160003016 | GO:0000166 | rawsci:gemini-4-neon: PMID:9109385 published 1997-04-07, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160003016 | GO:0000166 | peptalk:claude-opus-5-5: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| date_window | WARN | T101160003016 | GO:0003690 | GAF date 20160926 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T101160003016 | GO:0003690 | rawsci:claude-opus-5-5: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160003016 | GO:0003690 | rawsci:gpt-6.2-sol: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160003016 | GO:0003690 | rawsci:gemini-4-neon: PMID:9109385 published 1997-04-07, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160003016 | GO:0003690 | peptalk:claude-opus-5-5: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| date_window | WARN | T101160003016 | GO:0005509 | GAF date 20160926 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T101160003016 | GO:0005509 | rawsci:claude-opus-5-5: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160003016 | GO:0005509 | rawsci:gpt-6.2-sol: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160003016 | GO:0005509 | rawsci:gemini-4-neon: PMID:9109385 published 1997-04-07, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160003016 | GO:0005509 | peptalk:claude-opus-5-5: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| date_window | WARN | T101160003016 | GO:0005524 | GAF date 20160926 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T101160003016 | GO:0005524 | rawsci:claude-opus-5-5: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160003016 | GO:0005524 | rawsci:gpt-6.2-sol: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160003016 | GO:0005524 | rawsci:gemini-4-neon: PMID:9109385 published 1997-04-07, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160003016 | GO:0005524 | peptalk:claude-opus-5-5: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| date_window | WARN | T101160003016 | GO:0005525 | GAF date 20160926 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T101160003016 | GO:0005525 | rawsci:claude-opus-5-5: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160003016 | GO:0005525 | rawsci:gpt-6.2-sol: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160003016 | GO:0005525 | rawsci:gemini-4-neon: PMID:9109385 published 1997-04-07, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160003016 | GO:0005525 | peptalk:claude-opus-5-5: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| date_window | WARN | T101160003016 | GO:0016208 | GAF date 20160926 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T101160003016 | GO:0016208 | rawsci:claude-opus-5-5: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160003016 | GO:0016208 | rawsci:gpt-6.2-sol: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160003016 | GO:0016208 | rawsci:gemini-4-neon: PMID:9109385 published 1997-04-07, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160003016 | GO:0016208 | peptalk:claude-opus-5-5: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| date_window | WARN | T101160003016 | GO:0032564 | GAF date 20160926 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T101160003016 | GO:0032564 | rawsci:claude-opus-5-5: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160003016 | GO:0032564 | rawsci:gpt-6.2-sol: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160003016 | GO:0032564 | rawsci:gemini-4-neon: PMID:9109385 published 1997-04-07, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160003016 | GO:0032564 | peptalk:claude-opus-5-5: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| date_window | WARN | T101160003016 | GO:0043531 | GAF date 20160926 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T101160003016 | GO:0043531 | rawsci:claude-opus-5-5: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160003016 | GO:0043531 | rawsci:gpt-6.2-sol: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160003016 | GO:0043531 | rawsci:gemini-4-neon: PMID:9109385 published 1997-04-07, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160003016 | GO:0043531 | peptalk:claude-opus-5-5: PMID:9109385 published 1997-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160003080 | GO:0003682 | rawsci:claude-opus-5-5: PMID:28559304 published 2017-07-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160003080 | GO:0003682 | rawsci:gpt-6.2-sol: PMID:28559304 published 2017-07-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160003080 | GO:0003682 | rawsci:gemini-4-neon: PMID:28559304 published 2017-07-11, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160003080 | GO:0003682 | peptalk:claude-opus-5-5: PMID:28559304 published 2017-07-11, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T101160003080 | GO:0008134 | known on 2 PTHR10625:SF14 homolog(s) (22 in the family) at baseline, all species checked |
| reference_recency | WARN | T101160003080 | GO:0008134 | rawsci:claude-opus-5-5: PMID:25019367 published 2014-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160003080 | GO:0008134 | rawsci:gpt-6.2-sol: PMID:25019367 published 2014-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160003080 | GO:0008134 | rawsci:gemini-4-neon: PMID:25019367 published 2014-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160003080 | GO:0008134 | peptalk:claude-opus-5-5: PMID:25019367 published 2014-09-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T101160003080 | GO:0019213 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T101160003080 | GO:0019213 | known on 3 PTHR10625:SF14 homolog(s) (35 in the family) at baseline, all species checked |
| uniprot_leakage | WARN | T101160003080 | GO:0019213 | label 'deacetylase activity' appears in UniProt comment text |
| reference_recency | WARN | T101160003080 | GO:0019213 | rawsci:claude-opus-5-5: PMID:23868068 published 2013-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160003080 | GO:0019213 | rawsci:gpt-6.2-sol: PMID:23868068 published 2013-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160003080 | GO:0019213 | rawsci:gemini-4-neon: PMID:23868068 published 2013-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160003080 | GO:0019213 | peptalk:claude-opus-5-5: PMID:23868068 published 2013-01-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T101160003080 | GO:0019213 | protein name 'Histone deacetylase 8' shares ['deacetylase'] with the target label (FULL-header conditions) |
| present_in_current | FAIL | T101160003911 | GO:0001540 | term not on this protein in current release |
| date_window | WARN | T101160004171 | GO:0005515 | GAF date 20161101 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T101160004171 | GO:0005515 | predicted before cutoff by ISS |
| homolog_leakage | WARN | T101160004171 | GO:0005515 | known on 2 PTHR16501:SF17 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T101160004171 | GO:0005515 | rawsci:claude-opus-5-5: PMID:23792689 published 2013-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160004171 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:23792689 published 2013-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160004171 | GO:0005515 | rawsci:gemini-4-neon: PMID:23792689 published 2013-07-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160004171 | GO:0005515 | peptalk:claude-opus-5-5: PMID:23792689 published 2013-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160004171 | GO:0032403 | rawsci:claude-opus-5-5: PMID:23792689 published 2013-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160004171 | GO:0032403 | rawsci:gpt-6.2-sol: PMID:23792689 published 2013-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160004171 | GO:0032403 | rawsci:gemini-4-neon: PMID:23792689 published 2013-07-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160004171 | GO:0032403 | peptalk:claude-opus-5-5: PMID:23792689 published 2013-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160004171 | GO:0051020 | rawsci:claude-opus-5-5: PMID:23792689 published 2013-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160004171 | GO:0051020 | rawsci:gpt-6.2-sol: PMID:23792689 published 2013-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160004171 | GO:0051020 | rawsci:gemini-4-neon: PMID:23792689 published 2013-07-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160004171 | GO:0051020 | peptalk:claude-opus-5-5: PMID:23792689 published 2013-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160004173 | GO:0042803 | rawsci:claude-opus-5-5: PMID:14561718 published 2003-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160004173 | GO:0042803 | rawsci:gpt-6.2-sol: PMID:14561718 published 2003-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160004173 | GO:0042803 | rawsci:gemini-4-neon: PMID:14561718 published 2003-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160004173 | GO:0042803 | peptalk:claude-opus-5-5: PMID:14561718 published 2003-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160004541 | GO:0042328 | rawsci:claude-opus-5-5: PMID:9915799 published 1999-01-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160004541 | GO:0042328 | rawsci:gpt-6.2-sol: PMID:9915799 published 1999-01-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160004541 | GO:0042328 | rawsci:gemini-4-neon: PMID:9915799 published 1999-01-29, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160004541 | GO:0042328 | peptalk:claude-opus-5-5: PMID:9915799 published 1999-01-29, before model cutoff 2026-06-01 |
| header_leakage | WARN | T101160004541 | GO:0042328 | protein name 'Bifunctional heparan sulfate N-deacetylase/N-sulfotransferase 1' shares ['heparan', 'n', 'sulfate'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T101160005553 | GO:0017124 | rawsci:claude-opus-5-5: PMID:26797119 published 2016-03-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160005553 | GO:0017124 | rawsci:gpt-6.2-sol: PMID:26797119 published 2016-03-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160005553 | GO:0017124 | rawsci:gemini-4-neon: PMID:26797119 published 2016-03-18, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160005553 | GO:0017124 | peptalk:claude-opus-5-5: PMID:26797119 published 2016-03-18, before model cutoff 2026-06-01 |
| date_window | WARN | T101160006340 | GO:0009000 | GAF date 20161117 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T101160006340 | GO:0009000 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T101160006340 | GO:0009000 | known on 1 PTHR11601:SF62 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T101160006340 | GO:0009000 | rawsci:claude-opus-5-5: PMID:20164179 published 2010-04-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160006340 | GO:0009000 | rawsci:gpt-6.2-sol: PMID:20164179 published 2010-04-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160006340 | GO:0009000 | rawsci:gemini-4-neon: PMID:20164179 published 2010-04-16, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160006340 | GO:0009000 | peptalk:claude-opus-5-5: PMID:20164179 published 2010-04-16, before model cutoff 2026-06-01 |
| header_leakage | WARN | T101160006340 | GO:0009000 | protein name 'Selenocysteine lyase' shares ['lyase', 'selenocysteine'] with the target label (FULL-header conditions) |
| date_window | WARN | T101160006340 | GO:0016597 | GAF date 20161117 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T101160006340 | GO:0016597 | rawsci:claude-opus-5-5: PMID:20164179 published 2010-04-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160006340 | GO:0016597 | rawsci:gpt-6.2-sol: PMID:20164179 published 2010-04-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160006340 | GO:0016597 | rawsci:gemini-4-neon: PMID:20164179 published 2010-04-16, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160006340 | GO:0016597 | peptalk:claude-opus-5-5: PMID:20164179 published 2010-04-16, before model cutoff 2026-06-01 |
| date_window | WARN | T101160006340 | GO:0042803 | GAF date 20161117 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T101160006340 | GO:0042803 | rawsci:claude-opus-5-5: PMID:20164179 published 2010-04-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160006340 | GO:0042803 | rawsci:gpt-6.2-sol: PMID:20164179 published 2010-04-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160006340 | GO:0042803 | rawsci:gemini-4-neon: PMID:20164179 published 2010-04-16, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160006340 | GO:0042803 | peptalk:claude-opus-5-5: PMID:20164179 published 2010-04-16, before model cutoff 2026-06-01 |
| date_window | WARN | T101160006340 | GO:0070279 | GAF date 20161117 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T101160006340 | GO:0070279 | rawsci:claude-opus-5-5: PMID:20164179 published 2010-04-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160006340 | GO:0070279 | rawsci:gpt-6.2-sol: PMID:20164179 published 2010-04-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160006340 | GO:0070279 | rawsci:gemini-4-neon: PMID:20164179 published 2010-04-16, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160006340 | GO:0070279 | peptalk:claude-opus-5-5: PMID:20164179 published 2010-04-16, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T101160006585 | GO:0000149 | predicted before cutoff by IBA |
| homolog_leakage | WARN | T101160006585 | GO:0000149 | known on 1 PTHR13768:SF12 homolog(s) (4 in the family) at baseline, all species checked |
| reference_recency | WARN | T101160006585 | GO:0000149 | rawsci:claude-opus-5-5: PMID:11931741 published 2002-03-28, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160006585 | GO:0000149 | rawsci:gpt-6.2-sol: PMID:11931741 published 2002-03-28, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160006585 | GO:0000149 | rawsci:gemini-4-neon: PMID:11931741 published 2002-03-28, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160006585 | GO:0000149 | peptalk:claude-opus-5-5: PMID:11931741 published 2002-03-28, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T101160006585 | GO:0019905 | predicted before cutoff by IBA |
| homolog_leakage | WARN | T101160006585 | GO:0019905 | known on 1 PTHR13768:SF12 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T101160006585 | GO:0019905 | rawsci:claude-opus-5-5: PMID:11931741 published 2002-03-28, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160006585 | GO:0019905 | rawsci:gpt-6.2-sol: PMID:11931741 published 2002-03-28, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160006585 | GO:0019905 | rawsci:gemini-4-neon: PMID:11931741 published 2002-03-28, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160006585 | GO:0019905 | peptalk:claude-opus-5-5: PMID:11931741 published 2002-03-28, before model cutoff 2026-06-01 |
| date_window | WARN | T101160006857 | GO:0042802 | GAF date 20161108 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T101160006857 | GO:0042802 | rawsci:claude-opus-5-5: PMID:10583398 published 1999-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160006857 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:10583398 published 1999-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160006857 | GO:0042802 | rawsci:gemini-4-neon: PMID:10583398 published 1999-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160006857 | GO:0042802 | peptalk:claude-opus-5-5: PMID:10583398 published 1999-12-01, before model cutoff 2026-06-01 |
| date_window | WARN | T101160006857 | GO:0043621 | GAF date 20161108 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T101160006857 | GO:0043621 | rawsci:claude-opus-5-5: PMID:10583398 published 1999-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160006857 | GO:0043621 | rawsci:gpt-6.2-sol: PMID:10583398 published 1999-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160006857 | GO:0043621 | rawsci:gemini-4-neon: PMID:10583398 published 1999-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160006857 | GO:0043621 | peptalk:claude-opus-5-5: PMID:10583398 published 1999-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160006938 | GO:0000978 | rawsci:claude-opus-5-5: PMID:9022669 published 1996-12-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160006938 | GO:0000978 | rawsci:gpt-6.2-sol: PMID:9022669 published 1996-12-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160006938 | GO:0000978 | rawsci:gemini-4-neon: PMID:9022669 published 1996-12-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160006938 | GO:0000978 | peptalk:claude-opus-5-5: PMID:9022669 published 1996-12-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160006938 | GO:0001077 | rawsci:claude-opus-5-5: PMID:9022669 published 1996-12-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160006938 | GO:0001077 | rawsci:gpt-6.2-sol: PMID:9022669 published 1996-12-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160006938 | GO:0001077 | rawsci:gemini-4-neon: PMID:9022669 published 1996-12-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160006938 | GO:0001077 | peptalk:claude-opus-5-5: PMID:9022669 published 1996-12-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160007333 | GO:0042802 | rawsci:claude-opus-5-5: PMID:7568216 published 1995-10-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160007333 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:7568216 published 1995-10-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160007333 | GO:0042802 | rawsci:gemini-4-neon: PMID:7568216 published 1995-10-10, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160007333 | GO:0042802 | peptalk:claude-opus-5-5: PMID:7568216 published 1995-10-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160007333 | GO:0042803 | rawsci:claude-opus-5-5: PMID:7568216 published 1995-10-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160007333 | GO:0042803 | rawsci:gpt-6.2-sol: PMID:7568216 published 1995-10-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160007333 | GO:0042803 | rawsci:gemini-4-neon: PMID:7568216 published 1995-10-10, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160007333 | GO:0042803 | peptalk:claude-opus-5-5: PMID:7568216 published 1995-10-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160007333 | GO:0046982 | rawsci:claude-opus-5-5: PMID:7568216 published 1995-10-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160007333 | GO:0046982 | rawsci:gpt-6.2-sol: PMID:7568216 published 1995-10-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160007333 | GO:0046982 | rawsci:gemini-4-neon: PMID:7568216 published 1995-10-10, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160007333 | GO:0046982 | peptalk:claude-opus-5-5: PMID:7568216 published 1995-10-10, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T101160007333 | GO:0051015 | predicted before cutoff by IBA |
| reference_recency | WARN | T101160007333 | GO:0051015 | rawsci:claude-opus-5-5: PMID:7568216 published 1995-10-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160007333 | GO:0051015 | rawsci:gpt-6.2-sol: PMID:7568216 published 1995-10-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160007333 | GO:0051015 | rawsci:gemini-4-neon: PMID:7568216 published 1995-10-10, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160007333 | GO:0051015 | peptalk:claude-opus-5-5: PMID:7568216 published 1995-10-10, before model cutoff 2026-06-01 |
| novelty | FAIL | T101160007897 | GO:0000978 | already known at baseline from 1 row(s) |
| date_window | WARN | T101160007897 | GO:0000978 | GAF date 20161206 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| near_duplicate | WARN | T101160007897 | GO:0000978 | closest baseline term GO:0000978 RNA polymerase II proximal promoter sequence-specific DNA binding (Lin 1.00) |
| reference_recency | WARN | T101160007897 | GO:0000978 | rawsci:claude-opus-5-5: PMID:10207097 published 1999-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160007897 | GO:0000978 | rawsci:gpt-6.2-sol: PMID:10207097 published 1999-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160007897 | GO:0000978 | rawsci:gemini-4-neon: PMID:10207097 published 1999-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160007897 | GO:0000978 | peptalk:claude-opus-5-5: PMID:10207097 published 1999-05-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T101160007897 | GO:0001077 | already known at baseline from 1 row(s) |
| date_window | WARN | T101160007897 | GO:0001077 | GAF date 20161206 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| near_duplicate | WARN | T101160007897 | GO:0001077 | closest baseline term GO:0001077 transcriptional activator activity, RNA polymerase II proximal promoter sequence-specific DNA binding (Lin 1.00) |
| reference_recency | WARN | T101160007897 | GO:0001077 | rawsci:claude-opus-5-5: PMID:10207097 published 1999-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160007897 | GO:0001077 | rawsci:gpt-6.2-sol: PMID:10207097 published 1999-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T101160007897 | GO:0001077 | rawsci:gemini-4-neon: PMID:10207097 published 1999-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T101160007897 | GO:0001077 | peptalk:claude-opus-5-5: PMID:10207097 published 1999-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000226 | GO:0000976 | rawsci:claude-opus-5-5: PMID:19506074 published 2009-08-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000226 | GO:0000976 | rawsci:gpt-6.2-sol: PMID:19506074 published 2009-08-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000226 | GO:0000976 | rawsci:gemini-4-neon: PMID:19506074 published 2009-08-07, before model cutoff 2026-03-01 |
| reference_recency | WARN | T1604880000226 | GO:0000976 | peptalk:claude-opus-5-5: PMID:19506074 published 2009-08-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000226 | GO:0001217 | rawsci:claude-opus-5-5: PMID:19506074 published 2009-08-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000226 | GO:0001217 | rawsci:gpt-6.2-sol: PMID:19506074 published 2009-08-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000226 | GO:0001217 | rawsci:gemini-4-neon: PMID:19506074 published 2009-08-07, before model cutoff 2026-03-01 |
| reference_recency | WARN | T1604880000226 | GO:0001217 | peptalk:claude-opus-5-5: PMID:19506074 published 2009-08-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000257 | GO:0000976 | rawsci:claude-opus-5-5: PMID:17217960 published 2007-03-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000257 | GO:0000976 | rawsci:gpt-6.2-sol: PMID:17217960 published 2007-03-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000257 | GO:0000976 | rawsci:gemini-4-neon: PMID:17217960 published 2007-03-09, before model cutoff 2026-03-01 |
| reference_recency | WARN | T1604880000257 | GO:0000976 | peptalk:claude-opus-5-5: PMID:17217960 published 2007-03-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000257 | GO:0001216 | rawsci:claude-opus-5-5: PMID:21958188 published 2011-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000257 | GO:0001216 | rawsci:gpt-6.2-sol: PMID:21958188 published 2011-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000257 | GO:0001216 | rawsci:gemini-4-neon: PMID:21958188 published 2011-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T1604880000257 | GO:0001216 | peptalk:claude-opus-5-5: PMID:21958188 published 2011-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000257 | GO:0001217 | rawsci:claude-opus-5-5: PMID:17217960 published 2007-03-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000257 | GO:0001217 | rawsci:gpt-6.2-sol: PMID:17217960 published 2007-03-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000257 | GO:0001217 | rawsci:gemini-4-neon: PMID:17217960 published 2007-03-09, before model cutoff 2026-03-01 |
| reference_recency | WARN | T1604880000257 | GO:0001217 | peptalk:claude-opus-5-5: PMID:17217960 published 2007-03-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000286 | GO:0000976 | rawsci:claude-opus-5-5: PMID:17933893 published 2007-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000286 | GO:0000976 | rawsci:gpt-6.2-sol: PMID:17933893 published 2007-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000286 | GO:0000976 | rawsci:gemini-4-neon: PMID:17933893 published 2007-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T1604880000286 | GO:0000976 | peptalk:claude-opus-5-5: PMID:17933893 published 2007-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000286 | GO:0001217 | rawsci:claude-opus-5-5: PMID:17933893 published 2007-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000286 | GO:0001217 | rawsci:gpt-6.2-sol: PMID:17933893 published 2007-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000286 | GO:0001217 | rawsci:gemini-4-neon: PMID:17933893 published 2007-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T1604880000286 | GO:0001217 | peptalk:claude-opus-5-5: PMID:17933893 published 2007-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000287 | GO:0000976 | rawsci:claude-opus-5-5: PMID:15458417 published 2004-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000287 | GO:0000976 | rawsci:gpt-6.2-sol: PMID:15458417 published 2004-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000287 | GO:0000976 | rawsci:gemini-4-neon: PMID:15458417 published 2004-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T1604880000287 | GO:0000976 | peptalk:claude-opus-5-5: PMID:15458417 published 2004-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000287 | GO:0001217 | rawsci:claude-opus-5-5: PMID:15458417 published 2004-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000287 | GO:0001217 | rawsci:gpt-6.2-sol: PMID:15458417 published 2004-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T1604880000287 | GO:0001217 | rawsci:gemini-4-neon: PMID:15458417 published 2004-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T1604880000287 | GO:0001217 | peptalk:claude-opus-5-5: PMID:15458417 published 2004-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2089630002754 | GO:0042802 | rawsci:claude-opus-5-5: PMID:23954502 published 2013-09-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2089630002754 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:23954502 published 2013-09-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2089630002754 | GO:0042802 | rawsci:gemini-4-neon: PMID:23954502 published 2013-09-03, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2089630002754 | GO:0042802 | peptalk:claude-opus-5-5: PMID:23954502 published 2013-09-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2089630003085 | GO:0042802 | rawsci:claude-opus-5-5: PMID:19523907 published 2009-06-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2089630003085 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:19523907 published 2009-06-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2089630003085 | GO:0042802 | rawsci:gemini-4-neon: PMID:19523907 published 2009-06-10, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2089630003085 | GO:0042802 | peptalk:claude-opus-5-5: PMID:19523907 published 2009-06-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000334 | GO:0042802 | rawsci:claude-opus-5-5: PMID:20080671 published 2010-02-02, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000334 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:20080671 published 2010-02-02, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000334 | GO:0042802 | rawsci:gemini-4-neon: PMID:20080671 published 2010-02-02, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000334 | GO:0042802 | peptalk:claude-opus-5-5: PMID:20080671 published 2010-02-02, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000369 | GO:0000976 | rawsci:claude-opus-5-5: PMID:18048925 published 2007-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000369 | GO:0000976 | rawsci:gpt-6.2-sol: PMID:18048925 published 2007-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000369 | GO:0000976 | rawsci:gemini-4-neon: PMID:18048925 published 2007-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000369 | GO:0000976 | peptalk:claude-opus-5-5: PMID:18048925 published 2007-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000369 | GO:0001217 | rawsci:claude-opus-5-5: PMID:18048925 published 2007-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000369 | GO:0001217 | rawsci:gpt-6.2-sol: PMID:18048925 published 2007-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000369 | GO:0001217 | rawsci:gemini-4-neon: PMID:18048925 published 2007-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000369 | GO:0001217 | peptalk:claude-opus-5-5: PMID:18048925 published 2007-12-01, before model cutoff 2026-06-01 |
| date_window | WARN | T2243080000406 | GO:0009001 | GAF date 20170124 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T2243080000406 | GO:0009001 | predicted before cutoff by IBA,IEA |
| reference_recency | WARN | T2243080000406 | GO:0009001 | rawsci:claude-opus-5-5: PMID:18974048 published 2008-12-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000406 | GO:0009001 | rawsci:gpt-6.2-sol: PMID:18974048 published 2008-12-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000406 | GO:0009001 | rawsci:gemini-4-neon: PMID:18974048 published 2008-12-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000406 | GO:0009001 | peptalk:claude-opus-5-5: PMID:18974048 published 2008-12-19, before model cutoff 2026-06-01 |
| header_leakage | WARN | T2243080000406 | GO:0009001 | protein name 'Serine acetyltransferase' shares ['acetyltransferase', 'serine'] with the target label (FULL-header conditions) |
| date_window | WARN | T2243080000411 | GO:0004122 | GAF date 20170124 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| review_agreement | WARN | T2243080000411 | GO:0004122 | review contests the target (REMOVE) |
| reference_recency | WARN | T2243080000411 | GO:0004122 | rawsci:claude-opus-5-5: PMID:17056751 published 2007-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000411 | GO:0004122 | rawsci:gpt-6.2-sol: PMID:17056751 published 2007-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000411 | GO:0004122 | rawsci:gemini-4-neon: PMID:17056751 published 2007-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000411 | GO:0004122 | peptalk:claude-opus-5-5: PMID:17056751 published 2007-01-01, before model cutoff 2026-06-01 |
| date_window | WARN | T2243080000411 | GO:0004124 | GAF date 20170124 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T2243080000411 | GO:0004124 | predicted before cutoff by IBA,IEA |
| reference_recency | WARN | T2243080000411 | GO:0004124 | rawsci:claude-opus-5-5: PMID:17056751 published 2007-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000411 | GO:0004124 | rawsci:gpt-6.2-sol: PMID:17056751 published 2007-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000411 | GO:0004124 | rawsci:gemini-4-neon: PMID:17056751 published 2007-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000411 | GO:0004124 | peptalk:claude-opus-5-5: PMID:17056751 published 2007-01-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T2243080000411 | GO:0004124 | protein name 'Cysteine synthase' shares ['cysteine', 'synthase'] with the target label (FULL-header conditions) |
| date_window | WARN | T2243080000411 | GO:0008134 | GAF date 20170124 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T2243080000411 | GO:0008134 | rawsci:claude-opus-5-5: PMID:18974048 published 2008-12-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000411 | GO:0008134 | rawsci:gpt-6.2-sol: PMID:18974048 published 2008-12-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000411 | GO:0008134 | rawsci:gemini-4-neon: PMID:18974048 published 2008-12-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000411 | GO:0008134 | peptalk:claude-opus-5-5: PMID:18974048 published 2008-12-19, before model cutoff 2026-06-01 |
| date_window | WARN | T2243080000411 | GO:0042803 | GAF date 20170124 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T2243080000411 | GO:0042803 | rawsci:claude-opus-5-5: PMID:18974048 published 2008-12-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000411 | GO:0042803 | rawsci:gpt-6.2-sol: PMID:18974048 published 2008-12-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000411 | GO:0042803 | rawsci:gemini-4-neon: PMID:18974048 published 2008-12-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000411 | GO:0042803 | peptalk:claude-opus-5-5: PMID:18974048 published 2008-12-19, before model cutoff 2026-06-01 |
| present_in_current | FAIL | T2243080000511 | GO:0051499 | term not on this protein in current release |
| prior_prediction | WARN | T2243080000511 | GO:0051499 | predicted before cutoff by IBA,IEA |
| homolog_leakage | WARN | T2243080000511 | GO:0051499 | known on 2 PTHR10472:SF5 homolog(s) (2 in the family) at baseline, all species checked |
| header_leakage | WARN | T2243080000511 | GO:0051499 | protein name 'Inactive D-aminoacyl-tRNA deacylase' shares ['aminoacyl', 'd', 'deacylase', 'trna'] with the target label (FULL-header conditions) |
| prior_prediction | WARN | T2243080000592 | GO:0009055 | predicted before cutoff by IEA |
| reference_recency | WARN | T2243080000592 | GO:0009055 | rawsci:claude-opus-5-5: PMID:12538057 published 2003-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000592 | GO:0009055 | rawsci:gpt-6.2-sol: PMID:12538057 published 2003-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000592 | GO:0009055 | rawsci:gemini-4-neon: PMID:12538057 published 2003-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000592 | GO:0009055 | peptalk:claude-opus-5-5: PMID:12538057 published 2003-01-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T2243080000592 | GO:0051539 | predicted before cutoff by IEA |
| reference_recency | WARN | T2243080000592 | GO:0051539 | rawsci:claude-opus-5-5: PMID:12538057 published 2003-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000592 | GO:0051539 | rawsci:gpt-6.2-sol: PMID:12538057 published 2003-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000592 | GO:0051539 | rawsci:gemini-4-neon: PMID:12538057 published 2003-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000592 | GO:0051539 | peptalk:claude-opus-5-5: PMID:12538057 published 2003-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000612 | GO:0005515 | rawsci:claude-opus-5-5: PMID:22056770 published 2011-11-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000612 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:22056770 published 2011-11-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000612 | GO:0005515 | rawsci:gemini-4-neon: PMID:22056770 published 2011-11-06, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000612 | GO:0005515 | peptalk:claude-opus-5-5: PMID:22056770 published 2011-11-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000612 | GO:0042802 | rawsci:claude-opus-5-5: PMID:17699634 published 2007-08-21, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000612 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:17699634 published 2007-08-21, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000612 | GO:0042802 | rawsci:gemini-4-neon: PMID:17699634 published 2007-08-21, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000612 | GO:0042802 | peptalk:claude-opus-5-5: PMID:17699634 published 2007-08-21, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T2243080000736 | GO:0005515 | known on 1 PTHR30204:SF65 homolog(s) (3 in the family) at baseline, all species checked |
| reference_recency | WARN | T2243080000736 | GO:0005515 | rawsci:claude-opus-5-5: PMID:18195355 published 2008-01-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000736 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:18195355 published 2008-01-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000736 | GO:0005515 | rawsci:gemini-4-neon: PMID:18195355 published 2008-01-22, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000736 | GO:0005515 | peptalk:claude-opus-5-5: PMID:18195355 published 2008-01-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000736 | GO:0042802 | rawsci:claude-opus-5-5: PMID:18195355 published 2008-01-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000736 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:18195355 published 2008-01-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000736 | GO:0042802 | rawsci:gemini-4-neon: PMID:18195355 published 2008-01-22, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000736 | GO:0042802 | peptalk:claude-opus-5-5: PMID:18195355 published 2008-01-22, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T2243080000821 | GO:0042802 | known on 1 PTHR10395:SF7 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T2243080000821 | GO:0042802 | rawsci:claude-opus-5-5: PMID:16782815 published 2006-06-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000821 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:16782815 published 2006-06-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000821 | GO:0042802 | rawsci:gemini-4-neon: PMID:16782815 published 2006-06-27, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000821 | GO:0042802 | peptalk:claude-opus-5-5: PMID:16782815 published 2006-06-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000881 | GO:0070401 | rawsci:claude-opus-5-5: PMID:20133360 published 2010-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000881 | GO:0070401 | rawsci:gpt-6.2-sol: PMID:20133360 published 2010-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000881 | GO:0070401 | rawsci:gemini-4-neon: PMID:20133360 published 2010-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000881 | GO:0070401 | peptalk:claude-opus-5-5: PMID:20133360 published 2010-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000881 | GO:0070402 | rawsci:claude-opus-5-5: PMID:20133360 published 2010-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000881 | GO:0070402 | rawsci:gpt-6.2-sol: PMID:20133360 published 2010-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000881 | GO:0070402 | rawsci:gemini-4-neon: PMID:20133360 published 2010-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000881 | GO:0070402 | peptalk:claude-opus-5-5: PMID:20133360 published 2010-05-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T2243080000881 | GO:0102497 | predicted before cutoff by IEA |
| reference_recency | WARN | T2243080000881 | GO:0102497 | rawsci:claude-opus-5-5: PMID:20133360 published 2010-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000881 | GO:0102497 | rawsci:gpt-6.2-sol: PMID:20133360 published 2010-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000881 | GO:0102497 | rawsci:gemini-4-neon: PMID:20133360 published 2010-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000881 | GO:0102497 | peptalk:claude-opus-5-5: PMID:20133360 published 2010-05-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T2243080000881 | GO:0102497 | protein name 'scyllo-inositol 2-dehydrogenase' shares ['dehydrogenase', 'inositol', 'scyllo'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T2243080000882 | GO:0016616 | rawsci:claude-opus-5-5: PMID:20133360 published 2010-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000882 | GO:0016616 | rawsci:gpt-6.2-sol: PMID:20133360 published 2010-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000882 | GO:0016616 | rawsci:gemini-4-neon: PMID:20133360 published 2010-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000882 | GO:0016616 | peptalk:claude-opus-5-5: PMID:20133360 published 2010-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000882 | GO:0070403 | rawsci:claude-opus-5-5: PMID:20133360 published 2010-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000882 | GO:0070403 | rawsci:gpt-6.2-sol: PMID:20133360 published 2010-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000882 | GO:0070403 | rawsci:gemini-4-neon: PMID:20133360 published 2010-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000882 | GO:0070403 | peptalk:claude-opus-5-5: PMID:20133360 published 2010-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000882 | GO:0070404 | rawsci:claude-opus-5-5: PMID:20133360 published 2010-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000882 | GO:0070404 | rawsci:gpt-6.2-sol: PMID:20133360 published 2010-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000882 | GO:0070404 | rawsci:gemini-4-neon: PMID:20133360 published 2010-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000882 | GO:0070404 | peptalk:claude-opus-5-5: PMID:20133360 published 2010-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000923 | GO:0005515 | rawsci:claude-opus-5-5: PMID:23598340 published 2013-04-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000923 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:23598340 published 2013-04-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000923 | GO:0005515 | rawsci:gemini-4-neon: PMID:23598340 published 2013-04-18, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000923 | GO:0005515 | peptalk:claude-opus-5-5: PMID:23598340 published 2013-04-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000923 | GO:0042802 | rawsci:claude-opus-5-5: PMID:23598340 published 2013-04-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000923 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:23598340 published 2013-04-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000923 | GO:0042802 | rawsci:gemini-4-neon: PMID:23598340 published 2013-04-18, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000923 | GO:0042802 | peptalk:claude-opus-5-5: PMID:23598340 published 2013-04-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000946 | GO:0000976 | rawsci:claude-opus-5-5: PMID:16267290 published 2005-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000946 | GO:0000976 | rawsci:gpt-6.2-sol: PMID:16267290 published 2005-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000946 | GO:0000976 | rawsci:gemini-4-neon: PMID:16267290 published 2005-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000946 | GO:0000976 | peptalk:claude-opus-5-5: PMID:16267290 published 2005-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000946 | GO:0001217 | rawsci:claude-opus-5-5: PMID:16267290 published 2005-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000946 | GO:0001217 | rawsci:gpt-6.2-sol: PMID:16267290 published 2005-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000946 | GO:0001217 | rawsci:gemini-4-neon: PMID:16267290 published 2005-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000946 | GO:0001217 | peptalk:claude-opus-5-5: PMID:16267290 published 2005-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000946 | GO:0043565 | rawsci:claude-opus-5-5: PMID:12374844 published 2002-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000946 | GO:0043565 | rawsci:gpt-6.2-sol: PMID:12374844 published 2002-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080000946 | GO:0043565 | rawsci:gemini-4-neon: PMID:12374844 published 2002-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080000946 | GO:0043565 | peptalk:claude-opus-5-5: PMID:12374844 published 2002-11-01, before model cutoff 2026-06-01 |
| date_window | WARN | T2243080001018 | GO:0004122 | GAF date 20170124 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T2243080001018 | GO:0004122 | rawsci:claude-opus-5-5: PMID:17056751 published 2007-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001018 | GO:0004122 | rawsci:gpt-6.2-sol: PMID:17056751 published 2007-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001018 | GO:0004122 | rawsci:gemini-4-neon: PMID:17056751 published 2007-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080001018 | GO:0004122 | peptalk:claude-opus-5-5: PMID:17056751 published 2007-01-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T2243080001018 | GO:0004122 | protein name 'O-acetylserine dependent cystathionine beta-synthase' shares ['beta', 'cystathionine', 'synthase'] with the target label (FULL-header conditions) |
| date_window | WARN | T2243080001018 | GO:0004124 | GAF date 20170124 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T2243080001018 | GO:0004124 | predicted before cutoff by IBA |
| reference_recency | WARN | T2243080001018 | GO:0004124 | rawsci:claude-opus-5-5: PMID:17056751 published 2007-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001018 | GO:0004124 | rawsci:gpt-6.2-sol: PMID:17056751 published 2007-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001018 | GO:0004124 | rawsci:gemini-4-neon: PMID:17056751 published 2007-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080001018 | GO:0004124 | peptalk:claude-opus-5-5: PMID:17056751 published 2007-01-01, before model cutoff 2026-06-01 |
| date_window | WARN | T2243080001019 | GO:0004123 | GAF date 20170124 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T2243080001019 | GO:0004123 | predicted before cutoff by IBA,IEA |
| homolog_leakage | WARN | T2243080001019 | GO:0004123 | known on 4 PTHR11808:SF15 homolog(s) (4 in the family) at baseline, all species checked |
| reference_recency | WARN | T2243080001019 | GO:0004123 | rawsci:claude-opus-5-5: PMID:17056751 published 2007-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001019 | GO:0004123 | rawsci:gpt-6.2-sol: PMID:17056751 published 2007-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001019 | GO:0004123 | rawsci:gemini-4-neon: PMID:17056751 published 2007-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080001019 | GO:0004123 | peptalk:claude-opus-5-5: PMID:17056751 published 2007-01-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T2243080001019 | GO:0004123 | protein name 'Cystathionine gamma-lyase' shares ['cystathionine', 'gamma', 'lyase'] with the target label (FULL-header conditions) |
| homolog_leakage | WARN | T2243080001303 | GO:0005515 | known on 4 PTHR31829:SF0 homolog(s) (6 in the family) at baseline, all species checked |
| reference_recency | WARN | T2243080001303 | GO:0005515 | rawsci:claude-opus-5-5: PMID:17159152 published 2006-12-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001303 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:17159152 published 2006-12-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001303 | GO:0005515 | rawsci:gemini-4-neon: PMID:17159152 published 2006-12-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080001303 | GO:0005515 | peptalk:claude-opus-5-5: PMID:17159152 published 2006-12-19, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T2243080001303 | GO:0042802 | known on 2 PTHR31829:SF0 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T2243080001303 | GO:0042802 | rawsci:claude-opus-5-5: PMID:17159152 published 2006-12-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001303 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:17159152 published 2006-12-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001303 | GO:0042802 | rawsci:gemini-4-neon: PMID:17159152 published 2006-12-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080001303 | GO:0042802 | peptalk:claude-opus-5-5: PMID:17159152 published 2006-12-19, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T2243080001304 | GO:0005515 | known on 2 PTHR31559:SF0 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T2243080001304 | GO:0005515 | rawsci:claude-opus-5-5: PMID:17159152 published 2006-12-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001304 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:17159152 published 2006-12-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001304 | GO:0005515 | rawsci:gemini-4-neon: PMID:17159152 published 2006-12-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080001304 | GO:0005515 | peptalk:claude-opus-5-5: PMID:17159152 published 2006-12-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001304 | GO:0042802 | rawsci:claude-opus-5-5: PMID:17159152 published 2006-12-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001304 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:17159152 published 2006-12-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001304 | GO:0042802 | rawsci:gemini-4-neon: PMID:17159152 published 2006-12-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080001304 | GO:0042802 | peptalk:claude-opus-5-5: PMID:17159152 published 2006-12-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001309 | GO:0000976 | rawsci:claude-opus-5-5: PMID:11532148 published 2001-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001309 | GO:0000976 | rawsci:gpt-6.2-sol: PMID:11532148 published 2001-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001309 | GO:0000976 | rawsci:gemini-4-neon: PMID:11532148 published 2001-08-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080001309 | GO:0000976 | peptalk:claude-opus-5-5: PMID:11532148 published 2001-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001309 | GO:0001216 | rawsci:claude-opus-5-5: PMID:14563870 published 2003-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001309 | GO:0001216 | rawsci:gpt-6.2-sol: PMID:14563870 published 2003-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001309 | GO:0001216 | rawsci:gemini-4-neon: PMID:14563870 published 2003-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080001309 | GO:0001216 | peptalk:claude-opus-5-5: PMID:14563870 published 2003-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001309 | GO:0001217 | rawsci:claude-opus-5-5: PMID:11532148 published 2001-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001309 | GO:0001217 | rawsci:gpt-6.2-sol: PMID:11532148 published 2001-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001309 | GO:0001217 | rawsci:gemini-4-neon: PMID:11532148 published 2001-08-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080001309 | GO:0001217 | peptalk:claude-opus-5-5: PMID:11532148 published 2001-08-01, before model cutoff 2026-06-01 |
| date_window | WARN | T2243080001591 | GO:0004526 | GAF date 20161024 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T2243080001591 | GO:0004526 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T2243080001591 | GO:0004526 | known on 1 PTHR33992:SF1 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T2243080001591 | GO:0004526 | rawsci:claude-opus-5-5: PMID:11258888 published 2001-03-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001591 | GO:0004526 | rawsci:gpt-6.2-sol: PMID:11258888 published 2001-03-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001591 | GO:0004526 | rawsci:gemini-4-neon: PMID:11258888 published 2001-03-06, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080001591 | GO:0004526 | peptalk:claude-opus-5-5: PMID:11258888 published 2001-03-06, before model cutoff 2026-06-01 |
| header_leakage | WARN | T2243080001591 | GO:0004526 | protein name 'Ribonuclease P protein component' shares ['p', 'ribonuclease'] with the target label (FULL-header conditions) |
| date_window | WARN | T2243080001591 | GO:0031404 | GAF date 20161024 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T2243080001591 | GO:0031404 | rawsci:claude-opus-5-5: PMID:11258888 published 2001-03-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001591 | GO:0031404 | rawsci:gpt-6.2-sol: PMID:11258888 published 2001-03-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001591 | GO:0031404 | rawsci:gemini-4-neon: PMID:11258888 published 2001-03-06, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080001591 | GO:0031404 | peptalk:claude-opus-5-5: PMID:11258888 published 2001-03-06, before model cutoff 2026-06-01 |
| date_window | WARN | T2243080001591 | GO:0033204 | GAF date 20161024 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T2243080001591 | GO:0033204 | rawsci:claude-opus-5-5: PMID:11258888 published 2001-03-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001591 | GO:0033204 | rawsci:gpt-6.2-sol: PMID:11258888 published 2001-03-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001591 | GO:0033204 | rawsci:gemini-4-neon: PMID:11258888 published 2001-03-06, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080001591 | GO:0033204 | peptalk:claude-opus-5-5: PMID:11258888 published 2001-03-06, before model cutoff 2026-06-01 |
| date_window | WARN | T2243080001591 | GO:0042301 | GAF date 20161024 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T2243080001591 | GO:0042301 | rawsci:claude-opus-5-5: PMID:11258888 published 2001-03-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001591 | GO:0042301 | rawsci:gpt-6.2-sol: PMID:11258888 published 2001-03-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001591 | GO:0042301 | rawsci:gemini-4-neon: PMID:11258888 published 2001-03-06, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080001591 | GO:0042301 | peptalk:claude-opus-5-5: PMID:11258888 published 2001-03-06, before model cutoff 2026-06-01 |
| date_window | WARN | T2243080001591 | GO:0042781 | GAF date 20161024 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T2243080001591 | GO:0042781 | rawsci:claude-opus-5-5: PMID:11258888 published 2001-03-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001591 | GO:0042781 | rawsci:gpt-6.2-sol: PMID:11258888 published 2001-03-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001591 | GO:0042781 | rawsci:gemini-4-neon: PMID:11258888 published 2001-03-06, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080001591 | GO:0042781 | peptalk:claude-opus-5-5: PMID:11258888 published 2001-03-06, before model cutoff 2026-06-01 |
| date_window | WARN | T2243080001591 | GO:0043168 | GAF date 20161024 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T2243080001591 | GO:0043168 | rawsci:claude-opus-5-5: PMID:11258888 published 2001-03-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001591 | GO:0043168 | rawsci:gpt-6.2-sol: PMID:11258888 published 2001-03-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001591 | GO:0043168 | rawsci:gemini-4-neon: PMID:11258888 published 2001-03-06, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080001591 | GO:0043168 | peptalk:claude-opus-5-5: PMID:11258888 published 2001-03-06, before model cutoff 2026-06-01 |
| date_window | WARN | T2243080001591 | GO:0043199 | GAF date 20161024 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T2243080001591 | GO:0043199 | rawsci:claude-opus-5-5: PMID:11258888 published 2001-03-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001591 | GO:0043199 | rawsci:gpt-6.2-sol: PMID:11258888 published 2001-03-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001591 | GO:0043199 | rawsci:gemini-4-neon: PMID:11258888 published 2001-03-06, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080001591 | GO:0043199 | peptalk:claude-opus-5-5: PMID:11258888 published 2001-03-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001595 | GO:0042802 | rawsci:claude-opus-5-5: PMID:16518398 published 2006-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001595 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:16518398 published 2006-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001595 | GO:0042802 | rawsci:gemini-4-neon: PMID:16518398 published 2006-04-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080001595 | GO:0042802 | peptalk:claude-opus-5-5: PMID:16518398 published 2006-04-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T2243080001666 | GO:0005515 | predicted before cutoff by IEA |
| reference_recency | WARN | T2243080001666 | GO:0005515 | rawsci:claude-opus-5-5: PMID:19164760 published 2009-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001666 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:19164760 published 2009-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001666 | GO:0005515 | rawsci:gemini-4-neon: PMID:19164760 published 2009-02-17, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080001666 | GO:0005515 | peptalk:claude-opus-5-5: PMID:19164760 published 2009-02-17, before model cutoff 2026-06-01 |
| header_leakage | WARN | T2243080001666 | GO:0005515 | protein name 'Tryptophan RNA-binding attenuator protein inhibitory protein' shares ['binding'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T2243080001666 | GO:0042802 | rawsci:claude-opus-5-5: PMID:19164760 published 2009-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001666 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:19164760 published 2009-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001666 | GO:0042802 | rawsci:gemini-4-neon: PMID:19164760 published 2009-02-17, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080001666 | GO:0042802 | peptalk:claude-opus-5-5: PMID:19164760 published 2009-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001793 | GO:0042802 | rawsci:claude-opus-5-5: PMID:19000822 published 2008-11-12, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001793 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:19000822 published 2008-11-12, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080001793 | GO:0042802 | rawsci:gemini-4-neon: PMID:19000822 published 2008-11-12, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080001793 | GO:0042802 | peptalk:claude-opus-5-5: PMID:19000822 published 2008-11-12, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080002081 | GO:0005515 | rawsci:claude-opus-5-5: PMID:16461910 published 2006-02-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080002081 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:16461910 published 2006-02-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080002081 | GO:0005515 | rawsci:gemini-4-neon: PMID:16461910 published 2006-02-14, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080002081 | GO:0005515 | peptalk:claude-opus-5-5: PMID:16461910 published 2006-02-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080002081 | GO:0042802 | rawsci:claude-opus-5-5: PMID:16461910 published 2006-02-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080002081 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:16461910 published 2006-02-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080002081 | GO:0042802 | rawsci:gemini-4-neon: PMID:16461910 published 2006-02-14, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080002081 | GO:0042802 | peptalk:claude-opus-5-5: PMID:16461910 published 2006-02-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080003054 | GO:0000976 | rawsci:claude-opus-5-5: PMID:17158660 published 2007-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080003054 | GO:0000976 | rawsci:gpt-6.2-sol: PMID:17158660 published 2007-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080003054 | GO:0000976 | rawsci:gemini-4-neon: PMID:17158660 published 2007-03-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080003054 | GO:0000976 | peptalk:claude-opus-5-5: PMID:17158660 published 2007-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080003054 | GO:0001217 | rawsci:claude-opus-5-5: PMID:17158660 published 2007-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080003054 | GO:0001217 | rawsci:gpt-6.2-sol: PMID:17158660 published 2007-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080003054 | GO:0001217 | rawsci:gemini-4-neon: PMID:17158660 published 2007-03-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080003054 | GO:0001217 | peptalk:claude-opus-5-5: PMID:17158660 published 2007-03-01, before model cutoff 2026-06-01 |
| date_window | WARN | T2243080003079 | GO:0008270 | GAF date 20161012 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T2243080003079 | GO:0008270 | predicted before cutoff by IBA |
| reference_recency | WARN | T2243080003079 | GO:0008270 | rawsci:claude-opus-5-5: PMID:15897454 published 2005-05-24, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080003079 | GO:0008270 | rawsci:gpt-6.2-sol: PMID:15897454 published 2005-05-24, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080003079 | GO:0008270 | rawsci:gemini-4-neon: PMID:15897454 published 2005-05-24, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080003079 | GO:0008270 | peptalk:claude-opus-5-5: PMID:15897454 published 2005-05-24, before model cutoff 2026-06-01 |
| date_window | WARN | T2243080003079 | GO:0042803 | GAF date 20161012 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T2243080003079 | GO:0042803 | rawsci:claude-opus-5-5: PMID:15897454 published 2005-05-24, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080003079 | GO:0042803 | rawsci:gpt-6.2-sol: PMID:15897454 published 2005-05-24, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080003079 | GO:0042803 | rawsci:gemini-4-neon: PMID:15897454 published 2005-05-24, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080003079 | GO:0042803 | peptalk:claude-opus-5-5: PMID:15897454 published 2005-05-24, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080003754 | GO:0102497 | rawsci:claude-opus-5-5: PMID:28043209 published 2017-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080003754 | GO:0102497 | rawsci:gpt-6.2-sol: PMID:28043209 published 2017-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080003754 | GO:0102497 | rawsci:gemini-4-neon: PMID:28043209 published 2017-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080003754 | GO:0102497 | peptalk:claude-opus-5-5: PMID:28043209 published 2017-05-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T2243080003754 | GO:0102497 | protein name 'scyllo-inositol 2-dehydrogenase' shares ['dehydrogenase', 'inositol', 'scyllo'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T2243080003824 | GO:0000976 | rawsci:claude-opus-5-5: PMID:20639328 published 2010-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080003824 | GO:0000976 | rawsci:gpt-6.2-sol: PMID:20639328 published 2010-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080003824 | GO:0000976 | rawsci:gemini-4-neon: PMID:20639328 published 2010-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080003824 | GO:0000976 | peptalk:claude-opus-5-5: PMID:20639328 published 2010-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080003824 | GO:0001217 | rawsci:claude-opus-5-5: PMID:20639328 published 2010-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080003824 | GO:0001217 | rawsci:gpt-6.2-sol: PMID:20639328 published 2010-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080003824 | GO:0001217 | rawsci:gemini-4-neon: PMID:20639328 published 2010-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080003824 | GO:0001217 | peptalk:claude-opus-5-5: PMID:20639328 published 2010-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080004185 | GO:0000976 | rawsci:claude-opus-5-5: PMID:9811636 published 1998-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080004185 | GO:0000976 | rawsci:gpt-6.2-sol: PMID:9811636 published 1998-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080004185 | GO:0000976 | rawsci:gemini-4-neon: PMID:9811636 published 1998-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080004185 | GO:0000976 | peptalk:claude-opus-5-5: PMID:9811636 published 1998-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080004185 | GO:0001217 | rawsci:claude-opus-5-5: PMID:9811636 published 1998-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080004185 | GO:0001217 | rawsci:gpt-6.2-sol: PMID:9811636 published 1998-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2243080004185 | GO:0001217 | rawsci:gemini-4-neon: PMID:9811636 published 1998-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2243080004185 | GO:0001217 | peptalk:claude-opus-5-5: PMID:9811636 published 1998-11-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T2375610002156 | GO:0003678 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T2375610002156 | GO:0003678 | known on 4 PTHR47642:SF5 homolog(s) (9 in the family) at baseline, all species checked |
| reference_recency | WARN | T2375610002156 | GO:0003678 | rawsci:claude-opus-5-5: PMID:28216645 published 2017-02-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2375610002156 | GO:0003678 | rawsci:gpt-6.2-sol: PMID:28216645 published 2017-02-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2375610002156 | GO:0003678 | rawsci:gemini-4-neon: PMID:28216645 published 2017-02-20, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2375610002156 | GO:0003678 | peptalk:claude-opus-5-5: PMID:28216645 published 2017-02-20, before model cutoff 2026-06-01 |
| header_leakage | WARN | T2375610002156 | GO:0003678 | protein name 'ATP-dependent DNA helicase PIF1' shares ['dna', 'helicase'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T2375610002156 | GO:0008408 | rawsci:claude-opus-5-5: PMID:28216645 published 2017-02-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2375610002156 | GO:0008408 | rawsci:gpt-6.2-sol: PMID:28216645 published 2017-02-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2375610002156 | GO:0008408 | rawsci:gemini-4-neon: PMID:28216645 published 2017-02-20, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2375610002156 | GO:0008408 | peptalk:claude-opus-5-5: PMID:28216645 published 2017-02-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2375610002343 | GO:1903875 | rawsci:claude-opus-5-5: PMID:28559186 published 2017-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2375610002343 | GO:1903875 | rawsci:gpt-6.2-sol: PMID:28559186 published 2017-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2375610002343 | GO:1903875 | rawsci:gemini-4-neon: PMID:28559186 published 2017-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2375610002343 | GO:1903875 | peptalk:claude-opus-5-5: PMID:28559186 published 2017-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2375610002343 | GO:1903924 | rawsci:claude-opus-5-5: PMID:28559186 published 2017-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2375610002343 | GO:1903924 | rawsci:gpt-6.2-sol: PMID:28559186 published 2017-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2375610002343 | GO:1903924 | rawsci:gemini-4-neon: PMID:28559186 published 2017-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2375610002343 | GO:1903924 | peptalk:claude-opus-5-5: PMID:28559186 published 2017-10-01, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T2375610002991 | GO:0003714 | known on 2 PTHR46138:SF1 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T2375610002991 | GO:0003714 | rawsci:claude-opus-5-5: PMID:28383050 published 2017-04-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2375610002991 | GO:0003714 | rawsci:gpt-6.2-sol: PMID:28383050 published 2017-04-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2375610002991 | GO:0003714 | rawsci:gemini-4-neon: PMID:28383050 published 2017-04-06, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2375610002991 | GO:0003714 | peptalk:claude-opus-5-5: PMID:28383050 published 2017-04-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2375610002991 | GO:0043565 | rawsci:claude-opus-5-5: PMID:28383050 published 2017-04-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2375610002991 | GO:0043565 | rawsci:gpt-6.2-sol: PMID:28383050 published 2017-04-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2375610002991 | GO:0043565 | rawsci:gemini-4-neon: PMID:28383050 published 2017-04-06, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2375610002991 | GO:0043565 | peptalk:claude-opus-5-5: PMID:28383050 published 2017-04-06, before model cutoff 2026-06-01 |
| present_in_current | FAIL | T2375610006689 | GO:0050295 | term not on this protein in current release |
| homolog_leakage | WARN | T2375610006689 | GO:0050295 | known on 1 PTHR31308:SF5 homolog(s) (1 in the family) at baseline, all species checked |
| prior_prediction | WARN | T2375610010480 | GO:0005525 | predicted before cutoff by IEA |
| reference_recency | WARN | T2375610010480 | GO:0005525 | rawsci:claude-opus-5-5: PMID:28192532 published 2017-02-13, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2375610010480 | GO:0005525 | rawsci:gpt-6.2-sol: PMID:28192532 published 2017-02-13, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2375610010480 | GO:0005525 | rawsci:gemini-4-neon: PMID:28192532 published 2017-02-13, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2375610010480 | GO:0005525 | peptalk:claude-opus-5-5: PMID:28192532 published 2017-02-13, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T2375610012109 | GO:0070577 | known on 3 PTHR22880:SF225 homolog(s) (8 in the family) at baseline, all species checked |
| reference_recency | WARN | T2375610012109 | GO:0070577 | rawsci:claude-opus-5-5: PMID:28516956 published 2017-05-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2375610012109 | GO:0070577 | rawsci:gpt-6.2-sol: PMID:28516956 published 2017-05-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2375610012109 | GO:0070577 | rawsci:gemini-4-neon: PMID:28516956 published 2017-05-18, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2375610012109 | GO:0070577 | peptalk:claude-opus-5-5: PMID:28516956 published 2017-05-18, before model cutoff 2026-06-01 |
| date_window | WARN | T2432320000084 | GO:0042803 | GAF date 20161103 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T2432320000084 | GO:0042803 | rawsci:claude-opus-5-5: PMID:9506949 published 1998-03-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432320000084 | GO:0042803 | rawsci:gpt-6.2-sol: PMID:9506949 published 1998-03-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432320000084 | GO:0042803 | rawsci:gemini-4-neon: PMID:9506949 published 1998-03-20, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2432320000084 | GO:0042803 | peptalk:claude-opus-5-5: PMID:9506949 published 1998-03-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432320000103 | GO:0042802 | rawsci:claude-opus-5-5: PMID:23091000 published 2012-11-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432320000103 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:23091000 published 2012-11-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432320000103 | GO:0042802 | rawsci:gemini-4-neon: PMID:23091000 published 2012-11-06, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2432320000103 | GO:0042802 | peptalk:claude-opus-5-5: PMID:23091000 published 2012-11-06, before model cutoff 2026-06-01 |
| date_window | WARN | T2432320000224 | GO:0003994 | GAF date 20161117 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T2432320000224 | GO:0003994 | rawsci:claude-opus-5-5: PMID:20170198 published 2010-03-30, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432320000224 | GO:0003994 | rawsci:gpt-6.2-sol: PMID:20170198 published 2010-03-30, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432320000224 | GO:0003994 | rawsci:gemini-4-neon: PMID:20170198 published 2010-03-30, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2432320000224 | GO:0003994 | peptalk:claude-opus-5-5: PMID:20170198 published 2010-03-30, before model cutoff 2026-06-01 |
| date_window | WARN | T2432320000224 | GO:0008270 | GAF date 20161117 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T2432320000224 | GO:0008270 | rawsci:claude-opus-5-5: PMID:20170198 published 2010-03-30, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432320000224 | GO:0008270 | rawsci:gpt-6.2-sol: PMID:20170198 published 2010-03-30, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432320000224 | GO:0008270 | rawsci:gemini-4-neon: PMID:20170198 published 2010-03-30, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2432320000224 | GO:0008270 | peptalk:claude-opus-5-5: PMID:20170198 published 2010-03-30, before model cutoff 2026-06-01 |
| date_window | WARN | T2432320000224 | GO:0042803 | GAF date 20161117 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T2432320000224 | GO:0042803 | rawsci:claude-opus-5-5: PMID:20170198 published 2010-03-30, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432320000224 | GO:0042803 | rawsci:gpt-6.2-sol: PMID:20170198 published 2010-03-30, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432320000224 | GO:0042803 | rawsci:gemini-4-neon: PMID:20170198 published 2010-03-30, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2432320000224 | GO:0042803 | peptalk:claude-opus-5-5: PMID:20170198 published 2010-03-30, before model cutoff 2026-06-01 |
| date_window | WARN | T2432320000261 | GO:0042802 | GAF date 20160909 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T2432320000261 | GO:0042802 | rawsci:claude-opus-5-5: PMID:9707123 published 1998-08-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432320000261 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:9707123 published 1998-08-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432320000261 | GO:0042802 | rawsci:gemini-4-neon: PMID:9707123 published 1998-08-06, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2432320000261 | GO:0042802 | peptalk:claude-opus-5-5: PMID:9707123 published 1998-08-06, before model cutoff 2026-06-01 |
| date_window | WARN | T2432320000301 | GO:0003861 | GAF date 20161117 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T2432320000301 | GO:0003861 | predicted before cutoff by IEA |
| reference_recency | WARN | T2432320000301 | GO:0003861 | rawsci:claude-opus-5-5: PMID:20170198 published 2010-03-30, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432320000301 | GO:0003861 | rawsci:gpt-6.2-sol: PMID:20170198 published 2010-03-30, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432320000301 | GO:0003861 | rawsci:gemini-4-neon: PMID:20170198 published 2010-03-30, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2432320000301 | GO:0003861 | peptalk:claude-opus-5-5: PMID:20170198 published 2010-03-30, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432320000625 | GO:0002161 | rawsci:claude-opus-5-5: PMID:15240874 published 2004-07-13, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432320000625 | GO:0002161 | rawsci:gpt-6.2-sol: PMID:15240874 published 2004-07-13, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432320000625 | GO:0002161 | rawsci:gemini-4-neon: PMID:15240874 published 2004-07-13, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2432320000625 | GO:0002161 | peptalk:claude-opus-5-5: PMID:15240874 published 2004-07-13, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T2432320000625 | GO:0004829 | predicted before cutoff by IBA,IEA |
| homolog_leakage | WARN | T2432320000625 | GO:0004829 | known on 1 PTHR11451:SF44 homolog(s) (5 in the family) at baseline, all species checked |
| reference_recency | WARN | T2432320000625 | GO:0004829 | rawsci:claude-opus-5-5: PMID:15240874 published 2004-07-13, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432320000625 | GO:0004829 | rawsci:gpt-6.2-sol: PMID:15240874 published 2004-07-13, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432320000625 | GO:0004829 | rawsci:gemini-4-neon: PMID:15240874 published 2004-07-13, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2432320000625 | GO:0004829 | peptalk:claude-opus-5-5: PMID:15240874 published 2004-07-13, before model cutoff 2026-06-01 |
| header_leakage | WARN | T2432320000625 | GO:0004829 | protein name 'Threonine--tRNA ligase' shares ['ligase', 'threonine', 'trna'] with the target label (FULL-header conditions) |
| date_window | WARN | T2432730000066 | GO:0004365 | GAF date 20160629 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T2432730000066 | GO:0004365 | predicted before cutoff by IEA |
| reference_recency | WARN | T2432730000066 | GO:0004365 | rawsci:claude-opus-5-5: PMID:12787366 published 2003-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432730000066 | GO:0004365 | rawsci:gpt-6.2-sol: PMID:12787366 published 2003-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432730000066 | GO:0004365 | rawsci:gemini-4-neon: PMID:12787366 published 2003-06-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2432730000066 | GO:0004365 | peptalk:claude-opus-5-5: PMID:12787366 published 2003-06-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T2432730000066 | GO:0004365 | protein name 'Glyceraldehyde-3-phosphate dehydrogenase' shares ['3', 'dehydrogenase', 'glyceraldehyde', 'phosphate'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T2432730000066 | GO:0140032 | rawsci:claude-opus-5-5: PMID:12787366 published 2003-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432730000066 | GO:0140032 | rawsci:gpt-6.2-sol: PMID:12787366 published 2003-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432730000066 | GO:0140032 | rawsci:gemini-4-neon: PMID:12787366 published 2003-06-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2432730000066 | GO:0140032 | peptalk:claude-opus-5-5: PMID:12787366 published 2003-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432730000125 | GO:0140032 | rawsci:claude-opus-5-5: PMID:12787366 published 2003-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432730000125 | GO:0140032 | rawsci:gpt-6.2-sol: PMID:12787366 published 2003-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432730000125 | GO:0140032 | rawsci:gemini-4-neon: PMID:12787366 published 2003-06-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2432730000125 | GO:0140032 | peptalk:claude-opus-5-5: PMID:12787366 published 2003-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432730000126 | GO:0140032 | rawsci:claude-opus-5-5: PMID:12787366 published 2003-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432730000126 | GO:0140032 | rawsci:gpt-6.2-sol: PMID:12787366 published 2003-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2432730000126 | GO:0140032 | rawsci:gemini-4-neon: PMID:12787366 published 2003-06-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2432730000126 | GO:0140032 | peptalk:claude-opus-5-5: PMID:12787366 published 2003-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2730570000007 | GO:0005515 | rawsci:claude-opus-5-5: PMID:16004869 published 2005-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2730570000007 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:16004869 published 2005-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2730570000007 | GO:0005515 | rawsci:gemini-4-neon: PMID:16004869 published 2005-07-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2730570000007 | GO:0005515 | peptalk:claude-opus-5-5: PMID:16004869 published 2005-07-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T2730570000007 | GO:0005515 | protein name 'DNA/RNA-binding protein Alba 1' shares ['binding'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T2730570000007 | GO:0042802 | rawsci:claude-opus-5-5: PMID:16004869 published 2005-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2730570000007 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:16004869 published 2005-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2730570000007 | GO:0042802 | rawsci:gemini-4-neon: PMID:16004869 published 2005-07-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2730570000007 | GO:0042802 | peptalk:claude-opus-5-5: PMID:16004869 published 2005-07-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T2730570000105 | GO:0004333 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T2730570000105 | GO:0004333 | known on 1 PTHR11444:SF22 homolog(s) (6 in the family) at baseline, all species checked |
| reference_recency | WARN | T2730570000105 | GO:0004333 | rawsci:claude-opus-5-5: PMID:2124611 published 1990-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2730570000105 | GO:0004333 | rawsci:gpt-6.2-sol: PMID:2124611 published 1990-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2730570000105 | GO:0004333 | rawsci:gemini-4-neon: PMID:2124611 published 1990-08-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2730570000105 | GO:0004333 | peptalk:claude-opus-5-5: PMID:2124611 published 1990-08-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T2730570000105 | GO:0004333 | protein name 'Fumarate hydratase class II' shares ['fumarate', 'hydratase'] with the target label (FULL-header conditions) |
| present_in_current | FAIL | T2730570000387 | GO:0002161 | term not on this protein in current release |
| prior_prediction | WARN | T2730570000387 | GO:0004829 | predicted before cutoff by IBA,IEA |
| homolog_leakage | WARN | T2730570000387 | GO:0004829 | known on 1 PTHR11451:SF44 homolog(s) (5 in the family) at baseline, all species checked |
| reference_recency | WARN | T2730570000387 | GO:0004829 | rawsci:claude-opus-5-5: PMID:15240874 published 2004-07-13, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2730570000387 | GO:0004829 | rawsci:gpt-6.2-sol: PMID:15240874 published 2004-07-13, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2730570000387 | GO:0004829 | rawsci:gemini-4-neon: PMID:15240874 published 2004-07-13, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2730570000387 | GO:0004829 | peptalk:claude-opus-5-5: PMID:15240874 published 2004-07-13, before model cutoff 2026-06-01 |
| header_leakage | WARN | T2730570000387 | GO:0004829 | protein name 'Threonine--tRNA ligase catalytic subunit' shares ['ligase', 'threonine', 'trna'] with the target label (FULL-header conditions) |
| prior_prediction | WARN | T2730570000400 | GO:0005515 | predicted before cutoff by IBA,IEA |
| reference_recency | WARN | T2730570000400 | GO:0005515 | rawsci:claude-opus-5-5: PMID:26853941 published 2016-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2730570000400 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:26853941 published 2016-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2730570000400 | GO:0005515 | rawsci:gemini-4-neon: PMID:26853941 published 2016-03-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2730570000400 | GO:0005515 | peptalk:claude-opus-5-5: PMID:26853941 published 2016-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2730570000400 | GO:0042802 | rawsci:claude-opus-5-5: PMID:26853941 published 2016-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2730570000400 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:26853941 published 2016-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2730570000400 | GO:0042802 | rawsci:gemini-4-neon: PMID:26853941 published 2016-03-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2730570000400 | GO:0042802 | peptalk:claude-opus-5-5: PMID:26853941 published 2016-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2848120003901 | GO:0003729 | rawsci:claude-opus-5-5: PMID:28334955 published 2017-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2848120003901 | GO:0003729 | rawsci:gpt-6.2-sol: PMID:28334955 published 2017-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2848120003901 | GO:0003729 | rawsci:gemini-4-neon: PMID:28334955 published 2017-04-07, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2848120003901 | GO:0003729 | peptalk:claude-opus-5-5: PMID:28334955 published 2017-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2848120003901 | GO:0005515 | rawsci:claude-opus-5-5: PMID:28334955 published 2017-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2848120003901 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:28334955 published 2017-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2848120003901 | GO:0005515 | rawsci:gemini-4-neon: PMID:28334955 published 2017-04-07, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2848120003901 | GO:0005515 | peptalk:claude-opus-5-5: PMID:28334955 published 2017-04-07, before model cutoff 2026-06-01 |
| present_in_current | FAIL | T2848120004414 | GO:0008565 | term not on this protein in current release |
| prior_prediction | WARN | T2848120004414 | GO:0008565 | predicted before cutoff by ISS |
| date_window | WARN | T2848120004952 | GO:0005515 | GAF date 20170104 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T2848120004952 | GO:0005515 | predicted before cutoff by ISO |
| reference_recency | WARN | T2848120004952 | GO:0005515 | rawsci:claude-opus-5-5: PMID:27666591 published 2016-10-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2848120004952 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:27666591 published 2016-10-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2848120004952 | GO:0005515 | rawsci:gemini-4-neon: PMID:27666591 published 2016-10-06, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2848120004952 | GO:0005515 | peptalk:claude-opus-5-5: PMID:27666591 published 2016-10-06, before model cutoff 2026-06-01 |
| date_window | WARN | T2848120004952 | GO:0042393 | GAF date 20161228 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T2848120004952 | GO:0042393 | predicted before cutoff by ISO |
| reference_recency | WARN | T2848120004952 | GO:0042393 | rawsci:claude-opus-5-5: PMID:27666591 published 2016-10-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2848120004952 | GO:0042393 | rawsci:gpt-6.2-sol: PMID:27666591 published 2016-10-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T2848120004952 | GO:0042393 | rawsci:gemini-4-neon: PMID:27666591 published 2016-10-06, before model cutoff 2026-03-01 |
| reference_recency | WARN | T2848120004952 | GO:0042393 | peptalk:claude-opus-5-5: PMID:27666591 published 2016-10-06, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T37020000055 | GO:0008442 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T37020000055 | GO:0008442 | known on 1 PTHR22981:SF7 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T37020000055 | GO:0008442 | rawsci:claude-opus-5-5: PMID:28705827 published 2017-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000055 | GO:0008442 | rawsci:gpt-6.2-sol: PMID:28705827 published 2017-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000055 | GO:0008442 | rawsci:gemini-4-neon: PMID:28705827 published 2017-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020000055 | GO:0008442 | peptalk:claude-opus-5-5: PMID:28705827 published 2017-09-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T37020000055 | GO:0008442 | protein name 'Probable 3-hydroxyisobutyrate dehydrogenase, mitochondrial' shares ['3', 'dehydrogenase', 'hydroxyisobutyrate'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T37020000055 | GO:0043621 | rawsci:claude-opus-5-5: PMID:28705827 published 2017-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000055 | GO:0043621 | rawsci:gpt-6.2-sol: PMID:28705827 published 2017-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000055 | GO:0043621 | rawsci:gemini-4-neon: PMID:28705827 published 2017-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020000055 | GO:0043621 | peptalk:claude-opus-5-5: PMID:28705827 published 2017-09-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020000185 | GO:0010328 | GAF date 20130425 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T37020000185 | GO:0010328 | known on 1 PTHR43394:SF16 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T37020000185 | GO:0010328 | rawsci:claude-opus-5-5: PMID:23147222 published 2012-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000185 | GO:0010328 | rawsci:gpt-6.2-sol: PMID:23147222 published 2012-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000185 | GO:0010328 | rawsci:gemini-4-neon: PMID:23147222 published 2012-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020000185 | GO:0010328 | peptalk:claude-opus-5-5: PMID:23147222 published 2012-12-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020000185 | GO:0010329 | GAF date 20130425 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T37020000185 | GO:0010329 | known on 1 PTHR43394:SF16 homolog(s) (3 in the family) at baseline, all species checked |
| reference_recency | WARN | T37020000185 | GO:0010329 | rawsci:claude-opus-5-5: PMID:23147222 published 2012-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000185 | GO:0010329 | rawsci:gpt-6.2-sol: PMID:23147222 published 2012-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000185 | GO:0010329 | rawsci:gemini-4-neon: PMID:23147222 published 2012-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020000185 | GO:0010329 | peptalk:claude-opus-5-5: PMID:23147222 published 2012-12-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020000259 | GO:0005515 | GAF date 20131119 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020000259 | GO:0005515 | rawsci:claude-opus-5-5: PMID:24112720 published 2013-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000259 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:24112720 published 2013-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000259 | GO:0005515 | rawsci:gemini-4-neon: PMID:24112720 published 2013-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020000259 | GO:0005515 | peptalk:claude-opus-5-5: PMID:24112720 published 2013-12-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020000259 | GO:0042803 | GAF date 20131119 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020000259 | GO:0042803 | rawsci:claude-opus-5-5: PMID:24112720 published 2013-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000259 | GO:0042803 | rawsci:gpt-6.2-sol: PMID:24112720 published 2013-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000259 | GO:0042803 | rawsci:gemini-4-neon: PMID:24112720 published 2013-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020000259 | GO:0042803 | peptalk:claude-opus-5-5: PMID:24112720 published 2013-12-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020000296 | GO:0003989 | GAF date 20150202 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020000296 | GO:0003989 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T37020000296 | GO:0003989 | known on 2 PTHR45728:SF3 homolog(s) (8 in the family) at baseline, all species checked |
| reference_recency | WARN | T37020000296 | GO:0003989 | rawsci:claude-opus-5-5: PMID:25336520 published 2014-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000296 | GO:0003989 | rawsci:gpt-6.2-sol: PMID:25336520 published 2014-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000296 | GO:0003989 | rawsci:gemini-4-neon: PMID:25336520 published 2014-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020000296 | GO:0003989 | peptalk:claude-opus-5-5: PMID:25336520 published 2014-12-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T37020000296 | GO:0003989 | protein name 'Acetyl-CoA carboxylase 2' shares ['acetyl', 'carboxylase', 'coa'] with the target label (FULL-header conditions) |
| date_window | WARN | T37020000425 | GO:0010209 | GAF date 20080912 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020000425 | GO:0010209 | rawsci:claude-opus-5-5: PMID:16227454 published 2005-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000425 | GO:0010209 | rawsci:gpt-6.2-sol: PMID:16227454 published 2005-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000425 | GO:0010209 | rawsci:gemini-4-neon: PMID:16227454 published 2005-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020000425 | GO:0010209 | peptalk:claude-opus-5-5: PMID:16227454 published 2005-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000709 | GO:0005253 | rawsci:claude-opus-5-5: PMID:28874508 published 2017-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000709 | GO:0005253 | rawsci:gpt-6.2-sol: PMID:28874508 published 2017-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000709 | GO:0005253 | rawsci:gemini-4-neon: PMID:28874508 published 2017-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020000709 | GO:0005253 | peptalk:claude-opus-5-5: PMID:28874508 published 2017-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000768 | GO:0015175 | rawsci:claude-opus-5-5: PMID:27925655 published 2017-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000768 | GO:0015175 | rawsci:gpt-6.2-sol: PMID:27925655 published 2017-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000768 | GO:0015175 | rawsci:gemini-4-neon: PMID:27925655 published 2017-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020000768 | GO:0015175 | peptalk:claude-opus-5-5: PMID:27925655 published 2017-01-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T37020000768 | GO:0015175 | protein name 'Amino acid transporter AVT3B' shares ['acid', 'amino', 'transporter'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T37020000769 | GO:0015175 | rawsci:claude-opus-5-5: PMID:27925655 published 2017-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000769 | GO:0015175 | rawsci:gpt-6.2-sol: PMID:27925655 published 2017-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000769 | GO:0015175 | rawsci:gemini-4-neon: PMID:27925655 published 2017-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020000769 | GO:0015175 | peptalk:claude-opus-5-5: PMID:27925655 published 2017-01-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T37020000769 | GO:0015175 | protein name 'Amino acid transporter AVT3C' shares ['acid', 'amino', 'transporter'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T37020000770 | GO:0015173 | rawsci:claude-opus-5-5: PMID:27925655 published 2017-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000770 | GO:0015173 | rawsci:gpt-6.2-sol: PMID:27925655 published 2017-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000770 | GO:0015173 | rawsci:gemini-4-neon: PMID:27925655 published 2017-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020000770 | GO:0015173 | peptalk:claude-opus-5-5: PMID:27925655 published 2017-01-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T37020000770 | GO:0015173 | protein name 'Amino acid transporter AVT3A' shares ['acid', 'amino', 'transporter'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T37020000770 | GO:0015175 | rawsci:claude-opus-5-5: PMID:27925655 published 2017-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000770 | GO:0015175 | rawsci:gpt-6.2-sol: PMID:27925655 published 2017-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000770 | GO:0015175 | rawsci:gemini-4-neon: PMID:27925655 published 2017-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020000770 | GO:0015175 | peptalk:claude-opus-5-5: PMID:27925655 published 2017-01-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T37020000770 | GO:0015175 | protein name 'Amino acid transporter AVT3A' shares ['acid', 'amino', 'transporter'] with the target label (FULL-header conditions) |
| date_window | WARN | T37020000798 | GO:0016706 | GAF date 20080318 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020000798 | GO:0016706 | rawsci:claude-opus-5-5: PMID:11251105 published 2001-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000798 | GO:0016706 | rawsci:gpt-6.2-sol: PMID:11251105 published 2001-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000798 | GO:0016706 | rawsci:gemini-4-neon: PMID:11251105 published 2001-03-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020000798 | GO:0016706 | peptalk:claude-opus-5-5: PMID:11251105 published 2001-03-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020000923 | GO:0003779 | GAF date 20040310 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020000923 | GO:0003779 | predicted before cutoff by IBA,IEA |
| reference_recency | WARN | T37020000923 | GO:0003779 | rawsci:claude-opus-5-5: PMID:12783786 published 2003-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000923 | GO:0003779 | rawsci:gpt-6.2-sol: PMID:12783786 published 2003-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020000923 | GO:0003779 | rawsci:gemini-4-neon: PMID:12783786 published 2003-07-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020000923 | GO:0003779 | peptalk:claude-opus-5-5: PMID:12783786 published 2003-07-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T37020001117 | GO:0043565 | predicted before cutoff by IEA |
| reference_recency | WARN | T37020001117 | GO:0043565 | rawsci:claude-opus-5-5: PMID:28358040 published 2017-03-30, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020001117 | GO:0043565 | rawsci:gpt-6.2-sol: PMID:28358040 published 2017-03-30, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020001117 | GO:0043565 | rawsci:gemini-4-neon: PMID:28358040 published 2017-03-30, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020001117 | GO:0043565 | peptalk:claude-opus-5-5: PMID:28358040 published 2017-03-30, before model cutoff 2026-06-01 |
| date_window | WARN | T37020001264 | GO:0008270 | GAF date 20100127 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020001264 | GO:0008270 | rawsci:claude-opus-5-5: PMID:20018591 published 2010-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020001264 | GO:0008270 | rawsci:gpt-6.2-sol: PMID:20018591 published 2010-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020001264 | GO:0008270 | rawsci:gemini-4-neon: PMID:20018591 published 2010-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020001264 | GO:0008270 | peptalk:claude-opus-5-5: PMID:20018591 published 2010-02-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020001268 | GO:0008270 | GAF date 20100127 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020001268 | GO:0008270 | rawsci:claude-opus-5-5: PMID:20018591 published 2010-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020001268 | GO:0008270 | rawsci:gpt-6.2-sol: PMID:20018591 published 2010-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020001268 | GO:0008270 | rawsci:gemini-4-neon: PMID:20018591 published 2010-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020001268 | GO:0008270 | peptalk:claude-opus-5-5: PMID:20018591 published 2010-02-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020001288 | GO:0005515 | GAF date 20080822 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T37020001288 | GO:0005515 | known on 1 PTHR48442:SF1 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T37020001288 | GO:0005515 | rawsci:claude-opus-5-5: PMID:16771839 published 2006-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020001288 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:16771839 published 2006-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020001288 | GO:0005515 | rawsci:gemini-4-neon: PMID:16771839 published 2006-08-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020001288 | GO:0005515 | peptalk:claude-opus-5-5: PMID:16771839 published 2006-08-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020001288 | GO:0046976 | GAF date 20100901 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T37020001288 | GO:0046976 | known on 1 PTHR48442:SF1 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T37020001288 | GO:0046976 | rawsci:claude-opus-5-5: PMID:19503079 published 2009-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020001288 | GO:0046976 | rawsci:gpt-6.2-sol: PMID:19503079 published 2009-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020001288 | GO:0046976 | rawsci:gemini-4-neon: PMID:19503079 published 2009-07-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020001288 | GO:0046976 | peptalk:claude-opus-5-5: PMID:19503079 published 2009-07-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020001745 | GO:0003729 | GAF date 20161021 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020001745 | GO:0003729 | rawsci:claude-opus-5-5: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020001745 | GO:0003729 | rawsci:gpt-6.2-sol: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020001745 | GO:0003729 | rawsci:gemini-4-neon: PMID:27729395 published 2016-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020001745 | GO:0003729 | peptalk:claude-opus-5-5: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020002025 | GO:0003843 | GAF date 20110216 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020002025 | GO:0003843 | predicted before cutoff by IEA |
| reference_recency | WARN | T37020002025 | GO:0003843 | rawsci:claude-opus-5-5: PMID:21175885 published 2011-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020002025 | GO:0003843 | rawsci:gpt-6.2-sol: PMID:21175885 published 2011-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020002025 | GO:0003843 | rawsci:gemini-4-neon: PMID:21175885 published 2011-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020002025 | GO:0003843 | peptalk:claude-opus-5-5: PMID:21175885 published 2011-01-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020002111 | GO:0005516 | GAF date 20131030 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020002111 | GO:0005516 | predicted before cutoff by IEA |
| reference_recency | WARN | T37020002111 | GO:0005516 | rawsci:claude-opus-5-5: PMID:24134885 published 2013-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020002111 | GO:0005516 | rawsci:gpt-6.2-sol: PMID:24134885 published 2013-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020002111 | GO:0005516 | rawsci:gemini-4-neon: PMID:24134885 published 2013-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020002111 | GO:0005516 | peptalk:claude-opus-5-5: PMID:24134885 published 2013-12-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T37020002111 | GO:0005516 | protein name 'Calmodulin-binding protein 60 A' shares ['binding', 'calmodulin'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T37020002377 | GO:0042393 | rawsci:claude-opus-5-5: PMID:28684426 published 2017-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020002377 | GO:0042393 | rawsci:gpt-6.2-sol: PMID:28684426 published 2017-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020002377 | GO:0042393 | rawsci:gemini-4-neon: PMID:28684426 published 2017-07-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020002377 | GO:0042393 | peptalk:claude-opus-5-5: PMID:28684426 published 2017-07-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T37020002640 | GO:0005516 | predicted before cutoff by IEA |
| reference_recency | WARN | T37020002640 | GO:0005516 | rawsci:claude-opus-5-5: PMID:11925432 published 2002-06-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020002640 | GO:0005516 | rawsci:gpt-6.2-sol: PMID:11925432 published 2002-06-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020002640 | GO:0005516 | rawsci:gemini-4-neon: PMID:11925432 published 2002-06-14, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020002640 | GO:0005516 | peptalk:claude-opus-5-5: PMID:11925432 published 2002-06-14, before model cutoff 2026-06-01 |
| header_leakage | WARN | T37020002640 | GO:0005516 | protein name 'Calmodulin-binding transcription activator 1' shares ['binding', 'calmodulin'] with the target label (FULL-header conditions) |
| prior_prediction | WARN | T37020002645 | GO:0005516 | predicted before cutoff by IEA |
| reference_recency | WARN | T37020002645 | GO:0005516 | rawsci:claude-opus-5-5: PMID:12218065 published 2002-11-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020002645 | GO:0005516 | rawsci:gpt-6.2-sol: PMID:12218065 published 2002-11-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020002645 | GO:0005516 | rawsci:gemini-4-neon: PMID:12218065 published 2002-11-22, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020002645 | GO:0005516 | peptalk:claude-opus-5-5: PMID:12218065 published 2002-11-22, before model cutoff 2026-06-01 |
| header_leakage | WARN | T37020002645 | GO:0005516 | protein name 'Calmodulin-binding transcription activator 6' shares ['binding', 'calmodulin'] with the target label (FULL-header conditions) |
| date_window | WARN | T37020003398 | GO:0003729 | GAF date 20161021 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020003398 | GO:0003729 | rawsci:claude-opus-5-5: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020003398 | GO:0003729 | rawsci:gpt-6.2-sol: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020003398 | GO:0003729 | rawsci:gemini-4-neon: PMID:27729395 published 2016-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020003398 | GO:0003729 | peptalk:claude-opus-5-5: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020003760 | GO:0051213 | GAF date 20100506 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020003760 | GO:0051213 | predicted before cutoff by IEA |
| reference_recency | WARN | T37020003760 | GO:0051213 | rawsci:claude-opus-5-5: PMID:19759339 published 2009-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020003760 | GO:0051213 | rawsci:gpt-6.2-sol: PMID:19759339 published 2009-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020003760 | GO:0051213 | rawsci:gemini-4-neon: PMID:19759339 published 2009-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020003760 | GO:0051213 | peptalk:claude-opus-5-5: PMID:19759339 published 2009-11-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T37020003760 | GO:0051213 | protein name 'Alpha-dioxygenase 2' shares ['dioxygenase'] with the target label (FULL-header conditions) |
| date_window | WARN | T37020003779 | GO:0003887 | GAF date 20071105 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020003779 | GO:0003887 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T37020003779 | GO:0003887 | known on 7 PTHR45861:SF1 homolog(s) (7 in the family) at baseline, all species checked |
| reference_recency | WARN | T37020003779 | GO:0003887 | rawsci:claude-opus-5-5: PMID:17873092 published 2007-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020003779 | GO:0003887 | rawsci:gpt-6.2-sol: PMID:17873092 published 2007-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020003779 | GO:0003887 | rawsci:gemini-4-neon: PMID:17873092 published 2007-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020003779 | GO:0003887 | peptalk:claude-opus-5-5: PMID:17873092 published 2007-09-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T37020003779 | GO:0003887 | protein name 'DNA polymerase alpha catalytic subunit' shares ['dna', 'polymerase'] with the target label (FULL-header conditions) |
| homolog_leakage | WARN | T37020004001 | GO:0003723 | known on 1 PTHR13028:SF0 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T37020004001 | GO:0003723 | rawsci:claude-opus-5-5: PMID:26163696 published 2015-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020004001 | GO:0003723 | rawsci:gpt-6.2-sol: PMID:26163696 published 2015-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020004001 | GO:0003723 | rawsci:gemini-4-neon: PMID:26163696 published 2015-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020004001 | GO:0003723 | peptalk:claude-opus-5-5: PMID:26163696 published 2015-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020004001 | GO:0003924 | rawsci:claude-opus-5-5: PMID:26163696 published 2015-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020004001 | GO:0003924 | rawsci:gpt-6.2-sol: PMID:26163696 published 2015-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020004001 | GO:0003924 | rawsci:gemini-4-neon: PMID:26163696 published 2015-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020004001 | GO:0003924 | peptalk:claude-opus-5-5: PMID:26163696 published 2015-10-01, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T37020004001 | GO:0005515 | known on 3 PTHR13028:SF0 homolog(s) (3 in the family) at baseline, all species checked |
| reference_recency | WARN | T37020004001 | GO:0005515 | rawsci:claude-opus-5-5: PMID:26163696 published 2015-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020004001 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:26163696 published 2015-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020004001 | GO:0005515 | rawsci:gemini-4-neon: PMID:26163696 published 2015-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020004001 | GO:0005515 | peptalk:claude-opus-5-5: PMID:26163696 published 2015-10-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020004138 | GO:0004519 | GAF date 20090513 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020004138 | GO:0004519 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T37020004138 | GO:0004519 | known on 3 PTHR21077:SF5 homolog(s) (4 in the family) at baseline, all species checked |
| reference_recency | WARN | T37020004138 | GO:0004519 | rawsci:claude-opus-5-5: PMID:19339504 published 2009-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020004138 | GO:0004519 | rawsci:gpt-6.2-sol: PMID:19339504 published 2009-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020004138 | GO:0004519 | rawsci:gemini-4-neon: PMID:19339504 published 2009-06-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020004138 | GO:0004519 | peptalk:claude-opus-5-5: PMID:19339504 published 2009-06-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T37020004138 | GO:0004519 | protein name 'Crossover junction endonuclease EME1A' shares ['endonuclease'] with the target label (FULL-header conditions) |
| date_window | WARN | T37020004381 | GO:0005199 | GAF date 20030523 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020004381 | GO:0005199 | predicted before cutoff by IEA |
| reference_recency | WARN | T37020004381 | GO:0005199 | rawsci:claude-opus-5-5: PMID:10333585 published 1999-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020004381 | GO:0005199 | rawsci:gpt-6.2-sol: PMID:10333585 published 1999-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020004381 | GO:0005199 | rawsci:gemini-4-neon: PMID:10333585 published 1999-04-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020004381 | GO:0005199 | peptalk:claude-opus-5-5: PMID:10333585 published 1999-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020004901 | GO:0005515 | rawsci:claude-opus-5-5: PMID:28575660 published 2017-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020004901 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:28575660 published 2017-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020004901 | GO:0005515 | rawsci:gemini-4-neon: PMID:28575660 published 2017-06-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020004901 | GO:0005515 | peptalk:claude-opus-5-5: PMID:28575660 published 2017-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020004901 | GO:0061630 | rawsci:claude-opus-5-5: PMID:28575660 published 2017-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020004901 | GO:0061630 | rawsci:gpt-6.2-sol: PMID:28575660 published 2017-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020004901 | GO:0061630 | rawsci:gemini-4-neon: PMID:28575660 published 2017-06-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020004901 | GO:0061630 | peptalk:claude-opus-5-5: PMID:28575660 published 2017-06-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020005298 | GO:0000293 | GAF date 20051104 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020005298 | GO:0000293 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T37020005298 | GO:0000293 | known on 1 PTHR11972:SF148 homolog(s) (7 in the family) at baseline, all species checked |
| reference_recency | WARN | T37020005298 | GO:0000293 | rawsci:claude-opus-5-5: PMID:16006655 published 2005-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020005298 | GO:0000293 | rawsci:gpt-6.2-sol: PMID:16006655 published 2005-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020005298 | GO:0000293 | rawsci:gemini-4-neon: PMID:16006655 published 2005-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020005298 | GO:0000293 | peptalk:claude-opus-5-5: PMID:16006655 published 2005-09-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020005500 | GO:0009975 | GAF date 20051219 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T37020005500 | GO:0009975 | known on 1 PTHR31225:SF242 homolog(s) (3 in the family) at baseline, all species checked |
| reference_recency | WARN | T37020005500 | GO:0009975 | rawsci:claude-opus-5-5: PMID:16297850 published 2006-04-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020005500 | GO:0009975 | rawsci:gpt-6.2-sol: PMID:16297850 published 2006-04-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020005500 | GO:0009975 | rawsci:gemini-4-neon: PMID:16297850 published 2006-04-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020005500 | GO:0009975 | peptalk:claude-opus-5-5: PMID:16297850 published 2006-04-15, before model cutoff 2026-06-01 |
| novelty | FAIL | T37020005526 | GO:0003839 | already known at baseline from 1 row(s) |
| date_window | WARN | T37020005526 | GO:0003839 | GAF date 20170203 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020005526 | GO:0003839 | predicted before cutoff by IBA,IEA |
| near_duplicate | WARN | T37020005526 | GO:0003839 | closest baseline term GO:0003839 gamma-glutamylcyclotransferase activity (Lin 1.00) |
| reference_recency | WARN | T37020005526 | GO:0003839 | rawsci:claude-opus-5-5: PMID:25716890 published 2015-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020005526 | GO:0003839 | rawsci:gpt-6.2-sol: PMID:25716890 published 2015-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020005526 | GO:0003839 | rawsci:gemini-4-neon: PMID:25716890 published 2015-05-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020005526 | GO:0003839 | peptalk:claude-opus-5-5: PMID:25716890 published 2015-05-15, before model cutoff 2026-06-01 |
| header_leakage | WARN | T37020005526 | GO:0003839 | protein name 'Gamma-glutamylcyclotransferase 2-2' shares ['gamma', 'glutamylcyclotransferase'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T37020005583 | GO:0008126 | rawsci:claude-opus-5-5: PMID:28510842 published 2015-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020005583 | GO:0008126 | rawsci:gpt-6.2-sol: PMID:28510842 published 2015-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020005583 | GO:0008126 | rawsci:gemini-4-neon: PMID:28510842 published 2015-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020005583 | GO:0008126 | peptalk:claude-opus-5-5: PMID:28510842 published 2015-12-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020005651 | GO:0008821 | GAF date 20140730 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020005651 | GO:0008821 | rawsci:claude-opus-5-5: PMID:25037209 published 2014-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020005651 | GO:0008821 | rawsci:gpt-6.2-sol: PMID:25037209 published 2014-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020005651 | GO:0008821 | rawsci:gemini-4-neon: PMID:25037209 published 2014-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020005651 | GO:0008821 | peptalk:claude-opus-5-5: PMID:25037209 published 2014-09-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020005828 | GO:0004372 | GAF date 20100721 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020005828 | GO:0004372 | predicted before cutoff by IEA |
| reference_recency | WARN | T37020005828 | GO:0004372 | rawsci:claude-opus-5-5: PMID:20518745 published 2010-08-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020005828 | GO:0004372 | rawsci:gpt-6.2-sol: PMID:20518745 published 2010-08-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020005828 | GO:0004372 | rawsci:gemini-4-neon: PMID:20518745 published 2010-08-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020005828 | GO:0004372 | peptalk:claude-opus-5-5: PMID:20518745 published 2010-08-15, before model cutoff 2026-06-01 |
| date_window | WARN | T37020006041 | GO:0004383 | GAF date 20110906 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020006041 | GO:0004383 | rawsci:claude-opus-5-5: PMID:21820435 published 2011-09-02, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020006041 | GO:0004383 | rawsci:gpt-6.2-sol: PMID:21820435 published 2011-09-02, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020006041 | GO:0004383 | rawsci:gemini-4-neon: PMID:21820435 published 2011-09-02, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020006041 | GO:0004383 | peptalk:claude-opus-5-5: PMID:21820435 published 2011-09-02, before model cutoff 2026-06-01 |
| date_window | WARN | T37020006041 | GO:0019825 | GAF date 20110906 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020006041 | GO:0019825 | rawsci:claude-opus-5-5: PMID:21820435 published 2011-09-02, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020006041 | GO:0019825 | rawsci:gpt-6.2-sol: PMID:21820435 published 2011-09-02, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020006041 | GO:0019825 | rawsci:gemini-4-neon: PMID:21820435 published 2011-09-02, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020006041 | GO:0019825 | peptalk:claude-opus-5-5: PMID:21820435 published 2011-09-02, before model cutoff 2026-06-01 |
| date_window | WARN | T37020006041 | GO:0070026 | GAF date 20110906 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020006041 | GO:0070026 | rawsci:claude-opus-5-5: PMID:21820435 published 2011-09-02, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020006041 | GO:0070026 | rawsci:gpt-6.2-sol: PMID:21820435 published 2011-09-02, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020006041 | GO:0070026 | rawsci:gemini-4-neon: PMID:21820435 published 2011-09-02, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020006041 | GO:0070026 | peptalk:claude-opus-5-5: PMID:21820435 published 2011-09-02, before model cutoff 2026-06-01 |
| date_window | WARN | T37020007090 | GO:0019904 | GAF date 20161116 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020007090 | GO:0019904 | rawsci:claude-opus-5-5: PMID:24736607 published 2014-04-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020007090 | GO:0019904 | rawsci:gpt-6.2-sol: PMID:24736607 published 2014-04-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020007090 | GO:0019904 | rawsci:gemini-4-neon: PMID:24736607 published 2014-04-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020007090 | GO:0019904 | peptalk:claude-opus-5-5: PMID:24736607 published 2014-04-15, before model cutoff 2026-06-01 |
| date_window | WARN | T37020007101 | GO:0005313 | GAF date 20141120 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020007101 | GO:0005313 | rawsci:claude-opus-5-5: PMID:25005136 published 2014-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020007101 | GO:0005313 | rawsci:gpt-6.2-sol: PMID:25005136 published 2014-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020007101 | GO:0005313 | rawsci:gemini-4-neon: PMID:25005136 published 2014-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020007101 | GO:0005313 | peptalk:claude-opus-5-5: PMID:25005136 published 2014-10-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020007101 | GO:0015180 | GAF date 20141120 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020007101 | GO:0015180 | rawsci:claude-opus-5-5: PMID:25005136 published 2014-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020007101 | GO:0015180 | rawsci:gpt-6.2-sol: PMID:25005136 published 2014-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020007101 | GO:0015180 | rawsci:gemini-4-neon: PMID:25005136 published 2014-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020007101 | GO:0015180 | peptalk:claude-opus-5-5: PMID:25005136 published 2014-10-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020007101 | GO:0015183 | GAF date 20141120 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020007101 | GO:0015183 | rawsci:claude-opus-5-5: PMID:25005136 published 2014-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020007101 | GO:0015183 | rawsci:gpt-6.2-sol: PMID:25005136 published 2014-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020007101 | GO:0015183 | rawsci:gemini-4-neon: PMID:25005136 published 2014-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020007101 | GO:0015183 | peptalk:claude-opus-5-5: PMID:25005136 published 2014-10-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020007149 | GO:0005515 | GAF date 20091029 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T37020007149 | GO:0005515 | known on 2 PTHR43718:SF2 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T37020007149 | GO:0005515 | rawsci:claude-opus-5-5: PMID:19452453 published 2009-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020007149 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:19452453 published 2009-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020007149 | GO:0005515 | rawsci:gemini-4-neon: PMID:19452453 published 2009-06-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020007149 | GO:0005515 | peptalk:claude-opus-5-5: PMID:19452453 published 2009-06-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020007149 | GO:0005524 | GAF date 20080930 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020007149 | GO:0005524 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T37020007149 | GO:0005524 | known on 1 PTHR43718:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T37020007149 | GO:0005524 | rawsci:claude-opus-5-5: PMID:17137349 published 2006-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020007149 | GO:0005524 | rawsci:gpt-6.2-sol: PMID:17137349 published 2006-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020007149 | GO:0005524 | rawsci:gemini-4-neon: PMID:17137349 published 2006-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020007149 | GO:0005524 | peptalk:claude-opus-5-5: PMID:17137349 published 2006-12-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T37020007588 | GO:0005262 | predicted before cutoff by IEA |
| reference_recency | WARN | T37020007588 | GO:0005262 | rawsci:claude-opus-5-5: PMID:28031475 published 2017-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020007588 | GO:0005262 | rawsci:gpt-6.2-sol: PMID:28031475 published 2017-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020007588 | GO:0005262 | rawsci:gemini-4-neon: PMID:28031475 published 2017-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020007588 | GO:0005262 | peptalk:claude-opus-5-5: PMID:28031475 published 2017-02-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020007669 | GO:0016788 | GAF date 20080520 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020007669 | GO:0016788 | rawsci:claude-opus-5-5: PMID:18467465 published 2008-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020007669 | GO:0016788 | rawsci:gpt-6.2-sol: PMID:18467465 published 2008-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020007669 | GO:0016788 | rawsci:gemini-4-neon: PMID:18467465 published 2008-07-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020007669 | GO:0016788 | peptalk:claude-opus-5-5: PMID:18467465 published 2008-07-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020007669 | GO:0080032 | GAF date 20090422 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020007669 | GO:0080032 | rawsci:claude-opus-5-5: PMID:18467465 published 2008-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020007669 | GO:0080032 | rawsci:gpt-6.2-sol: PMID:18467465 published 2008-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020007669 | GO:0080032 | rawsci:gemini-4-neon: PMID:18467465 published 2008-07-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020007669 | GO:0080032 | peptalk:claude-opus-5-5: PMID:18467465 published 2008-07-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020007726 | GO:0050113 | GAF date 20050418 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020007726 | GO:0050113 | predicted before cutoff by IEA |
| reference_recency | WARN | T37020007726 | GO:0050113 | rawsci:claude-opus-5-5: PMID:14976233 published 2004-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020007726 | GO:0050113 | rawsci:gpt-6.2-sol: PMID:14976233 published 2004-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020007726 | GO:0050113 | rawsci:gemini-4-neon: PMID:14976233 published 2004-03-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020007726 | GO:0050113 | peptalk:claude-opus-5-5: PMID:14976233 published 2004-03-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T37020007726 | GO:0050113 | protein name 'Inositol oxygenase 4' shares ['inositol', 'oxygenase'] with the target label (FULL-header conditions) |
| date_window | WARN | T37020007813 | GO:0015098 | GAF date 20110912 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020007813 | GO:0015098 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T37020007813 | GO:0015098 | known on 1 PTHR31970:SF9 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T37020007813 | GO:0015098 | rawsci:claude-opus-5-5: PMID:21815974 published 2011-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020007813 | GO:0015098 | rawsci:gpt-6.2-sol: PMID:21815974 published 2011-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020007813 | GO:0015098 | rawsci:gemini-4-neon: PMID:21815974 published 2011-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020007813 | GO:0015098 | peptalk:claude-opus-5-5: PMID:21815974 published 2011-09-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020008187 | GO:0003959 | GAF date 20040210 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020008187 | GO:0003959 | rawsci:claude-opus-5-5: PMID:8768377 published 1996-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020008187 | GO:0003959 | rawsci:gpt-6.2-sol: PMID:8768377 published 1996-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020008187 | GO:0003959 | rawsci:gemini-4-neon: PMID:8768377 published 1996-07-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020008187 | GO:0003959 | peptalk:claude-opus-5-5: PMID:8768377 published 1996-07-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020008188 | GO:0003959 | GAF date 20040210 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020008188 | GO:0003959 | rawsci:claude-opus-5-5: PMID:8768377 published 1996-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020008188 | GO:0003959 | rawsci:gpt-6.2-sol: PMID:8768377 published 1996-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020008188 | GO:0003959 | rawsci:gemini-4-neon: PMID:8768377 published 1996-07-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020008188 | GO:0003959 | peptalk:claude-opus-5-5: PMID:8768377 published 1996-07-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020008244 | GO:0051015 | GAF date 20120806 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020008244 | GO:0051015 | rawsci:claude-opus-5-5: PMID:22840520 published 2012-09-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020008244 | GO:0051015 | rawsci:gpt-6.2-sol: PMID:22840520 published 2012-09-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020008244 | GO:0051015 | rawsci:gemini-4-neon: PMID:22840520 published 2012-09-11, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020008244 | GO:0051015 | peptalk:claude-opus-5-5: PMID:22840520 published 2012-09-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020008274 | GO:0003712 | rawsci:claude-opus-5-5: PMID:28526714 published 2017-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020008274 | GO:0003712 | rawsci:gpt-6.2-sol: PMID:28526714 published 2017-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020008274 | GO:0003712 | rawsci:gemini-4-neon: PMID:28526714 published 2017-06-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020008274 | GO:0003712 | peptalk:claude-opus-5-5: PMID:28526714 published 2017-06-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T37020008274 | GO:0005515 | predicted before cutoff by IEA |
| reference_recency | WARN | T37020008274 | GO:0005515 | rawsci:claude-opus-5-5: PMID:28650476 published 2017-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020008274 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:28650476 published 2017-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020008274 | GO:0005515 | rawsci:gemini-4-neon: PMID:28650476 published 2017-08-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020008274 | GO:0005515 | peptalk:claude-opus-5-5: PMID:28650476 published 2017-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020008424 | GO:0005384 | rawsci:claude-opus-5-5: PMID:28913895 published 2018-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020008424 | GO:0005384 | rawsci:gpt-6.2-sol: PMID:28913895 published 2018-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020008424 | GO:0005384 | rawsci:gemini-4-neon: PMID:28913895 published 2018-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020008424 | GO:0005384 | peptalk:claude-opus-5-5: PMID:28913895 published 2018-01-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020008493 | GO:0003954 | GAF date 20040210 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020008493 | GO:0003954 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T37020008493 | GO:0003954 | known on 1 PTHR11058:SF9 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T37020008493 | GO:0003954 | rawsci:claude-opus-5-5: PMID:8768377 published 1996-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020008493 | GO:0003954 | rawsci:gpt-6.2-sol: PMID:8768377 published 1996-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020008493 | GO:0003954 | rawsci:gemini-4-neon: PMID:8768377 published 1996-07-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020008493 | GO:0003954 | peptalk:claude-opus-5-5: PMID:8768377 published 1996-07-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020008496 | GO:0003959 | GAF date 20040210 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020008496 | GO:0003959 | rawsci:claude-opus-5-5: PMID:8768377 published 1996-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020008496 | GO:0003959 | rawsci:gpt-6.2-sol: PMID:8768377 published 1996-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020008496 | GO:0003959 | rawsci:gemini-4-neon: PMID:8768377 published 1996-07-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020008496 | GO:0003959 | peptalk:claude-opus-5-5: PMID:8768377 published 1996-07-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020008638 | GO:0046915 | GAF date 20140530 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020008638 | GO:0046915 | rawsci:claude-opus-5-5: PMID:24867923 published 2014-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020008638 | GO:0046915 | rawsci:gpt-6.2-sol: PMID:24867923 published 2014-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020008638 | GO:0046915 | rawsci:gemini-4-neon: PMID:24867923 published 2014-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020008638 | GO:0046915 | peptalk:claude-opus-5-5: PMID:24867923 published 2014-05-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020008850 | GO:0008143 | GAF date 20040209 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020008850 | GO:0008143 | rawsci:claude-opus-5-5: PMID:8341686 published 1993-07-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020008850 | GO:0008143 | rawsci:gpt-6.2-sol: PMID:8341686 published 1993-07-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020008850 | GO:0008143 | rawsci:gemini-4-neon: PMID:8341686 published 1993-07-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020008850 | GO:0008143 | peptalk:claude-opus-5-5: PMID:8341686 published 1993-07-15, before model cutoff 2026-06-01 |
| date_window | WARN | T37020009016 | GO:0052667 | GAF date 20110429 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020009016 | GO:0052667 | rawsci:claude-opus-5-5: PMID:20650897 published 2010-09-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020009016 | GO:0052667 | rawsci:gpt-6.2-sol: PMID:20650897 published 2010-09-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020009016 | GO:0052667 | rawsci:gemini-4-neon: PMID:20650897 published 2010-09-17, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020009016 | GO:0052667 | peptalk:claude-opus-5-5: PMID:20650897 published 2010-09-17, before model cutoff 2026-06-01 |
| header_leakage | WARN | T37020009016 | GO:0052667 | protein name 'Phosphoethanolamine N-methyltransferase 2' shares ['methyltransferase', 'n'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T37020009194 | GO:0032266 | rawsci:claude-opus-5-5: PMID:11001876 published 2000-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020009194 | GO:0032266 | rawsci:gpt-6.2-sol: PMID:11001876 published 2000-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020009194 | GO:0032266 | rawsci:gemini-4-neon: PMID:11001876 published 2000-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020009194 | GO:0032266 | peptalk:claude-opus-5-5: PMID:11001876 published 2000-10-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020009212 | GO:0005515 | GAF date 20160721 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020009212 | GO:0005515 | rawsci:claude-opus-5-5: PMID:26586833 published 2016-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020009212 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:26586833 published 2016-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020009212 | GO:0005515 | rawsci:gemini-4-neon: PMID:26586833 published 2016-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020009212 | GO:0005515 | peptalk:claude-opus-5-5: PMID:26586833 published 2016-01-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020009212 | GO:0043565 | GAF date 20160721 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020009212 | GO:0043565 | rawsci:claude-opus-5-5: PMID:26586833 published 2016-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020009212 | GO:0043565 | rawsci:gpt-6.2-sol: PMID:26586833 published 2016-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020009212 | GO:0043565 | rawsci:gemini-4-neon: PMID:26586833 published 2016-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020009212 | GO:0043565 | peptalk:claude-opus-5-5: PMID:26586833 published 2016-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020009213 | GO:0005515 | rawsci:claude-opus-5-5: PMID:21798944 published 2011-07-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020009213 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:21798944 published 2011-07-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020009213 | GO:0005515 | rawsci:gemini-4-neon: PMID:21798944 published 2011-07-29, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020009213 | GO:0005515 | peptalk:claude-opus-5-5: PMID:21798944 published 2011-07-29, before model cutoff 2026-06-01 |
| date_window | WARN | T37020009213 | GO:0043565 | GAF date 20160721 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020009213 | GO:0043565 | rawsci:claude-opus-5-5: PMID:26586833 published 2016-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020009213 | GO:0043565 | rawsci:gpt-6.2-sol: PMID:26586833 published 2016-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020009213 | GO:0043565 | rawsci:gemini-4-neon: PMID:26586833 published 2016-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020009213 | GO:0043565 | peptalk:claude-opus-5-5: PMID:26586833 published 2016-01-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T37020009492 | GO:0030599 | predicted before cutoff by IBA,IEA |
| reference_recency | WARN | T37020009492 | GO:0030599 | rawsci:claude-opus-5-5: PMID:28381503 published 2017-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020009492 | GO:0030599 | rawsci:gpt-6.2-sol: PMID:28381503 published 2017-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020009492 | GO:0030599 | rawsci:gemini-4-neon: PMID:28381503 published 2017-06-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020009492 | GO:0030599 | peptalk:claude-opus-5-5: PMID:28381503 published 2017-06-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T37020009492 | GO:0030599 | protein name 'Probable pectinesterase/pectinesterase inhibitor 34 [Includes: Pectinesterase inhibitor 34' shares ['pectinesterase'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T37020009731 | GO:0003735 | rawsci:claude-opus-5-5: PMID:28011633 published 2017-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020009731 | GO:0003735 | rawsci:gpt-6.2-sol: PMID:28011633 published 2017-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020009731 | GO:0003735 | rawsci:gemini-4-neon: PMID:28011633 published 2017-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020009731 | GO:0003735 | peptalk:claude-opus-5-5: PMID:28011633 published 2017-02-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020010241 | GO:0003729 | GAF date 20161021 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020010241 | GO:0003729 | rawsci:claude-opus-5-5: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010241 | GO:0003729 | rawsci:gpt-6.2-sol: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010241 | GO:0003729 | rawsci:gemini-4-neon: PMID:27729395 published 2016-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020010241 | GO:0003729 | peptalk:claude-opus-5-5: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020010298 | GO:0019904 | GAF date 20161116 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020010298 | GO:0019904 | rawsci:claude-opus-5-5: PMID:24736607 published 2014-04-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010298 | GO:0019904 | rawsci:gpt-6.2-sol: PMID:24736607 published 2014-04-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010298 | GO:0019904 | rawsci:gemini-4-neon: PMID:24736607 published 2014-04-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020010298 | GO:0019904 | peptalk:claude-opus-5-5: PMID:24736607 published 2014-04-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010379 | GO:0005515 | rawsci:claude-opus-5-5: PMID:25675505 published 2015-03-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010379 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:25675505 published 2015-03-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010379 | GO:0005515 | rawsci:gemini-4-neon: PMID:25675505 published 2015-03-17, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020010379 | GO:0005515 | peptalk:claude-opus-5-5: PMID:25675505 published 2015-03-17, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T37020010379 | GO:0016767 | predicted before cutoff by IEA |
| reference_recency | WARN | T37020010379 | GO:0016767 | rawsci:claude-opus-5-5: PMID:25675505 published 2015-03-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010379 | GO:0016767 | rawsci:gpt-6.2-sol: PMID:25675505 published 2015-03-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010379 | GO:0016767 | rawsci:gemini-4-neon: PMID:25675505 published 2015-03-17, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020010379 | GO:0016767 | peptalk:claude-opus-5-5: PMID:25675505 published 2015-03-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010416 | GO:0080054 | rawsci:claude-opus-5-5: PMID:28743909 published 2017-07-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010416 | GO:0080054 | rawsci:gpt-6.2-sol: PMID:28743909 published 2017-07-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010416 | GO:0080054 | rawsci:gemini-4-neon: PMID:28743909 published 2017-07-25, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020010416 | GO:0080054 | peptalk:claude-opus-5-5: PMID:28743909 published 2017-07-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010431 | GO:0080054 | rawsci:claude-opus-5-5: PMID:28743909 published 2017-07-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010431 | GO:0080054 | rawsci:gpt-6.2-sol: PMID:28743909 published 2017-07-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010431 | GO:0080054 | rawsci:gemini-4-neon: PMID:28743909 published 2017-07-25, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020010431 | GO:0080054 | peptalk:claude-opus-5-5: PMID:28743909 published 2017-07-25, before model cutoff 2026-06-01 |
| date_window | WARN | T37020010451 | GO:0015108 | GAF date 20170206 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020010451 | GO:0015108 | rawsci:claude-opus-5-5: PMID:28111585 published 2017-01-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010451 | GO:0015108 | rawsci:gpt-6.2-sol: PMID:28111585 published 2017-01-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010451 | GO:0015108 | rawsci:gemini-4-neon: PMID:28111585 published 2017-01-05, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020010451 | GO:0015108 | peptalk:claude-opus-5-5: PMID:28111585 published 2017-01-05, before model cutoff 2026-06-01 |
| date_window | WARN | T37020010453 | GO:0090448 | GAF date 20120907 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020010453 | GO:0090448 | rawsci:claude-opus-5-5: PMID:22864417 published 2012-08-23, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010453 | GO:0090448 | rawsci:gpt-6.2-sol: PMID:22864417 published 2012-08-23, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010453 | GO:0090448 | rawsci:gemini-4-neon: PMID:22864417 published 2012-08-23, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020010453 | GO:0090448 | peptalk:claude-opus-5-5: PMID:22864417 published 2012-08-23, before model cutoff 2026-06-01 |
| novelty | FAIL | T37020010509 | GO:0004842 | already known at baseline from 1 row(s) |
| date_window | WARN | T37020010509 | GO:0004842 | GAF date 20170123 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020010509 | GO:0004842 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T37020010509 | GO:0004842 | known on 2 PTHR23315:SF265 homolog(s) (16 in the family) at baseline, all species checked |
| near_duplicate | WARN | T37020010509 | GO:0004842 | closest baseline term GO:0004842 ubiquitin-protein transferase activity (Lin 1.00) |
| reference_recency | WARN | T37020010509 | GO:0004842 | rawsci:claude-opus-5-5: PMID:28077082 published 2017-01-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010509 | GO:0004842 | rawsci:gpt-6.2-sol: PMID:28077082 published 2017-01-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010509 | GO:0004842 | rawsci:gemini-4-neon: PMID:28077082 published 2017-01-11, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020010509 | GO:0004842 | peptalk:claude-opus-5-5: PMID:28077082 published 2017-01-11, before model cutoff 2026-06-01 |
| novelty | FAIL | T37020010510 | GO:0004842 | already known at baseline from 1 row(s) |
| date_window | WARN | T37020010510 | GO:0004842 | GAF date 20170123 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020010510 | GO:0004842 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T37020010510 | GO:0004842 | known on 2 PTHR23315:SF265 homolog(s) (16 in the family) at baseline, all species checked |
| near_duplicate | WARN | T37020010510 | GO:0004842 | closest baseline term GO:0004842 ubiquitin-protein transferase activity (Lin 1.00) |
| reference_recency | WARN | T37020010510 | GO:0004842 | rawsci:claude-opus-5-5: PMID:28077082 published 2017-01-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010510 | GO:0004842 | rawsci:gpt-6.2-sol: PMID:28077082 published 2017-01-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010510 | GO:0004842 | rawsci:gemini-4-neon: PMID:28077082 published 2017-01-11, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020010510 | GO:0004842 | peptalk:claude-opus-5-5: PMID:28077082 published 2017-01-11, before model cutoff 2026-06-01 |
| novelty | FAIL | T37020010511 | GO:0004842 | already known at baseline from 1 row(s) |
| date_window | WARN | T37020010511 | GO:0004842 | GAF date 20170123 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020010511 | GO:0004842 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T37020010511 | GO:0004842 | known on 2 PTHR23315:SF265 homolog(s) (16 in the family) at baseline, all species checked |
| near_duplicate | WARN | T37020010511 | GO:0004842 | closest baseline term GO:0004842 ubiquitin-protein transferase activity (Lin 1.00) |
| reference_recency | WARN | T37020010511 | GO:0004842 | rawsci:claude-opus-5-5: PMID:28077082 published 2017-01-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010511 | GO:0004842 | rawsci:gpt-6.2-sol: PMID:28077082 published 2017-01-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010511 | GO:0004842 | rawsci:gemini-4-neon: PMID:28077082 published 2017-01-11, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020010511 | GO:0004842 | peptalk:claude-opus-5-5: PMID:28077082 published 2017-01-11, before model cutoff 2026-06-01 |
| date_window | WARN | T37020010586 | GO:0004642 | GAF date 20080818 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020010586 | GO:0004642 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T37020010586 | GO:0004642 | known on 3 PTHR10099:SF1 homolog(s) (3 in the family) at baseline, all species checked |
| reference_recency | WARN | T37020010586 | GO:0004642 | rawsci:claude-opus-5-5: PMID:18441219 published 2008-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010586 | GO:0004642 | rawsci:gpt-6.2-sol: PMID:18441219 published 2008-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010586 | GO:0004642 | rawsci:gemini-4-neon: PMID:18441219 published 2008-06-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020010586 | GO:0004642 | peptalk:claude-opus-5-5: PMID:18441219 published 2008-06-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T37020010586 | GO:0004642 | protein name 'Probable phosphoribosylformylglycinamidine synthase, chloroplastic/mitochondrial' shares ['phosphoribosylformylglycinamidine', 'synthase'] with the target label (FULL-header conditions) |
| date_window | WARN | T37020010586 | GO:0005524 | GAF date 20080930 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020010586 | GO:0005524 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T37020010586 | GO:0005524 | known on 1 PTHR10099:SF1 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T37020010586 | GO:0005524 | rawsci:claude-opus-5-5: PMID:17137349 published 2006-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010586 | GO:0005524 | rawsci:gpt-6.2-sol: PMID:17137349 published 2006-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010586 | GO:0005524 | rawsci:gemini-4-neon: PMID:17137349 published 2006-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020010586 | GO:0005524 | peptalk:claude-opus-5-5: PMID:17137349 published 2006-12-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020010882 | GO:0019904 | GAF date 20161116 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020010882 | GO:0019904 | rawsci:claude-opus-5-5: PMID:24736607 published 2014-04-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010882 | GO:0019904 | rawsci:gpt-6.2-sol: PMID:24736607 published 2014-04-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020010882 | GO:0019904 | rawsci:gemini-4-neon: PMID:24736607 published 2014-04-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020010882 | GO:0019904 | peptalk:claude-opus-5-5: PMID:24736607 published 2014-04-15, before model cutoff 2026-06-01 |
| date_window | WARN | T37020011171 | GO:0003729 | GAF date 20161021 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020011171 | GO:0003729 | rawsci:claude-opus-5-5: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020011171 | GO:0003729 | rawsci:gpt-6.2-sol: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020011171 | GO:0003729 | rawsci:gemini-4-neon: PMID:27729395 published 2016-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020011171 | GO:0003729 | peptalk:claude-opus-5-5: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020011349 | GO:0003729 | GAF date 20161021 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020011349 | GO:0003729 | rawsci:claude-opus-5-5: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020011349 | GO:0003729 | rawsci:gpt-6.2-sol: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020011349 | GO:0003729 | rawsci:gemini-4-neon: PMID:27729395 published 2016-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020011349 | GO:0003729 | peptalk:claude-opus-5-5: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020011367 | GO:0004521 | GAF date 20080815 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020011367 | GO:0004521 | rawsci:claude-opus-5-5: PMID:18515828 published 2008-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020011367 | GO:0004521 | rawsci:gpt-6.2-sol: PMID:18515828 published 2008-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020011367 | GO:0004521 | rawsci:gemini-4-neon: PMID:18515828 published 2008-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020011367 | GO:0004521 | peptalk:claude-opus-5-5: PMID:18515828 published 2008-01-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020011435 | GO:0003899 | GAF date 20040210 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020011435 | GO:0003899 | predicted before cutoff by IEA |
| reference_recency | WARN | T37020011435 | GO:0003899 | rawsci:claude-opus-5-5: PMID:9161043 published 1997-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020011435 | GO:0003899 | rawsci:gpt-6.2-sol: PMID:9161043 published 1997-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020011435 | GO:0003899 | rawsci:gemini-4-neon: PMID:9161043 published 1997-04-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020011435 | GO:0003899 | peptalk:claude-opus-5-5: PMID:9161043 published 1997-04-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T37020011435 | GO:0003899 | protein name 'DNA-directed RNA polymerase subunit beta' shares ['directed', 'dna', 'polymerase', 'rna'] with the target label (FULL-header conditions) |
| date_window | WARN | T37020011435 | GO:0005515 | GAF date 20091029 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020011435 | GO:0005515 | rawsci:claude-opus-5-5: PMID:19452453 published 2009-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020011435 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:19452453 published 2009-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020011435 | GO:0005515 | rawsci:gemini-4-neon: PMID:19452453 published 2009-06-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020011435 | GO:0005515 | peptalk:claude-opus-5-5: PMID:19452453 published 2009-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020011727 | GO:0005515 | rawsci:claude-opus-5-5: PMID:28039858 published 2017-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020011727 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:28039858 published 2017-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020011727 | GO:0005515 | rawsci:gemini-4-neon: PMID:28039858 published 2017-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020011727 | GO:0005515 | peptalk:claude-opus-5-5: PMID:28039858 published 2017-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020011727 | GO:0061630 | rawsci:claude-opus-5-5: PMID:28039858 published 2017-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020011727 | GO:0061630 | rawsci:gpt-6.2-sol: PMID:28039858 published 2017-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020011727 | GO:0061630 | rawsci:gemini-4-neon: PMID:28039858 published 2017-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020011727 | GO:0061630 | peptalk:claude-opus-5-5: PMID:28039858 published 2017-05-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T37020011939 | GO:0008865 | predicted before cutoff by IEA |
| reference_recency | WARN | T37020011939 | GO:0008865 | rawsci:claude-opus-5-5: PMID:28441933 published 2017-04-26, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020011939 | GO:0008865 | rawsci:gpt-6.2-sol: PMID:28441933 published 2017-04-26, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020011939 | GO:0008865 | rawsci:gemini-4-neon: PMID:28441933 published 2017-04-26, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020011939 | GO:0008865 | peptalk:claude-opus-5-5: PMID:28441933 published 2017-04-26, before model cutoff 2026-06-01 |
| header_leakage | WARN | T37020011939 | GO:0008865 | protein name 'Probable fructokinase-3' shares ['fructokinase'] with the target label (FULL-header conditions) |
| prior_prediction | WARN | T37020011940 | GO:0008865 | predicted before cutoff by IEA |
| reference_recency | WARN | T37020011940 | GO:0008865 | rawsci:claude-opus-5-5: PMID:28441933 published 2017-04-26, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020011940 | GO:0008865 | rawsci:gpt-6.2-sol: PMID:28441933 published 2017-04-26, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020011940 | GO:0008865 | rawsci:gemini-4-neon: PMID:28441933 published 2017-04-26, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020011940 | GO:0008865 | peptalk:claude-opus-5-5: PMID:28441933 published 2017-04-26, before model cutoff 2026-06-01 |
| header_leakage | WARN | T37020011940 | GO:0008865 | protein name 'Probable fructokinase-4' shares ['fructokinase'] with the target label (FULL-header conditions) |
| prior_prediction | WARN | T37020011941 | GO:0008865 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T37020011941 | GO:0008865 | known on 1 PTHR43085:SF6 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T37020011941 | GO:0008865 | rawsci:claude-opus-5-5: PMID:28441933 published 2017-04-26, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020011941 | GO:0008865 | rawsci:gpt-6.2-sol: PMID:28441933 published 2017-04-26, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020011941 | GO:0008865 | rawsci:gemini-4-neon: PMID:28441933 published 2017-04-26, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020011941 | GO:0008865 | peptalk:claude-opus-5-5: PMID:28441933 published 2017-04-26, before model cutoff 2026-06-01 |
| header_leakage | WARN | T37020011941 | GO:0008865 | protein name 'Probable fructokinase-5' shares ['fructokinase'] with the target label (FULL-header conditions) |
| date_window | WARN | T37020012256 | GO:0052689 | GAF date 20140718 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T37020012256 | GO:0052689 | known on 2 PTHR10655:SF17 homolog(s) (5 in the family) at baseline, all species checked |
| reference_recency | WARN | T37020012256 | GO:0052689 | rawsci:claude-opus-5-5: PMID:17293566 published 2007-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020012256 | GO:0052689 | rawsci:gpt-6.2-sol: PMID:17293566 published 2007-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020012256 | GO:0052689 | rawsci:gemini-4-neon: PMID:17293566 published 2007-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020012256 | GO:0052689 | peptalk:claude-opus-5-5: PMID:17293566 published 2007-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020012331 | GO:0005515 | rawsci:claude-opus-5-5: PMID:24335506 published 2014-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020012331 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:24335506 published 2014-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020012331 | GO:0005515 | rawsci:gemini-4-neon: PMID:24335506 published 2014-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020012331 | GO:0005515 | peptalk:claude-opus-5-5: PMID:24335506 published 2014-02-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T37020012331 | GO:0005515 | protein name 'Squamosa promoter-binding-like protein 7' shares ['binding'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T37020012331 | GO:0042803 | rawsci:claude-opus-5-5: PMID:24335506 published 2014-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020012331 | GO:0042803 | rawsci:gpt-6.2-sol: PMID:24335506 published 2014-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020012331 | GO:0042803 | rawsci:gemini-4-neon: PMID:24335506 published 2014-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020012331 | GO:0042803 | peptalk:claude-opus-5-5: PMID:24335506 published 2014-02-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020012426 | GO:0003677 | GAF date 20100328 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020012426 | GO:0003677 | predicted before cutoff by IEA |
| reference_recency | WARN | T37020012426 | GO:0003677 | rawsci:claude-opus-5-5: PMID:20154152 published 2010-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020012426 | GO:0003677 | rawsci:gpt-6.2-sol: PMID:20154152 published 2010-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020012426 | GO:0003677 | rawsci:gemini-4-neon: PMID:20154152 published 2010-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020012426 | GO:0003677 | peptalk:claude-opus-5-5: PMID:20154152 published 2010-02-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020012426 | GO:0046982 | GAF date 20080822 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020012426 | GO:0046982 | rawsci:claude-opus-5-5: PMID:16740146 published 2006-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020012426 | GO:0046982 | rawsci:gpt-6.2-sol: PMID:16740146 published 2006-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020012426 | GO:0046982 | rawsci:gemini-4-neon: PMID:16740146 published 2006-07-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020012426 | GO:0046982 | peptalk:claude-opus-5-5: PMID:16740146 published 2006-07-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020012431 | GO:0003729 | GAF date 20161021 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020012431 | GO:0003729 | rawsci:claude-opus-5-5: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020012431 | GO:0003729 | rawsci:gpt-6.2-sol: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020012431 | GO:0003729 | rawsci:gemini-4-neon: PMID:27729395 published 2016-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020012431 | GO:0003729 | peptalk:claude-opus-5-5: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020012431 | GO:0005515 | rawsci:claude-opus-5-5: PMID:24146632 published 2013-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020012431 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:24146632 published 2013-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020012431 | GO:0005515 | rawsci:gemini-4-neon: PMID:24146632 published 2013-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020012431 | GO:0005515 | peptalk:claude-opus-5-5: PMID:24146632 published 2013-01-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020012803 | GO:1990538 | GAF date 20160315 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020012803 | GO:1990538 | rawsci:claude-opus-5-5: PMID:26795157 published 2016-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020012803 | GO:1990538 | rawsci:gpt-6.2-sol: PMID:26795157 published 2016-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020012803 | GO:1990538 | rawsci:gemini-4-neon: PMID:26795157 published 2016-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020012803 | GO:1990538 | peptalk:claude-opus-5-5: PMID:26795157 published 2016-02-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020012872 | GO:0043565 | GAF date 20160922 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020012872 | GO:0043565 | rawsci:claude-opus-5-5: PMID:25352272 published 2014-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020012872 | GO:0043565 | rawsci:gpt-6.2-sol: PMID:25352272 published 2014-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020012872 | GO:0043565 | rawsci:gemini-4-neon: PMID:25352272 published 2014-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020012872 | GO:0043565 | peptalk:claude-opus-5-5: PMID:25352272 published 2014-12-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020013000 | GO:0015462 | GAF date 20030903 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T37020013000 | GO:0015462 | known on 1 PTHR10721:SF1 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T37020013000 | GO:0015462 | rawsci:claude-opus-5-5: PMID:12692332 published 2003-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020013000 | GO:0015462 | rawsci:gpt-6.2-sol: PMID:12692332 published 2003-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020013000 | GO:0015462 | rawsci:gemini-4-neon: PMID:12692332 published 2003-04-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020013000 | GO:0015462 | peptalk:claude-opus-5-5: PMID:12692332 published 2003-04-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T37020013090 | GO:0005515 | predicted before cutoff by IEA |
| reference_recency | WARN | T37020013090 | GO:0005515 | rawsci:claude-opus-5-5: PMID:27662897 published 2016-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020013090 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:27662897 published 2016-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020013090 | GO:0005515 | rawsci:gemini-4-neon: PMID:27662897 published 2016-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020013090 | GO:0005515 | peptalk:claude-opus-5-5: PMID:27662897 published 2016-10-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020013090 | GO:0008565 | GAF date 20090304 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020013090 | GO:0008565 | rawsci:claude-opus-5-5: PMID:14756317 published 2003-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020013090 | GO:0008565 | rawsci:gpt-6.2-sol: PMID:14756317 published 2003-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020013090 | GO:0008565 | rawsci:gemini-4-neon: PMID:14756317 published 2003-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020013090 | GO:0008565 | peptalk:claude-opus-5-5: PMID:14756317 published 2003-09-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T37020013153 | GO:0010333 | already known at baseline from 1 row(s) |
| date_window | WARN | T37020013153 | GO:0010333 | GAF date 20170109 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020013153 | GO:0010333 | predicted before cutoff by IEA |
| near_duplicate | WARN | T37020013153 | GO:0010333 | closest baseline term GO:0010333 terpene synthase activity (Lin 1.00) |
| reference_recency | WARN | T37020013153 | GO:0010333 | rawsci:claude-opus-5-5: PMID:27933080 published 2016-11-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020013153 | GO:0010333 | rawsci:gpt-6.2-sol: PMID:27933080 published 2016-11-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020013153 | GO:0010333 | rawsci:gemini-4-neon: PMID:27933080 published 2016-11-25, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020013153 | GO:0010333 | peptalk:claude-opus-5-5: PMID:27933080 published 2016-11-25, before model cutoff 2026-06-01 |
| novelty | FAIL | T37020013173 | GO:0010333 | already known at baseline from 1 row(s) |
| date_window | WARN | T37020013173 | GO:0010333 | GAF date 20170109 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020013173 | GO:0010333 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T37020013173 | GO:0010333 | known on 7 PTHR31225:SF93 homolog(s) (45 in the family) at baseline, all species checked |
| near_duplicate | WARN | T37020013173 | GO:0010333 | closest baseline term GO:0010333 terpene synthase activity (Lin 1.00) |
| reference_recency | WARN | T37020013173 | GO:0010333 | rawsci:claude-opus-5-5: PMID:27933080 published 2016-11-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020013173 | GO:0010333 | rawsci:gpt-6.2-sol: PMID:27933080 published 2016-11-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020013173 | GO:0010333 | rawsci:gemini-4-neon: PMID:27933080 published 2016-11-25, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020013173 | GO:0010333 | peptalk:claude-opus-5-5: PMID:27933080 published 2016-11-25, before model cutoff 2026-06-01 |
| date_window | WARN | T37020013182 | GO:0008476 | GAF date 20090917 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T37020013182 | GO:0008476 | predicted before cutoff by IEA |
| reference_recency | WARN | T37020013182 | GO:0008476 | rawsci:claude-opus-5-5: PMID:19666544 published 2009-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020013182 | GO:0008476 | rawsci:gpt-6.2-sol: PMID:19666544 published 2009-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020013182 | GO:0008476 | rawsci:gemini-4-neon: PMID:19666544 published 2009-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020013182 | GO:0008476 | peptalk:claude-opus-5-5: PMID:19666544 published 2009-09-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T37020013182 | GO:0008476 | protein name 'Protein-tyrosine sulfotransferase' shares ['sulfotransferase', 'tyrosine'] with the target label (FULL-header conditions) |
| date_window | WARN | T37020013875 | GO:0003729 | GAF date 20161021 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020013875 | GO:0003729 | rawsci:claude-opus-5-5: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020013875 | GO:0003729 | rawsci:gpt-6.2-sol: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020013875 | GO:0003729 | rawsci:gemini-4-neon: PMID:27729395 published 2016-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020013875 | GO:0003729 | peptalk:claude-opus-5-5: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020013875 | GO:0051015 | GAF date 20101217 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020013875 | GO:0051015 | rawsci:claude-opus-5-5: PMID:20817848 published 2010-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020013875 | GO:0051015 | rawsci:gpt-6.2-sol: PMID:20817848 published 2010-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020013875 | GO:0051015 | rawsci:gemini-4-neon: PMID:20817848 published 2010-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020013875 | GO:0051015 | peptalk:claude-opus-5-5: PMID:20817848 published 2010-09-01, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T37020013905 | GO:0005515 | known on 1 PTHR11017:SF456 homolog(s) (8 in the family) at baseline, all species checked |
| reference_recency | WARN | T37020013905 | GO:0005515 | rawsci:claude-opus-5-5: PMID:24744375 published 2014-04-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020013905 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:24744375 published 2014-04-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020013905 | GO:0005515 | rawsci:gemini-4-neon: PMID:24744375 published 2014-04-18, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020013905 | GO:0005515 | peptalk:claude-opus-5-5: PMID:24744375 published 2014-04-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020013905 | GO:0042802 | rawsci:claude-opus-5-5: PMID:24744375 published 2014-04-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020013905 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:24744375 published 2014-04-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020013905 | GO:0042802 | rawsci:gemini-4-neon: PMID:24744375 published 2014-04-18, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020013905 | GO:0042802 | peptalk:claude-opus-5-5: PMID:24744375 published 2014-04-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020014494 | GO:0005515 | rawsci:claude-opus-5-5: PMID:28724620 published 2018-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020014494 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:28724620 published 2018-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020014494 | GO:0005515 | rawsci:gemini-4-neon: PMID:28724620 published 2018-03-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020014494 | GO:0005515 | peptalk:claude-opus-5-5: PMID:28724620 published 2018-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020014494 | GO:0015035 | rawsci:claude-opus-5-5: PMID:28724620 published 2018-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020014494 | GO:0015035 | rawsci:gpt-6.2-sol: PMID:28724620 published 2018-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020014494 | GO:0015035 | rawsci:gemini-4-neon: PMID:28724620 published 2018-03-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020014494 | GO:0015035 | peptalk:claude-opus-5-5: PMID:28724620 published 2018-03-01, before model cutoff 2026-06-01 |
| date_window | WARN | T37020014620 | GO:0051082 | GAF date 20061004 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020014620 | GO:0051082 | rawsci:claude-opus-5-5: PMID:14645254 published 2004-03-12, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020014620 | GO:0051082 | rawsci:gpt-6.2-sol: PMID:14645254 published 2004-03-12, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020014620 | GO:0051082 | rawsci:gemini-4-neon: PMID:14645254 published 2004-03-12, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020014620 | GO:0051082 | peptalk:claude-opus-5-5: PMID:14645254 published 2004-03-12, before model cutoff 2026-06-01 |
| date_window | WARN | T37020014661 | GO:0003729 | GAF date 20161021 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T37020014661 | GO:0003729 | rawsci:claude-opus-5-5: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020014661 | GO:0003729 | rawsci:gpt-6.2-sol: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T37020014661 | GO:0003729 | rawsci:gemini-4-neon: PMID:27729395 published 2016-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T37020014661 | GO:0003729 | peptalk:claude-opus-5-5: PMID:27729395 published 2016-10-01, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T446890000954 | GO:0005515 | known on 2 PTHR12702:SF0 homolog(s) (5 in the family) at baseline, all species checked |
| reference_recency | WARN | T446890000954 | GO:0005515 | rawsci:claude-opus-5-5: PMID:22323285 published 2012-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890000954 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:22323285 published 2012-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890000954 | GO:0005515 | rawsci:gemini-4-neon: PMID:22323285 published 2012-04-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T446890000954 | GO:0005515 | peptalk:claude-opus-5-5: PMID:22323285 published 2012-04-01, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T446890000954 | GO:0017137 | known on 2 PTHR12702:SF0 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T446890000954 | GO:0017137 | rawsci:claude-opus-5-5: PMID:22323285 published 2012-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890000954 | GO:0017137 | rawsci:gpt-6.2-sol: PMID:22323285 published 2012-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890000954 | GO:0017137 | rawsci:gemini-4-neon: PMID:22323285 published 2012-04-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T446890000954 | GO:0017137 | peptalk:claude-opus-5-5: PMID:22323285 published 2012-04-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T446890001556 | GO:0008017 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T446890001556 | GO:0008017 | known on 1 PTHR47972:SF45 homolog(s) (8 in the family) at baseline, all species checked |
| reference_recency | WARN | T446890001556 | GO:0008017 | rawsci:claude-opus-5-5: PMID:10854856 published 2000-06-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890001556 | GO:0008017 | rawsci:gpt-6.2-sol: PMID:10854856 published 2000-06-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890001556 | GO:0008017 | rawsci:gemini-4-neon: PMID:10854856 published 2000-06-09, before model cutoff 2026-03-01 |
| reference_recency | WARN | T446890001556 | GO:0008017 | peptalk:claude-opus-5-5: PMID:10854856 published 2000-06-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890001556 | GO:0008574 | rawsci:claude-opus-5-5: PMID:9693369 published 1998-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890001556 | GO:0008574 | rawsci:gpt-6.2-sol: PMID:9693369 published 1998-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890001556 | GO:0008574 | rawsci:gemini-4-neon: PMID:9693369 published 1998-08-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T446890001556 | GO:0008574 | peptalk:claude-opus-5-5: PMID:9693369 published 1998-08-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T446890001556 | GO:0016887 | predicted before cutoff by IBA |
| homolog_leakage | WARN | T446890001556 | GO:0016887 | known on 6 PTHR47972:SF45 homolog(s) (12 in the family) at baseline, all species checked |
| reference_recency | WARN | T446890001556 | GO:0016887 | rawsci:claude-opus-5-5: PMID:10854856 published 2000-06-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890001556 | GO:0016887 | rawsci:gpt-6.2-sol: PMID:10854856 published 2000-06-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890001556 | GO:0016887 | rawsci:gemini-4-neon: PMID:10854856 published 2000-06-09, before model cutoff 2026-03-01 |
| reference_recency | WARN | T446890001556 | GO:0016887 | peptalk:claude-opus-5-5: PMID:10854856 published 2000-06-09, before model cutoff 2026-06-01 |
| novelty | FAIL | T446890001819 | GO:0032403 | already known at baseline from 1 row(s) |
| date_window | WARN | T446890001819 | GO:0032403 | GAF date 20170209 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| near_duplicate | WARN | T446890001819 | GO:0032403 | closest baseline term GO:0032403 protein complex binding (Lin 1.00) |
| reference_recency | WARN | T446890001819 | GO:0032403 | rawsci:claude-opus-5-5: PMID:27791032 published 2016-10-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890001819 | GO:0032403 | rawsci:gpt-6.2-sol: PMID:27791032 published 2016-10-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890001819 | GO:0032403 | rawsci:gemini-4-neon: PMID:27791032 published 2016-10-25, before model cutoff 2026-03-01 |
| reference_recency | WARN | T446890001819 | GO:0032403 | peptalk:claude-opus-5-5: PMID:27791032 published 2016-10-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890002155 | GO:0008526 | rawsci:claude-opus-5-5: PMID:10769190 published 2000-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890002155 | GO:0008526 | rawsci:gpt-6.2-sol: PMID:10769190 published 2000-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890002155 | GO:0008526 | rawsci:gemini-4-neon: PMID:10769190 published 2000-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T446890002155 | GO:0008526 | peptalk:claude-opus-5-5: PMID:10769190 published 2000-05-01, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T446890002156 | GO:0008526 | known on 1 PTHR10658:SF81 homolog(s) (8 in the family) at baseline, all species checked |
| reference_recency | WARN | T446890002156 | GO:0008526 | rawsci:claude-opus-5-5: PMID:10769190 published 2000-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890002156 | GO:0008526 | rawsci:gpt-6.2-sol: PMID:10769190 published 2000-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890002156 | GO:0008526 | rawsci:gemini-4-neon: PMID:10769190 published 2000-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T446890002156 | GO:0008526 | peptalk:claude-opus-5-5: PMID:10769190 published 2000-05-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T446890002509 | GO:0004748 | predicted before cutoff by IEA,ISS |
| homolog_leakage | WARN | T446890002509 | GO:0004748 | known on 5 PTHR23409:SF18 homolog(s) (9 in the family) at baseline, all species checked |
| reference_recency | WARN | T446890002509 | GO:0004748 | rawsci:claude-opus-5-5: PMID:23372162 published 2013-03-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890002509 | GO:0004748 | rawsci:gpt-6.2-sol: PMID:23372162 published 2013-03-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890002509 | GO:0004748 | rawsci:gemini-4-neon: PMID:23372162 published 2013-03-22, before model cutoff 2026-03-01 |
| reference_recency | WARN | T446890002509 | GO:0004748 | peptalk:claude-opus-5-5: PMID:23372162 published 2013-03-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890002650 | GO:0008526 | rawsci:claude-opus-5-5: PMID:10769190 published 2000-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890002650 | GO:0008526 | rawsci:gpt-6.2-sol: PMID:10769190 published 2000-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890002650 | GO:0008526 | rawsci:gemini-4-neon: PMID:10769190 published 2000-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T446890002650 | GO:0008526 | peptalk:claude-opus-5-5: PMID:10769190 published 2000-05-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T446890003376 | GO:0005096 | already known at baseline from 1 row(s) |
| date_window | WARN | T446890003376 | GO:0005096 | GAF date 20170201 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T446890003376 | GO:0005096 | predicted before cutoff by IEA |
| near_duplicate | WARN | T446890003376 | GO:0005096 | closest baseline term GO:0005096 GTPase activator activity (Lin 1.00) |
| reference_recency | WARN | T446890003376 | GO:0005096 | rawsci:claude-opus-5-5: PMID:19284976 published 2009-04-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890003376 | GO:0005096 | rawsci:gpt-6.2-sol: PMID:19284976 published 2009-04-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890003376 | GO:0005096 | rawsci:gemini-4-neon: PMID:19284976 published 2009-04-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T446890003376 | GO:0005096 | peptalk:claude-opus-5-5: PMID:19284976 published 2009-04-15, before model cutoff 2026-06-01 |
| novelty | FAIL | T446890003376 | GO:0005547 | already known at baseline from 1 row(s) |
| date_window | WARN | T446890003376 | GO:0005547 | GAF date 20170202 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| near_duplicate | WARN | T446890003376 | GO:0005547 | closest baseline term GO:0005547 phosphatidylinositol-3,4,5-trisphosphate binding (Lin 1.00) |
| reference_recency | WARN | T446890003376 | GO:0005547 | rawsci:claude-opus-5-5: PMID:20547830 published 2010-06-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890003376 | GO:0005547 | rawsci:gpt-6.2-sol: PMID:20547830 published 2010-06-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890003376 | GO:0005547 | rawsci:gemini-4-neon: PMID:20547830 published 2010-06-29, before model cutoff 2026-03-01 |
| reference_recency | WARN | T446890003376 | GO:0005547 | peptalk:claude-opus-5-5: PMID:20547830 published 2010-06-29, before model cutoff 2026-06-01 |
| novelty | FAIL | T446890003557 | GO:0005547 | already known at baseline from 1 row(s) |
| date_window | WARN | T446890003557 | GO:0005547 | GAF date 20170202 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| near_duplicate | WARN | T446890003557 | GO:0005547 | closest baseline term GO:0005547 phosphatidylinositol-3,4,5-trisphosphate binding (Lin 1.00) |
| reference_recency | WARN | T446890003557 | GO:0005547 | rawsci:claude-opus-5-5: PMID:20547830 published 2010-06-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890003557 | GO:0005547 | rawsci:gpt-6.2-sol: PMID:20547830 published 2010-06-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T446890003557 | GO:0005547 | rawsci:gemini-4-neon: PMID:20547830 published 2010-06-29, before model cutoff 2026-03-01 |
| reference_recency | WARN | T446890003557 | GO:0005547 | peptalk:claude-opus-5-5: PMID:20547830 published 2010-06-29, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T5592920001529 | GO:0046316 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T5592920001529 | GO:0046316 | known on 2 PTHR43442:SF3 homolog(s) (3 in the family) at baseline, all species checked |
| reference_recency | WARN | T5592920001529 | GO:0046316 | rawsci:claude-opus-5-5: PMID:26279678 published 2015-08-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T5592920001529 | GO:0046316 | rawsci:gpt-6.2-sol: PMID:26279678 published 2015-08-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T5592920001529 | GO:0046316 | rawsci:gemini-4-neon: PMID:26279678 published 2015-08-16, before model cutoff 2026-03-01 |
| reference_recency | WARN | T5592920001529 | GO:0046316 | peptalk:claude-opus-5-5: PMID:26279678 published 2015-08-16, before model cutoff 2026-06-01 |
| header_leakage | WARN | T5592920001529 | GO:0046316 | protein name 'Probable gluconokinase' shares ['gluconokinase'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T5592920002757 | GO:0005546 | rawsci:claude-opus-5-5: PMID:22562153 published 2012-06-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T5592920002757 | GO:0005546 | rawsci:gpt-6.2-sol: PMID:22562153 published 2012-06-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T5592920002757 | GO:0005546 | rawsci:gemini-4-neon: PMID:22562153 published 2012-06-29, before model cutoff 2026-03-01 |
| reference_recency | WARN | T5592920002757 | GO:0005546 | peptalk:claude-opus-5-5: PMID:22562153 published 2012-06-29, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T5592920004487 | GO:0004674 | predicted before cutoff by IBA,IEA |
| reference_recency | WARN | T5592920004487 | GO:0004674 | rawsci:claude-opus-5-5: PMID:25593311 published 2015-03-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T5592920004487 | GO:0004674 | rawsci:gpt-6.2-sol: PMID:25593311 published 2015-03-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T5592920004487 | GO:0004674 | rawsci:gemini-4-neon: PMID:25593311 published 2015-03-06, before model cutoff 2026-03-01 |
| reference_recency | WARN | T5592920004487 | GO:0004674 | peptalk:claude-opus-5-5: PMID:25593311 published 2015-03-06, before model cutoff 2026-06-01 |
| header_leakage | WARN | T5592920004487 | GO:0004674 | protein name 'Serine/threonine-protein kinase TDA1' shares ['kinase', 'serine', 'threonine'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T5592920005364 | GO:0019150 | rawsci:claude-opus-5-5: PMID:27909055 published 2017-01-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T5592920005364 | GO:0019150 | rawsci:gpt-6.2-sol: PMID:27909055 published 2017-01-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T5592920005364 | GO:0019150 | rawsci:gemini-4-neon: PMID:27909055 published 2017-01-20, before model cutoff 2026-03-01 |
| reference_recency | WARN | T5592920005364 | GO:0019150 | peptalk:claude-opus-5-5: PMID:27909055 published 2017-01-20, before model cutoff 2026-06-01 |
| header_leakage | WARN | T5592920005364 | GO:0019150 | protein name 'D-ribulokinase YDR109C' shares ['d', 'ribulokinase'] with the target label (FULL-header conditions) |
| prior_prediction | WARN | T5592920005636 | GO:0016616 | predicted before cutoff by ISS |
| homolog_leakage | WARN | T5592920005636 | GO:0016616 | known on 2 PTHR10996:SF178 homolog(s) (9 in the family) at baseline, all species checked |
| reference_recency | WARN | T5592920005636 | GO:0016616 | rawsci:claude-opus-5-5: PMID:17173333 published 2007-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T5592920005636 | GO:0016616 | rawsci:gpt-6.2-sol: PMID:17173333 published 2007-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T5592920005636 | GO:0016616 | rawsci:gemini-4-neon: PMID:17173333 published 2007-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T5592920005636 | GO:0016616 | peptalk:claude-opus-5-5: PMID:17173333 published 2007-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T5592920005810 | GO:0015116 | rawsci:claude-opus-5-5: PMID:28165463 published 2017-02-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T5592920005810 | GO:0015116 | rawsci:gpt-6.2-sol: PMID:28165463 published 2017-02-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T5592920005810 | GO:0015116 | rawsci:gemini-4-neon: PMID:28165463 published 2017-02-06, before model cutoff 2026-03-01 |
| reference_recency | WARN | T5592920005810 | GO:0015116 | peptalk:claude-opus-5-5: PMID:28165463 published 2017-02-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T5592920005810 | GO:1901682 | rawsci:claude-opus-5-5: PMID:28165463 published 2017-02-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T5592920005810 | GO:1901682 | rawsci:gpt-6.2-sol: PMID:28165463 published 2017-02-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T5592920005810 | GO:1901682 | rawsci:gemini-4-neon: PMID:28165463 published 2017-02-06, before model cutoff 2026-03-01 |
| reference_recency | WARN | T5592920005810 | GO:1901682 | peptalk:claude-opus-5-5: PMID:28165463 published 2017-02-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270000115 | GO:0003682 | rawsci:claude-opus-5-5: PMID:28522526 published 2017-05-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270000115 | GO:0003682 | rawsci:gpt-6.2-sol: PMID:28522526 published 2017-05-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270000115 | GO:0003682 | rawsci:gemini-4-neon: PMID:28522526 published 2017-05-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270000115 | GO:0003682 | peptalk:claude-opus-5-5: PMID:28522526 published 2017-05-19, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:0036435 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0036435 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0036435 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0036435 | closest baseline term GO:0036435 K48-linked polyubiquitin modification-dependent protein binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:0036435 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0036435 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0036435 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0036435 | closest baseline term GO:0036435 K48-linked polyubiquitin modification-dependent protein binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:0036435 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0036435 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0036435 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0036435 | closest baseline term GO:0036435 K48-linked polyubiquitin modification-dependent protein binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:0036435 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0036435 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0036435 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0036435 | closest baseline term GO:0036435 K48-linked polyubiquitin modification-dependent protein binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:0036435 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0036435 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0036435 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0036435 | closest baseline term GO:0036435 K48-linked polyubiquitin modification-dependent protein binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:0036435 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0036435 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0036435 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0036435 | closest baseline term GO:0036435 K48-linked polyubiquitin modification-dependent protein binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:0036435 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0036435 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0036435 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0036435 | closest baseline term GO:0036435 K48-linked polyubiquitin modification-dependent protein binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:0036435 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0036435 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0036435 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0036435 | closest baseline term GO:0036435 K48-linked polyubiquitin modification-dependent protein binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0036435 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:0061630 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0061630 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0061630 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0061630 | closest baseline term GO:0061630 ubiquitin protein ligase activity (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T72270002492 | GO:0061630 | protein name 'Linear ubiquitin E3 ligase, isoform D' shares ['ligase', 'ubiquitin'] with the target label (FULL-header conditions) |
| novelty | FAIL | T72270002492 | GO:0061630 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0061630 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0061630 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0061630 | closest baseline term GO:0061630 ubiquitin protein ligase activity (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T72270002492 | GO:0061630 | protein name 'Linear ubiquitin E3 ligase, isoform D' shares ['ligase', 'ubiquitin'] with the target label (FULL-header conditions) |
| novelty | FAIL | T72270002492 | GO:0061630 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0061630 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0061630 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0061630 | closest baseline term GO:0061630 ubiquitin protein ligase activity (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T72270002492 | GO:0061630 | protein name 'Linear ubiquitin E3 ligase, isoform D' shares ['ligase', 'ubiquitin'] with the target label (FULL-header conditions) |
| novelty | FAIL | T72270002492 | GO:0061630 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0061630 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0061630 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0061630 | closest baseline term GO:0061630 ubiquitin protein ligase activity (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T72270002492 | GO:0061630 | protein name 'Linear ubiquitin E3 ligase, isoform D' shares ['ligase', 'ubiquitin'] with the target label (FULL-header conditions) |
| novelty | FAIL | T72270002492 | GO:0061630 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0061630 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0061630 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0061630 | closest baseline term GO:0061630 ubiquitin protein ligase activity (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T72270002492 | GO:0061630 | protein name 'Linear ubiquitin E3 ligase, isoform D' shares ['ligase', 'ubiquitin'] with the target label (FULL-header conditions) |
| novelty | FAIL | T72270002492 | GO:0061630 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0061630 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0061630 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0061630 | closest baseline term GO:0061630 ubiquitin protein ligase activity (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T72270002492 | GO:0061630 | protein name 'Linear ubiquitin E3 ligase, isoform D' shares ['ligase', 'ubiquitin'] with the target label (FULL-header conditions) |
| novelty | FAIL | T72270002492 | GO:0061630 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0061630 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0061630 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0061630 | closest baseline term GO:0061630 ubiquitin protein ligase activity (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T72270002492 | GO:0061630 | protein name 'Linear ubiquitin E3 ligase, isoform D' shares ['ligase', 'ubiquitin'] with the target label (FULL-header conditions) |
| novelty | FAIL | T72270002492 | GO:0061630 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0061630 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0061630 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0061630 | closest baseline term GO:0061630 ubiquitin protein ligase activity (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0061630 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T72270002492 | GO:0061630 | protein name 'Linear ubiquitin E3 ligase, isoform D' shares ['ligase', 'ubiquitin'] with the target label (FULL-header conditions) |
| novelty | FAIL | T72270002492 | GO:0070530 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0070530 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0070530 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0070530 | closest baseline term GO:0070530 K63-linked polyubiquitin modification-dependent protein binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:0070530 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0070530 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0070530 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0070530 | closest baseline term GO:0070530 K63-linked polyubiquitin modification-dependent protein binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:0070530 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0070530 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0070530 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0070530 | closest baseline term GO:0070530 K63-linked polyubiquitin modification-dependent protein binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:0070530 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0070530 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0070530 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0070530 | closest baseline term GO:0070530 K63-linked polyubiquitin modification-dependent protein binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:0070530 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0070530 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0070530 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0070530 | closest baseline term GO:0070530 K63-linked polyubiquitin modification-dependent protein binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:0070530 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0070530 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0070530 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0070530 | closest baseline term GO:0070530 K63-linked polyubiquitin modification-dependent protein binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:0070530 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0070530 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0070530 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0070530 | closest baseline term GO:0070530 K63-linked polyubiquitin modification-dependent protein binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:0070530 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:0070530 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:0070530 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:0070530 | closest baseline term GO:0070530 K63-linked polyubiquitin modification-dependent protein binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:0070530 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:1990450 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:1990450 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:1990450 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:1990450 | closest baseline term GO:1990450 linear polyubiquitin binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:1990450 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:1990450 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:1990450 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:1990450 | closest baseline term GO:1990450 linear polyubiquitin binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:1990450 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:1990450 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:1990450 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:1990450 | closest baseline term GO:1990450 linear polyubiquitin binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:1990450 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:1990450 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:1990450 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:1990450 | closest baseline term GO:1990450 linear polyubiquitin binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:1990450 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:1990450 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:1990450 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:1990450 | closest baseline term GO:1990450 linear polyubiquitin binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:1990450 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:1990450 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:1990450 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:1990450 | closest baseline term GO:1990450 linear polyubiquitin binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:1990450 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:1990450 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:1990450 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:1990450 | closest baseline term GO:1990450 linear polyubiquitin binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270002492 | GO:1990450 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270002492 | GO:1990450 | GAF date 20161215 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270002492 | GO:1990450 | known on 1 PTHR16004:SF2 homolog(s) (1 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270002492 | GO:1990450 | closest baseline term GO:1990450 linear polyubiquitin binding (Lin 1.00) |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:gpt-6.2-sol: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | rawsci:gemini-4-neon: PMID:27702987 published 2016-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002492 | GO:1990450 | peptalk:claude-opus-5-5: PMID:27702987 published 2016-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002728 | GO:0043908 | rawsci:claude-opus-5-5: PMID:28362257 published 2017-03-31, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002728 | GO:0043908 | rawsci:gpt-6.2-sol: PMID:28362257 published 2017-03-31, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002728 | GO:0043908 | rawsci:gemini-4-neon: PMID:28362257 published 2017-03-31, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002728 | GO:0043908 | peptalk:claude-opus-5-5: PMID:28362257 published 2017-03-31, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002728 | GO:0106026 | rawsci:claude-opus-5-5: PMID:28362257 published 2017-03-31, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002728 | GO:0106026 | rawsci:gpt-6.2-sol: PMID:28362257 published 2017-03-31, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002728 | GO:0106026 | rawsci:gemini-4-neon: PMID:28362257 published 2017-03-31, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002728 | GO:0106026 | peptalk:claude-opus-5-5: PMID:28362257 published 2017-03-31, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T72270002980 | GO:0003756 | predicted before cutoff by IBA,IEA |
| homolog_leakage | WARN | T72270002980 | GO:0003756 | known on 1 PTHR12613:SF0 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T72270002980 | GO:0003756 | rawsci:claude-opus-5-5: PMID:18809725 published 2008-09-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002980 | GO:0003756 | rawsci:gpt-6.2-sol: PMID:18809725 published 2008-09-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002980 | GO:0003756 | rawsci:gemini-4-neon: PMID:18809725 published 2008-09-22, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002980 | GO:0003756 | peptalk:claude-opus-5-5: PMID:18809725 published 2008-09-22, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T72270002984 | GO:0008239 | known on 1 PTHR11731:SF200 homolog(s) (7 in the family) at baseline, all species checked |
| reference_recency | WARN | T72270002984 | GO:0008239 | rawsci:claude-opus-5-5: PMID:27198182 published 2016-05-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002984 | GO:0008239 | rawsci:gpt-6.2-sol: PMID:27198182 published 2016-05-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002984 | GO:0008239 | rawsci:gemini-4-neon: PMID:27198182 published 2016-05-20, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002984 | GO:0008239 | peptalk:claude-opus-5-5: PMID:27198182 published 2016-05-20, before model cutoff 2026-06-01 |
| header_leakage | WARN | T72270002984 | GO:0008239 | protein name 'Venom dipeptidyl peptidase 4' shares ['dipeptidyl', 'peptidase'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T72270002984 | GO:0015459 | rawsci:claude-opus-5-5: PMID:27198182 published 2016-05-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002984 | GO:0015459 | rawsci:gpt-6.2-sol: PMID:27198182 published 2016-05-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002984 | GO:0015459 | rawsci:gemini-4-neon: PMID:27198182 published 2016-05-20, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002984 | GO:0015459 | peptalk:claude-opus-5-5: PMID:27198182 published 2016-05-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002984 | GO:0044325 | rawsci:claude-opus-5-5: PMID:27198182 published 2016-05-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002984 | GO:0044325 | rawsci:gpt-6.2-sol: PMID:27198182 published 2016-05-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270002984 | GO:0044325 | rawsci:gemini-4-neon: PMID:27198182 published 2016-05-20, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270002984 | GO:0044325 | peptalk:claude-opus-5-5: PMID:27198182 published 2016-05-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270003104 | GO:0008574 | rawsci:claude-opus-5-5: PMID:26659188 published 2015-12-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270003104 | GO:0008574 | rawsci:gpt-6.2-sol: PMID:26659188 published 2015-12-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270003104 | GO:0008574 | rawsci:gemini-4-neon: PMID:26659188 published 2015-12-10, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270003104 | GO:0008574 | peptalk:claude-opus-5-5: PMID:26659188 published 2015-12-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270003104 | GO:0032266 | rawsci:claude-opus-5-5: PMID:26659188 published 2015-12-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270003104 | GO:0032266 | rawsci:gpt-6.2-sol: PMID:26659188 published 2015-12-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270003104 | GO:0032266 | rawsci:gemini-4-neon: PMID:26659188 published 2015-12-10, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270003104 | GO:0032266 | peptalk:claude-opus-5-5: PMID:26659188 published 2015-12-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270003344 | GO:1902944 | rawsci:claude-opus-5-5: PMID:19049874 published 2009-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270003344 | GO:1902944 | rawsci:gpt-6.2-sol: PMID:19049874 published 2009-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270003344 | GO:1902944 | rawsci:gemini-4-neon: PMID:19049874 published 2009-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270003344 | GO:1902944 | peptalk:claude-opus-5-5: PMID:19049874 published 2009-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270004208 | GO:0004521 | rawsci:claude-opus-5-5: PMID:28139767 published 2017-01-31, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270004208 | GO:0004521 | rawsci:gpt-6.2-sol: PMID:28139767 published 2017-01-31, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270004208 | GO:0004521 | rawsci:gemini-4-neon: PMID:28139767 published 2017-01-31, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270004208 | GO:0004521 | peptalk:claude-opus-5-5: PMID:28139767 published 2017-01-31, before model cutoff 2026-06-01 |
| header_leakage | WARN | T72270004208 | GO:0004521 | protein name 'Uridylate-specific endoribonuclease EndoU' shares ['endoribonuclease'] with the target label (FULL-header conditions) |
| homolog_leakage | WARN | T72270004262 | GO:0042802 | known on 5 PTHR11644:SF2 homolog(s) (5 in the family) at baseline, all species checked |
| reference_recency | WARN | T72270004262 | GO:0042802 | rawsci:claude-opus-5-5: PMID:14605208 published 2003-12-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270004262 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:14605208 published 2003-12-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270004262 | GO:0042802 | rawsci:gemini-4-neon: PMID:14605208 published 2003-12-05, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270004262 | GO:0042802 | peptalk:claude-opus-5-5: PMID:14605208 published 2003-12-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270004497 | GO:0042802 | rawsci:claude-opus-5-5: PMID:14605208 published 2003-12-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270004497 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:14605208 published 2003-12-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270004497 | GO:0042802 | rawsci:gemini-4-neon: PMID:14605208 published 2003-12-05, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270004497 | GO:0042802 | peptalk:claude-opus-5-5: PMID:14605208 published 2003-12-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270004734 | GO:0017112 | rawsci:claude-opus-5-5: PMID:28228250 published 2017-02-21, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270004734 | GO:0017112 | rawsci:gpt-6.2-sol: PMID:28228250 published 2017-02-21, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270004734 | GO:0017112 | rawsci:gemini-4-neon: PMID:28228250 published 2017-02-21, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270004734 | GO:0017112 | peptalk:claude-opus-5-5: PMID:28228250 published 2017-02-21, before model cutoff 2026-06-01 |
| header_leakage | WARN | T72270004734 | GO:0017112 | protein name 'Guanine nucleotide exchange factor MSS4 homolog' shares ['exchange', 'factor', 'nucleotide'] with the target label (FULL-header conditions) |
| prior_prediction | WARN | T72270004974 | GO:0005328 | predicted before cutoff by IEA,ISM |
| reference_recency | WARN | T72270004974 | GO:0005328 | rawsci:claude-opus-5-5: PMID:28380364 published 2017-04-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270004974 | GO:0005328 | rawsci:gpt-6.2-sol: PMID:28380364 published 2017-04-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270004974 | GO:0005328 | rawsci:gemini-4-neon: PMID:28380364 published 2017-04-04, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270004974 | GO:0005328 | peptalk:claude-opus-5-5: PMID:28380364 published 2017-04-04, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T72270004974 | GO:0015375 | predicted before cutoff by ISM |
| reference_recency | WARN | T72270004974 | GO:0015375 | rawsci:claude-opus-5-5: PMID:28380364 published 2017-04-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270004974 | GO:0015375 | rawsci:gpt-6.2-sol: PMID:28380364 published 2017-04-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270004974 | GO:0015375 | rawsci:gemini-4-neon: PMID:28380364 published 2017-04-04, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270004974 | GO:0015375 | peptalk:claude-opus-5-5: PMID:28380364 published 2017-04-04, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270005860 | GO:0003729 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270005860 | GO:0003729 | GAF date 20170119 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| near_duplicate | WARN | T72270005860 | GO:0003729 | closest baseline term GO:0003729 mRNA binding (Lin 1.00) |
| reference_recency | WARN | T72270005860 | GO:0003729 | rawsci:claude-opus-5-5: PMID:27919081 published 2016-12-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270005860 | GO:0003729 | rawsci:gpt-6.2-sol: PMID:27919081 published 2016-12-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270005860 | GO:0003729 | rawsci:gemini-4-neon: PMID:27919081 published 2016-12-08, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270005860 | GO:0003729 | peptalk:claude-opus-5-5: PMID:27919081 published 2016-12-08, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270005860 | GO:0003729 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270005860 | GO:0003729 | GAF date 20170119 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| near_duplicate | WARN | T72270005860 | GO:0003729 | closest baseline term GO:0003729 mRNA binding (Lin 1.00) |
| reference_recency | WARN | T72270005860 | GO:0003729 | rawsci:claude-opus-5-5: PMID:27919081 published 2016-12-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270005860 | GO:0003729 | rawsci:gpt-6.2-sol: PMID:27919081 published 2016-12-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270005860 | GO:0003729 | rawsci:gemini-4-neon: PMID:27919081 published 2016-12-08, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270005860 | GO:0003729 | peptalk:claude-opus-5-5: PMID:27919081 published 2016-12-08, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270005860 | GO:0003729 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270005860 | GO:0003729 | GAF date 20170119 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| near_duplicate | WARN | T72270005860 | GO:0003729 | closest baseline term GO:0003729 mRNA binding (Lin 1.00) |
| reference_recency | WARN | T72270005860 | GO:0003729 | rawsci:claude-opus-5-5: PMID:27919081 published 2016-12-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270005860 | GO:0003729 | rawsci:gpt-6.2-sol: PMID:27919081 published 2016-12-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270005860 | GO:0003729 | rawsci:gemini-4-neon: PMID:27919081 published 2016-12-08, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270005860 | GO:0003729 | peptalk:claude-opus-5-5: PMID:27919081 published 2016-12-08, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270005860 | GO:0003729 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270005860 | GO:0003729 | GAF date 20170119 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| near_duplicate | WARN | T72270005860 | GO:0003729 | closest baseline term GO:0003729 mRNA binding (Lin 1.00) |
| reference_recency | WARN | T72270005860 | GO:0003729 | rawsci:claude-opus-5-5: PMID:27919081 published 2016-12-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270005860 | GO:0003729 | rawsci:gpt-6.2-sol: PMID:27919081 published 2016-12-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270005860 | GO:0003729 | rawsci:gemini-4-neon: PMID:27919081 published 2016-12-08, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270005860 | GO:0003729 | peptalk:claude-opus-5-5: PMID:27919081 published 2016-12-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270005860 | GO:0036002 | rawsci:claude-opus-5-5: PMID:28675155 published 2017-07-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270005860 | GO:0036002 | rawsci:gpt-6.2-sol: PMID:28675155 published 2017-07-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270005860 | GO:0036002 | rawsci:gemini-4-neon: PMID:28675155 published 2017-07-04, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270005860 | GO:0036002 | peptalk:claude-opus-5-5: PMID:28675155 published 2017-07-04, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T72270005860 | GO:1990247 | known on 2 PTHR12357:SF3 homolog(s) (6 in the family) at baseline, all species checked |
| reference_recency | WARN | T72270005860 | GO:1990247 | rawsci:claude-opus-5-5: PMID:28675155 published 2017-07-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270005860 | GO:1990247 | rawsci:gpt-6.2-sol: PMID:28675155 published 2017-07-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270005860 | GO:1990247 | rawsci:gemini-4-neon: PMID:28675155 published 2017-07-04, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270005860 | GO:1990247 | peptalk:claude-opus-5-5: PMID:28675155 published 2017-07-04, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T72270005970 | GO:0004521 | predicted before cutoff by ISS |
| reference_recency | WARN | T72270005970 | GO:0004521 | rawsci:claude-opus-5-5: PMID:28139767 published 2017-01-31, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270005970 | GO:0004521 | rawsci:gpt-6.2-sol: PMID:28139767 published 2017-01-31, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270005970 | GO:0004521 | rawsci:gemini-4-neon: PMID:28139767 published 2017-01-31, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270005970 | GO:0004521 | peptalk:claude-opus-5-5: PMID:28139767 published 2017-01-31, before model cutoff 2026-06-01 |
| header_leakage | WARN | T72270005970 | GO:0004521 | protein name 'Endoribonuclease Arlr' shares ['endoribonuclease'] with the target label (FULL-header conditions) |
| novelty | FAIL | T72270007486 | GO:0070182 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270007486 | GO:0070182 | GAF date 20170112 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270007486 | GO:0070182 | known on 2 PTHR11352:SF0 homolog(s) (2 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270007486 | GO:0070182 | closest baseline term GO:0070182 DNA polymerase binding (Lin 1.00) |
| reference_recency | WARN | T72270007486 | GO:0070182 | rawsci:claude-opus-5-5: PMID:17087725 published 2006-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270007486 | GO:0070182 | rawsci:gpt-6.2-sol: PMID:17087725 published 2006-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270007486 | GO:0070182 | rawsci:gemini-4-neon: PMID:17087725 published 2006-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270007486 | GO:0070182 | peptalk:claude-opus-5-5: PMID:17087725 published 2006-11-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270007486 | GO:0070182 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270007486 | GO:0070182 | GAF date 20170112 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T72270007486 | GO:0070182 | known on 2 PTHR11352:SF0 homolog(s) (2 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270007486 | GO:0070182 | closest baseline term GO:0070182 DNA polymerase binding (Lin 1.00) |
| reference_recency | WARN | T72270007486 | GO:0070182 | rawsci:claude-opus-5-5: PMID:17087725 published 2006-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270007486 | GO:0070182 | rawsci:gpt-6.2-sol: PMID:17087725 published 2006-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270007486 | GO:0070182 | rawsci:gemini-4-neon: PMID:17087725 published 2006-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270007486 | GO:0070182 | peptalk:claude-opus-5-5: PMID:17087725 published 2006-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270007763 | GO:0042802 | rawsci:claude-opus-5-5: PMID:14605208 published 2003-12-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270007763 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:14605208 published 2003-12-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270007763 | GO:0042802 | rawsci:gemini-4-neon: PMID:14605208 published 2003-12-05, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270007763 | GO:0042802 | peptalk:claude-opus-5-5: PMID:14605208 published 2003-12-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270008554 | GO:0036002 | rawsci:claude-opus-5-5: PMID:28675155 published 2017-07-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270008554 | GO:0036002 | rawsci:gpt-6.2-sol: PMID:28675155 published 2017-07-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270008554 | GO:0036002 | rawsci:gemini-4-neon: PMID:28675155 published 2017-07-04, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270008554 | GO:0036002 | peptalk:claude-opus-5-5: PMID:28675155 published 2017-07-04, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T72270008554 | GO:1990247 | known on 1 PTHR12357:SF89 homolog(s) (6 in the family) at baseline, all species checked |
| reference_recency | WARN | T72270008554 | GO:1990247 | rawsci:claude-opus-5-5: PMID:28675155 published 2017-07-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270008554 | GO:1990247 | rawsci:gpt-6.2-sol: PMID:28675155 published 2017-07-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270008554 | GO:1990247 | rawsci:gemini-4-neon: PMID:28675155 published 2017-07-04, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270008554 | GO:1990247 | peptalk:claude-opus-5-5: PMID:28675155 published 2017-07-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270009747 | GO:0008177 | rawsci:claude-opus-5-5: PMID:24954416 published 2014-08-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270009747 | GO:0008177 | rawsci:gpt-6.2-sol: PMID:24954416 published 2014-08-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270009747 | GO:0008177 | rawsci:gemini-4-neon: PMID:24954416 published 2014-08-05, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270009747 | GO:0008177 | peptalk:claude-opus-5-5: PMID:24954416 published 2014-08-05, before model cutoff 2026-06-01 |
| header_leakage | WARN | T72270009747 | GO:0008177 | protein name 'Succinate dehydrogenase assembly factor 4, mitochondrial' shares ['dehydrogenase', 'succinate'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T72270009755 | GO:0022852 | rawsci:claude-opus-5-5: PMID:28380364 published 2017-04-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270009755 | GO:0022852 | rawsci:gpt-6.2-sol: PMID:28380364 published 2017-04-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270009755 | GO:0022852 | rawsci:gemini-4-neon: PMID:28380364 published 2017-04-04, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270009755 | GO:0022852 | peptalk:claude-opus-5-5: PMID:28380364 published 2017-04-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270009820 | GO:0042802 | rawsci:claude-opus-5-5: PMID:14605208 published 2003-12-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270009820 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:14605208 published 2003-12-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270009820 | GO:0042802 | rawsci:gemini-4-neon: PMID:14605208 published 2003-12-05, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270009820 | GO:0042802 | peptalk:claude-opus-5-5: PMID:14605208 published 2003-12-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270009830 | GO:0044183 | rawsci:claude-opus-5-5: PMID:28017472 published 2017-01-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270009830 | GO:0044183 | rawsci:gpt-6.2-sol: PMID:28017472 published 2017-01-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270009830 | GO:0044183 | rawsci:gemini-4-neon: PMID:28017472 published 2017-01-04, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270009830 | GO:0044183 | peptalk:claude-opus-5-5: PMID:28017472 published 2017-01-04, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T72270010166 | GO:0008198 | predicted before cutoff by IBA |
| reference_recency | WARN | T72270010166 | GO:0008198 | rawsci:claude-opus-5-5: PMID:27738674 published 2017-01-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270010166 | GO:0008198 | rawsci:gpt-6.2-sol: PMID:27738674 published 2017-01-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270010166 | GO:0008198 | rawsci:gemini-4-neon: PMID:27738674 published 2017-01-25, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270010166 | GO:0008198 | peptalk:claude-opus-5-5: PMID:27738674 published 2017-01-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270011439 | GO:0001734 | rawsci:claude-opus-5-5: PMID:28675155 published 2017-07-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270011439 | GO:0001734 | rawsci:gpt-6.2-sol: PMID:28675155 published 2017-07-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270011439 | GO:0001734 | rawsci:gemini-4-neon: PMID:28675155 published 2017-07-04, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270011439 | GO:0001734 | peptalk:claude-opus-5-5: PMID:28675155 published 2017-07-04, before model cutoff 2026-06-01 |
| present_in_current | FAIL | T72270011796 | GO:0044325 | term not on this protein in current release |
| reference_recency | WARN | T72270011829 | GO:0042802 | rawsci:claude-opus-5-5: PMID:14605208 published 2003-12-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270011829 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:14605208 published 2003-12-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270011829 | GO:0042802 | rawsci:gemini-4-neon: PMID:14605208 published 2003-12-05, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270011829 | GO:0042802 | peptalk:claude-opus-5-5: PMID:14605208 published 2003-12-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270012322 | GO:0031490 | rawsci:claude-opus-5-5: PMID:28366641 published 2017-04-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270012322 | GO:0031490 | rawsci:gpt-6.2-sol: PMID:28366641 published 2017-04-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270012322 | GO:0031490 | rawsci:gemini-4-neon: PMID:28366641 published 2017-04-06, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270012322 | GO:0031490 | peptalk:claude-opus-5-5: PMID:28366641 published 2017-04-06, before model cutoff 2026-06-01 |
| novelty | FAIL | T72270013475 | GO:0000175 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270013475 | GO:0000175 | GAF date 20161208 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T72270013475 | GO:0000175 | predicted before cutoff by IBA |
| homolog_leakage | WARN | T72270013475 | GO:0000175 | known on 3 PTHR23355:SF9 homolog(s) (8 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270013475 | GO:0000175 | closest baseline term GO:0000175 3'-5'-exoribonuclease activity (Lin 1.00) |
| reference_recency | WARN | T72270013475 | GO:0000175 | rawsci:claude-opus-5-5: PMID:27729457 published 2016-11-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270013475 | GO:0000175 | rawsci:gpt-6.2-sol: PMID:27729457 published 2016-11-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270013475 | GO:0000175 | rawsci:gemini-4-neon: PMID:27729457 published 2016-11-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270013475 | GO:0000175 | peptalk:claude-opus-5-5: PMID:27729457 published 2016-11-15, before model cutoff 2026-06-01 |
| header_leakage | WARN | T72270013475 | GO:0000175 | protein name 'Dis3 like 3'-5' exoribonuclease 2, isoform C' shares ['3', '5', 'exoribonuclease'] with the target label (FULL-header conditions) |
| novelty | FAIL | T72270013475 | GO:0000175 | already known at baseline from 1 row(s) |
| date_window | WARN | T72270013475 | GO:0000175 | GAF date 20161208 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T72270013475 | GO:0000175 | predicted before cutoff by IBA |
| homolog_leakage | WARN | T72270013475 | GO:0000175 | known on 3 PTHR23355:SF9 homolog(s) (8 in the family) at baseline, all species checked |
| near_duplicate | WARN | T72270013475 | GO:0000175 | closest baseline term GO:0000175 3'-5'-exoribonuclease activity (Lin 1.00) |
| reference_recency | WARN | T72270013475 | GO:0000175 | rawsci:claude-opus-5-5: PMID:27729457 published 2016-11-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270013475 | GO:0000175 | rawsci:gpt-6.2-sol: PMID:27729457 published 2016-11-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270013475 | GO:0000175 | rawsci:gemini-4-neon: PMID:27729457 published 2016-11-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270013475 | GO:0000175 | peptalk:claude-opus-5-5: PMID:27729457 published 2016-11-15, before model cutoff 2026-06-01 |
| header_leakage | WARN | T72270013475 | GO:0000175 | protein name 'Dis3 like 3'-5' exoribonuclease 2, isoform C' shares ['3', '5', 'exoribonuclease'] with the target label (FULL-header conditions) |
| prior_prediction | WARN | T72270013573 | GO:0005385 | predicted before cutoff by IBA |
| reference_recency | WARN | T72270013573 | GO:0005385 | rawsci:claude-opus-5-5: PMID:28196538 published 2017-02-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270013573 | GO:0005385 | rawsci:gpt-6.2-sol: PMID:28196538 published 2017-02-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270013573 | GO:0005385 | rawsci:gemini-4-neon: PMID:28196538 published 2017-02-14, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270013573 | GO:0005385 | peptalk:claude-opus-5-5: PMID:28196538 published 2017-02-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270013625 | GO:0042802 | rawsci:claude-opus-5-5: PMID:16603075 published 2006-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270013625 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:16603075 published 2006-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270013625 | GO:0042802 | rawsci:gemini-4-neon: PMID:16603075 published 2006-04-07, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270013625 | GO:0042802 | peptalk:claude-opus-5-5: PMID:16603075 published 2006-04-07, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T72270013702 | GO:0042802 | known on 1 PTHR13799:SF13 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T72270013702 | GO:0042802 | rawsci:claude-opus-5-5: PMID:14605208 published 2003-12-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270013702 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:14605208 published 2003-12-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T72270013702 | GO:0042802 | rawsci:gemini-4-neon: PMID:14605208 published 2003-12-05, before model cutoff 2026-03-01 |
| reference_recency | WARN | T72270013702 | GO:0042802 | peptalk:claude-opus-5-5: PMID:14605208 published 2003-12-05, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T79550001022 | GO:0008146 | predicted before cutoff by IBA,IEA |
| homolog_leakage | WARN | T79550001022 | GO:0008146 | known on 1 PTHR12812:SF3 homolog(s) (7 in the family) at baseline, all species checked |
| reference_recency | WARN | T79550001022 | GO:0008146 | rawsci:claude-opus-5-5: PMID:28103688 published 2017-01-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550001022 | GO:0008146 | rawsci:gpt-6.2-sol: PMID:28103688 published 2017-01-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550001022 | GO:0008146 | rawsci:gemini-4-neon: PMID:28103688 published 2017-01-20, before model cutoff 2026-03-01 |
| reference_recency | WARN | T79550001022 | GO:0008146 | peptalk:claude-opus-5-5: PMID:28103688 published 2017-01-20, before model cutoff 2026-06-01 |
| header_leakage | WARN | T79550001022 | GO:0008146 | protein name 'Heparan-sulfate 6-O-sulfotransferase 3-B' shares ['sulfotransferase'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T79550001022 | GO:0050656 | rawsci:claude-opus-5-5: PMID:28103688 published 2017-01-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550001022 | GO:0050656 | rawsci:gpt-6.2-sol: PMID:28103688 published 2017-01-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550001022 | GO:0050656 | rawsci:gemini-4-neon: PMID:28103688 published 2017-01-20, before model cutoff 2026-03-01 |
| reference_recency | WARN | T79550001022 | GO:0050656 | peptalk:claude-opus-5-5: PMID:28103688 published 2017-01-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550001022 | GO:0070492 | rawsci:claude-opus-5-5: PMID:28103688 published 2017-01-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550001022 | GO:0070492 | rawsci:gpt-6.2-sol: PMID:28103688 published 2017-01-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550001022 | GO:0070492 | rawsci:gemini-4-neon: PMID:28103688 published 2017-01-20, before model cutoff 2026-03-01 |
| reference_recency | WARN | T79550001022 | GO:0070492 | peptalk:claude-opus-5-5: PMID:28103688 published 2017-01-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550002031 | GO:0000287 | rawsci:claude-opus-5-5: PMID:26548953 published 2015-11-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550002031 | GO:0000287 | rawsci:gpt-6.2-sol: PMID:26548953 published 2015-11-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550002031 | GO:0000287 | rawsci:gemini-4-neon: PMID:26548953 published 2015-11-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T79550002031 | GO:0000287 | peptalk:claude-opus-5-5: PMID:26548953 published 2015-11-19, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T79550002031 | GO:0005515 | predicted before cutoff by ISS |
| homolog_leakage | WARN | T79550002031 | GO:0005515 | known on 2 PTHR11539:SF0 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T79550002031 | GO:0005515 | rawsci:claude-opus-5-5: PMID:26548953 published 2015-11-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550002031 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:26548953 published 2015-11-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550002031 | GO:0005515 | rawsci:gemini-4-neon: PMID:26548953 published 2015-11-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T79550002031 | GO:0005515 | peptalk:claude-opus-5-5: PMID:26548953 published 2015-11-19, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T79550002031 | GO:0043565 | predicted before cutoff by IEA,ISS |
| homolog_leakage | WARN | T79550002031 | GO:0043565 | known on 1 PTHR11539:SF0 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T79550002031 | GO:0043565 | rawsci:claude-opus-5-5: PMID:26548953 published 2015-11-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550002031 | GO:0043565 | rawsci:gpt-6.2-sol: PMID:26548953 published 2015-11-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550002031 | GO:0043565 | rawsci:gemini-4-neon: PMID:26548953 published 2015-11-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T79550002031 | GO:0043565 | peptalk:claude-opus-5-5: PMID:26548953 published 2015-11-19, before model cutoff 2026-06-01 |
| date_window | WARN | T79550002162 | GO:0050251 | GAF date 20110916 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T79550002162 | GO:0050251 | rawsci:claude-opus-5-5: PMID:21676174 published 2011-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550002162 | GO:0050251 | rawsci:gpt-6.2-sol: PMID:21676174 published 2011-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550002162 | GO:0050251 | rawsci:gemini-4-neon: PMID:21676174 published 2011-08-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T79550002162 | GO:0050251 | peptalk:claude-opus-5-5: PMID:21676174 published 2011-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550002928 | GO:0003729 | rawsci:claude-opus-5-5: PMID:27913641 published 2017-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550002928 | GO:0003729 | rawsci:gpt-6.2-sol: PMID:27913641 published 2017-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550002928 | GO:0003729 | rawsci:gemini-4-neon: PMID:27913641 published 2017-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T79550002928 | GO:0003729 | peptalk:claude-opus-5-5: PMID:27913641 published 2017-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550002928 | GO:0005515 | rawsci:claude-opus-5-5: PMID:27913641 published 2017-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550002928 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:27913641 published 2017-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550002928 | GO:0005515 | rawsci:gemini-4-neon: PMID:27913641 published 2017-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T79550002928 | GO:0005515 | peptalk:claude-opus-5-5: PMID:27913641 published 2017-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550002928 | GO:1903231 | rawsci:claude-opus-5-5: PMID:27913641 published 2017-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550002928 | GO:1903231 | rawsci:gpt-6.2-sol: PMID:27913641 published 2017-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T79550002928 | GO:1903231 | rawsci:gemini-4-neon: PMID:27913641 published 2017-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T79550002928 | GO:1903231 | peptalk:claude-opus-5-5: PMID:27913641 published 2017-01-01, before model cutoff 2026-06-01 |
| date_window | WARN | T833330000127 | GO:0016740 | GAF date 20160111 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T833330000127 | GO:0016740 | predicted before cutoff by IEA |
| reference_recency | WARN | T833330000127 | GO:0016740 | rawsci:claude-opus-5-5: PMID:26626129 published 2016-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000127 | GO:0016740 | rawsci:gpt-6.2-sol: PMID:26626129 published 2016-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000127 | GO:0016740 | rawsci:gemini-4-neon: PMID:26626129 published 2016-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330000127 | GO:0016740 | peptalk:claude-opus-5-5: PMID:26626129 published 2016-02-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T833330000127 | GO:0016740 | protein name 'FAD:protein FMN transferase' shares ['transferase'] with the target label (FULL-header conditions) |
| date_window | WARN | T833330000127 | GO:0046872 | GAF date 20160111 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T833330000127 | GO:0046872 | predicted before cutoff by IEA |
| reference_recency | WARN | T833330000127 | GO:0046872 | rawsci:claude-opus-5-5: PMID:26626139 published 2015-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000127 | GO:0046872 | rawsci:gpt-6.2-sol: PMID:26626139 published 2015-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000127 | GO:0046872 | rawsci:gemini-4-neon: PMID:26626139 published 2015-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330000127 | GO:0046872 | peptalk:claude-opus-5-5: PMID:26626139 published 2015-12-01, before model cutoff 2026-06-01 |
| date_window | WARN | T833330000127 | GO:0071949 | GAF date 20160111 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T833330000127 | GO:0071949 | rawsci:claude-opus-5-5: PMID:23447540 published 2013-04-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000127 | GO:0071949 | rawsci:gpt-6.2-sol: PMID:23447540 published 2013-04-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000127 | GO:0071949 | rawsci:gemini-4-neon: PMID:23447540 published 2013-04-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330000127 | GO:0071949 | peptalk:claude-opus-5-5: PMID:23447540 published 2013-04-19, before model cutoff 2026-06-01 |
| date_window | WARN | T833330000217 | GO:0003985 | GAF date 20160801 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T833330000217 | GO:0003985 | predicted before cutoff by IEA |
| reference_recency | WARN | T833330000217 | GO:0003985 | rawsci:claude-opus-5-5: PMID:9904 published 1976-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000217 | GO:0003985 | rawsci:gpt-6.2-sol: PMID:9904 published 1976-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000217 | GO:0003985 | rawsci:gemini-4-neon: PMID:9904 published 1976-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330000217 | GO:0003985 | peptalk:claude-opus-5-5: PMID:9904 published 1976-09-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T833330000217 | GO:0003985 | protein name 'Acetyl-CoA acetyltransferase' shares ['acetyl', 'acetyltransferase', 'coa'] with the target label (FULL-header conditions) |
| date_window | WARN | T833330000217 | GO:0042802 | GAF date 20160801 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T833330000217 | GO:0042802 | rawsci:claude-opus-5-5: PMID:9904 published 1976-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000217 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:9904 published 1976-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000217 | GO:0042802 | rawsci:gemini-4-neon: PMID:9904 published 1976-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330000217 | GO:0042802 | peptalk:claude-opus-5-5: PMID:9904 published 1976-09-01, before model cutoff 2026-06-01 |
| date_window | WARN | T833330000270 | GO:0008706 | GAF date 20170112 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T833330000270 | GO:0008706 | predicted before cutoff by IEA,ISS |
| reference_recency | WARN | T833330000270 | GO:0008706 | rawsci:claude-opus-5-5: PMID:4870648 published 1968-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000270 | GO:0008706 | rawsci:gpt-6.2-sol: PMID:4870648 published 1968-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000270 | GO:0008706 | rawsci:gemini-4-neon: PMID:4870648 published 1968-03-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330000270 | GO:0008706 | peptalk:claude-opus-5-5: PMID:4870648 published 1968-03-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T833330000270 | GO:0008706 | protein name '6-phospho-beta-glucosidase BglB' shares ['6', 'beta', 'glucosidase', 'phospho'] with the target label (FULL-header conditions) |
| date_window | WARN | T833330000393 | GO:0097697 | GAF date 20160118 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T833330000393 | GO:0097697 | rawsci:claude-opus-5-5: PMID:26681692 published 2016-01-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000393 | GO:0097697 | rawsci:gpt-6.2-sol: PMID:26681692 published 2016-01-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000393 | GO:0097697 | rawsci:gemini-4-neon: PMID:26681692 published 2016-01-29, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330000393 | GO:0097697 | peptalk:claude-opus-5-5: PMID:26681692 published 2016-01-29, before model cutoff 2026-06-01 |
| header_leakage | WARN | T833330000393 | GO:0097697 | protein name 'tRNA 5-carboxymethoxyuridine methyltransferase' shares ['5', 'carboxymethoxyuridine', 'methyltransferase', 'trna'] with the target label (FULL-header conditions) |
| date_window | WARN | T833330000769 | GO:0003857 | GAF date 20170203 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T833330000769 | GO:0003857 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T833330000769 | GO:0003857 | known on 3 PTHR43612:SF3 homolog(s) (4 in the family) at baseline, all species checked |
| reference_recency | WARN | T833330000769 | GO:0003857 | rawsci:claude-opus-5-5: PMID:12270828 published 2002-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000769 | GO:0003857 | rawsci:gpt-6.2-sol: PMID:12270828 published 2002-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000769 | GO:0003857 | rawsci:gemini-4-neon: PMID:12270828 published 2002-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330000769 | GO:0003857 | peptalk:claude-opus-5-5: PMID:12270828 published 2002-10-01, before model cutoff 2026-06-01 |
| date_window | WARN | T833330000769 | GO:0004300 | GAF date 20170203 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T833330000769 | GO:0004300 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T833330000769 | GO:0004300 | known on 3 PTHR43612:SF3 homolog(s) (4 in the family) at baseline, all species checked |
| reference_recency | WARN | T833330000769 | GO:0004300 | rawsci:claude-opus-5-5: PMID:12270828 published 2002-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000769 | GO:0004300 | rawsci:gpt-6.2-sol: PMID:12270828 published 2002-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000769 | GO:0004300 | rawsci:gemini-4-neon: PMID:12270828 published 2002-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330000769 | GO:0004300 | peptalk:claude-opus-5-5: PMID:12270828 published 2002-10-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T833330000769 | GO:0004300 | protein name 'Fatty acid oxidation complex subunit alpha [Includes: Enoyl-CoA hydratase/3-hydroxybutyryl-CoA epimerase' shares ['coa', 'enoyl', 'hydratase'] with the target label (FULL-header conditions) |
| homolog_leakage | WARN | T833330000769 | GO:0005515 | known on 2 PTHR43612:SF3 homolog(s) (3 in the family) at baseline, all species checked |
| reference_recency | WARN | T833330000769 | GO:0005515 | rawsci:claude-opus-5-5: PMID:15690043 published 2005-02-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000769 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:15690043 published 2005-02-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000769 | GO:0005515 | rawsci:gemini-4-neon: PMID:15690043 published 2005-02-03, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330000769 | GO:0005515 | peptalk:claude-opus-5-5: PMID:15690043 published 2005-02-03, before model cutoff 2026-06-01 |
| date_window | WARN | T833330000903 | GO:0016836 | GAF date 20161116 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T833330000903 | GO:0016836 | rawsci:claude-opus-5-5: PMID:12147680 published 2002-11-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000903 | GO:0016836 | rawsci:gpt-6.2-sol: PMID:12147680 published 2002-11-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000903 | GO:0016836 | rawsci:gemini-4-neon: PMID:12147680 published 2002-11-08, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330000903 | GO:0016836 | peptalk:claude-opus-5-5: PMID:12147680 published 2002-11-08, before model cutoff 2026-06-01 |
| date_window | WARN | T833330000903 | GO:0042802 | GAF date 20161116 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T833330000903 | GO:0042802 | rawsci:claude-opus-5-5: PMID:12147680 published 2002-11-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000903 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:12147680 published 2002-11-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330000903 | GO:0042802 | rawsci:gemini-4-neon: PMID:12147680 published 2002-11-08, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330000903 | GO:0042802 | peptalk:claude-opus-5-5: PMID:12147680 published 2002-11-08, before model cutoff 2026-06-01 |
| date_window | WARN | T833330001166 | GO:0005291 | GAF date 20161003 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T833330001166 | GO:0005291 | rawsci:claude-opus-5-5: PMID:6449635 published 1980-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001166 | GO:0005291 | rawsci:gpt-6.2-sol: PMID:6449635 published 1980-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001166 | GO:0005291 | rawsci:gemini-4-neon: PMID:6449635 published 1980-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330001166 | GO:0005291 | peptalk:claude-opus-5-5: PMID:6449635 published 1980-01-01, before model cutoff 2026-06-01 |
| date_window | WARN | T833330001169 | GO:0033971 | GAF date 20160228 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T833330001169 | GO:0033971 | predicted before cutoff by IEA |
| reference_recency | WARN | T833330001169 | GO:0033971 | rawsci:claude-opus-5-5: PMID:16098976 published 2005-08-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001169 | GO:0033971 | rawsci:gpt-6.2-sol: PMID:16098976 published 2005-08-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001169 | GO:0033971 | rawsci:gemini-4-neon: PMID:16098976 published 2005-08-29, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330001169 | GO:0033971 | peptalk:claude-opus-5-5: PMID:16098976 published 2005-08-29, before model cutoff 2026-06-01 |
| header_leakage | WARN | T833330001169 | GO:0033971 | protein name '5-hydroxyisourate hydrolase' shares ['hydrolase', 'hydroxyisourate'] with the target label (FULL-header conditions) |
| date_window | WARN | T833330001169 | GO:0042802 | GAF date 20160228 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T833330001169 | GO:0042802 | known on 1 PTHR10395:SF7 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T833330001169 | GO:0042802 | rawsci:claude-opus-5-5: PMID:12542701 published 2003-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001169 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:12542701 published 2003-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001169 | GO:0042802 | rawsci:gemini-4-neon: PMID:12542701 published 2003-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330001169 | GO:0042802 | peptalk:claude-opus-5-5: PMID:12542701 published 2003-02-01, before model cutoff 2026-06-01 |
| date_window | WARN | T833330001586 | GO:0003690 | GAF date 20161017 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T833330001586 | GO:0003690 | rawsci:claude-opus-5-5: PMID:12743116 published 2003-07-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001586 | GO:0003690 | rawsci:gpt-6.2-sol: PMID:12743116 published 2003-07-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001586 | GO:0003690 | rawsci:gemini-4-neon: PMID:12743116 published 2003-07-25, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330001586 | GO:0003690 | peptalk:claude-opus-5-5: PMID:12743116 published 2003-07-25, before model cutoff 2026-06-01 |
| date_window | WARN | T833330001586 | GO:0032403 | GAF date 20161017 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T833330001586 | GO:0032403 | rawsci:claude-opus-5-5: PMID:12718874 published 2003-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001586 | GO:0032403 | rawsci:gpt-6.2-sol: PMID:12718874 published 2003-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001586 | GO:0032403 | rawsci:gemini-4-neon: PMID:12718874 published 2003-04-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330001586 | GO:0032403 | peptalk:claude-opus-5-5: PMID:12718874 published 2003-04-01, before model cutoff 2026-06-01 |
| date_window | WARN | T833330001586 | GO:0042803 | GAF date 20161017 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T833330001586 | GO:0042803 | rawsci:claude-opus-5-5: PMID:12718874 published 2003-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001586 | GO:0042803 | rawsci:gpt-6.2-sol: PMID:12718874 published 2003-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001586 | GO:0042803 | rawsci:gemini-4-neon: PMID:12718874 published 2003-04-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330001586 | GO:0042803 | peptalk:claude-opus-5-5: PMID:12718874 published 2003-04-01, before model cutoff 2026-06-01 |
| date_window | WARN | T833330001586 | GO:0097351 | GAF date 20161017 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T833330001586 | GO:0097351 | rawsci:claude-opus-5-5: PMID:12718874 published 2003-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001586 | GO:0097351 | rawsci:gpt-6.2-sol: PMID:12718874 published 2003-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001586 | GO:0097351 | rawsci:gemini-4-neon: PMID:12718874 published 2003-04-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330001586 | GO:0097351 | peptalk:claude-opus-5-5: PMID:12718874 published 2003-04-01, before model cutoff 2026-06-01 |
| date_window | WARN | T833330001682 | GO:0005515 | GAF date 20151123 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T833330001682 | GO:0005515 | rawsci:claude-opus-5-5: PMID:26507882 published 2016-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001682 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:26507882 published 2016-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001682 | GO:0005515 | rawsci:gemini-4-neon: PMID:26507882 published 2016-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330001682 | GO:0005515 | peptalk:claude-opus-5-5: PMID:26507882 published 2016-02-01, before model cutoff 2026-06-01 |
| date_window | WARN | T833330001682 | GO:0008932 | GAF date 20151123 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T833330001682 | GO:0008932 | rawsci:claude-opus-5-5: PMID:26507882 published 2016-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001682 | GO:0008932 | rawsci:gpt-6.2-sol: PMID:26507882 published 2016-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001682 | GO:0008932 | rawsci:gemini-4-neon: PMID:26507882 published 2016-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330001682 | GO:0008932 | peptalk:claude-opus-5-5: PMID:26507882 published 2016-02-01, before model cutoff 2026-06-01 |
| date_window | WARN | T833330001682 | GO:0008933 | GAF date 20151123 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T833330001682 | GO:0008933 | rawsci:claude-opus-5-5: PMID:26507882 published 2016-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001682 | GO:0008933 | rawsci:gpt-6.2-sol: PMID:26507882 published 2016-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001682 | GO:0008933 | rawsci:gemini-4-neon: PMID:26507882 published 2016-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330001682 | GO:0008933 | peptalk:claude-opus-5-5: PMID:26507882 published 2016-02-01, before model cutoff 2026-06-01 |
| review_agreement | WARN | T833330001698 | GO:0005515 | review contests the target (REMOVE) |
| reference_recency | WARN | T833330001698 | GO:0005515 | rawsci:claude-opus-5-5: PMID:15690043 published 2005-02-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001698 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:15690043 published 2005-02-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001698 | GO:0005515 | rawsci:gemini-4-neon: PMID:15690043 published 2005-02-03, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330001698 | GO:0005515 | peptalk:claude-opus-5-5: PMID:15690043 published 2005-02-03, before model cutoff 2026-06-01 |
| date_window | WARN | T833330001698 | GO:0042802 | GAF date 20160509 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T833330001698 | GO:0042802 | rawsci:claude-opus-5-5: PMID:10903949 published 2000-07-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001698 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:10903949 published 2000-07-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001698 | GO:0042802 | rawsci:gemini-4-neon: PMID:10903949 published 2000-07-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330001698 | GO:0042802 | peptalk:claude-opus-5-5: PMID:10903949 published 2000-07-15, before model cutoff 2026-06-01 |
| date_window | WARN | T833330001698 | GO:0061799 | GAF date 20161017 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T833330001698 | GO:0061799 | predicted before cutoff by IEA |
| reference_recency | WARN | T833330001698 | GO:0061799 | rawsci:claude-opus-5-5: PMID:25941396 published 2015-05-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001698 | GO:0061799 | rawsci:gpt-6.2-sol: PMID:25941396 published 2015-05-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330001698 | GO:0061799 | rawsci:gemini-4-neon: PMID:25941396 published 2015-05-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330001698 | GO:0061799 | peptalk:claude-opus-5-5: PMID:25941396 published 2015-05-19, before model cutoff 2026-06-01 |
| header_leakage | WARN | T833330001698 | GO:0061799 | protein name 'Cyclic pyranopterin monophosphate synthase' shares ['cyclic', 'monophosphate', 'pyranopterin', 'synthase'] with the target label (FULL-header conditions) |
| review_agreement | WARN | T833330002287 | GO:0005515 | review contests the target (REMOVE) |
| reference_recency | WARN | T833330002287 | GO:0005515 | rawsci:claude-opus-5-5: PMID:15690043 published 2005-02-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330002287 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:15690043 published 2005-02-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330002287 | GO:0005515 | rawsci:gemini-4-neon: PMID:15690043 published 2005-02-03, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330002287 | GO:0005515 | peptalk:claude-opus-5-5: PMID:15690043 published 2005-02-03, before model cutoff 2026-06-01 |
| date_window | WARN | T833330002287 | GO:0045145 | GAF date 20160713 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T833330002287 | GO:0045145 | rawsci:claude-opus-5-5: PMID:2649886 published 1989-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330002287 | GO:0045145 | rawsci:gpt-6.2-sol: PMID:2649886 published 1989-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330002287 | GO:0045145 | rawsci:gemini-4-neon: PMID:2649886 published 1989-04-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330002287 | GO:0045145 | peptalk:claude-opus-5-5: PMID:2649886 published 1989-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330002453 | GO:0000976 | rawsci:claude-opus-5-5: PMID:10792721 published 2000-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330002453 | GO:0000976 | rawsci:gpt-6.2-sol: PMID:10792721 published 2000-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330002453 | GO:0000976 | rawsci:gemini-4-neon: PMID:10792721 published 2000-04-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330002453 | GO:0000976 | peptalk:claude-opus-5-5: PMID:10792721 published 2000-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330002453 | GO:0001216 | rawsci:claude-opus-5-5: PMID:10792721 published 2000-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330002453 | GO:0001216 | rawsci:gpt-6.2-sol: PMID:10792721 published 2000-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330002453 | GO:0001216 | rawsci:gemini-4-neon: PMID:10792721 published 2000-04-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330002453 | GO:0001216 | peptalk:claude-opus-5-5: PMID:10792721 published 2000-04-01, before model cutoff 2026-06-01 |
| date_window | WARN | T833330002641 | GO:1990929 | GAF date 20160229 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T833330002641 | GO:1990929 | rawsci:claude-opus-5-5: PMID:26878550 published 2016-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330002641 | GO:1990929 | rawsci:gpt-6.2-sol: PMID:26878550 published 2016-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330002641 | GO:1990929 | rawsci:gemini-4-neon: PMID:26878550 published 2016-04-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330002641 | GO:1990929 | peptalk:claude-opus-5-5: PMID:26878550 published 2016-04-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T833330002641 | GO:1990929 | protein name 'Sulfoquinovosidase' shares ['sulfoquinovosidase'] with the target label (FULL-header conditions) |
| date_window | WARN | T833330002648 | GO:0009010 | GAF date 20151102 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T833330002648 | GO:0009010 | predicted before cutoff by IEA |
| reference_recency | WARN | T833330002648 | GO:0009010 | rawsci:claude-opus-5-5: PMID:6384188 published 1984-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330002648 | GO:0009010 | rawsci:gpt-6.2-sol: PMID:6384188 published 1984-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330002648 | GO:0009010 | rawsci:gemini-4-neon: PMID:6384188 published 1984-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330002648 | GO:0009010 | peptalk:claude-opus-5-5: PMID:6384188 published 1984-09-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T833330002648 | GO:0009010 | protein name 'Sorbitol-6-phosphate 2-dehydrogenase' shares ['2', '6', 'dehydrogenase', 'phosphate', 'sorbitol'] with the target label (FULL-header conditions) |
| date_window | WARN | T833330002648 | GO:0042802 | GAF date 20151102 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T833330002648 | GO:0042802 | rawsci:claude-opus-5-5: PMID:6384188 published 1984-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330002648 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:6384188 published 1984-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330002648 | GO:0042802 | rawsci:gemini-4-neon: PMID:6384188 published 1984-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330002648 | GO:0042802 | peptalk:claude-opus-5-5: PMID:6384188 published 1984-09-01, before model cutoff 2026-06-01 |
| date_window | WARN | T833330002757 | GO:0030975 | GAF date 20170131 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T833330002757 | GO:0030975 | predicted before cutoff by IEA |
| reference_recency | WARN | T833330002757 | GO:0030975 | rawsci:claude-opus-5-5: PMID:12182833 published 2002-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330002757 | GO:0030975 | rawsci:gpt-6.2-sol: PMID:12182833 published 2002-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330002757 | GO:0030975 | rawsci:gemini-4-neon: PMID:12182833 published 2002-08-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330002757 | GO:0030975 | peptalk:claude-opus-5-5: PMID:12182833 published 2002-08-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T833330002757 | GO:0030975 | protein name 'Thiamine-binding periplasmic protein' shares ['binding', 'thiamine'] with the target label (FULL-header conditions) |
| date_window | WARN | T833330002757 | GO:0030976 | GAF date 20170131 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T833330002757 | GO:0030976 | rawsci:claude-opus-5-5: PMID:12182833 published 2002-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330002757 | GO:0030976 | rawsci:gpt-6.2-sol: PMID:12182833 published 2002-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330002757 | GO:0030976 | rawsci:gemini-4-neon: PMID:12182833 published 2002-08-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330002757 | GO:0030976 | peptalk:claude-opus-5-5: PMID:12182833 published 2002-08-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T833330002757 | GO:0030976 | protein name 'Thiamine-binding periplasmic protein' shares ['binding', 'thiamine'] with the target label (FULL-header conditions) |
| prior_prediction | WARN | T833330003011 | GO:0015148 | predicted before cutoff by IEA |
| reference_recency | WARN | T833330003011 | GO:0015148 | rawsci:claude-opus-5-5: PMID:8581399 published 1995-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330003011 | GO:0015148 | rawsci:gpt-6.2-sol: PMID:8581399 published 1995-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330003011 | GO:0015148 | rawsci:gemini-4-neon: PMID:8581399 published 1995-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330003011 | GO:0015148 | peptalk:claude-opus-5-5: PMID:8581399 published 1995-01-01, before model cutoff 2026-06-01 |
| date_window | WARN | T833330003446 | GO:0050660 | GAF date 20170207 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T833330003446 | GO:0050660 | predicted before cutoff by IEA |
| reference_recency | WARN | T833330003446 | GO:0050660 | rawsci:claude-opus-5-5: PMID:25117543 published 2014-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330003446 | GO:0050660 | rawsci:gpt-6.2-sol: PMID:25117543 published 2014-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330003446 | GO:0050660 | rawsci:gemini-4-neon: PMID:25117543 published 2014-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330003446 | GO:0050660 | peptalk:claude-opus-5-5: PMID:25117543 published 2014-10-01, before model cutoff 2026-06-01 |
| date_window | WARN | T833330003446 | GO:0051539 | GAF date 20170207 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T833330003446 | GO:0051539 | predicted before cutoff by IEA |
| reference_recency | WARN | T833330003446 | GO:0051539 | rawsci:claude-opus-5-5: PMID:25117543 published 2014-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330003446 | GO:0051539 | rawsci:gpt-6.2-sol: PMID:25117543 published 2014-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330003446 | GO:0051539 | rawsci:gemini-4-neon: PMID:25117543 published 2014-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330003446 | GO:0051539 | peptalk:claude-opus-5-5: PMID:25117543 published 2014-10-01, before model cutoff 2026-06-01 |
| date_window | WARN | T833330003823 | GO:0001216 | GAF date 20161115 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T833330003823 | GO:0001216 | rawsci:claude-opus-5-5: PMID:27713734 published 2016-09-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330003823 | GO:0001216 | rawsci:gpt-6.2-sol: PMID:27713734 published 2016-09-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330003823 | GO:0001216 | rawsci:gemini-4-neon: PMID:27713734 published 2016-09-22, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330003823 | GO:0001216 | peptalk:claude-opus-5-5: PMID:27713734 published 2016-09-22, before model cutoff 2026-06-01 |
| date_window | WARN | T833330003842 | GO:0051539 | GAF date 20170207 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T833330003842 | GO:0051539 | predicted before cutoff by IEA |
| reference_recency | WARN | T833330003842 | GO:0051539 | rawsci:claude-opus-5-5: PMID:25117543 published 2014-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330003842 | GO:0051539 | rawsci:gpt-6.2-sol: PMID:25117543 published 2014-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330003842 | GO:0051539 | rawsci:gemini-4-neon: PMID:25117543 published 2014-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330003842 | GO:0051539 | peptalk:claude-opus-5-5: PMID:25117543 published 2014-10-01, before model cutoff 2026-06-01 |
| date_window | WARN | T833330004141 | GO:0071111 | GAF date 20151125 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T833330004141 | GO:0071111 | predicted before cutoff by IEA |
| reference_recency | WARN | T833330004141 | GO:0071111 | rawsci:claude-opus-5-5: PMID:26553851 published 2015-11-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330004141 | GO:0071111 | rawsci:gpt-6.2-sol: PMID:26553851 published 2015-11-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330004141 | GO:0071111 | rawsci:gemini-4-neon: PMID:26553851 published 2015-11-09, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330004141 | GO:0071111 | peptalk:claude-opus-5-5: PMID:26553851 published 2015-11-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330004425 | GO:0005515 | rawsci:claude-opus-5-5: PMID:15690043 published 2005-02-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330004425 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:15690043 published 2005-02-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330004425 | GO:0005515 | rawsci:gemini-4-neon: PMID:15690043 published 2005-02-03, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330004425 | GO:0005515 | peptalk:claude-opus-5-5: PMID:15690043 published 2005-02-03, before model cutoff 2026-06-01 |
| date_window | WARN | T833330004425 | GO:0022883 | GAF date 20160920 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T833330004425 | GO:0022883 | rawsci:claude-opus-5-5: PMID:12142406 published 2002-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330004425 | GO:0022883 | rawsci:gpt-6.2-sol: PMID:12142406 published 2002-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330004425 | GO:0022883 | rawsci:gemini-4-neon: PMID:12142406 published 2002-08-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330004425 | GO:0022883 | peptalk:claude-opus-5-5: PMID:12142406 published 2002-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330004427 | GO:0008270 | rawsci:claude-opus-5-5: PMID:17306297 published 2007-04-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330004427 | GO:0008270 | rawsci:gpt-6.2-sol: PMID:17306297 published 2007-04-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T833330004427 | GO:0008270 | rawsci:gemini-4-neon: PMID:17306297 published 2007-04-06, before model cutoff 2026-03-01 |
| reference_recency | WARN | T833330004427 | GO:0008270 | peptalk:claude-opus-5-5: PMID:17306297 published 2007-04-06, before model cutoff 2026-06-01 |
| date_window | WARN | T83550001279 | GO:0061676 | GAF date 20161010 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T83550001279 | GO:0061676 | rawsci:claude-opus-5-5: PMID:12695505 published 2003-07-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550001279 | GO:0061676 | rawsci:gpt-6.2-sol: PMID:12695505 published 2003-07-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550001279 | GO:0061676 | rawsci:gemini-4-neon: PMID:12695505 published 2003-07-25, before model cutoff 2026-03-01 |
| reference_recency | WARN | T83550001279 | GO:0061676 | peptalk:claude-opus-5-5: PMID:12695505 published 2003-07-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550001593 | GO:0042802 | rawsci:claude-opus-5-5: PMID:27619977 published 2016-09-13, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550001593 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:27619977 published 2016-09-13, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550001593 | GO:0042802 | rawsci:gemini-4-neon: PMID:27619977 published 2016-09-13, before model cutoff 2026-03-01 |
| reference_recency | WARN | T83550001593 | GO:0042802 | peptalk:claude-opus-5-5: PMID:27619977 published 2016-09-13, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T83550001980 | GO:0042802 | known on 1 PTHR22747:SF28 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T83550001980 | GO:0042802 | rawsci:claude-opus-5-5: PMID:15576029 published 2004-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550001980 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:15576029 published 2004-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550001980 | GO:0042802 | rawsci:gemini-4-neon: PMID:15576029 published 2004-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T83550001980 | GO:0042802 | peptalk:claude-opus-5-5: PMID:15576029 published 2004-12-01, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T83550002035 | GO:0005515 | known on 1 PTHR22747:SF14 homolog(s) (7 in the family) at baseline, all species checked |
| reference_recency | WARN | T83550002035 | GO:0005515 | rawsci:claude-opus-5-5: PMID:26051712 published 2015-07-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550002035 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:26051712 published 2015-07-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550002035 | GO:0005515 | rawsci:gemini-4-neon: PMID:26051712 published 2015-07-07, before model cutoff 2026-03-01 |
| reference_recency | WARN | T83550002035 | GO:0005515 | peptalk:claude-opus-5-5: PMID:26051712 published 2015-07-07, before model cutoff 2026-06-01 |
| date_window | WARN | T83550002035 | GO:0031491 | GAF date 20161010 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T83550002035 | GO:0031491 | rawsci:claude-opus-5-5: PMID:17510054 published 2007-07-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550002035 | GO:0031491 | rawsci:gpt-6.2-sol: PMID:17510054 published 2007-07-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550002035 | GO:0031491 | rawsci:gemini-4-neon: PMID:17510054 published 2007-07-20, before model cutoff 2026-03-01 |
| reference_recency | WARN | T83550002035 | GO:0031491 | peptalk:claude-opus-5-5: PMID:17510054 published 2007-07-20, before model cutoff 2026-06-01 |
| date_window | WARN | T83550002058 | GO:0003682 | GAF date 20160725 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T83550002058 | GO:0003682 | known on 2 PTHR14052:SF0 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T83550002058 | GO:0003682 | rawsci:claude-opus-5-5: PMID:11125146 published 2000-12-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550002058 | GO:0003682 | rawsci:gpt-6.2-sol: PMID:11125146 published 2000-12-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550002058 | GO:0003682 | rawsci:gemini-4-neon: PMID:11125146 published 2000-12-22, before model cutoff 2026-03-01 |
| reference_recency | WARN | T83550002058 | GO:0003682 | peptalk:claude-opus-5-5: PMID:11125146 published 2000-12-22, before model cutoff 2026-06-01 |
| date_window | WARN | T83550002320 | GO:0003727 | GAF date 20161014 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T83550002320 | GO:0003727 | known on 1 PTHR11208:SF125 homolog(s) (5 in the family) at baseline, all species checked |
| reference_recency | WARN | T83550002320 | GO:0003727 | rawsci:claude-opus-5-5: PMID:9303534 published 1997-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550002320 | GO:0003727 | rawsci:gpt-6.2-sol: PMID:9303534 published 1997-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550002320 | GO:0003727 | rawsci:gemini-4-neon: PMID:9303534 published 1997-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T83550002320 | GO:0003727 | peptalk:claude-opus-5-5: PMID:9303534 published 1997-09-01, before model cutoff 2026-06-01 |
| date_window | WARN | T83550002320 | GO:0008266 | GAF date 20161014 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T83550002320 | GO:0008266 | rawsci:claude-opus-5-5: PMID:9303534 published 1997-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550002320 | GO:0008266 | rawsci:gpt-6.2-sol: PMID:9303534 published 1997-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550002320 | GO:0008266 | rawsci:gemini-4-neon: PMID:9303534 published 1997-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T83550002320 | GO:0008266 | peptalk:claude-opus-5-5: PMID:9303534 published 1997-09-01, before model cutoff 2026-06-01 |
| date_window | WARN | T83550002320 | GO:0042803 | GAF date 20161014 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T83550002320 | GO:0042803 | rawsci:claude-opus-5-5: PMID:9303534 published 1997-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550002320 | GO:0042803 | rawsci:gpt-6.2-sol: PMID:9303534 published 1997-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550002320 | GO:0042803 | rawsci:gemini-4-neon: PMID:9303534 published 1997-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T83550002320 | GO:0042803 | peptalk:claude-opus-5-5: PMID:9303534 published 1997-09-01, before model cutoff 2026-06-01 |
| date_window | WARN | T83550003281 | GO:0003684 | GAF date 20160909 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T83550003281 | GO:0003684 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T83550003281 | GO:0003684 | known on 2 PTHR10142:SF0 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T83550003281 | GO:0003684 | rawsci:claude-opus-5-5: PMID:11420437 published 2001-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550003281 | GO:0003684 | rawsci:gpt-6.2-sol: PMID:11420437 published 2001-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550003281 | GO:0003684 | rawsci:gemini-4-neon: PMID:11420437 published 2001-07-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T83550003281 | GO:0003684 | peptalk:claude-opus-5-5: PMID:11420437 published 2001-07-01, before model cutoff 2026-06-01 |
| date_window | WARN | T83550003281 | GO:0003690 | GAF date 20160909 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T83550003281 | GO:0003690 | rawsci:claude-opus-5-5: PMID:11772010 published 2002-01-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550003281 | GO:0003690 | rawsci:gpt-6.2-sol: PMID:11772010 published 2002-01-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550003281 | GO:0003690 | rawsci:gemini-4-neon: PMID:11772010 published 2002-01-08, before model cutoff 2026-03-01 |
| reference_recency | WARN | T83550003281 | GO:0003690 | peptalk:claude-opus-5-5: PMID:11772010 published 2002-01-08, before model cutoff 2026-06-01 |
| date_window | WARN | T83550003281 | GO:0008270 | GAF date 20160909 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| homolog_leakage | WARN | T83550003281 | GO:0008270 | known on 1 PTHR10142:SF0 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T83550003281 | GO:0008270 | rawsci:claude-opus-5-5: PMID:9920741 published 1999-01-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550003281 | GO:0008270 | rawsci:gpt-6.2-sol: PMID:9920741 published 1999-01-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T83550003281 | GO:0008270 | rawsci:gemini-4-neon: PMID:9920741 published 1999-01-08, before model cutoff 2026-03-01 |
| reference_recency | WARN | T83550003281 | GO:0008270 | peptalk:claude-opus-5-5: PMID:9920741 published 1999-01-08, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T859620000051 | GO:0042802 | known on 2 PTHR10772:SF58 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T859620000051 | GO:0042802 | rawsci:claude-opus-5-5: PMID:11196647 published 2001-01-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T859620000051 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:11196647 published 2001-01-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T859620000051 | GO:0042802 | rawsci:gemini-4-neon: PMID:11196647 published 2001-01-11, before model cutoff 2026-03-01 |
| reference_recency | WARN | T859620000051 | GO:0042802 | peptalk:claude-opus-5-5: PMID:11196647 published 2001-01-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T859620000265 | GO:0042802 | rawsci:claude-opus-5-5: PMID:18647830 published 2008-07-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T859620000265 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:18647830 published 2008-07-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T859620000265 | GO:0042802 | rawsci:gemini-4-neon: PMID:18647830 published 2008-07-29, before model cutoff 2026-03-01 |
| reference_recency | WARN | T859620000265 | GO:0042802 | peptalk:claude-opus-5-5: PMID:18647830 published 2008-07-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000211 | GO:0008474 | rawsci:claude-opus-5-5: PMID:26701913 published 2015-12-23, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000211 | GO:0008474 | rawsci:gpt-6.2-sol: PMID:26701913 published 2015-12-23, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000211 | GO:0008474 | rawsci:gemini-4-neon: PMID:26701913 published 2015-12-23, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060000211 | GO:0008474 | peptalk:claude-opus-5-5: PMID:26701913 published 2015-12-23, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060000544 | GO:0016740 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060000544 | GO:0016740 | rawsci:claude-opus-5-5: PMID:14525949 published 2003-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000544 | GO:0016740 | rawsci:gpt-6.2-sol: PMID:14525949 published 2003-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000544 | GO:0016740 | rawsci:gemini-4-neon: PMID:14525949 published 2003-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060000544 | GO:0016740 | peptalk:claude-opus-5-5: PMID:14525949 published 2003-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000625 | GO:0008013 | rawsci:claude-opus-5-5: PMID:14595118 published 2004-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000625 | GO:0008013 | rawsci:gpt-6.2-sol: PMID:14595118 published 2004-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000625 | GO:0008013 | rawsci:gemini-4-neon: PMID:14595118 published 2004-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060000625 | GO:0008013 | peptalk:claude-opus-5-5: PMID:14595118 published 2004-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000625 | GO:0032403 | rawsci:claude-opus-5-5: PMID:14595118 published 2004-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000625 | GO:0032403 | rawsci:gpt-6.2-sol: PMID:14595118 published 2004-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000625 | GO:0032403 | rawsci:gemini-4-neon: PMID:14595118 published 2004-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060000625 | GO:0032403 | peptalk:claude-opus-5-5: PMID:14595118 published 2004-01-01, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T96060000639 | GO:0005515 | known on 1 PTHR35075:SF1 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T96060000639 | GO:0005515 | rawsci:claude-opus-5-5: PMID:12475942 published 2002-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000639 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:12475942 published 2002-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000639 | GO:0005515 | rawsci:gemini-4-neon: PMID:12475942 published 2002-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060000639 | GO:0005515 | peptalk:claude-opus-5-5: PMID:12475942 published 2002-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000639 | GO:0034237 | rawsci:claude-opus-5-5: PMID:12475942 published 2002-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000639 | GO:0034237 | rawsci:gpt-6.2-sol: PMID:12475942 published 2002-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000639 | GO:0034237 | rawsci:gemini-4-neon: PMID:12475942 published 2002-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060000639 | GO:0034237 | peptalk:claude-opus-5-5: PMID:12475942 published 2002-12-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060000768 | GO:0008233 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060000768 | GO:0008233 | rawsci:claude-opus-5-5: PMID:15972818 published 2005-08-26, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000768 | GO:0008233 | rawsci:gpt-6.2-sol: PMID:15972818 published 2005-08-26, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000768 | GO:0008233 | rawsci:gemini-4-neon: PMID:15972818 published 2005-08-26, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060000768 | GO:0008233 | peptalk:claude-opus-5-5: PMID:15972818 published 2005-08-26, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060000769 | GO:0008233 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060000769 | GO:0008233 | rawsci:claude-opus-5-5: PMID:15972818 published 2005-08-26, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000769 | GO:0008233 | rawsci:gpt-6.2-sol: PMID:15972818 published 2005-08-26, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000769 | GO:0008233 | rawsci:gemini-4-neon: PMID:15972818 published 2005-08-26, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060000769 | GO:0008233 | peptalk:claude-opus-5-5: PMID:15972818 published 2005-08-26, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000845 | GO:0005515 | rawsci:claude-opus-5-5: PMID:25737013 published 2015-03-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000845 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:25737013 published 2015-03-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000845 | GO:0005515 | rawsci:gemini-4-neon: PMID:25737013 published 2015-03-04, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060000845 | GO:0005515 | peptalk:claude-opus-5-5: PMID:25737013 published 2015-03-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000845 | GO:0016274 | rawsci:claude-opus-5-5: PMID:25737013 published 2015-03-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000845 | GO:0016274 | rawsci:gpt-6.2-sol: PMID:25737013 published 2015-03-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000845 | GO:0016274 | rawsci:gemini-4-neon: PMID:25737013 published 2015-03-04, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060000845 | GO:0016274 | peptalk:claude-opus-5-5: PMID:25737013 published 2015-03-04, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060000845 | GO:0016274 | protein name 'Protein arginine N-methyltransferase 9' shares ['arginine', 'methyltransferase', 'n'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T96060000845 | GO:0035243 | rawsci:claude-opus-5-5: PMID:25737013 published 2015-03-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000845 | GO:0035243 | rawsci:gpt-6.2-sol: PMID:25737013 published 2015-03-04, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060000845 | GO:0035243 | rawsci:gemini-4-neon: PMID:25737013 published 2015-03-04, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060000845 | GO:0035243 | peptalk:claude-opus-5-5: PMID:25737013 published 2015-03-04, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060000845 | GO:0035243 | protein name 'Protein arginine N-methyltransferase 9' shares ['arginine', 'methyltransferase', 'n'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T96060001139 | GO:0002039 | rawsci:claude-opus-5-5: PMID:17904127 published 2007-10-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001139 | GO:0002039 | rawsci:gpt-6.2-sol: PMID:17904127 published 2007-10-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001139 | GO:0002039 | rawsci:gemini-4-neon: PMID:17904127 published 2007-10-16, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060001139 | GO:0002039 | peptalk:claude-opus-5-5: PMID:17904127 published 2007-10-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001139 | GO:0050692 | rawsci:claude-opus-5-5: PMID:17904127 published 2007-10-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001139 | GO:0050692 | rawsci:gpt-6.2-sol: PMID:17904127 published 2007-10-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001139 | GO:0050692 | rawsci:gemini-4-neon: PMID:17904127 published 2007-10-16, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060001139 | GO:0050692 | peptalk:claude-opus-5-5: PMID:17904127 published 2007-10-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001212 | GO:0005515 | rawsci:claude-opus-5-5: PMID:16325183 published 2005-12-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001212 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:16325183 published 2005-12-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001212 | GO:0005515 | rawsci:gemini-4-neon: PMID:16325183 published 2005-12-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060001212 | GO:0005515 | peptalk:claude-opus-5-5: PMID:16325183 published 2005-12-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001212 | GO:0061630 | rawsci:claude-opus-5-5: PMID:16325183 published 2005-12-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001212 | GO:0061630 | rawsci:gpt-6.2-sol: PMID:16325183 published 2005-12-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001212 | GO:0061630 | rawsci:gemini-4-neon: PMID:16325183 published 2005-12-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060001212 | GO:0061630 | peptalk:claude-opus-5-5: PMID:16325183 published 2005-12-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001440 | GO:0005184 | rawsci:claude-opus-5-5: PMID:20233222 published 2010-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001440 | GO:0005184 | rawsci:gpt-6.2-sol: PMID:20233222 published 2010-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001440 | GO:0005184 | rawsci:gemini-4-neon: PMID:20233222 published 2010-04-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060001440 | GO:0005184 | peptalk:claude-opus-5-5: PMID:20233222 published 2010-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001550 | GO:0005102 | rawsci:claude-opus-5-5: PMID:11782428 published 2002-01-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001550 | GO:0005102 | rawsci:gpt-6.2-sol: PMID:11782428 published 2002-01-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001550 | GO:0005102 | rawsci:gemini-4-neon: PMID:11782428 published 2002-01-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060001550 | GO:0005102 | peptalk:claude-opus-5-5: PMID:11782428 published 2002-01-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001550 | GO:1990782 | rawsci:claude-opus-5-5: PMID:11782428 published 2002-01-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001550 | GO:1990782 | rawsci:gpt-6.2-sol: PMID:11782428 published 2002-01-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001550 | GO:1990782 | rawsci:gemini-4-neon: PMID:11782428 published 2002-01-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060001550 | GO:1990782 | peptalk:claude-opus-5-5: PMID:11782428 published 2002-01-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001643 | GO:0042826 | rawsci:claude-opus-5-5: PMID:27512957 published 2016-08-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001643 | GO:0042826 | rawsci:gpt-6.2-sol: PMID:27512957 published 2016-08-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001643 | GO:0042826 | rawsci:gemini-4-neon: PMID:27512957 published 2016-08-11, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060001643 | GO:0042826 | peptalk:claude-opus-5-5: PMID:27512957 published 2016-08-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001643 | GO:0043014 | rawsci:claude-opus-5-5: PMID:27512957 published 2016-08-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001643 | GO:0043014 | rawsci:gpt-6.2-sol: PMID:27512957 published 2016-08-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001643 | GO:0043014 | rawsci:gemini-4-neon: PMID:27512957 published 2016-08-11, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060001643 | GO:0043014 | peptalk:claude-opus-5-5: PMID:27512957 published 2016-08-11, before model cutoff 2026-06-01 |
| date_window | WARN | T96060001649 | GO:0000166 | GAF date 20170110 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T96060001649 | GO:0000166 | rawsci:claude-opus-5-5: PMID:12198488 published 2002-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001649 | GO:0000166 | rawsci:gpt-6.2-sol: PMID:12198488 published 2002-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001649 | GO:0000166 | rawsci:gemini-4-neon: PMID:12198488 published 2002-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060001649 | GO:0000166 | peptalk:claude-opus-5-5: PMID:12198488 published 2002-09-01, before model cutoff 2026-06-01 |
| date_window | WARN | T96060001649 | GO:0003823 | GAF date 20170110 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T96060001649 | GO:0003823 | rawsci:claude-opus-5-5: PMID:12198488 published 2002-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001649 | GO:0003823 | rawsci:gpt-6.2-sol: PMID:12198488 published 2002-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001649 | GO:0003823 | rawsci:gemini-4-neon: PMID:12198488 published 2002-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060001649 | GO:0003823 | peptalk:claude-opus-5-5: PMID:12198488 published 2002-09-01, before model cutoff 2026-06-01 |
| date_window | WARN | T96060001649 | GO:0030145 | GAF date 20170110 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T96060001649 | GO:0030145 | rawsci:claude-opus-5-5: PMID:12198488 published 2002-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001649 | GO:0030145 | rawsci:gpt-6.2-sol: PMID:12198488 published 2002-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001649 | GO:0030145 | rawsci:gemini-4-neon: PMID:12198488 published 2002-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060001649 | GO:0030145 | peptalk:claude-opus-5-5: PMID:12198488 published 2002-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:0001972 | rawsci:claude-opus-5-5: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:0001972 | rawsci:gpt-6.2-sol: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:0001972 | rawsci:gemini-4-neon: PMID:27059013 published 2016-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060001910 | GO:0001972 | peptalk:claude-opus-5-5: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:0005502 | rawsci:claude-opus-5-5: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:0005502 | rawsci:gpt-6.2-sol: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:0005502 | rawsci:gemini-4-neon: PMID:27059013 published 2016-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060001910 | GO:0005502 | peptalk:claude-opus-5-5: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:0005503 | rawsci:claude-opus-5-5: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:0005503 | rawsci:gpt-6.2-sol: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:0005503 | rawsci:gemini-4-neon: PMID:27059013 published 2016-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060001910 | GO:0005503 | peptalk:claude-opus-5-5: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:0061896 | rawsci:claude-opus-5-5: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:0061896 | rawsci:gpt-6.2-sol: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:0061896 | rawsci:gemini-4-neon: PMID:27059013 published 2016-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060001910 | GO:0061896 | peptalk:claude-opus-5-5: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:0061897 | rawsci:claude-opus-5-5: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:0061897 | rawsci:gpt-6.2-sol: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:0061897 | rawsci:gemini-4-neon: PMID:27059013 published 2016-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060001910 | GO:0061897 | peptalk:claude-opus-5-5: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:0061898 | rawsci:claude-opus-5-5: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:0061898 | rawsci:gpt-6.2-sol: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:0061898 | rawsci:gemini-4-neon: PMID:27059013 published 2016-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060001910 | GO:0061898 | peptalk:claude-opus-5-5: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:0061899 | rawsci:claude-opus-5-5: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:0061899 | rawsci:gpt-6.2-sol: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:0061899 | rawsci:gemini-4-neon: PMID:27059013 published 2016-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060001910 | GO:0061899 | peptalk:claude-opus-5-5: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:1904768 | rawsci:claude-opus-5-5: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:1904768 | rawsci:gpt-6.2-sol: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001910 | GO:1904768 | rawsci:gemini-4-neon: PMID:27059013 published 2016-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060001910 | GO:1904768 | peptalk:claude-opus-5-5: PMID:27059013 published 2016-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001914 | GO:0005548 | rawsci:claude-opus-5-5: PMID:28209843 published 2017-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001914 | GO:0005548 | rawsci:gpt-6.2-sol: PMID:28209843 published 2017-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001914 | GO:0005548 | rawsci:gemini-4-neon: PMID:28209843 published 2017-02-17, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060001914 | GO:0005548 | peptalk:claude-opus-5-5: PMID:28209843 published 2017-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001914 | GO:0008526 | rawsci:claude-opus-5-5: PMID:28209843 published 2017-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001914 | GO:0008526 | rawsci:gpt-6.2-sol: PMID:28209843 published 2017-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001914 | GO:0008526 | rawsci:gemini-4-neon: PMID:28209843 published 2017-02-17, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060001914 | GO:0008526 | peptalk:claude-opus-5-5: PMID:28209843 published 2017-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001914 | GO:0035091 | rawsci:claude-opus-5-5: PMID:28209843 published 2017-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001914 | GO:0035091 | rawsci:gpt-6.2-sol: PMID:28209843 published 2017-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060001914 | GO:0035091 | rawsci:gemini-4-neon: PMID:28209843 published 2017-02-17, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060001914 | GO:0035091 | peptalk:claude-opus-5-5: PMID:28209843 published 2017-02-17, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060002144 | GO:0004869 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060002144 | GO:0004869 | rawsci:claude-opus-5-5: PMID:16920334 published 2006-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002144 | GO:0004869 | rawsci:gpt-6.2-sol: PMID:16920334 published 2006-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002144 | GO:0004869 | rawsci:gemini-4-neon: PMID:16920334 published 2006-08-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060002144 | GO:0004869 | peptalk:claude-opus-5-5: PMID:16920334 published 2006-08-01, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T96060002144 | GO:0005515 | known on 4 PTHR47901:SF3 homolog(s) (13 in the family) at baseline, all species checked |
| reference_recency | WARN | T96060002144 | GO:0005515 | rawsci:claude-opus-5-5: PMID:11536016 published 2001-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002144 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:11536016 published 2001-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002144 | GO:0005515 | rawsci:gemini-4-neon: PMID:11536016 published 2001-06-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060002144 | GO:0005515 | peptalk:claude-opus-5-5: PMID:11536016 published 2001-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002144 | GO:0019900 | rawsci:claude-opus-5-5: PMID:11536016 published 2001-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002144 | GO:0019900 | rawsci:gpt-6.2-sol: PMID:11536016 published 2001-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002144 | GO:0019900 | rawsci:gemini-4-neon: PMID:11536016 published 2001-06-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060002144 | GO:0019900 | peptalk:claude-opus-5-5: PMID:11536016 published 2001-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002144 | GO:0042802 | rawsci:claude-opus-5-5: PMID:11432859 published 2001-09-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002144 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:11432859 published 2001-09-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002144 | GO:0042802 | rawsci:gemini-4-neon: PMID:11432859 published 2001-09-14, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060002144 | GO:0042802 | peptalk:claude-opus-5-5: PMID:11432859 published 2001-09-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002144 | GO:0050700 | rawsci:claude-opus-5-5: PMID:11821383 published 2002-04-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002144 | GO:0050700 | rawsci:gpt-6.2-sol: PMID:11821383 published 2002-04-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002144 | GO:0050700 | rawsci:gemini-4-neon: PMID:11821383 published 2002-04-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060002144 | GO:0050700 | peptalk:claude-opus-5-5: PMID:11821383 published 2002-04-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002144 | GO:0089720 | rawsci:claude-opus-5-5: PMID:11536016 published 2001-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002144 | GO:0089720 | rawsci:gpt-6.2-sol: PMID:11536016 published 2001-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002144 | GO:0089720 | rawsci:gemini-4-neon: PMID:11536016 published 2001-06-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060002144 | GO:0089720 | peptalk:claude-opus-5-5: PMID:11536016 published 2001-06-01, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T96060002145 | GO:0005515 | known on 4 PTHR47901:SF3 homolog(s) (13 in the family) at baseline, all species checked |
| reference_recency | WARN | T96060002145 | GO:0005515 | rawsci:claude-opus-5-5: PMID:15383541 published 2004-12-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002145 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:15383541 published 2004-12-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002145 | GO:0005515 | rawsci:gemini-4-neon: PMID:15383541 published 2004-12-10, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060002145 | GO:0005515 | peptalk:claude-opus-5-5: PMID:15383541 published 2004-12-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002145 | GO:0042802 | rawsci:claude-opus-5-5: PMID:15383541 published 2004-12-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002145 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:15383541 published 2004-12-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002145 | GO:0042802 | rawsci:gemini-4-neon: PMID:15383541 published 2004-12-10, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060002145 | GO:0042802 | peptalk:claude-opus-5-5: PMID:15383541 published 2004-12-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002145 | GO:0089720 | rawsci:claude-opus-5-5: PMID:15383541 published 2004-12-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002145 | GO:0089720 | rawsci:gpt-6.2-sol: PMID:15383541 published 2004-12-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002145 | GO:0089720 | rawsci:gemini-4-neon: PMID:15383541 published 2004-12-10, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060002145 | GO:0089720 | peptalk:claude-opus-5-5: PMID:15383541 published 2004-12-10, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T96060002146 | GO:0005515 | known on 4 PTHR47901:SF3 homolog(s) (13 in the family) at baseline, all species checked |
| reference_recency | WARN | T96060002146 | GO:0005515 | rawsci:claude-opus-5-5: PMID:11536016 published 2001-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002146 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:11536016 published 2001-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002146 | GO:0005515 | rawsci:gemini-4-neon: PMID:11536016 published 2001-06-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060002146 | GO:0005515 | peptalk:claude-opus-5-5: PMID:11536016 published 2001-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002146 | GO:0050700 | rawsci:claude-opus-5-5: PMID:11821383 published 2002-04-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002146 | GO:0050700 | rawsci:gpt-6.2-sol: PMID:11821383 published 2002-04-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002146 | GO:0050700 | rawsci:gemini-4-neon: PMID:11821383 published 2002-04-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060002146 | GO:0050700 | peptalk:claude-opus-5-5: PMID:11821383 published 2002-04-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002146 | GO:0089720 | rawsci:claude-opus-5-5: PMID:11536016 published 2001-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002146 | GO:0089720 | rawsci:gpt-6.2-sol: PMID:11536016 published 2001-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002146 | GO:0089720 | rawsci:gemini-4-neon: PMID:11536016 published 2001-06-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060002146 | GO:0089720 | peptalk:claude-opus-5-5: PMID:11536016 published 2001-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002166 | GO:0047186 | rawsci:claude-opus-5-5: PMID:26169044 published 2015-07-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002166 | GO:0047186 | rawsci:gpt-6.2-sol: PMID:26169044 published 2015-07-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002166 | GO:0047186 | rawsci:gemini-4-neon: PMID:26169044 published 2015-07-14, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060002166 | GO:0047186 | peptalk:claude-opus-5-5: PMID:26169044 published 2015-07-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002806 | GO:0046848 | rawsci:claude-opus-5-5: PMID:19393626 published 2009-06-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002806 | GO:0046848 | rawsci:gpt-6.2-sol: PMID:19393626 published 2009-06-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002806 | GO:0046848 | rawsci:gemini-4-neon: PMID:19393626 published 2009-06-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060002806 | GO:0046848 | peptalk:claude-opus-5-5: PMID:19393626 published 2009-06-19, before model cutoff 2026-06-01 |
| novelty | FAIL | T96060002951 | GO:0005179 | already known at baseline from 1 row(s) |
| date_window | WARN | T96060002951 | GO:0005179 | GAF date 20170201 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T96060002951 | GO:0005179 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T96060002951 | GO:0005179 | known on 3 PTHR11515:SF25 homolog(s) (10 in the family) at baseline, all species checked |
| near_duplicate | WARN | T96060002951 | GO:0005179 | closest baseline term GO:0005179 hormone activity (Lin 1.00) |
| reference_recency | WARN | T96060002951 | GO:0005179 | rawsci:claude-opus-5-5: PMID:6690982 published 1984-01-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002951 | GO:0005179 | rawsci:gpt-6.2-sol: PMID:6690982 published 1984-01-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060002951 | GO:0005179 | rawsci:gemini-4-neon: PMID:6690982 published 1984-01-05, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060002951 | GO:0005179 | peptalk:claude-opus-5-5: PMID:6690982 published 1984-01-05, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060003191 | GO:0008427 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T96060003191 | GO:0008427 | known on 1 PTHR31007:SF3 homolog(s) (3 in the family) at baseline, all species checked |
| reference_recency | WARN | T96060003191 | GO:0008427 | rawsci:claude-opus-5-5: PMID:18305109 published 2008-04-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003191 | GO:0008427 | rawsci:gpt-6.2-sol: PMID:18305109 published 2008-04-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003191 | GO:0008427 | rawsci:gemini-4-neon: PMID:18305109 published 2008-04-25, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060003191 | GO:0008427 | peptalk:claude-opus-5-5: PMID:18305109 published 2008-04-25, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060003191 | GO:0008427 | protein name 'Calcium/calmodulin-dependent protein kinase II inhibitor 1' shares ['calcium', 'dependent', 'inhibitor', 'kinase'] with the target label (FULL-header conditions) |
| prior_prediction | WARN | T96060003191 | GO:0019901 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T96060003191 | GO:0019901 | known on 1 PTHR31007:SF3 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T96060003191 | GO:0019901 | rawsci:claude-opus-5-5: PMID:18305109 published 2008-04-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003191 | GO:0019901 | rawsci:gpt-6.2-sol: PMID:18305109 published 2008-04-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003191 | GO:0019901 | rawsci:gemini-4-neon: PMID:18305109 published 2008-04-25, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060003191 | GO:0019901 | peptalk:claude-opus-5-5: PMID:18305109 published 2008-04-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003236 | GO:0019903 | rawsci:claude-opus-5-5: PMID:17562706 published 2007-08-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003236 | GO:0019903 | rawsci:gpt-6.2-sol: PMID:17562706 published 2007-08-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003236 | GO:0019903 | rawsci:gemini-4-neon: PMID:17562706 published 2007-08-03, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060003236 | GO:0019903 | peptalk:claude-opus-5-5: PMID:17562706 published 2007-08-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003236 | GO:0030547 | rawsci:claude-opus-5-5: PMID:17562706 published 2007-08-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003236 | GO:0030547 | rawsci:gpt-6.2-sol: PMID:17562706 published 2007-08-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003236 | GO:0030547 | rawsci:gemini-4-neon: PMID:17562706 published 2007-08-03, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060003236 | GO:0030547 | peptalk:claude-opus-5-5: PMID:17562706 published 2007-08-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003308 | GO:0001618 | rawsci:claude-opus-5-5: PMID:20375010 published 2010-07-02, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003308 | GO:0001618 | rawsci:gpt-6.2-sol: PMID:20375010 published 2010-07-02, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003308 | GO:0001618 | rawsci:gemini-4-neon: PMID:20375010 published 2010-07-02, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060003308 | GO:0001618 | peptalk:claude-opus-5-5: PMID:20375010 published 2010-07-02, before model cutoff 2026-06-01 |
| review_agreement | WARN | T96060003308 | GO:0005515 | review contests the target (REMOVE) |
| prior_prediction | WARN | T96060003308 | GO:0005515 | predicted before cutoff by ISS |
| reference_recency | WARN | T96060003308 | GO:0005515 | rawsci:claude-opus-5-5: PMID:20375010 published 2010-07-02, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003308 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:20375010 published 2010-07-02, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003308 | GO:0005515 | rawsci:gemini-4-neon: PMID:20375010 published 2010-07-02, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060003308 | GO:0005515 | peptalk:claude-opus-5-5: PMID:20375010 published 2010-07-02, before model cutoff 2026-06-01 |
| review_agreement | WARN | T96060003618 | GO:0005515 | review contests the target (MARK_AS_OVER_ANNOTATED) |
| reference_recency | WARN | T96060003618 | GO:0005515 | rawsci:claude-opus-5-5: PMID:25152161 published 2014-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003618 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:25152161 published 2014-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003618 | GO:0005515 | rawsci:gemini-4-neon: PMID:25152161 published 2014-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060003618 | GO:0005515 | peptalk:claude-opus-5-5: PMID:25152161 published 2014-11-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060003618 | GO:0102005 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060003618 | GO:0102005 | rawsci:claude-opus-5-5: PMID:25152161 published 2014-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003618 | GO:0102005 | rawsci:gpt-6.2-sol: PMID:25152161 published 2014-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003618 | GO:0102005 | rawsci:gemini-4-neon: PMID:25152161 published 2014-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060003618 | GO:0102005 | peptalk:claude-opus-5-5: PMID:25152161 published 2014-11-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060003618 | GO:0102005 | protein name '2-methoxy-6-polyprenyl-1,4-benzoquinol methylase, mitochondrial' shares ['1', '2', '4', '6', 'methoxy', 'methylase'] with the target label (FULL-header conditions) |
| present_in_current | FAIL | T96060003727 | GO:0052869 | term not on this protein in current release |
| reference_recency | WARN | T96060003727 | GO:0102116 | rawsci:claude-opus-5-5: PMID:10860550 published 2000-06-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003727 | GO:0102116 | rawsci:gpt-6.2-sol: PMID:10860550 published 2000-06-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003727 | GO:0102116 | rawsci:gemini-4-neon: PMID:10860550 published 2000-06-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060003727 | GO:0102116 | peptalk:claude-opus-5-5: PMID:10860550 published 2000-06-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003727 | GO:0103002 | rawsci:claude-opus-5-5: PMID:10860550 published 2000-06-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003727 | GO:0103002 | rawsci:gpt-6.2-sol: PMID:10860550 published 2000-06-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003727 | GO:0103002 | rawsci:gemini-4-neon: PMID:10860550 published 2000-06-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060003727 | GO:0103002 | peptalk:claude-opus-5-5: PMID:10860550 published 2000-06-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003842 | GO:0051018 | rawsci:claude-opus-5-5: PMID:25097019 published 2015-01-13, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003842 | GO:0051018 | rawsci:gpt-6.2-sol: PMID:25097019 published 2015-01-13, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060003842 | GO:0051018 | rawsci:gemini-4-neon: PMID:25097019 published 2015-01-13, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060003842 | GO:0051018 | peptalk:claude-opus-5-5: PMID:25097019 published 2015-01-13, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060003842 | GO:0051018 | protein name 'Very large A-kinase anchor protein' shares ['a', 'kinase'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T96060004189 | GO:0005243 | rawsci:claude-opus-5-5: PMID:12064583 published 2001-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004189 | GO:0005243 | rawsci:gpt-6.2-sol: PMID:12064583 published 2001-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004189 | GO:0005243 | rawsci:gemini-4-neon: PMID:12064583 published 2001-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060004189 | GO:0005243 | peptalk:claude-opus-5-5: PMID:12064583 published 2001-01-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060004189 | GO:0005243 | protein name 'Gap junction beta-7 protein' shares ['gap', 'junction'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T96060004207 | GO:1903763 | rawsci:claude-opus-5-5: PMID:17344063 published 2007-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004207 | GO:1903763 | rawsci:gpt-6.2-sol: PMID:17344063 published 2007-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004207 | GO:1903763 | rawsci:gemini-4-neon: PMID:17344063 published 2007-04-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060004207 | GO:1903763 | peptalk:claude-opus-5-5: PMID:17344063 published 2007-04-01, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T96060004258 | GO:0042056 | known on 1 PTHR20515:SF0 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T96060004258 | GO:0042056 | rawsci:claude-opus-5-5: PMID:11481241 published 2001-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004258 | GO:0042056 | rawsci:gpt-6.2-sol: PMID:11481241 published 2001-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004258 | GO:0042056 | rawsci:gemini-4-neon: PMID:11481241 published 2001-08-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060004258 | GO:0042056 | peptalk:claude-opus-5-5: PMID:11481241 published 2001-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004260 | GO:0001530 | rawsci:claude-opus-5-5: PMID:24189797 published 2014-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004260 | GO:0001530 | rawsci:gpt-6.2-sol: PMID:24189797 published 2014-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004260 | GO:0001530 | rawsci:gemini-4-neon: PMID:24189797 published 2014-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060004260 | GO:0001530 | peptalk:claude-opus-5-5: PMID:24189797 published 2014-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004260 | GO:0005515 | rawsci:claude-opus-5-5: PMID:23938203 published 2013-11-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004260 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:23938203 published 2013-11-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004260 | GO:0005515 | rawsci:gemini-4-neon: PMID:23938203 published 2013-11-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060004260 | GO:0005515 | peptalk:claude-opus-5-5: PMID:23938203 published 2013-11-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004260 | GO:0008201 | rawsci:claude-opus-5-5: PMID:24189797 published 2014-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004260 | GO:0008201 | rawsci:gpt-6.2-sol: PMID:24189797 published 2014-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004260 | GO:0008201 | rawsci:gemini-4-neon: PMID:24189797 published 2014-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060004260 | GO:0008201 | peptalk:claude-opus-5-5: PMID:24189797 published 2014-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004260 | GO:0031727 | rawsci:claude-opus-5-5: PMID:23938203 published 2013-11-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004260 | GO:0031727 | rawsci:gpt-6.2-sol: PMID:23938203 published 2013-11-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004260 | GO:0031727 | rawsci:gemini-4-neon: PMID:23938203 published 2013-11-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060004260 | GO:0031727 | peptalk:claude-opus-5-5: PMID:23938203 published 2013-11-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004321 | GO:0001530 | rawsci:claude-opus-5-5: PMID:24449502 published 2014-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004321 | GO:0001530 | rawsci:gpt-6.2-sol: PMID:24449502 published 2014-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004321 | GO:0001530 | rawsci:gemini-4-neon: PMID:24449502 published 2014-04-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060004321 | GO:0001530 | peptalk:claude-opus-5-5: PMID:24449502 published 2014-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004404 | GO:0005515 | rawsci:claude-opus-5-5: PMID:27782195 published 2016-10-26, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004404 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:27782195 published 2016-10-26, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004404 | GO:0005515 | rawsci:gemini-4-neon: PMID:27782195 published 2016-10-26, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060004404 | GO:0005515 | peptalk:claude-opus-5-5: PMID:27782195 published 2016-10-26, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004404 | GO:0061630 | rawsci:claude-opus-5-5: PMID:27782195 published 2016-10-26, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004404 | GO:0061630 | rawsci:gpt-6.2-sol: PMID:27782195 published 2016-10-26, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004404 | GO:0061630 | rawsci:gemini-4-neon: PMID:27782195 published 2016-10-26, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060004404 | GO:0061630 | peptalk:claude-opus-5-5: PMID:27782195 published 2016-10-26, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060004404 | GO:0061630 | protein name 'E3 ubiquitin-protein ligase DCST1' shares ['ligase', 'ubiquitin'] with the target label (FULL-header conditions) |
| homolog_leakage | WARN | T96060004525 | GO:0005515 | known on 1 PTHR13374:SF3 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T96060004525 | GO:0005515 | rawsci:claude-opus-5-5: PMID:14739464 published 2004-02-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004525 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:14739464 published 2004-02-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004525 | GO:0005515 | rawsci:gemini-4-neon: PMID:14739464 published 2004-02-27, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060004525 | GO:0005515 | peptalk:claude-opus-5-5: PMID:14739464 published 2004-02-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004525 | GO:0031625 | rawsci:claude-opus-5-5: PMID:14739464 published 2004-02-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004525 | GO:0031625 | rawsci:gpt-6.2-sol: PMID:14739464 published 2004-02-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004525 | GO:0031625 | rawsci:gemini-4-neon: PMID:14739464 published 2004-02-27, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060004525 | GO:0031625 | peptalk:claude-opus-5-5: PMID:14739464 published 2004-02-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004525 | GO:0032403 | rawsci:claude-opus-5-5: PMID:14739464 published 2004-02-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004525 | GO:0032403 | rawsci:gpt-6.2-sol: PMID:14739464 published 2004-02-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004525 | GO:0032403 | rawsci:gemini-4-neon: PMID:14739464 published 2004-02-27, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060004525 | GO:0032403 | peptalk:claude-opus-5-5: PMID:14739464 published 2004-02-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004525 | GO:1990756 | rawsci:claude-opus-5-5: PMID:14739464 published 2004-02-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004525 | GO:1990756 | rawsci:gpt-6.2-sol: PMID:14739464 published 2004-02-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004525 | GO:1990756 | rawsci:gemini-4-neon: PMID:14739464 published 2004-02-27, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060004525 | GO:1990756 | peptalk:claude-opus-5-5: PMID:14739464 published 2004-02-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004575 | GO:0000253 | rawsci:claude-opus-5-5: PMID:26920053 published 2016-03-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004575 | GO:0000253 | rawsci:gpt-6.2-sol: PMID:26920053 published 2016-03-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004575 | GO:0000253 | rawsci:gemini-4-neon: PMID:26920053 published 2016-03-25, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060004575 | GO:0000253 | peptalk:claude-opus-5-5: PMID:26920053 published 2016-03-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004575 | GO:0004303 | rawsci:claude-opus-5-5: PMID:26920053 published 2016-03-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004575 | GO:0004303 | rawsci:gpt-6.2-sol: PMID:26920053 published 2016-03-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004575 | GO:0004303 | rawsci:gemini-4-neon: PMID:26920053 published 2016-03-25, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060004575 | GO:0004303 | peptalk:claude-opus-5-5: PMID:26920053 published 2016-03-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004575 | GO:0072555 | rawsci:claude-opus-5-5: PMID:26920053 published 2016-03-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004575 | GO:0072555 | rawsci:gpt-6.2-sol: PMID:26920053 published 2016-03-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004575 | GO:0072555 | rawsci:gemini-4-neon: PMID:26920053 published 2016-03-25, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060004575 | GO:0072555 | peptalk:claude-opus-5-5: PMID:26920053 published 2016-03-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004575 | GO:0072582 | rawsci:claude-opus-5-5: PMID:26920053 published 2016-03-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004575 | GO:0072582 | rawsci:gpt-6.2-sol: PMID:26920053 published 2016-03-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004575 | GO:0072582 | rawsci:gemini-4-neon: PMID:26920053 published 2016-03-25, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060004575 | GO:0072582 | peptalk:claude-opus-5-5: PMID:26920053 published 2016-03-25, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060004927 | GO:0008138 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060004927 | GO:0008138 | rawsci:claude-opus-5-5: PMID:17498703 published 2007-05-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004927 | GO:0008138 | rawsci:gpt-6.2-sol: PMID:17498703 published 2007-05-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004927 | GO:0008138 | rawsci:gemini-4-neon: PMID:17498703 published 2007-05-29, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060004927 | GO:0008138 | peptalk:claude-opus-5-5: PMID:17498703 published 2007-05-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004927 | GO:0042803 | rawsci:claude-opus-5-5: PMID:21543850 published 2011-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004927 | GO:0042803 | rawsci:gpt-6.2-sol: PMID:21543850 published 2011-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060004927 | GO:0042803 | rawsci:gemini-4-neon: PMID:21543850 published 2011-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060004927 | GO:0042803 | peptalk:claude-opus-5-5: PMID:21543850 published 2011-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060005169 | GO:0005515 | rawsci:claude-opus-5-5: PMID:15970276 published 2005-08-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060005169 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:15970276 published 2005-08-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060005169 | GO:0005515 | rawsci:gemini-4-neon: PMID:15970276 published 2005-08-05, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060005169 | GO:0005515 | peptalk:claude-opus-5-5: PMID:15970276 published 2005-08-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060005169 | GO:0042802 | rawsci:claude-opus-5-5: PMID:15970276 published 2005-08-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060005169 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:15970276 published 2005-08-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060005169 | GO:0042802 | rawsci:gemini-4-neon: PMID:15970276 published 2005-08-05, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060005169 | GO:0042802 | peptalk:claude-opus-5-5: PMID:15970276 published 2005-08-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060005363 | GO:0004301 | rawsci:claude-opus-5-5: PMID:22798687 published 2012-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060005363 | GO:0004301 | rawsci:gpt-6.2-sol: PMID:22798687 published 2012-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060005363 | GO:0004301 | rawsci:gemini-4-neon: PMID:22798687 published 2012-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060005363 | GO:0004301 | peptalk:claude-opus-5-5: PMID:22798687 published 2012-10-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060005363 | GO:0004301 | protein name 'Epoxide hydrolase 3' shares ['epoxide', 'hydrolase'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T96060005380 | GO:0019901 | rawsci:claude-opus-5-5: PMID:20873783 published 2010-12-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060005380 | GO:0019901 | rawsci:gpt-6.2-sol: PMID:20873783 published 2010-12-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060005380 | GO:0019901 | rawsci:gemini-4-neon: PMID:20873783 published 2010-12-03, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060005380 | GO:0019901 | peptalk:claude-opus-5-5: PMID:20873783 published 2010-12-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060005449 | GO:0005515 | rawsci:claude-opus-5-5: PMID:14565974 published 2004-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060005449 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:14565974 published 2004-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060005449 | GO:0005515 | rawsci:gemini-4-neon: PMID:14565974 published 2004-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060005449 | GO:0005515 | peptalk:claude-opus-5-5: PMID:14565974 published 2004-01-01, before model cutoff 2026-06-01 |
| present_in_current | FAIL | T96060005449 | GO:0030676 | term not on this protein in current release |
| present_in_current | FAIL | T96060005449 | GO:0051015 | term not on this protein in current release |
| reference_recency | WARN | T96060005496 | GO:0008201 | rawsci:claude-opus-5-5: PMID:19470522 published 2009-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060005496 | GO:0008201 | rawsci:gpt-6.2-sol: PMID:19470522 published 2009-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060005496 | GO:0008201 | rawsci:gemini-4-neon: PMID:19470522 published 2009-09-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060005496 | GO:0008201 | peptalk:claude-opus-5-5: PMID:19470522 published 2009-09-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006047 | GO:0019900 | rawsci:claude-opus-5-5: PMID:19843936 published 2009-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006047 | GO:0019900 | rawsci:gpt-6.2-sol: PMID:19843936 published 2009-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006047 | GO:0019900 | rawsci:gemini-4-neon: PMID:19843936 published 2009-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060006047 | GO:0019900 | peptalk:claude-opus-5-5: PMID:19843936 published 2009-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006047 | GO:0019902 | rawsci:claude-opus-5-5: PMID:19843936 published 2009-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006047 | GO:0019902 | rawsci:gpt-6.2-sol: PMID:19843936 published 2009-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006047 | GO:0019902 | rawsci:gemini-4-neon: PMID:19843936 published 2009-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060006047 | GO:0019902 | peptalk:claude-opus-5-5: PMID:19843936 published 2009-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006134 | GO:0005515 | rawsci:claude-opus-5-5: PMID:23487775 published 2013-03-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006134 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:23487775 published 2013-03-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006134 | GO:0005515 | rawsci:gemini-4-neon: PMID:23487775 published 2013-03-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060006134 | GO:0005515 | peptalk:claude-opus-5-5: PMID:23487775 published 2013-03-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006134 | GO:0042803 | rawsci:claude-opus-5-5: PMID:23487775 published 2013-03-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006134 | GO:0042803 | rawsci:gpt-6.2-sol: PMID:23487775 published 2013-03-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006134 | GO:0042803 | rawsci:gemini-4-neon: PMID:23487775 published 2013-03-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060006134 | GO:0042803 | peptalk:claude-opus-5-5: PMID:23487775 published 2013-03-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006134 | GO:0046982 | rawsci:claude-opus-5-5: PMID:23487775 published 2013-03-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006134 | GO:0046982 | rawsci:gpt-6.2-sol: PMID:23487775 published 2013-03-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006134 | GO:0046982 | rawsci:gemini-4-neon: PMID:23487775 published 2013-03-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060006134 | GO:0046982 | peptalk:claude-opus-5-5: PMID:23487775 published 2013-03-19, before model cutoff 2026-06-01 |
| novelty | FAIL | T96060006137 | GO:0005515 | already known at baseline from 2 row(s) |
| near_duplicate | WARN | T96060006137 | GO:0005515 | closest baseline term GO:0005515 protein binding (Lin 1.00) |
| reference_recency | WARN | T96060006137 | GO:0005515 | rawsci:claude-opus-5-5: PMID:23487775 published 2013-03-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006137 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:23487775 published 2013-03-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006137 | GO:0005515 | rawsci:gemini-4-neon: PMID:23487775 published 2013-03-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060006137 | GO:0005515 | peptalk:claude-opus-5-5: PMID:23487775 published 2013-03-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006137 | GO:0042803 | rawsci:claude-opus-5-5: PMID:23487775 published 2013-03-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006137 | GO:0042803 | rawsci:gpt-6.2-sol: PMID:23487775 published 2013-03-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006137 | GO:0042803 | rawsci:gemini-4-neon: PMID:23487775 published 2013-03-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060006137 | GO:0042803 | peptalk:claude-opus-5-5: PMID:23487775 published 2013-03-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006137 | GO:0046982 | rawsci:claude-opus-5-5: PMID:23487775 published 2013-03-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006137 | GO:0046982 | rawsci:gpt-6.2-sol: PMID:23487775 published 2013-03-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006137 | GO:0046982 | rawsci:gemini-4-neon: PMID:23487775 published 2013-03-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060006137 | GO:0046982 | peptalk:claude-opus-5-5: PMID:23487775 published 2013-03-19, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060006268 | GO:0043565 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060006268 | GO:0043565 | rawsci:claude-opus-5-5: PMID:23332764 published 2013-01-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006268 | GO:0043565 | rawsci:gpt-6.2-sol: PMID:23332764 published 2013-01-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006268 | GO:0043565 | rawsci:gemini-4-neon: PMID:23332764 published 2013-01-17, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060006268 | GO:0043565 | peptalk:claude-opus-5-5: PMID:23332764 published 2013-01-17, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060006830 | GO:0004653 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060006830 | GO:0004653 | rawsci:claude-opus-5-5: PMID:22186971 published 2012-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006830 | GO:0004653 | rawsci:gpt-6.2-sol: PMID:22186971 published 2012-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006830 | GO:0004653 | rawsci:gemini-4-neon: PMID:22186971 published 2012-06-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060006830 | GO:0004653 | peptalk:claude-opus-5-5: PMID:22186971 published 2012-06-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060006830 | GO:0004653 | protein name 'Polypeptide N-acetylgalactosaminyltransferase 18' shares ['acetylgalactosaminyltransferase', 'n', 'polypeptide'] with the target label (FULL-header conditions) |
| prior_prediction | WARN | T96060006834 | GO:0004653 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060006834 | GO:0004653 | rawsci:claude-opus-5-5: PMID:22186971 published 2012-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006834 | GO:0004653 | rawsci:gpt-6.2-sol: PMID:22186971 published 2012-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006834 | GO:0004653 | rawsci:gemini-4-neon: PMID:22186971 published 2012-06-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060006834 | GO:0004653 | peptalk:claude-opus-5-5: PMID:22186971 published 2012-06-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060006834 | GO:0004653 | protein name 'Polypeptide N-acetylgalactosaminyltransferase-like 6' shares ['acetylgalactosaminyltransferase', 'n', 'polypeptide'] with the target label (FULL-header conditions) |
| prior_prediction | WARN | T96060006843 | GO:0047946 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060006843 | GO:0047946 | rawsci:claude-opus-5-5: PMID:22475485 published 2012-04-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006843 | GO:0047946 | rawsci:gpt-6.2-sol: PMID:22475485 published 2012-04-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006843 | GO:0047946 | rawsci:gemini-4-neon: PMID:22475485 published 2012-04-20, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060006843 | GO:0047946 | peptalk:claude-opus-5-5: PMID:22475485 published 2012-04-20, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060006843 | GO:0047946 | protein name 'Glycine N-acyltransferase-like protein 1' shares ['acyltransferase', 'n'] with the target label (FULL-header conditions) |
| prior_prediction | WARN | T96060006844 | GO:0047961 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060006844 | GO:0047961 | rawsci:claude-opus-5-5: PMID:20305126 published 2010-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006844 | GO:0047961 | rawsci:gpt-6.2-sol: PMID:20305126 published 2010-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060006844 | GO:0047961 | rawsci:gemini-4-neon: PMID:20305126 published 2010-08-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060006844 | GO:0047961 | peptalk:claude-opus-5-5: PMID:20305126 published 2010-08-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060006844 | GO:0047961 | protein name 'Glycine N-acyltransferase-like protein 2' shares ['acyltransferase', 'glycine', 'n'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T96060007177 | GO:0004860 | rawsci:claude-opus-5-5: PMID:19830702 published 2009-12-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060007177 | GO:0004860 | rawsci:gpt-6.2-sol: PMID:19830702 published 2009-12-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060007177 | GO:0004860 | rawsci:gemini-4-neon: PMID:19830702 published 2009-12-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060007177 | GO:0004860 | peptalk:claude-opus-5-5: PMID:19830702 published 2009-12-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060007177 | GO:0005515 | rawsci:claude-opus-5-5: PMID:20007971 published 2010-02-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060007177 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:20007971 published 2010-02-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060007177 | GO:0005515 | rawsci:gemini-4-neon: PMID:20007971 published 2010-02-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060007177 | GO:0005515 | peptalk:claude-opus-5-5: PMID:20007971 published 2010-02-19, before model cutoff 2026-06-01 |
| present_in_current | FAIL | T96060007177 | GO:0008013 | term not on this protein in current release |
| reference_recency | WARN | T96060007177 | GO:0034237 | rawsci:claude-opus-5-5: PMID:27484798 published 2016-09-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060007177 | GO:0034237 | rawsci:gpt-6.2-sol: PMID:27484798 published 2016-09-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060007177 | GO:0034237 | rawsci:gemini-4-neon: PMID:27484798 published 2016-09-09, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060007177 | GO:0034237 | peptalk:claude-opus-5-5: PMID:27484798 published 2016-09-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060007177 | GO:0051018 | rawsci:claude-opus-5-5: PMID:20007971 published 2010-02-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060007177 | GO:0051018 | rawsci:gpt-6.2-sol: PMID:20007971 published 2010-02-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060007177 | GO:0051018 | rawsci:gemini-4-neon: PMID:20007971 published 2010-02-19, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060007177 | GO:0051018 | peptalk:claude-opus-5-5: PMID:20007971 published 2010-02-19, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060007957 | GO:0031625 | rawsci:claude-opus-5-5: PMID:16479015 published 2006-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060007957 | GO:0031625 | rawsci:gpt-6.2-sol: PMID:16479015 published 2006-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060007957 | GO:0031625 | rawsci:gemini-4-neon: PMID:16479015 published 2006-03-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060007957 | GO:0031625 | peptalk:claude-opus-5-5: PMID:16479015 published 2006-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008010 | GO:0005102 | rawsci:claude-opus-5-5: PMID:21454693 published 2011-05-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008010 | GO:0005102 | rawsci:gpt-6.2-sol: PMID:21454693 published 2011-05-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008010 | GO:0005102 | rawsci:gemini-4-neon: PMID:21454693 published 2011-05-27, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008010 | GO:0005102 | peptalk:claude-opus-5-5: PMID:21454693 published 2011-05-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008011 | GO:0005102 | rawsci:claude-opus-5-5: PMID:21454693 published 2011-05-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008011 | GO:0005102 | rawsci:gpt-6.2-sol: PMID:21454693 published 2011-05-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008011 | GO:0005102 | rawsci:gemini-4-neon: PMID:21454693 published 2011-05-27, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008011 | GO:0005102 | peptalk:claude-opus-5-5: PMID:21454693 published 2011-05-27, before model cutoff 2026-06-01 |
| novelty | FAIL | T96060008058 | GO:0000977 | already known at baseline from 1 row(s) |
| date_window | WARN | T96060008058 | GO:0000977 | GAF date 20161125 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| near_duplicate | WARN | T96060008058 | GO:0000977 | closest baseline term GO:0000977 RNA polymerase II regulatory region sequence-specific DNA binding (Lin 1.00) |
| reference_recency | WARN | T96060008058 | GO:0000977 | rawsci:claude-opus-5-5: PMID:10978333 published 2000-12-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008058 | GO:0000977 | rawsci:gpt-6.2-sol: PMID:10978333 published 2000-12-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008058 | GO:0000977 | rawsci:gemini-4-neon: PMID:10978333 published 2000-12-08, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008058 | GO:0000977 | peptalk:claude-opus-5-5: PMID:10978333 published 2000-12-08, before model cutoff 2026-06-01 |
| novelty | FAIL | T96060008058 | GO:0001227 | already known at baseline from 1 row(s) |
| date_window | WARN | T96060008058 | GO:0001227 | GAF date 20161125 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| near_duplicate | WARN | T96060008058 | GO:0001227 | closest baseline term GO:0001227 transcriptional repressor activity, RNA polymerase II transcription regulatory region sequence-specific DNA binding (Lin 1.00) |
| reference_recency | WARN | T96060008058 | GO:0001227 | rawsci:claude-opus-5-5: PMID:10978333 published 2000-12-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008058 | GO:0001227 | rawsci:gpt-6.2-sol: PMID:10978333 published 2000-12-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008058 | GO:0001227 | rawsci:gemini-4-neon: PMID:10978333 published 2000-12-08, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008058 | GO:0001227 | peptalk:claude-opus-5-5: PMID:10978333 published 2000-12-08, before model cutoff 2026-06-01 |
| date_window | WARN | T96060008058 | GO:0008270 | GAF date 20170111 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T96060008058 | GO:0008270 | rawsci:claude-opus-5-5: PMID:15491138 published 2004-10-26, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008058 | GO:0008270 | rawsci:gpt-6.2-sol: PMID:15491138 published 2004-10-26, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008058 | GO:0008270 | rawsci:gemini-4-neon: PMID:15491138 published 2004-10-26, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008058 | GO:0008270 | peptalk:claude-opus-5-5: PMID:15491138 published 2004-10-26, before model cutoff 2026-06-01 |
| date_window | WARN | T96060008058 | GO:0019904 | GAF date 20170111 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T96060008058 | GO:0019904 | rawsci:claude-opus-5-5: PMID:15491138 published 2004-10-26, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008058 | GO:0019904 | rawsci:gpt-6.2-sol: PMID:15491138 published 2004-10-26, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008058 | GO:0019904 | rawsci:gemini-4-neon: PMID:15491138 published 2004-10-26, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008058 | GO:0019904 | peptalk:claude-opus-5-5: PMID:15491138 published 2004-10-26, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060008068 | GO:0005125 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060008068 | GO:0005125 | rawsci:claude-opus-5-5: PMID:12097364 published 2002-07-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008068 | GO:0005125 | rawsci:gpt-6.2-sol: PMID:12097364 published 2002-07-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008068 | GO:0005125 | rawsci:gemini-4-neon: PMID:12097364 published 2002-07-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008068 | GO:0005125 | peptalk:claude-opus-5-5: PMID:12097364 published 2002-07-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008068 | GO:0042803 | rawsci:claude-opus-5-5: PMID:12097364 published 2002-07-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008068 | GO:0042803 | rawsci:gpt-6.2-sol: PMID:12097364 published 2002-07-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008068 | GO:0042803 | rawsci:gemini-4-neon: PMID:12097364 published 2002-07-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008068 | GO:0042803 | peptalk:claude-opus-5-5: PMID:12097364 published 2002-07-15, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060008068 | GO:0048018 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060008068 | GO:0048018 | rawsci:claude-opus-5-5: PMID:12097364 published 2002-07-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008068 | GO:0048018 | rawsci:gpt-6.2-sol: PMID:12097364 published 2002-07-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008068 | GO:0048018 | rawsci:gemini-4-neon: PMID:12097364 published 2002-07-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008068 | GO:0048018 | peptalk:claude-opus-5-5: PMID:12097364 published 2002-07-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008120 | GO:0042802 | rawsci:claude-opus-5-5: PMID:15381095 published 2004-10-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008120 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:15381095 published 2004-10-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008120 | GO:0042802 | rawsci:gemini-4-neon: PMID:15381095 published 2004-10-22, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008120 | GO:0042802 | peptalk:claude-opus-5-5: PMID:15381095 published 2004-10-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008186 | GO:0005515 | rawsci:claude-opus-5-5: PMID:16458856 published 2006-03-24, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008186 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:16458856 published 2006-03-24, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008186 | GO:0005515 | rawsci:gemini-4-neon: PMID:16458856 published 2006-03-24, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008186 | GO:0005515 | peptalk:claude-opus-5-5: PMID:16458856 published 2006-03-24, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008186 | GO:0019904 | rawsci:claude-opus-5-5: PMID:22074847 published 2011-11-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008186 | GO:0019904 | rawsci:gpt-6.2-sol: PMID:22074847 published 2011-11-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008186 | GO:0019904 | rawsci:gemini-4-neon: PMID:22074847 published 2011-11-29, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008186 | GO:0019904 | peptalk:claude-opus-5-5: PMID:22074847 published 2011-11-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008186 | GO:0030674 | rawsci:claude-opus-5-5: PMID:16458856 published 2006-03-24, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008186 | GO:0030674 | rawsci:gpt-6.2-sol: PMID:16458856 published 2006-03-24, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008186 | GO:0030674 | rawsci:gemini-4-neon: PMID:16458856 published 2006-03-24, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008186 | GO:0030674 | peptalk:claude-opus-5-5: PMID:16458856 published 2006-03-24, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060008263 | GO:0005086 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060008263 | GO:0005086 | rawsci:claude-opus-5-5: PMID:26793055 published 2016-01-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008263 | GO:0005086 | rawsci:gpt-6.2-sol: PMID:26793055 published 2016-01-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008263 | GO:0005086 | rawsci:gemini-4-neon: PMID:26793055 published 2016-01-11, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008263 | GO:0005086 | peptalk:claude-opus-5-5: PMID:26793055 published 2016-01-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008285 | GO:0005515 | rawsci:claude-opus-5-5: PMID:25891078 published 2015-05-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008285 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:25891078 published 2015-05-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008285 | GO:0005515 | rawsci:gemini-4-neon: PMID:25891078 published 2015-05-07, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008285 | GO:0005515 | peptalk:claude-opus-5-5: PMID:25891078 published 2015-05-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008285 | GO:0019901 | rawsci:claude-opus-5-5: PMID:25891078 published 2015-05-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008285 | GO:0019901 | rawsci:gpt-6.2-sol: PMID:25891078 published 2015-05-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008285 | GO:0019901 | rawsci:gemini-4-neon: PMID:25891078 published 2015-05-07, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008285 | GO:0019901 | peptalk:claude-opus-5-5: PMID:25891078 published 2015-05-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008285 | GO:0043539 | rawsci:claude-opus-5-5: PMID:28389568 published 2017-04-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008285 | GO:0043539 | rawsci:gpt-6.2-sol: PMID:28389568 published 2017-04-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008285 | GO:0043539 | rawsci:gemini-4-neon: PMID:28389568 published 2017-04-25, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008285 | GO:0043539 | peptalk:claude-opus-5-5: PMID:28389568 published 2017-04-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008285 | GO:0050700 | rawsci:claude-opus-5-5: PMID:25891078 published 2015-05-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008285 | GO:0050700 | rawsci:gpt-6.2-sol: PMID:25891078 published 2015-05-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008285 | GO:0050700 | rawsci:gemini-4-neon: PMID:25891078 published 2015-05-07, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008285 | GO:0050700 | peptalk:claude-opus-5-5: PMID:25891078 published 2015-05-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008285 | GO:0051434 | rawsci:claude-opus-5-5: PMID:25891078 published 2015-05-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008285 | GO:0051434 | rawsci:gpt-6.2-sol: PMID:25891078 published 2015-05-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008285 | GO:0051434 | rawsci:gemini-4-neon: PMID:25891078 published 2015-05-07, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008285 | GO:0051434 | peptalk:claude-opus-5-5: PMID:25891078 published 2015-05-07, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060008292 | GO:0043565 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060008292 | GO:0043565 | rawsci:claude-opus-5-5: PMID:28473536 published 2017-05-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008292 | GO:0043565 | rawsci:gpt-6.2-sol: PMID:28473536 published 2017-05-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008292 | GO:0043565 | rawsci:gemini-4-neon: PMID:28473536 published 2017-05-05, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008292 | GO:0043565 | peptalk:claude-opus-5-5: PMID:28473536 published 2017-05-05, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060008293 | GO:0043565 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060008293 | GO:0043565 | rawsci:claude-opus-5-5: PMID:23332764 published 2013-01-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008293 | GO:0043565 | rawsci:gpt-6.2-sol: PMID:23332764 published 2013-01-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008293 | GO:0043565 | rawsci:gemini-4-neon: PMID:23332764 published 2013-01-17, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008293 | GO:0043565 | peptalk:claude-opus-5-5: PMID:23332764 published 2013-01-17, before model cutoff 2026-06-01 |
| novelty | FAIL | T96060008598 | GO:0042802 | already known at baseline from 1 row(s) |
| near_duplicate | WARN | T96060008598 | GO:0042802 | closest baseline term GO:0042802 identical protein binding (Lin 1.00) |
| reference_recency | WARN | T96060008598 | GO:0042802 | rawsci:claude-opus-5-5: PMID:27152988 published 2016-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008598 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:27152988 published 2016-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008598 | GO:0042802 | rawsci:gemini-4-neon: PMID:27152988 published 2016-06-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008598 | GO:0042802 | peptalk:claude-opus-5-5: PMID:27152988 published 2016-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008607 | GO:0042826 | rawsci:claude-opus-5-5: PMID:21472142 published 2011-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008607 | GO:0042826 | rawsci:gpt-6.2-sol: PMID:21472142 published 2011-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008607 | GO:0042826 | rawsci:gemini-4-neon: PMID:21472142 published 2011-04-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008607 | GO:0042826 | peptalk:claude-opus-5-5: PMID:21472142 published 2011-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008607 | GO:0097602 | rawsci:claude-opus-5-5: PMID:21472142 published 2011-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008607 | GO:0097602 | rawsci:gpt-6.2-sol: PMID:21472142 published 2011-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008607 | GO:0097602 | rawsci:gemini-4-neon: PMID:21472142 published 2011-04-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008607 | GO:0097602 | peptalk:claude-opus-5-5: PMID:21472142 published 2011-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008733 | GO:0032454 | rawsci:claude-opus-5-5: PMID:21914792 published 2011-12-02, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008733 | GO:0032454 | rawsci:gpt-6.2-sol: PMID:21914792 published 2011-12-02, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060008733 | GO:0032454 | rawsci:gemini-4-neon: PMID:21914792 published 2011-12-02, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060008733 | GO:0032454 | peptalk:claude-opus-5-5: PMID:21914792 published 2011-12-02, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T96060009225 | GO:0005515 | known on 1 PTHR22792:SF71 homolog(s) (9 in the family) at baseline, all species checked |
| reference_recency | WARN | T96060009225 | GO:0005515 | rawsci:claude-opus-5-5: PMID:20603131 published 2010-08-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009225 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:20603131 published 2010-08-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009225 | GO:0005515 | rawsci:gemini-4-neon: PMID:20603131 published 2010-08-27, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060009225 | GO:0005515 | peptalk:claude-opus-5-5: PMID:20603131 published 2010-08-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009225 | GO:0048027 | rawsci:claude-opus-5-5: PMID:20603131 published 2010-08-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009225 | GO:0048027 | rawsci:gpt-6.2-sol: PMID:20603131 published 2010-08-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009225 | GO:0048027 | rawsci:gemini-4-neon: PMID:20603131 published 2010-08-27, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060009225 | GO:0048027 | peptalk:claude-opus-5-5: PMID:20603131 published 2010-08-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009225 | GO:1990825 | rawsci:claude-opus-5-5: PMID:22190748 published 2012-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009225 | GO:1990825 | rawsci:gpt-6.2-sol: PMID:22190748 published 2012-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009225 | GO:1990825 | rawsci:gemini-4-neon: PMID:22190748 published 2012-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060009225 | GO:1990825 | peptalk:claude-opus-5-5: PMID:22190748 published 2012-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009459 | GO:0004872 | rawsci:claude-opus-5-5: PMID:11287427 published 2001-06-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009459 | GO:0004872 | rawsci:gpt-6.2-sol: PMID:11287427 published 2001-06-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009459 | GO:0004872 | rawsci:gemini-4-neon: PMID:11287427 published 2001-06-08, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060009459 | GO:0004872 | peptalk:claude-opus-5-5: PMID:11287427 published 2001-06-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009459 | GO:0005515 | rawsci:claude-opus-5-5: PMID:11287427 published 2001-06-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009459 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:11287427 published 2001-06-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009459 | GO:0005515 | rawsci:gemini-4-neon: PMID:11287427 published 2001-06-08, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060009459 | GO:0005515 | peptalk:claude-opus-5-5: PMID:11287427 published 2001-06-08, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060009474 | GO:0003785 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060009474 | GO:0003785 | rawsci:claude-opus-5-5: PMID:25250574 published 2014-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009474 | GO:0003785 | rawsci:gpt-6.2-sol: PMID:25250574 published 2014-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009474 | GO:0003785 | rawsci:gemini-4-neon: PMID:25250574 published 2014-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060009474 | GO:0003785 | peptalk:claude-opus-5-5: PMID:25250574 published 2014-11-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060009474 | GO:0005523 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060009474 | GO:0005523 | rawsci:claude-opus-5-5: PMID:25250574 published 2014-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009474 | GO:0005523 | rawsci:gpt-6.2-sol: PMID:25250574 published 2014-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009474 | GO:0005523 | rawsci:gemini-4-neon: PMID:25250574 published 2014-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060009474 | GO:0005523 | peptalk:claude-opus-5-5: PMID:25250574 published 2014-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009556 | GO:0005249 | rawsci:claude-opus-5-5: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009556 | GO:0005249 | rawsci:gpt-6.2-sol: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009556 | GO:0005249 | rawsci:gemini-4-neon: PMID:22547800 published 2012-05-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060009556 | GO:0005249 | peptalk:claude-opus-5-5: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009556 | GO:0044325 | rawsci:claude-opus-5-5: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009556 | GO:0044325 | rawsci:gpt-6.2-sol: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009556 | GO:0044325 | rawsci:gemini-4-neon: PMID:22547800 published 2012-05-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060009556 | GO:0044325 | peptalk:claude-opus-5-5: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009556 | GO:0099104 | rawsci:claude-opus-5-5: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009556 | GO:0099104 | rawsci:gpt-6.2-sol: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009556 | GO:0099104 | rawsci:gemini-4-neon: PMID:22547800 published 2012-05-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060009556 | GO:0099104 | peptalk:claude-opus-5-5: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009570 | GO:0005249 | rawsci:claude-opus-5-5: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009570 | GO:0005249 | rawsci:gpt-6.2-sol: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009570 | GO:0005249 | rawsci:gemini-4-neon: PMID:22547800 published 2012-05-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060009570 | GO:0005249 | peptalk:claude-opus-5-5: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009570 | GO:0044325 | rawsci:claude-opus-5-5: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009570 | GO:0044325 | rawsci:gpt-6.2-sol: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009570 | GO:0044325 | rawsci:gemini-4-neon: PMID:22547800 published 2012-05-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060009570 | GO:0044325 | peptalk:claude-opus-5-5: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009570 | GO:0099104 | rawsci:claude-opus-5-5: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009570 | GO:0099104 | rawsci:gpt-6.2-sol: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009570 | GO:0099104 | rawsci:gemini-4-neon: PMID:22547800 published 2012-05-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060009570 | GO:0099104 | peptalk:claude-opus-5-5: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009572 | GO:0005249 | rawsci:claude-opus-5-5: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009572 | GO:0005249 | rawsci:gpt-6.2-sol: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009572 | GO:0005249 | rawsci:gemini-4-neon: PMID:22547800 published 2012-05-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060009572 | GO:0005249 | peptalk:claude-opus-5-5: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009572 | GO:0044325 | rawsci:claude-opus-5-5: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009572 | GO:0044325 | rawsci:gpt-6.2-sol: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009572 | GO:0044325 | rawsci:gemini-4-neon: PMID:22547800 published 2012-05-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060009572 | GO:0044325 | peptalk:claude-opus-5-5: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009572 | GO:0099104 | rawsci:claude-opus-5-5: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009572 | GO:0099104 | rawsci:gpt-6.2-sol: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009572 | GO:0099104 | rawsci:gemini-4-neon: PMID:22547800 published 2012-05-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060009572 | GO:0099104 | peptalk:claude-opus-5-5: PMID:22547800 published 2012-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009738 | GO:0042802 | rawsci:claude-opus-5-5: PMID:17008713 published 2006-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009738 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:17008713 published 2006-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009738 | GO:0042802 | rawsci:gemini-4-neon: PMID:17008713 published 2006-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060009738 | GO:0042802 | peptalk:claude-opus-5-5: PMID:17008713 published 2006-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009739 | GO:0042802 | rawsci:claude-opus-5-5: PMID:17008713 published 2006-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009739 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:17008713 published 2006-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009739 | GO:0042802 | rawsci:gemini-4-neon: PMID:17008713 published 2006-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060009739 | GO:0042802 | peptalk:claude-opus-5-5: PMID:17008713 published 2006-10-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060009757 | GO:0003796 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060009757 | GO:0003796 | rawsci:claude-opus-5-5: PMID:21093056 published 2011-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009757 | GO:0003796 | rawsci:gpt-6.2-sol: PMID:21093056 published 2011-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009757 | GO:0003796 | rawsci:gemini-4-neon: PMID:21093056 published 2011-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060009757 | GO:0003796 | peptalk:claude-opus-5-5: PMID:21093056 published 2011-01-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060009757 | GO:0003796 | protein name 'Lysozyme g-like protein 2' shares ['lysozyme'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T96060009955 | GO:0008017 | rawsci:claude-opus-5-5: PMID:16049101 published 2005-08-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009955 | GO:0008017 | rawsci:gpt-6.2-sol: PMID:16049101 published 2005-08-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060009955 | GO:0008017 | rawsci:gemini-4-neon: PMID:16049101 published 2005-08-09, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060009955 | GO:0008017 | peptalk:claude-opus-5-5: PMID:16049101 published 2005-08-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010036 | GO:0035064 | rawsci:claude-opus-5-5: PMID:19841675 published 2009-10-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010036 | GO:0035064 | rawsci:gpt-6.2-sol: PMID:19841675 published 2009-10-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010036 | GO:0035064 | rawsci:gemini-4-neon: PMID:19841675 published 2009-10-20, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060010036 | GO:0035064 | peptalk:claude-opus-5-5: PMID:19841675 published 2009-10-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010045 | GO:0005289 | rawsci:claude-opus-5-5: PMID:24652292 published 2014-05-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010045 | GO:0005289 | rawsci:gpt-6.2-sol: PMID:24652292 published 2014-05-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010045 | GO:0005289 | rawsci:gemini-4-neon: PMID:24652292 published 2014-05-09, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060010045 | GO:0005289 | peptalk:claude-opus-5-5: PMID:24652292 published 2014-05-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010045 | GO:0005292 | rawsci:claude-opus-5-5: PMID:24652292 published 2014-05-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010045 | GO:0005292 | rawsci:gpt-6.2-sol: PMID:24652292 published 2014-05-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010045 | GO:0005292 | rawsci:gemini-4-neon: PMID:24652292 published 2014-05-09, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060010045 | GO:0005292 | peptalk:claude-opus-5-5: PMID:24652292 published 2014-05-09, before model cutoff 2026-06-01 |
| date_window | WARN | T96060010045 | GO:0015174 | GAF date 20170131 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| header_leakage | WARN | T96060010045 | GO:0015174 | protein name 'Mitochondrial basic amino acids transporter' shares ['amino', 'basic', 'transporter'] with the target label (FULL-header conditions) |
| prior_prediction | WARN | T96060010045 | GO:0015227 | predicted before cutoff by IBA,IEA |
| homolog_leakage | WARN | T96060010045 | GO:0015227 | known on 1 PTHR45624:SF61 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T96060010078 | GO:0003688 | rawsci:claude-opus-5-5: PMID:21383955 published 2011-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010078 | GO:0003688 | rawsci:gpt-6.2-sol: PMID:21383955 published 2011-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010078 | GO:0003688 | rawsci:gemini-4-neon: PMID:21383955 published 2011-02-17, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060010078 | GO:0003688 | peptalk:claude-opus-5-5: PMID:21383955 published 2011-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010078 | GO:0005515 | rawsci:claude-opus-5-5: PMID:21383955 published 2011-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010078 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:21383955 published 2011-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010078 | GO:0005515 | rawsci:gemini-4-neon: PMID:21383955 published 2011-02-17, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060010078 | GO:0005515 | peptalk:claude-opus-5-5: PMID:21383955 published 2011-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010078 | GO:0042393 | rawsci:claude-opus-5-5: PMID:21383955 published 2011-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010078 | GO:0042393 | rawsci:gpt-6.2-sol: PMID:21383955 published 2011-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010078 | GO:0042393 | rawsci:gemini-4-neon: PMID:21383955 published 2011-02-17, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060010078 | GO:0042393 | peptalk:claude-opus-5-5: PMID:21383955 published 2011-02-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010196 | GO:0005515 | rawsci:claude-opus-5-5: PMID:23349634 published 2013-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010196 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:23349634 published 2013-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010196 | GO:0005515 | rawsci:gemini-4-neon: PMID:23349634 published 2013-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060010196 | GO:0005515 | peptalk:claude-opus-5-5: PMID:23349634 published 2013-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010196 | GO:0031072 | rawsci:claude-opus-5-5: PMID:23349634 published 2013-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010196 | GO:0031072 | rawsci:gpt-6.2-sol: PMID:23349634 published 2013-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010196 | GO:0031072 | rawsci:gemini-4-neon: PMID:23349634 published 2013-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060010196 | GO:0031072 | peptalk:claude-opus-5-5: PMID:23349634 published 2013-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010198 | GO:0005515 | rawsci:claude-opus-5-5: PMID:23349634 published 2013-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010198 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:23349634 published 2013-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010198 | GO:0005515 | rawsci:gemini-4-neon: PMID:23349634 published 2013-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060010198 | GO:0005515 | peptalk:claude-opus-5-5: PMID:23349634 published 2013-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010198 | GO:0008134 | rawsci:claude-opus-5-5: PMID:24501276 published 2014-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010198 | GO:0008134 | rawsci:gpt-6.2-sol: PMID:24501276 published 2014-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010198 | GO:0008134 | rawsci:gemini-4-neon: PMID:24501276 published 2014-07-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060010198 | GO:0008134 | peptalk:claude-opus-5-5: PMID:24501276 published 2014-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010198 | GO:0031072 | rawsci:claude-opus-5-5: PMID:23349634 published 2013-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010198 | GO:0031072 | rawsci:gpt-6.2-sol: PMID:23349634 published 2013-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010198 | GO:0031072 | rawsci:gemini-4-neon: PMID:23349634 published 2013-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060010198 | GO:0031072 | peptalk:claude-opus-5-5: PMID:23349634 published 2013-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010311 | GO:0004407 | rawsci:claude-opus-5-5: PMID:28046085 published 2017-01-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010311 | GO:0004407 | rawsci:gpt-6.2-sol: PMID:28046085 published 2017-01-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010311 | GO:0004407 | rawsci:gemini-4-neon: PMID:28046085 published 2017-01-03, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060010311 | GO:0004407 | peptalk:claude-opus-5-5: PMID:28046085 published 2017-01-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010311 | GO:0042826 | rawsci:claude-opus-5-5: PMID:28046085 published 2017-01-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010311 | GO:0042826 | rawsci:gpt-6.2-sol: PMID:28046085 published 2017-01-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010311 | GO:0042826 | rawsci:gemini-4-neon: PMID:28046085 published 2017-01-03, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060010311 | GO:0042826 | peptalk:claude-opus-5-5: PMID:28046085 published 2017-01-03, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060010670 | GO:0003677 | predicted before cutoff by IEA,ISS |
| homolog_leakage | WARN | T96060010670 | GO:0003677 | known on 1 PTHR15437:SF1 homolog(s) (4 in the family) at baseline, all species checked |
| reference_recency | WARN | T96060010670 | GO:0003677 | rawsci:claude-opus-5-5: PMID:19366608 published 2009-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010670 | GO:0003677 | rawsci:gpt-6.2-sol: PMID:19366608 published 2009-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010670 | GO:0003677 | rawsci:gemini-4-neon: PMID:19366608 published 2009-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060010670 | GO:0003677 | peptalk:claude-opus-5-5: PMID:19366608 published 2009-05-01, before model cutoff 2026-06-01 |
| date_window | WARN | T96060010696 | GO:0004438 | GAF date 20151110 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T96060010696 | GO:0004438 | predicted before cutoff by IEA |
| header_leakage | WARN | T96060010696 | GO:0004438 | protein name 'Phosphatidylinositol-3,5-bisphosphate 3-phosphatase MTMR8' shares ['3', 'phosphatase', 'phosphatidylinositol'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T96060010696 | GO:0005515 | rawsci:claude-opus-5-5: PMID:16787938 published 2006-07-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010696 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:16787938 published 2006-07-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010696 | GO:0005515 | rawsci:gemini-4-neon: PMID:16787938 published 2006-07-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060010696 | GO:0005515 | peptalk:claude-opus-5-5: PMID:16787938 published 2006-07-15, before model cutoff 2026-06-01 |
| date_window | WARN | T96060010696 | GO:0052629 | GAF date 20151110 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T96060010696 | GO:0052629 | predicted before cutoff by IEA |
| header_leakage | WARN | T96060010696 | GO:0052629 | protein name 'Phosphatidylinositol-3,5-bisphosphate 3-phosphatase MTMR8' shares ['3', '5', 'bisphosphate', 'phosphatase', 'phosphatidylinositol'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T96060010715 | GO:0005096 | rawsci:claude-opus-5-5: PMID:20875796 published 2010-10-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010715 | GO:0005096 | rawsci:gpt-6.2-sol: PMID:20875796 published 2010-10-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010715 | GO:0005096 | rawsci:gemini-4-neon: PMID:20875796 published 2010-10-29, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060010715 | GO:0005096 | peptalk:claude-opus-5-5: PMID:20875796 published 2010-10-29, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060010715 | GO:0048365 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T96060010715 | GO:0048365 | known on 1 PTHR15708:SF8 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T96060010715 | GO:0048365 | rawsci:claude-opus-5-5: PMID:20875796 published 2010-10-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010715 | GO:0048365 | rawsci:gpt-6.2-sol: PMID:20875796 published 2010-10-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010715 | GO:0048365 | rawsci:gemini-4-neon: PMID:20875796 published 2010-10-29, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060010715 | GO:0048365 | peptalk:claude-opus-5-5: PMID:20875796 published 2010-10-29, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060010824 | GO:0003779 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060010824 | GO:0003779 | rawsci:claude-opus-5-5: PMID:23568824 published 2013-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010824 | GO:0003779 | rawsci:gpt-6.2-sol: PMID:23568824 published 2013-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010824 | GO:0003779 | rawsci:gemini-4-neon: PMID:23568824 published 2013-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060010824 | GO:0003779 | peptalk:claude-opus-5-5: PMID:23568824 published 2013-05-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060010824 | GO:0016887 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T96060010824 | GO:0016887 | known on 1 PTHR13140:SF289 homolog(s) (14 in the family) at baseline, all species checked |
| uniprot_leakage | WARN | T96060010824 | GO:0016887 | label 'ATPase activity' appears in UniProt comment text |
| reference_recency | WARN | T96060010824 | GO:0016887 | rawsci:claude-opus-5-5: PMID:23568824 published 2013-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010824 | GO:0016887 | rawsci:gpt-6.2-sol: PMID:23568824 published 2013-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010824 | GO:0016887 | rawsci:gemini-4-neon: PMID:23568824 published 2013-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060010824 | GO:0016887 | peptalk:claude-opus-5-5: PMID:23568824 published 2013-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010935 | GO:0019828 | rawsci:claude-opus-5-5: PMID:15817483 published 2005-06-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010935 | GO:0019828 | rawsci:gpt-6.2-sol: PMID:15817483 published 2005-06-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010935 | GO:0019828 | rawsci:gemini-4-neon: PMID:15817483 published 2005-06-10, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060010935 | GO:0019828 | peptalk:claude-opus-5-5: PMID:15817483 published 2005-06-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010935 | GO:0019966 | rawsci:claude-opus-5-5: PMID:15817483 published 2005-06-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010935 | GO:0019966 | rawsci:gpt-6.2-sol: PMID:15817483 published 2005-06-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010935 | GO:0019966 | rawsci:gemini-4-neon: PMID:15817483 published 2005-06-10, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060010935 | GO:0019966 | peptalk:claude-opus-5-5: PMID:15817483 published 2005-06-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010935 | GO:0089720 | rawsci:claude-opus-5-5: PMID:15817483 published 2005-06-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010935 | GO:0089720 | rawsci:gpt-6.2-sol: PMID:15817483 published 2005-06-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010935 | GO:0089720 | rawsci:gemini-4-neon: PMID:15817483 published 2005-06-10, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060010935 | GO:0089720 | peptalk:claude-opus-5-5: PMID:15817483 published 2005-06-10, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010968 | GO:0008017 | rawsci:claude-opus-5-5: PMID:25678558 published 2015-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010968 | GO:0008017 | rawsci:gpt-6.2-sol: PMID:25678558 published 2015-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060010968 | GO:0008017 | rawsci:gemini-4-neon: PMID:25678558 published 2015-03-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060010968 | GO:0008017 | peptalk:claude-opus-5-5: PMID:25678558 published 2015-03-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060011073 | GO:0015016 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060011073 | GO:0015016 | rawsci:claude-opus-5-5: PMID:9915799 published 1999-01-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060011073 | GO:0015016 | rawsci:gpt-6.2-sol: PMID:9915799 published 1999-01-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060011073 | GO:0015016 | rawsci:gemini-4-neon: PMID:9915799 published 1999-01-29, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060011073 | GO:0015016 | peptalk:claude-opus-5-5: PMID:9915799 published 1999-01-29, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060011073 | GO:0015016 | protein name 'Bifunctional heparan sulfate N-deacetylase/N-sulfotransferase 3' shares ['heparan', 'n', 'sulfate', 'sulfotransferase'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T96060011073 | GO:0042328 | rawsci:claude-opus-5-5: PMID:9915799 published 1999-01-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060011073 | GO:0042328 | rawsci:gpt-6.2-sol: PMID:9915799 published 1999-01-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060011073 | GO:0042328 | rawsci:gemini-4-neon: PMID:9915799 published 1999-01-29, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060011073 | GO:0042328 | peptalk:claude-opus-5-5: PMID:9915799 published 1999-01-29, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060011073 | GO:0042328 | protein name 'Bifunctional heparan sulfate N-deacetylase/N-sulfotransferase 3' shares ['heparan', 'n', 'sulfate'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T96060011210 | GO:0000987 | rawsci:claude-opus-5-5: PMID:15273251 published 2004-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060011210 | GO:0000987 | rawsci:gpt-6.2-sol: PMID:15273251 published 2004-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060011210 | GO:0000987 | rawsci:gemini-4-neon: PMID:15273251 published 2004-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060011210 | GO:0000987 | peptalk:claude-opus-5-5: PMID:15273251 published 2004-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060011210 | GO:0003700 | rawsci:claude-opus-5-5: PMID:11003662 published 2000-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060011210 | GO:0003700 | rawsci:gpt-6.2-sol: PMID:11003662 published 2000-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060011210 | GO:0003700 | rawsci:gemini-4-neon: PMID:11003662 published 2000-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060011210 | GO:0003700 | peptalk:claude-opus-5-5: PMID:11003662 published 2000-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060011210 | GO:0005515 | rawsci:claude-opus-5-5: PMID:11003662 published 2000-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060011210 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:11003662 published 2000-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060011210 | GO:0005515 | rawsci:gemini-4-neon: PMID:11003662 published 2000-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060011210 | GO:0005515 | peptalk:claude-opus-5-5: PMID:11003662 published 2000-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060011210 | GO:0042803 | rawsci:claude-opus-5-5: PMID:11003662 published 2000-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060011210 | GO:0042803 | rawsci:gpt-6.2-sol: PMID:11003662 published 2000-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060011210 | GO:0042803 | rawsci:gemini-4-neon: PMID:11003662 published 2000-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060011210 | GO:0042803 | peptalk:claude-opus-5-5: PMID:11003662 published 2000-10-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060011316 | GO:0043565 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060011316 | GO:0043565 | rawsci:claude-opus-5-5: PMID:28473536 published 2017-05-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060011316 | GO:0043565 | rawsci:gpt-6.2-sol: PMID:28473536 published 2017-05-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060011316 | GO:0043565 | rawsci:gemini-4-neon: PMID:28473536 published 2017-05-05, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060011316 | GO:0043565 | peptalk:claude-opus-5-5: PMID:28473536 published 2017-05-05, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060011364 | GO:0043565 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T96060011364 | GO:0043565 | known on 1 PTHR47060:SF1 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T96060011364 | GO:0043565 | rawsci:claude-opus-5-5: PMID:27798098 published 2016-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060011364 | GO:0043565 | rawsci:gpt-6.2-sol: PMID:27798098 published 2016-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060011364 | GO:0043565 | rawsci:gemini-4-neon: PMID:27798098 published 2016-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060011364 | GO:0043565 | peptalk:claude-opus-5-5: PMID:27798098 published 2016-12-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060011601 | GO:0008418 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T96060011601 | GO:0008418 | known on 1 PTHR12498:SF0 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T96060011601 | GO:0008418 | rawsci:claude-opus-5-5: PMID:21375249 published 2011-04-12, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060011601 | GO:0008418 | rawsci:gpt-6.2-sol: PMID:21375249 published 2011-04-12, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060011601 | GO:0008418 | rawsci:gemini-4-neon: PMID:21375249 published 2011-04-12, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060011601 | GO:0008418 | peptalk:claude-opus-5-5: PMID:21375249 published 2011-04-12, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060011601 | GO:0008418 | protein name 'Protein N-terminal asparagine amidohydrolase' shares ['amidohydrolase', 'asparagine', 'n', 'terminal'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T96060012541 | GO:0001191 | rawsci:claude-opus-5-5: PMID:16061477 published 2005-10-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060012541 | GO:0001191 | rawsci:gpt-6.2-sol: PMID:16061477 published 2005-10-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060012541 | GO:0001191 | rawsci:gemini-4-neon: PMID:16061477 published 2005-10-07, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060012541 | GO:0001191 | peptalk:claude-opus-5-5: PMID:16061477 published 2005-10-07, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060012541 | GO:0003950 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060012541 | GO:0003950 | rawsci:claude-opus-5-5: PMID:16061477 published 2005-10-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060012541 | GO:0003950 | rawsci:gpt-6.2-sol: PMID:16061477 published 2005-10-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060012541 | GO:0003950 | rawsci:gemini-4-neon: PMID:16061477 published 2005-10-07, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060012541 | GO:0003950 | peptalk:claude-opus-5-5: PMID:16061477 published 2005-10-07, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060012541 | GO:0003950 | protein name 'Protein mono-ADP-ribosyltransferase PARP15' shares ['adp', 'ribosyltransferase'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T96060012541 | GO:0005515 | rawsci:claude-opus-5-5: PMID:23473667 published 2013-03-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060012541 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:23473667 published 2013-03-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060012541 | GO:0005515 | rawsci:gemini-4-neon: PMID:23473667 published 2013-03-05, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060012541 | GO:0005515 | peptalk:claude-opus-5-5: PMID:23473667 published 2013-03-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060012541 | GO:0070403 | rawsci:claude-opus-5-5: PMID:16061477 published 2005-10-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060012541 | GO:0070403 | rawsci:gpt-6.2-sol: PMID:16061477 published 2005-10-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060012541 | GO:0070403 | rawsci:gemini-4-neon: PMID:16061477 published 2005-10-07, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060012541 | GO:0070403 | peptalk:claude-opus-5-5: PMID:16061477 published 2005-10-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060012574 | GO:0030548 | rawsci:claude-opus-5-5: PMID:18387948 published 2008-06-13, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060012574 | GO:0030548 | rawsci:gpt-6.2-sol: PMID:18387948 published 2008-06-13, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060012574 | GO:0030548 | rawsci:gemini-4-neon: PMID:18387948 published 2008-06-13, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060012574 | GO:0030548 | peptalk:claude-opus-5-5: PMID:18387948 published 2008-06-13, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060012741 | GO:0000175 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060012741 | GO:0000175 | rawsci:claude-opus-5-5: PMID:21245038 published 2011-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060012741 | GO:0000175 | rawsci:gpt-6.2-sol: PMID:21245038 published 2011-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060012741 | GO:0000175 | rawsci:gemini-4-neon: PMID:21245038 published 2011-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060012741 | GO:0000175 | peptalk:claude-opus-5-5: PMID:21245038 published 2011-05-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060012741 | GO:0004527 | predicted before cutoff by IEA |
| uniprot_leakage | WARN | T96060012741 | GO:0004527 | label 'exonuclease activity' appears in UniProt comment text |
| reference_recency | WARN | T96060012741 | GO:0004527 | rawsci:claude-opus-5-5: PMID:15231837 published 2004-09-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060012741 | GO:0004527 | rawsci:gpt-6.2-sol: PMID:15231837 published 2004-09-03, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060012741 | GO:0004527 | rawsci:gemini-4-neon: PMID:15231837 published 2004-09-03, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060012741 | GO:0004527 | peptalk:claude-opus-5-5: PMID:15231837 published 2004-09-03, before model cutoff 2026-06-01 |
| date_window | WARN | T96060013234 | GO:0016787 | GAF date 20161213 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T96060013234 | GO:0016787 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060013234 | GO:0042577 | rawsci:claude-opus-5-5: PMID:16464866 published 2006-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060013234 | GO:0042577 | rawsci:gpt-6.2-sol: PMID:16464866 published 2006-04-07, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060013234 | GO:0042577 | rawsci:gemini-4-neon: PMID:16464866 published 2006-04-07, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060013234 | GO:0042577 | peptalk:claude-opus-5-5: PMID:16464866 published 2006-04-07, before model cutoff 2026-06-01 |
| novelty | FAIL | T96060013286 | GO:0004535 | already known at baseline from 1 row(s) |
| date_window | WARN | T96060013286 | GO:0004535 | GAF date 20170207 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T96060013286 | GO:0004535 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T96060013286 | GO:0004535 | known on 1 PTHR15092:SF22 homolog(s) (3 in the family) at baseline, all species checked |
| near_duplicate | WARN | T96060013286 | GO:0004535 | closest baseline term GO:0004535 poly(A)-specific ribonuclease activity (Lin 1.00) |
| reference_recency | WARN | T96060013286 | GO:0004535 | rawsci:claude-opus-5-5: PMID:27515512 published 2016-10-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060013286 | GO:0004535 | rawsci:gpt-6.2-sol: PMID:27515512 published 2016-10-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060013286 | GO:0004535 | rawsci:gemini-4-neon: PMID:27515512 published 2016-10-14, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060013286 | GO:0004535 | peptalk:claude-opus-5-5: PMID:27515512 published 2016-10-14, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060013286 | GO:0004535 | protein name 'Poly(A)-specific ribonuclease PNLDC1' shares ['a', 'poly', 'ribonuclease', 'specific'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T96060013328 | GO:0051015 | rawsci:claude-opus-5-5: PMID:16773570 published 2006-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060013328 | GO:0051015 | rawsci:gpt-6.2-sol: PMID:16773570 published 2006-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060013328 | GO:0051015 | rawsci:gemini-4-neon: PMID:16773570 published 2006-07-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060013328 | GO:0051015 | peptalk:claude-opus-5-5: PMID:16773570 published 2006-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060013545 | GO:0030332 | rawsci:claude-opus-5-5: PMID:15159402 published 2004-08-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060013545 | GO:0030332 | rawsci:gpt-6.2-sol: PMID:15159402 published 2004-08-06, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060013545 | GO:0030332 | rawsci:gemini-4-neon: PMID:15159402 published 2004-08-06, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060013545 | GO:0030332 | peptalk:claude-opus-5-5: PMID:15159402 published 2004-08-06, before model cutoff 2026-06-01 |
| date_window | WARN | T96060013608 | GO:0004657 | GAF date 20170113 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T96060013608 | GO:0004657 | predicted before cutoff by IBA,IEA |
| uniprot_leakage | WARN | T96060013608 | GO:0004657 | label 'proline dehydrogenase activity' appears in UniProt comment text |
| prior_prediction | WARN | T96060013608 | GO:0016645 | predicted before cutoff by IBA,IEA |
| reference_recency | WARN | T96060013608 | GO:0016645 | rawsci:claude-opus-5-5: PMID:25697095 published 2015-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060013608 | GO:0016645 | rawsci:gpt-6.2-sol: PMID:25697095 published 2015-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060013608 | GO:0016645 | rawsci:gemini-4-neon: PMID:25697095 published 2015-03-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060013608 | GO:0016645 | peptalk:claude-opus-5-5: PMID:25697095 published 2015-03-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060013684 | GO:0004252 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060013684 | GO:0004252 | rawsci:claude-opus-5-5: PMID:12795636 published 2003-08-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060013684 | GO:0004252 | rawsci:gpt-6.2-sol: PMID:12795636 published 2003-08-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060013684 | GO:0004252 | rawsci:gemini-4-neon: PMID:12795636 published 2003-08-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060013684 | GO:0004252 | peptalk:claude-opus-5-5: PMID:12795636 published 2003-08-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060013902 | GO:0004872 | rawsci:claude-opus-5-5: PMID:26755705 published 2016-02-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060013902 | GO:0004872 | rawsci:gpt-6.2-sol: PMID:26755705 published 2016-02-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060013902 | GO:0004872 | rawsci:gemini-4-neon: PMID:26755705 published 2016-02-08, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060013902 | GO:0004872 | peptalk:claude-opus-5-5: PMID:26755705 published 2016-02-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060013902 | GO:0005515 | rawsci:claude-opus-5-5: PMID:26755705 published 2016-02-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060013902 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:26755705 published 2016-02-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060013902 | GO:0005515 | rawsci:gemini-4-neon: PMID:26755705 published 2016-02-08, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060013902 | GO:0005515 | peptalk:claude-opus-5-5: PMID:26755705 published 2016-02-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060013902 | GO:0019902 | rawsci:claude-opus-5-5: PMID:26755705 published 2016-02-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060013902 | GO:0019902 | rawsci:gpt-6.2-sol: PMID:26755705 published 2016-02-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060013902 | GO:0019902 | rawsci:gemini-4-neon: PMID:26755705 published 2016-02-08, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060013902 | GO:0019902 | peptalk:claude-opus-5-5: PMID:26755705 published 2016-02-08, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060014111 | GO:0005525 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060014111 | GO:0005525 | rawsci:claude-opus-5-5: PMID:22399288 published 2012-04-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014111 | GO:0005525 | rawsci:gpt-6.2-sol: PMID:22399288 published 2012-04-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014111 | GO:0005525 | rawsci:gemini-4-neon: PMID:22399288 published 2012-04-27, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014111 | GO:0005525 | peptalk:claude-opus-5-5: PMID:22399288 published 2012-04-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014111 | GO:0019003 | rawsci:claude-opus-5-5: PMID:17448446 published 2007-06-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014111 | GO:0019003 | rawsci:gpt-6.2-sol: PMID:17448446 published 2007-06-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014111 | GO:0019003 | rawsci:gemini-4-neon: PMID:17448446 published 2007-06-08, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014111 | GO:0019003 | peptalk:claude-opus-5-5: PMID:17448446 published 2007-06-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014111 | GO:0042802 | rawsci:claude-opus-5-5: PMID:17448446 published 2007-06-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014111 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:17448446 published 2007-06-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014111 | GO:0042802 | rawsci:gemini-4-neon: PMID:17448446 published 2007-06-08, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014111 | GO:0042802 | peptalk:claude-opus-5-5: PMID:17448446 published 2007-06-08, before model cutoff 2026-06-01 |
| novelty | FAIL | T96060014133 | GO:0000978 | already known at baseline from 1 row(s) |
| date_window | WARN | T96060014133 | GO:0000978 | GAF date 20161124 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| near_duplicate | WARN | T96060014133 | GO:0000978 | closest baseline term GO:0000978 RNA polymerase II proximal promoter sequence-specific DNA binding (Lin 1.00) |
| reference_recency | WARN | T96060014133 | GO:0000978 | rawsci:claude-opus-5-5: PMID:15028672 published 2004-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014133 | GO:0000978 | rawsci:gpt-6.2-sol: PMID:15028672 published 2004-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014133 | GO:0000978 | rawsci:gemini-4-neon: PMID:15028672 published 2004-05-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014133 | GO:0000978 | peptalk:claude-opus-5-5: PMID:15028672 published 2004-05-15, before model cutoff 2026-06-01 |
| novelty | FAIL | T96060014133 | GO:0001077 | already known at baseline from 1 row(s) |
| date_window | WARN | T96060014133 | GO:0001077 | GAF date 20161124 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| near_duplicate | WARN | T96060014133 | GO:0001077 | closest baseline term GO:0001077 transcriptional activator activity, RNA polymerase II proximal promoter sequence-specific DNA binding (Lin 1.00) |
| reference_recency | WARN | T96060014133 | GO:0001077 | rawsci:claude-opus-5-5: PMID:15028672 published 2004-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014133 | GO:0001077 | rawsci:gpt-6.2-sol: PMID:15028672 published 2004-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014133 | GO:0001077 | rawsci:gemini-4-neon: PMID:15028672 published 2004-05-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014133 | GO:0001077 | peptalk:claude-opus-5-5: PMID:15028672 published 2004-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014206 | GO:0008143 | rawsci:claude-opus-5-5: PMID:10675610 published 2000-02-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014206 | GO:0008143 | rawsci:gpt-6.2-sol: PMID:10675610 published 2000-02-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014206 | GO:0008143 | rawsci:gemini-4-neon: PMID:10675610 published 2000-02-08, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014206 | GO:0008143 | peptalk:claude-opus-5-5: PMID:10675610 published 2000-02-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014206 | GO:0008266 | rawsci:claude-opus-5-5: PMID:10675610 published 2000-02-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014206 | GO:0008266 | rawsci:gpt-6.2-sol: PMID:10675610 published 2000-02-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014206 | GO:0008266 | rawsci:gemini-4-neon: PMID:10675610 published 2000-02-08, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014206 | GO:0008266 | peptalk:claude-opus-5-5: PMID:10675610 published 2000-02-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014206 | GO:0035925 | rawsci:claude-opus-5-5: PMID:10675610 published 2000-02-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014206 | GO:0035925 | rawsci:gpt-6.2-sol: PMID:10675610 published 2000-02-08, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014206 | GO:0035925 | rawsci:gemini-4-neon: PMID:10675610 published 2000-02-08, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014206 | GO:0035925 | peptalk:claude-opus-5-5: PMID:10675610 published 2000-02-08, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060014225 | GO:0003723 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060014225 | GO:0003723 | rawsci:claude-opus-5-5: PMID:10749975 published 2000-03-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014225 | GO:0003723 | rawsci:gpt-6.2-sol: PMID:10749975 published 2000-03-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014225 | GO:0003723 | rawsci:gemini-4-neon: PMID:10749975 published 2000-03-22, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014225 | GO:0003723 | peptalk:claude-opus-5-5: PMID:10749975 published 2000-03-22, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060014225 | GO:0003723 | protein name 'RNA-binding motif protein, Y chromosome, family 1 member C' shares ['binding', 'rna'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T96060014225 | GO:0005515 | rawsci:claude-opus-5-5: PMID:10332027 published 1999-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014225 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:10332027 published 1999-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014225 | GO:0005515 | rawsci:gemini-4-neon: PMID:10332027 published 1999-06-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014225 | GO:0005515 | peptalk:claude-opus-5-5: PMID:10332027 published 1999-06-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060014225 | GO:0005515 | protein name 'RNA-binding motif protein, Y chromosome, family 1 member C' shares ['binding'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T96060014225 | GO:0042802 | rawsci:claude-opus-5-5: PMID:10749975 published 2000-03-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014225 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:10749975 published 2000-03-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014225 | GO:0042802 | rawsci:gemini-4-neon: PMID:10749975 published 2000-03-22, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014225 | GO:0042802 | peptalk:claude-opus-5-5: PMID:10749975 published 2000-03-22, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060014271 | GO:0003723 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060014271 | GO:0003723 | rawsci:claude-opus-5-5: PMID:10557333 published 1999-11-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014271 | GO:0003723 | rawsci:gpt-6.2-sol: PMID:10557333 published 1999-11-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014271 | GO:0003723 | rawsci:gemini-4-neon: PMID:10557333 published 1999-11-09, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014271 | GO:0003723 | peptalk:claude-opus-5-5: PMID:10557333 published 1999-11-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014271 | GO:0005515 | rawsci:claude-opus-5-5: PMID:10557333 published 1999-11-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014271 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:10557333 published 1999-11-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014271 | GO:0005515 | rawsci:gemini-4-neon: PMID:10557333 published 1999-11-09, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014271 | GO:0005515 | peptalk:claude-opus-5-5: PMID:10557333 published 1999-11-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014271 | GO:0035613 | rawsci:claude-opus-5-5: PMID:11105755 published 2000-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014271 | GO:0035613 | rawsci:gpt-6.2-sol: PMID:11105755 published 2000-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014271 | GO:0035613 | rawsci:gemini-4-neon: PMID:11105755 published 2000-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014271 | GO:0035613 | peptalk:claude-opus-5-5: PMID:11105755 published 2000-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014271 | GO:0042803 | rawsci:claude-opus-5-5: PMID:10557333 published 1999-11-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014271 | GO:0042803 | rawsci:gpt-6.2-sol: PMID:10557333 published 1999-11-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014271 | GO:0042803 | rawsci:gemini-4-neon: PMID:10557333 published 1999-11-09, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014271 | GO:0042803 | peptalk:claude-opus-5-5: PMID:10557333 published 1999-11-09, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060014484 | GO:0005096 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T96060014484 | GO:0005096 | known on 1 PTHR12552:SF3 homolog(s) (6 in the family) at baseline, all species checked |
| reference_recency | WARN | T96060014484 | GO:0005096 | rawsci:claude-opus-5-5: PMID:24335996 published 2013-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014484 | GO:0005096 | rawsci:gpt-6.2-sol: PMID:24335996 published 2013-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014484 | GO:0005096 | rawsci:gemini-4-neon: PMID:24335996 published 2013-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014484 | GO:0005096 | peptalk:claude-opus-5-5: PMID:24335996 published 2013-01-01, before model cutoff 2026-06-01 |
| date_window | WARN | T96060014522 | GO:0072590 | GAF date 20161018 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T96060014522 | GO:0072590 | predicted before cutoff by IBA,IEA,ISS |
| homolog_leakage | WARN | T96060014522 | GO:0072590 | known on 1 PTHR21621:SF1 homolog(s) (2 in the family) at baseline, all species checked |
| date_window | WARN | T96060014523 | GO:0072590 | GAF date 20161018 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T96060014523 | GO:0072590 | predicted before cutoff by IBA,IEA,ISS |
| homolog_leakage | WARN | T96060014523 | GO:0072590 | known on 1 PTHR21621:SF5 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T96060014742 | GO:0046332 | rawsci:claude-opus-5-5: PMID:25755279 published 2015-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014742 | GO:0046332 | rawsci:gpt-6.2-sol: PMID:25755279 published 2015-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014742 | GO:0046332 | rawsci:gemini-4-neon: PMID:25755279 published 2015-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014742 | GO:0046332 | peptalk:claude-opus-5-5: PMID:25755279 published 2015-05-01, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T96060014756 | GO:0005515 | known on 2 PTHR22696:SF1 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T96060014756 | GO:0005515 | rawsci:claude-opus-5-5: PMID:27368102 published 2016-06-30, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014756 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:27368102 published 2016-06-30, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014756 | GO:0005515 | rawsci:gemini-4-neon: PMID:27368102 published 2016-06-30, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014756 | GO:0005515 | peptalk:claude-opus-5-5: PMID:27368102 published 2016-06-30, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014756 | GO:0061630 | rawsci:claude-opus-5-5: PMID:25254379 published 2014-09-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014756 | GO:0061630 | rawsci:gpt-6.2-sol: PMID:25254379 published 2014-09-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014756 | GO:0061630 | rawsci:gemini-4-neon: PMID:25254379 published 2014-09-25, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014756 | GO:0061630 | peptalk:claude-opus-5-5: PMID:25254379 published 2014-09-25, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060014756 | GO:0061630 | protein name 'E3 ubiquitin-protein ligase RNF26' shares ['ligase', 'ubiquitin'] with the target label (FULL-header conditions) |
| date_window | WARN | T96060014777 | GO:0016651 | GAF date 20170123 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T96060014777 | GO:0051379 | rawsci:claude-opus-5-5: PMID:23964689 published 2013-09-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014777 | GO:0051379 | rawsci:gpt-6.2-sol: PMID:23964689 published 2013-09-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014777 | GO:0051379 | rawsci:gemini-4-neon: PMID:23964689 published 2013-09-18, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014777 | GO:0051379 | peptalk:claude-opus-5-5: PMID:23964689 published 2013-09-18, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014777 | GO:0070404 | rawsci:claude-opus-5-5: PMID:25531177 published 2015-01-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014777 | GO:0070404 | rawsci:gpt-6.2-sol: PMID:25531177 published 2015-01-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014777 | GO:0070404 | rawsci:gemini-4-neon: PMID:25531177 published 2015-01-27, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014777 | GO:0070404 | peptalk:claude-opus-5-5: PMID:25531177 published 2015-01-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014777 | GO:0097621 | rawsci:claude-opus-5-5: PMID:15841207 published 2005-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014777 | GO:0097621 | rawsci:gpt-6.2-sol: PMID:15841207 published 2005-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014777 | GO:0097621 | rawsci:gemini-4-neon: PMID:15841207 published 2005-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014777 | GO:0097621 | peptalk:claude-opus-5-5: PMID:15841207 published 2005-05-01, before model cutoff 2026-06-01 |
| novelty | FAIL | T96060014778 | GO:0070006 | already known at baseline from 1 row(s) |
| date_window | WARN | T96060014778 | GO:0070006 | GAF date 20170126 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T96060014778 | GO:0070006 | predicted before cutoff by IBA,IEA |
| near_duplicate | WARN | T96060014778 | GO:0070006 | closest baseline term GO:0070006 metalloaminopeptidase activity (Lin 1.00) |
| reference_recency | WARN | T96060014778 | GO:0070006 | rawsci:claude-opus-5-5: PMID:11017071 published 2000-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014778 | GO:0070006 | rawsci:gpt-6.2-sol: PMID:11017071 published 2000-10-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014778 | GO:0070006 | rawsci:gemini-4-neon: PMID:11017071 published 2000-10-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014778 | GO:0070006 | peptalk:claude-opus-5-5: PMID:11017071 published 2000-10-01, before model cutoff 2026-06-01 |
| date_window | WARN | T96060014856 | GO:0004750 | GAF date 20170125 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T96060014856 | GO:0004750 | predicted before cutoff by IBA,IEA |
| reference_recency | WARN | T96060014856 | GO:0004750 | rawsci:claude-opus-5-5: PMID:7396409 published 1980-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014856 | GO:0004750 | rawsci:gpt-6.2-sol: PMID:7396409 published 1980-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060014856 | GO:0004750 | rawsci:gemini-4-neon: PMID:7396409 published 1980-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060014856 | GO:0004750 | peptalk:claude-opus-5-5: PMID:7396409 published 1980-05-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060014856 | GO:0004750 | protein name 'Ribulose-phosphate 3-epimerase-like protein 1' shares ['3', 'epimerase', 'phosphate', 'ribulose'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T96060015038 | GO:0017124 | rawsci:claude-opus-5-5: PMID:11877430 published 2002-08-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060015038 | GO:0017124 | rawsci:gpt-6.2-sol: PMID:11877430 published 2002-08-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060015038 | GO:0017124 | rawsci:gemini-4-neon: PMID:11877430 published 2002-08-16, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060015038 | GO:0017124 | peptalk:claude-opus-5-5: PMID:11877430 published 2002-08-16, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060015080 | GO:0005509 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060015080 | GO:0005509 | rawsci:claude-opus-5-5: PMID:11747429 published 2001-12-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060015080 | GO:0005509 | rawsci:gpt-6.2-sol: PMID:11747429 published 2001-12-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060015080 | GO:0005509 | rawsci:gemini-4-neon: PMID:11747429 published 2001-12-25, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060015080 | GO:0005509 | peptalk:claude-opus-5-5: PMID:11747429 published 2001-12-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060015080 | GO:0005515 | rawsci:claude-opus-5-5: PMID:11747429 published 2001-12-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060015080 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:11747429 published 2001-12-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060015080 | GO:0005515 | rawsci:gemini-4-neon: PMID:11747429 published 2001-12-25, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060015080 | GO:0005515 | peptalk:claude-opus-5-5: PMID:11747429 published 2001-12-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060015080 | GO:0042803 | rawsci:claude-opus-5-5: PMID:11747429 published 2001-12-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060015080 | GO:0042803 | rawsci:gpt-6.2-sol: PMID:11747429 published 2001-12-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060015080 | GO:0042803 | rawsci:gemini-4-neon: PMID:11747429 published 2001-12-25, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060015080 | GO:0042803 | peptalk:claude-opus-5-5: PMID:11747429 published 2001-12-25, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060015955 | GO:0003924 | rawsci:claude-opus-5-5: PMID:19734146 published 2009-10-30, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060015955 | GO:0003924 | rawsci:gpt-6.2-sol: PMID:19734146 published 2009-10-30, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060015955 | GO:0003924 | rawsci:gemini-4-neon: PMID:19734146 published 2009-10-30, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060015955 | GO:0003924 | peptalk:claude-opus-5-5: PMID:19734146 published 2009-10-30, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060015955 | GO:0003924 | protein name 'Nuclear GTPase SLIP-GC' shares ['gtpase'] with the target label (FULL-header conditions) |
| date_window | WARN | T96060016090 | GO:0046872 | GAF date 20160923 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T96060016090 | GO:0046872 | rawsci:claude-opus-5-5: PMID:16246365 published 2005-12-02, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060016090 | GO:0046872 | rawsci:gpt-6.2-sol: PMID:16246365 published 2005-12-02, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060016090 | GO:0046872 | rawsci:gemini-4-neon: PMID:16246365 published 2005-12-02, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060016090 | GO:0046872 | peptalk:claude-opus-5-5: PMID:16246365 published 2005-12-02, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060016192 | GO:0036122 | rawsci:claude-opus-5-5: PMID:15020244 published 2004-04-02, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060016192 | GO:0036122 | rawsci:gpt-6.2-sol: PMID:15020244 published 2004-04-02, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060016192 | GO:0036122 | rawsci:gemini-4-neon: PMID:15020244 published 2004-04-02, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060016192 | GO:0036122 | peptalk:claude-opus-5-5: PMID:15020244 published 2004-04-02, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060016192 | GO:0098821 | rawsci:claude-opus-5-5: PMID:15020244 published 2004-04-02, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060016192 | GO:0098821 | rawsci:gpt-6.2-sol: PMID:15020244 published 2004-04-02, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060016192 | GO:0098821 | rawsci:gemini-4-neon: PMID:15020244 published 2004-04-02, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060016192 | GO:0098821 | peptalk:claude-opus-5-5: PMID:15020244 published 2004-04-02, before model cutoff 2026-06-01 |
| novelty | FAIL | T96060016381 | GO:0004756 | already known at baseline from 1 row(s) |
| date_window | WARN | T96060016381 | GO:0004756 | GAF date 20170126 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T96060016381 | GO:0004756 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T96060016381 | GO:0004756 | known on 1 PTHR10256:SF1 homolog(s) (3 in the family) at baseline, all species checked |
| near_duplicate | WARN | T96060016381 | GO:0004756 | closest baseline term GO:0004756 selenide, water dikinase activity (Lin 1.00) |
| header_leakage | WARN | T96060016381 | GO:0004756 | protein name 'Selenide, water dikinase 2' shares ['dikinase', 'selenide', 'water'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T96060016545 | GO:0001047 | rawsci:claude-opus-5-5: PMID:18676404 published 2008-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060016545 | GO:0001047 | rawsci:gpt-6.2-sol: PMID:18676404 published 2008-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060016545 | GO:0001047 | rawsci:gemini-4-neon: PMID:18676404 published 2008-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060016545 | GO:0001047 | peptalk:claude-opus-5-5: PMID:18676404 published 2008-11-01, before model cutoff 2026-06-01 |
| date_window | WARN | T96060016549 | GO:0004062 | GAF date 20170201 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T96060016549 | GO:0004062 | predicted before cutoff by IEA |
| date_window | WARN | T96060016569 | GO:0004062 | GAF date 20170201 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T96060017387 | GO:0020037 | rawsci:claude-opus-5-5: PMID:21387410 published 2011-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017387 | GO:0020037 | rawsci:gpt-6.2-sol: PMID:21387410 published 2011-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017387 | GO:0020037 | rawsci:gemini-4-neon: PMID:21387410 published 2011-04-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060017387 | GO:0020037 | peptalk:claude-opus-5-5: PMID:21387410 published 2011-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017387 | GO:0042803 | rawsci:claude-opus-5-5: PMID:21387410 published 2011-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017387 | GO:0042803 | rawsci:gpt-6.2-sol: PMID:21387410 published 2011-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017387 | GO:0042803 | rawsci:gemini-4-neon: PMID:21387410 published 2011-04-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060017387 | GO:0042803 | peptalk:claude-opus-5-5: PMID:21387410 published 2011-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017500 | GO:0031835 | rawsci:claude-opus-5-5: PMID:12716968 published 2003-05-13, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017500 | GO:0031835 | rawsci:gpt-6.2-sol: PMID:12716968 published 2003-05-13, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017500 | GO:0031835 | rawsci:gemini-4-neon: PMID:12716968 published 2003-05-13, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060017500 | GO:0031835 | peptalk:claude-opus-5-5: PMID:12716968 published 2003-05-13, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017500 | GO:0031837 | rawsci:claude-opus-5-5: PMID:12716968 published 2003-05-13, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017500 | GO:0031837 | rawsci:gpt-6.2-sol: PMID:12716968 published 2003-05-13, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017500 | GO:0031837 | rawsci:gemini-4-neon: PMID:12716968 published 2003-05-13, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060017500 | GO:0031837 | peptalk:claude-opus-5-5: PMID:12716968 published 2003-05-13, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017500 | GO:0048018 | rawsci:claude-opus-5-5: PMID:12716968 published 2003-05-13, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017500 | GO:0048018 | rawsci:gpt-6.2-sol: PMID:12716968 published 2003-05-13, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017500 | GO:0048018 | rawsci:gemini-4-neon: PMID:12716968 published 2003-05-13, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060017500 | GO:0048018 | peptalk:claude-opus-5-5: PMID:12716968 published 2003-05-13, before model cutoff 2026-06-01 |
| novelty | FAIL | T96060017531 | GO:0001228 | already known at baseline from 1 row(s) |
| date_window | WARN | T96060017531 | GO:0001228 | GAF date 20161125 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| near_duplicate | WARN | T96060017531 | GO:0001228 | closest baseline term GO:0001228 transcriptional activator activity, RNA polymerase II transcription regulatory region sequence-specific DNA binding (Lin 1.00) |
| reference_recency | WARN | T96060017531 | GO:0001228 | rawsci:claude-opus-5-5: PMID:10869550 published 2000-06-23, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017531 | GO:0001228 | rawsci:gpt-6.2-sol: PMID:10869550 published 2000-06-23, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017531 | GO:0001228 | rawsci:gemini-4-neon: PMID:10869550 published 2000-06-23, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060017531 | GO:0001228 | peptalk:claude-opus-5-5: PMID:10869550 published 2000-06-23, before model cutoff 2026-06-01 |
| novelty | FAIL | T96060017531 | GO:0043565 | already known at baseline from 1 row(s) |
| date_window | WARN | T96060017531 | GO:0043565 | GAF date 20161125 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T96060017531 | GO:0043565 | predicted before cutoff by IEA |
| near_duplicate | WARN | T96060017531 | GO:0043565 | closest baseline term GO:0043565 sequence-specific DNA binding (Lin 1.00) |
| reference_recency | WARN | T96060017531 | GO:0043565 | rawsci:claude-opus-5-5: PMID:10869550 published 2000-06-23, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017531 | GO:0043565 | rawsci:gpt-6.2-sol: PMID:10869550 published 2000-06-23, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017531 | GO:0043565 | rawsci:gemini-4-neon: PMID:10869550 published 2000-06-23, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060017531 | GO:0043565 | peptalk:claude-opus-5-5: PMID:10869550 published 2000-06-23, before model cutoff 2026-06-01 |
| date_window | WARN | T96060017543 | GO:0009019 | GAF date 20160726 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| reference_recency | WARN | T96060017543 | GO:0009019 | rawsci:claude-opus-5-5: PMID:23042678 published 2012-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017543 | GO:0009019 | rawsci:gpt-6.2-sol: PMID:23042678 published 2012-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017543 | GO:0009019 | rawsci:gemini-4-neon: PMID:23042678 published 2012-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060017543 | GO:0009019 | peptalk:claude-opus-5-5: PMID:23042678 published 2012-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017706 | GO:0005515 | rawsci:claude-opus-5-5: PMID:24454821 published 2014-01-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017706 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:24454821 published 2014-01-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017706 | GO:0005515 | rawsci:gemini-4-neon: PMID:24454821 published 2014-01-14, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060017706 | GO:0005515 | peptalk:claude-opus-5-5: PMID:24454821 published 2014-01-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017706 | GO:0042803 | rawsci:claude-opus-5-5: PMID:24454821 published 2014-01-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017706 | GO:0042803 | rawsci:gpt-6.2-sol: PMID:24454821 published 2014-01-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017706 | GO:0042803 | rawsci:gemini-4-neon: PMID:24454821 published 2014-01-14, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060017706 | GO:0042803 | peptalk:claude-opus-5-5: PMID:24454821 published 2014-01-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017706 | GO:0046982 | rawsci:claude-opus-5-5: PMID:24454821 published 2014-01-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017706 | GO:0046982 | rawsci:gpt-6.2-sol: PMID:24454821 published 2014-01-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017706 | GO:0046982 | rawsci:gemini-4-neon: PMID:24454821 published 2014-01-14, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060017706 | GO:0046982 | peptalk:claude-opus-5-5: PMID:24454821 published 2014-01-14, before model cutoff 2026-06-01 |
| date_window | WARN | T96060017895 | GO:0016206 | GAF date 20170110 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T96060017895 | GO:0016206 | predicted before cutoff by IEA,ISS |
| homolog_leakage | WARN | T96060017895 | GO:0016206 | known on 1 PTHR43836:SF1 homolog(s) (5 in the family) at baseline, all species checked |
| header_leakage | WARN | T96060017895 | GO:0016206 | protein name 'Transmembrane O-methyltransferase' shares ['methyltransferase', 'o'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T96060017967 | GO:0015631 | rawsci:claude-opus-5-5: PMID:17105200 published 2006-11-21, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017967 | GO:0015631 | rawsci:gpt-6.2-sol: PMID:17105200 published 2006-11-21, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060017967 | GO:0015631 | rawsci:gemini-4-neon: PMID:17105200 published 2006-11-21, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060017967 | GO:0015631 | peptalk:claude-opus-5-5: PMID:17105200 published 2006-11-21, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018291 | GO:0019900 | rawsci:claude-opus-5-5: PMID:23036704 published 2012-12-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018291 | GO:0019900 | rawsci:gpt-6.2-sol: PMID:23036704 published 2012-12-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018291 | GO:0019900 | rawsci:gemini-4-neon: PMID:23036704 published 2012-12-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060018291 | GO:0019900 | peptalk:claude-opus-5-5: PMID:23036704 published 2012-12-15, before model cutoff 2026-06-01 |
| date_window | WARN | T96060018318 | GO:0070740 | GAF date 20160330 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| date_window | WARN | T96060018320 | GO:0070740 | GAF date 20160330 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| date_window | WARN | T96060018324 | GO:0070740 | GAF date 20160330 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| date_window | WARN | T96060018328 | GO:0070735 | GAF date 20170110 before cutoff yet absent from baseline (late export or filtered from the baseline release) |
| prior_prediction | WARN | T96060018328 | GO:0070735 | predicted before cutoff by ISS |
| homolog_leakage | WARN | T96060018328 | GO:0070735 | known on 1 PTHR45870:SF3 homolog(s) (12 in the family) at baseline, all species checked |
| prior_prediction | WARN | T96060018330 | GO:0004835 | predicted before cutoff by IEA |
| homolog_leakage | WARN | T96060018330 | GO:0004835 | known on 2 PTHR46570:SF1 homolog(s) (2 in the family) at baseline, all species checked |
| reference_recency | WARN | T96060018330 | GO:0004835 | rawsci:claude-opus-5-5: PMID:25908662 published 2015-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018330 | GO:0004835 | rawsci:gpt-6.2-sol: PMID:25908662 published 2015-05-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018330 | GO:0004835 | rawsci:gemini-4-neon: PMID:25908662 published 2015-05-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060018330 | GO:0004835 | peptalk:claude-opus-5-5: PMID:25908662 published 2015-05-15, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060018330 | GO:0004835 | protein name 'Tubulin--tyrosine ligase' shares ['ligase', 'tubulin', 'tyrosine'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T96060018421 | GO:0000987 | rawsci:claude-opus-5-5: PMID:16260628 published 2005-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018421 | GO:0000987 | rawsci:gpt-6.2-sol: PMID:16260628 published 2005-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018421 | GO:0000987 | rawsci:gemini-4-neon: PMID:16260628 published 2005-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060018421 | GO:0000987 | peptalk:claude-opus-5-5: PMID:16260628 published 2005-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018421 | GO:0043565 | rawsci:claude-opus-5-5: PMID:23332764 published 2013-01-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018421 | GO:0043565 | rawsci:gpt-6.2-sol: PMID:23332764 published 2013-01-17, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018421 | GO:0043565 | rawsci:gemini-4-neon: PMID:23332764 published 2013-01-17, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060018421 | GO:0043565 | peptalk:claude-opus-5-5: PMID:23332764 published 2013-01-17, before model cutoff 2026-06-01 |
| present_in_current | FAIL | T96060018429 | GO:0003723 | term not on this protein in current release |
| homolog_leakage | WARN | T96060018429 | GO:0004843 | known on 5 PTHR24006:SF651 homolog(s) (49 in the family) at baseline, all species checked |
| reference_recency | WARN | T96060018429 | GO:0004843 | rawsci:claude-opus-5-5: PMID:17109758 published 2006-11-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018429 | GO:0004843 | rawsci:gpt-6.2-sol: PMID:17109758 published 2006-11-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018429 | GO:0004843 | rawsci:gemini-4-neon: PMID:17109758 published 2006-11-16, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060018429 | GO:0004843 | peptalk:claude-opus-5-5: PMID:17109758 published 2006-11-16, before model cutoff 2026-06-01 |
| present_in_current | FAIL | T96060018429 | GO:0005540 | term not on this protein in current release |
| reference_recency | WARN | T96060018443 | GO:0003723 | rawsci:claude-opus-5-5: PMID:17109758 published 2006-11-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018443 | GO:0003723 | rawsci:gpt-6.2-sol: PMID:17109758 published 2006-11-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018443 | GO:0003723 | rawsci:gemini-4-neon: PMID:17109758 published 2006-11-16, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060018443 | GO:0003723 | peptalk:claude-opus-5-5: PMID:17109758 published 2006-11-16, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T96060018443 | GO:0004843 | known on 5 PTHR24006:SF651 homolog(s) (49 in the family) at baseline, all species checked |
| reference_recency | WARN | T96060018443 | GO:0004843 | rawsci:claude-opus-5-5: PMID:10936051 published 2000-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018443 | GO:0004843 | rawsci:gpt-6.2-sol: PMID:10936051 published 2000-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018443 | GO:0004843 | rawsci:gemini-4-neon: PMID:10936051 published 2000-08-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060018443 | GO:0004843 | peptalk:claude-opus-5-5: PMID:10936051 published 2000-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018443 | GO:0005540 | rawsci:claude-opus-5-5: PMID:17109758 published 2006-11-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018443 | GO:0005540 | rawsci:gpt-6.2-sol: PMID:17109758 published 2006-11-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018443 | GO:0005540 | rawsci:gemini-4-neon: PMID:17109758 published 2006-11-16, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060018443 | GO:0005540 | peptalk:claude-opus-5-5: PMID:17109758 published 2006-11-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018517 | GO:0030332 | rawsci:claude-opus-5-5: PMID:15749827 published 2005-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018517 | GO:0030332 | rawsci:gpt-6.2-sol: PMID:15749827 published 2005-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018517 | GO:0030332 | rawsci:gemini-4-neon: PMID:15749827 published 2005-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060018517 | GO:0030332 | peptalk:claude-opus-5-5: PMID:15749827 published 2005-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018517 | GO:0044390 | rawsci:claude-opus-5-5: PMID:15749827 published 2005-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018517 | GO:0044390 | rawsci:gpt-6.2-sol: PMID:15749827 published 2005-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018517 | GO:0044390 | rawsci:gemini-4-neon: PMID:15749827 published 2005-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060018517 | GO:0044390 | peptalk:claude-opus-5-5: PMID:15749827 published 2005-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018517 | GO:0061630 | rawsci:claude-opus-5-5: PMID:15749827 published 2005-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018517 | GO:0061630 | rawsci:gpt-6.2-sol: PMID:15749827 published 2005-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018517 | GO:0061630 | rawsci:gemini-4-neon: PMID:15749827 published 2005-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060018517 | GO:0061630 | peptalk:claude-opus-5-5: PMID:15749827 published 2005-02-01, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060018517 | GO:0061630 | protein name 'E3 ubiquitin-protein ligase E3D' shares ['ligase', 'ubiquitin'] with the target label (FULL-header conditions) |
| prior_prediction | WARN | T96060018553 | GO:0036459 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060018553 | GO:0036459 | rawsci:claude-opus-5-5: PMID:10958632 published 2000-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018553 | GO:0036459 | rawsci:gpt-6.2-sol: PMID:10958632 published 2000-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018553 | GO:0036459 | rawsci:gemini-4-neon: PMID:10958632 published 2000-08-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060018553 | GO:0036459 | peptalk:claude-opus-5-5: PMID:10958632 published 2000-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018852 | GO:0042802 | rawsci:claude-opus-5-5: PMID:26228159 published 2015-07-31, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018852 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:26228159 published 2015-07-31, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060018852 | GO:0042802 | rawsci:gemini-4-neon: PMID:26228159 published 2015-07-31, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060018852 | GO:0042802 | peptalk:claude-opus-5-5: PMID:26228159 published 2015-07-31, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T96060019073 | GO:0005515 | known on 1 PTHR45938:SF7 homolog(s) (3 in the family) at baseline, all species checked |
| reference_recency | WARN | T96060019073 | GO:0005515 | rawsci:claude-opus-5-5: PMID:18596030 published 2008-08-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019073 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:18596030 published 2008-08-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019073 | GO:0005515 | rawsci:gemini-4-neon: PMID:18596030 published 2008-08-29, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060019073 | GO:0005515 | peptalk:claude-opus-5-5: PMID:18596030 published 2008-08-29, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019073 | GO:0048019 | rawsci:claude-opus-5-5: PMID:21054789 published 2010-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019073 | GO:0048019 | rawsci:gpt-6.2-sol: PMID:21054789 published 2010-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019073 | GO:0048019 | rawsci:gemini-4-neon: PMID:21054789 published 2010-12-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060019073 | GO:0048019 | peptalk:claude-opus-5-5: PMID:21054789 published 2010-12-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019073 | GO:0050431 | rawsci:claude-opus-5-5: PMID:12595574 published 2003-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019073 | GO:0050431 | rawsci:gpt-6.2-sol: PMID:12595574 published 2003-06-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019073 | GO:0050431 | rawsci:gemini-4-neon: PMID:12595574 published 2003-06-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060019073 | GO:0050431 | peptalk:claude-opus-5-5: PMID:12595574 published 2003-06-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T96060019148 | GO:0003779 | predicted before cutoff by IEA |
| reference_recency | WARN | T96060019148 | GO:0003779 | rawsci:claude-opus-5-5: PMID:15454575 published 2004-10-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019148 | GO:0003779 | rawsci:gpt-6.2-sol: PMID:15454575 published 2004-10-15, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019148 | GO:0003779 | rawsci:gemini-4-neon: PMID:15454575 published 2004-10-15, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060019148 | GO:0003779 | peptalk:claude-opus-5-5: PMID:15454575 published 2004-10-15, before model cutoff 2026-06-01 |
| header_leakage | WARN | T96060019148 | GO:0003779 | protein name 'Xin actin-binding repeat-containing protein 2' shares ['actin', 'binding'] with the target label (FULL-header conditions) |
| reference_recency | WARN | T96060019755 | GO:0042803 | rawsci:claude-opus-5-5: PMID:12801647 published 2003-05-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019755 | GO:0042803 | rawsci:gpt-6.2-sol: PMID:12801647 published 2003-05-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019755 | GO:0042803 | rawsci:gemini-4-neon: PMID:12801647 published 2003-05-22, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060019755 | GO:0042803 | peptalk:claude-opus-5-5: PMID:12801647 published 2003-05-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019755 | GO:0046982 | rawsci:claude-opus-5-5: PMID:12801647 published 2003-05-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019755 | GO:0046982 | rawsci:gpt-6.2-sol: PMID:12801647 published 2003-05-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019755 | GO:0046982 | rawsci:gemini-4-neon: PMID:12801647 published 2003-05-22, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060019755 | GO:0046982 | peptalk:claude-opus-5-5: PMID:12801647 published 2003-05-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019928 | GO:0003714 | rawsci:claude-opus-5-5: PMID:12920234 published 2003-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019928 | GO:0003714 | rawsci:gpt-6.2-sol: PMID:12920234 published 2003-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019928 | GO:0003714 | rawsci:gemini-4-neon: PMID:12920234 published 2003-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060019928 | GO:0003714 | peptalk:claude-opus-5-5: PMID:12920234 published 2003-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019928 | GO:0008134 | rawsci:claude-opus-5-5: PMID:12920234 published 2003-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019928 | GO:0008134 | rawsci:gpt-6.2-sol: PMID:12920234 published 2003-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019928 | GO:0008134 | rawsci:gemini-4-neon: PMID:12920234 published 2003-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060019928 | GO:0008134 | peptalk:claude-opus-5-5: PMID:12920234 published 2003-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019928 | GO:0048019 | rawsci:claude-opus-5-5: PMID:12920234 published 2003-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019928 | GO:0048019 | rawsci:gpt-6.2-sol: PMID:12920234 published 2003-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019928 | GO:0048019 | rawsci:gemini-4-neon: PMID:12920234 published 2003-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060019928 | GO:0048019 | peptalk:claude-opus-5-5: PMID:12920234 published 2003-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019928 | GO:0050682 | rawsci:claude-opus-5-5: PMID:12920234 published 2003-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019928 | GO:0050682 | rawsci:gpt-6.2-sol: PMID:12920234 published 2003-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T96060019928 | GO:0050682 | rawsci:gemini-4-neon: PMID:12920234 published 2003-11-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T96060019928 | GO:0050682 | peptalk:claude-opus-5-5: PMID:12920234 published 2003-11-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000027 | GO:0042802 | rawsci:claude-opus-5-5: PMID:19578361 published 2009-08-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000027 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:19578361 published 2009-08-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000027 | GO:0042802 | rawsci:gemini-4-neon: PMID:19578361 published 2009-08-20, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870000027 | GO:0042802 | peptalk:claude-opus-5-5: PMID:19578361 published 2009-08-20, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000225 | GO:0000976 | rawsci:claude-opus-5-5: PMID:9068635 published 1997-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000225 | GO:0000976 | rawsci:gpt-6.2-sol: PMID:9068635 published 1997-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000225 | GO:0000976 | rawsci:gemini-4-neon: PMID:9068635 published 1997-03-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870000225 | GO:0000976 | peptalk:claude-opus-5-5: PMID:9068635 published 1997-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000225 | GO:0001216 | rawsci:claude-opus-5-5: PMID:9068635 published 1997-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000225 | GO:0001216 | rawsci:gpt-6.2-sol: PMID:9068635 published 1997-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000225 | GO:0001216 | rawsci:gemini-4-neon: PMID:9068635 published 1997-03-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870000225 | GO:0001216 | peptalk:claude-opus-5-5: PMID:9068635 published 1997-03-01, before model cutoff 2026-06-01 |
| review_agreement | WARN | T992870000449 | GO:0005515 | review contests the target (REMOVE) |
| homolog_leakage | WARN | T992870000449 | GO:0005515 | known on 1 PTHR15184:SF81 homolog(s) (12 in the family) at baseline, all species checked |
| reference_recency | WARN | T992870000449 | GO:0005515 | rawsci:claude-opus-5-5: PMID:20421493 published 2010-05-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000449 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:20421493 published 2010-05-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000449 | GO:0005515 | rawsci:gemini-4-neon: PMID:20421493 published 2010-05-11, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870000449 | GO:0005515 | peptalk:claude-opus-5-5: PMID:20421493 published 2010-05-11, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T992870000449 | GO:0042802 | known on 1 PTHR15184:SF81 homolog(s) (1 in the family) at baseline, all species checked |
| reference_recency | WARN | T992870000449 | GO:0042802 | rawsci:claude-opus-5-5: PMID:21278755 published 2011-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000449 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:21278755 published 2011-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000449 | GO:0042802 | rawsci:gemini-4-neon: PMID:21278755 published 2011-03-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870000449 | GO:0042802 | peptalk:claude-opus-5-5: PMID:21278755 published 2011-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000460 | GO:0005515 | rawsci:claude-opus-5-5: PMID:17088562 published 2006-11-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000460 | GO:0005515 | rawsci:gpt-6.2-sol: PMID:17088562 published 2006-11-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000460 | GO:0005515 | rawsci:gemini-4-neon: PMID:17088562 published 2006-11-14, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870000460 | GO:0005515 | peptalk:claude-opus-5-5: PMID:17088562 published 2006-11-14, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000460 | GO:0042802 | rawsci:claude-opus-5-5: PMID:20421493 published 2010-05-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000460 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:20421493 published 2010-05-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000460 | GO:0042802 | rawsci:gemini-4-neon: PMID:20421493 published 2010-05-11, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870000460 | GO:0042802 | peptalk:claude-opus-5-5: PMID:20421493 published 2010-05-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000466 | GO:0000976 | rawsci:claude-opus-5-5: PMID:9068635 published 1997-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000466 | GO:0000976 | rawsci:gpt-6.2-sol: PMID:9068635 published 1997-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000466 | GO:0000976 | rawsci:gemini-4-neon: PMID:9068635 published 1997-03-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870000466 | GO:0000976 | peptalk:claude-opus-5-5: PMID:9068635 published 1997-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000466 | GO:0001216 | rawsci:claude-opus-5-5: PMID:9068635 published 1997-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000466 | GO:0001216 | rawsci:gpt-6.2-sol: PMID:9068635 published 1997-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000466 | GO:0001216 | rawsci:gemini-4-neon: PMID:9068635 published 1997-03-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870000466 | GO:0001216 | peptalk:claude-opus-5-5: PMID:9068635 published 1997-03-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000568 | GO:0042802 | rawsci:claude-opus-5-5: PMID:21737752 published 2011-08-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000568 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:21737752 published 2011-08-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000568 | GO:0042802 | rawsci:gemini-4-neon: PMID:21737752 published 2011-08-09, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870000568 | GO:0042802 | peptalk:claude-opus-5-5: PMID:21737752 published 2011-08-09, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000631 | GO:0042802 | rawsci:claude-opus-5-5: PMID:19396170 published 2009-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000631 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:19396170 published 2009-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000631 | GO:0042802 | rawsci:gemini-4-neon: PMID:19396170 published 2009-05-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870000631 | GO:0042802 | peptalk:claude-opus-5-5: PMID:19396170 published 2009-05-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000685 | GO:0000976 | rawsci:claude-opus-5-5: PMID:22149171 published 2012-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000685 | GO:0000976 | rawsci:gpt-6.2-sol: PMID:22149171 published 2012-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000685 | GO:0000976 | rawsci:gemini-4-neon: PMID:22149171 published 2012-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870000685 | GO:0000976 | peptalk:claude-opus-5-5: PMID:22149171 published 2012-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000685 | GO:0001216 | rawsci:claude-opus-5-5: PMID:22149171 published 2012-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000685 | GO:0001216 | rawsci:gpt-6.2-sol: PMID:22149171 published 2012-01-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000685 | GO:0001216 | rawsci:gemini-4-neon: PMID:22149171 published 2012-01-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870000685 | GO:0001216 | peptalk:claude-opus-5-5: PMID:22149171 published 2012-01-01, before model cutoff 2026-06-01 |
| homolog_leakage | WARN | T992870000828 | GO:0042802 | known on 1 PTHR43394:SF1 homolog(s) (4 in the family) at baseline, all species checked |
| reference_recency | WARN | T992870000828 | GO:0042802 | rawsci:claude-opus-5-5: PMID:18024585 published 2007-11-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000828 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:18024585 published 2007-11-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870000828 | GO:0042802 | rawsci:gemini-4-neon: PMID:18024585 published 2007-11-27, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870000828 | GO:0042802 | peptalk:claude-opus-5-5: PMID:18024585 published 2007-11-27, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001023 | GO:0000976 | rawsci:claude-opus-5-5: PMID:15703297 published 2005-02-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001023 | GO:0000976 | rawsci:gpt-6.2-sol: PMID:15703297 published 2005-02-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001023 | GO:0000976 | rawsci:gemini-4-neon: PMID:15703297 published 2005-02-22, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870001023 | GO:0000976 | peptalk:claude-opus-5-5: PMID:15703297 published 2005-02-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001023 | GO:0001130 | rawsci:claude-opus-5-5: PMID:20661307 published 2010-07-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001023 | GO:0001130 | rawsci:gpt-6.2-sol: PMID:20661307 published 2010-07-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001023 | GO:0001130 | rawsci:gemini-4-neon: PMID:20661307 published 2010-07-22, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870001023 | GO:0001130 | peptalk:claude-opus-5-5: PMID:20661307 published 2010-07-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001023 | GO:0001216 | rawsci:claude-opus-5-5: PMID:15703297 published 2005-02-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001023 | GO:0001216 | rawsci:gpt-6.2-sol: PMID:15703297 published 2005-02-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001023 | GO:0001216 | rawsci:gemini-4-neon: PMID:15703297 published 2005-02-22, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870001023 | GO:0001216 | peptalk:claude-opus-5-5: PMID:15703297 published 2005-02-22, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001052 | GO:0042802 | rawsci:claude-opus-5-5: PMID:20543831 published 2010-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001052 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:20543831 published 2010-07-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001052 | GO:0042802 | rawsci:gemini-4-neon: PMID:20543831 published 2010-07-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870001052 | GO:0042802 | peptalk:claude-opus-5-5: PMID:20543831 published 2010-07-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T992870001087 | GO:0003677 | predicted before cutoff by IEA |
| reference_recency | WARN | T992870001087 | GO:0003677 | rawsci:claude-opus-5-5: PMID:27987384 published 2017-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001087 | GO:0003677 | rawsci:gpt-6.2-sol: PMID:27987384 published 2017-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001087 | GO:0003677 | rawsci:gemini-4-neon: PMID:27987384 published 2017-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870001087 | GO:0003677 | peptalk:claude-opus-5-5: PMID:27987384 published 2017-02-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T992870001087 | GO:0003700 | predicted before cutoff by IEA |
| reference_recency | WARN | T992870001087 | GO:0003700 | rawsci:claude-opus-5-5: PMID:27987384 published 2017-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001087 | GO:0003700 | rawsci:gpt-6.2-sol: PMID:27987384 published 2017-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001087 | GO:0003700 | rawsci:gemini-4-neon: PMID:27987384 published 2017-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870001087 | GO:0003700 | peptalk:claude-opus-5-5: PMID:27987384 published 2017-02-01, before model cutoff 2026-06-01 |
| prior_prediction | WARN | T992870001087 | GO:0030170 | predicted before cutoff by IEA |
| reference_recency | WARN | T992870001087 | GO:0030170 | rawsci:claude-opus-5-5: PMID:27987384 published 2017-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001087 | GO:0030170 | rawsci:gpt-6.2-sol: PMID:27987384 published 2017-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001087 | GO:0030170 | rawsci:gemini-4-neon: PMID:27987384 published 2017-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870001087 | GO:0030170 | peptalk:claude-opus-5-5: PMID:27987384 published 2017-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001259 | GO:0000976 | rawsci:claude-opus-5-5: PMID:24007446 published 2013-09-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001259 | GO:0000976 | rawsci:gpt-6.2-sol: PMID:24007446 published 2013-09-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001259 | GO:0000976 | rawsci:gemini-4-neon: PMID:24007446 published 2013-09-05, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870001259 | GO:0000976 | peptalk:claude-opus-5-5: PMID:24007446 published 2013-09-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001259 | GO:0001216 | rawsci:claude-opus-5-5: PMID:24007446 published 2013-09-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001259 | GO:0001216 | rawsci:gpt-6.2-sol: PMID:24007446 published 2013-09-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001259 | GO:0001216 | rawsci:gemini-4-neon: PMID:24007446 published 2013-09-05, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870001259 | GO:0001216 | peptalk:claude-opus-5-5: PMID:24007446 published 2013-09-05, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001336 | GO:0042802 | rawsci:claude-opus-5-5: PMID:19478065 published 2009-06-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001336 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:19478065 published 2009-06-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001336 | GO:0042802 | rawsci:gemini-4-neon: PMID:19478065 published 2009-06-16, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870001336 | GO:0042802 | peptalk:claude-opus-5-5: PMID:19478065 published 2009-06-16, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001601 | GO:0042802 | rawsci:claude-opus-5-5: PMID:18204465 published 2008-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001601 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:18204465 published 2008-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001601 | GO:0042802 | rawsci:gemini-4-neon: PMID:18204465 published 2008-02-01, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870001601 | GO:0042802 | peptalk:claude-opus-5-5: PMID:18204465 published 2008-02-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001784 | GO:0042802 | rawsci:claude-opus-5-5: PMID:21565704 published 2011-05-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001784 | GO:0042802 | rawsci:gpt-6.2-sol: PMID:21565704 published 2011-05-11, before model cutoff 2026-06-01 |
| reference_recency | WARN | T992870001784 | GO:0042802 | rawsci:gemini-4-neon: PMID:21565704 published 2011-05-11, before model cutoff 2026-03-01 |
| reference_recency | WARN | T992870001784 | GO:0042802 | peptalk:claude-opus-5-5: PMID:21565704 published 2011-05-11, before model cutoff 2026-06-01 |

## Sources

- baseline_gaf: http://ftp.ebi.ac.uk/pub/databases/GO/goa/old/UNIPROT/goa_uniprot_all.gaf.163.gz (release UniProt-GOA 163 (2017-02-13 16:27), sha256 4d2d1e737eb08359573011d72f5fec8446282c41a705c903118158ac83d6a525)
- current_gaf: http://ftp.ebi.ac.uk/pub/databases/GO/goa/old/UNIPROT/goa_uniprot_all.gaf.172.gz (release UniProt-GOA 172 (2017-11-21 16:12), sha256 88d8feb87785007bc09a06fb95f194669317bc08ceae6e4a14aef069c3f41adc)
- current_ontology: https://release.geneontology.org/2017-12-01/ontology/go-basic.obo (release 2017-12-01, sha256 0eebb1db9f477b98b895ffb502a2523ea71a3cbcb47de11c876ad811e4f1c0b8)
- panther_subfamilies: https://rest.uniprot.org/uniprotkb/stream (release 2026_04, sha256 n/a)
- cafa3:benchmark20171115/00README.txt: https://figshare.com/articles/dataset/Supplementary_data/8135393/3 (release , sha256 928140297e671dbe1837b60c7fba4f20daa6ee5fc5d6c8376b678b06161188ca)
- cafa3:benchmark20171115/lists/mfo_all_type1.txt: https://figshare.com/articles/dataset/Supplementary_data/8135393/3 (release , sha256 897e5c9091fea1e9524aa90eea7fb78002121465fa2aebfec82cab2efaad801b)
- cafa3:benchmark20171115/groundtruth/leafonly_MFO.txt: https://figshare.com/articles/dataset/Supplementary_data/8135393/3 (release , sha256 d76a5d6e069fc7fd392e785d1f31b6986a0b10fd9747e5ac0e8bc6e811ecfc85)
- cafa3:Target files/target.10090.fasta: https://figshare.com/articles/dataset/Supplementary_data/8135393/3 (release , sha256 5f0eaa648ca2dbf198c3dcae0f851358f1d7e54f3ab1ecf20cd9b2d84353e1d9)
- cafa3:Target files/target.10116.fasta: https://figshare.com/articles/dataset/Supplementary_data/8135393/3 (release , sha256 2ebf1f0d734118ee69f01e333a9bb13df2022349d7c262c9946ab56912605f80)
- cafa3:Target files/target.160488.fasta: https://figshare.com/articles/dataset/Supplementary_data/8135393/3 (release , sha256 fb511b2ac5a052147746e7c19dc049c8c4bc32369a4a18c44ed6ba39b6550a37)
- cafa3:Target files/target.208963.fasta: https://figshare.com/articles/dataset/Supplementary_data/8135393/3 (release , sha256 9281f4c0c1fc763ecaf9b7e9b9719036e3bdfbae1270b9a0e9af6b3e1e1bb12a)
- cafa3:Target files/target.224308.fasta: https://figshare.com/articles/dataset/Supplementary_data/8135393/3 (release , sha256 48055d5d45a48637b8a22b75883b8275ce183a06c72759f51530f81db1bf9b28)
- cafa3:Target files/target.237561.fasta: https://figshare.com/articles/dataset/Supplementary_data/8135393/3 (release , sha256 a540abec0c284c126d3613f58c0e493ebbcf5940a5d6f308f69a2d59c95901f0)
- cafa3:Target files/target.243232.fasta: https://figshare.com/articles/dataset/Supplementary_data/8135393/3 (release , sha256 5d6d45b9e16bce2eae94edbf63b6e11b84cbf564237749dfa7d1b0e33b211f36)
- cafa3:Target files/target.243273.fasta: https://figshare.com/articles/dataset/Supplementary_data/8135393/3 (release , sha256 ad85880ce7f94ab6e983d788eb143a42d163bc3da20161e0c1919bba504b87e7)
- cafa3:Target files/target.273057.fasta: https://figshare.com/articles/dataset/Supplementary_data/8135393/3 (release , sha256 2cc462a453301b1aebeb3ef852815ac8afcc934f7243c96206b775a64c359b91)
- cafa3:Target files/target.284812.fasta: https://figshare.com/articles/dataset/Supplementary_data/8135393/3 (release , sha256 d982bc08b13c9f4e9c8716fd21b06d8a084241d88a024997727f7bf4438d5cdf)
- cafa3:Target files/target.3702.fasta: https://figshare.com/articles/dataset/Supplementary_data/8135393/3 (release , sha256 9f159981b27229cf13f6bbcbc5595316a76cc5dff017b5485e15468b81c41eef)
- cafa3:Target files/target.44689.fasta: https://figshare.com/articles/dataset/Supplementary_data/8135393/3 (release , sha256 08cd1798c4c90d2bdc4c27506ed04aad6943c0c6fc2f3ba911e339eea624bc21)
- cafa3:Target files/target.559292.fasta: https://figshare.com/articles/dataset/Supplementary_data/8135393/3 (release , sha256 b841d913090c57fd6d169f9bca7690b0cec2ab8a6619ece3723599b2cf04be7b)
- cafa3:Target files/target.7227.fasta: https://figshare.com/articles/dataset/Supplementary_data/8135393/3 (release , sha256 74544e26fb2441fd61558a8b1ff35565258bf266c9b3961da14bb77d998abf69)
- cafa3:Target files/target.7955.fasta: https://figshare.com/articles/dataset/Supplementary_data/8135393/3 (release , sha256 17c8779b30b939e3ee8fa5ffbfd1c881b544c113fbdcf8f62e30ce4e72e50033)
- cafa3:Target files/target.83333.fasta: https://figshare.com/articles/dataset/Supplementary_data/8135393/3 (release , sha256 301f277e8713e7cb13b27f18e28a9f0a1287cbd47be8052fd23657f829d2dca1)
- cafa3:Target files/target.8355.fasta: https://figshare.com/articles/dataset/Supplementary_data/8135393/3 (release , sha256 e2efa8ae7167a80b06f2680198466098a4b6e7279278709bcae8edba18a49f5b)
- cafa3:Target files/target.85962.fasta: https://figshare.com/articles/dataset/Supplementary_data/8135393/3 (release , sha256 38212771a2dfc310825fdf3c2e755f0bbe9f7f38dbefd28d4caff346ebbfc98c)
- cafa3:Target files/target.9606.fasta: https://figshare.com/articles/dataset/Supplementary_data/8135393/3 (release , sha256 f25c3a507caca9b56a7a459a1f73456d489bbaea0fc9fde253130ddf20848696)
- cafa3:Target files/target.99287.fasta: https://figshare.com/articles/dataset/Supplementary_data/8135393/3 (release , sha256 9c3e4cab2f78d16da3781b28bc07de2c0eb7bdcc083aecc1d515fd2e1e7a23d4)
- gene2pubmed: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi (release , sha256 n/a)
- unisave: https://rest.uniprot.org/unisave (release , sha256 n/a)
