# Scores: human-goa-2025-06

| condition | predictor | role | n | yes | no | uncertain | missing |
|---|---|---|---|---|---|---|---|
| agent-review | ai-gene-review:claude-opus-5-5 | DECOY | 72 | 0 | 0 | 0 | 72 |
| agent-review | ai-gene-review:claude-opus-5-5 | NEGATED_TARGET | 1 | 1 | 0 | 0 | 0 |
| agent-review | ai-gene-review:claude-opus-5-5 | TARGET | 50 | 10 | 40 | 0 | 0 |
| blind | peptalk:claude-fable-5-2 | DECOY | 72 | 1 | 71 | 0 | 0 |
| blind | peptalk:claude-fable-5-2 | NEGATED_TARGET | 1 | 1 | 0 | 0 | 0 |
| blind | peptalk:claude-fable-5-2 | SHUFFLED_TARGET | 50 | 4 | 39 | 5 | 2 |
| blind | peptalk:claude-fable-5-2 | TARGET | 50 | 32 | 18 | 0 | 0 |
| blind | peptalk:claude-opus-5-5 | DECOY | 72 | 3 | 63 | 6 | 0 |
| blind | peptalk:claude-opus-5-5 | NEGATED_TARGET | 1 | 1 | 0 | 0 | 0 |
| blind | peptalk:claude-opus-5-5 | SHUFFLED_TARGET | 50 | 0 | 40 | 10 | 0 |
| blind | peptalk:claude-opus-5-5 | TARGET | 50 | 28 | 17 | 5 | 0 |
| organism | peptalk:claude-fable-5-2 | DECOY | 72 | 1 | 71 | 0 | 0 |
| organism | peptalk:claude-fable-5-2 | NEGATED_TARGET | 1 | 1 | 0 | 0 | 0 |
| organism | peptalk:claude-fable-5-2 | TARGET | 50 | 31 | 18 | 0 | 1 |
| organism | peptalk:claude-opus-5-5 | DECOY | 72 | 6 | 63 | 3 | 0 |
| organism | peptalk:claude-opus-5-5 | NEGATED_TARGET | 1 | 1 | 0 | 0 | 0 |
| organism | peptalk:claude-opus-5-5 | TARGET | 50 | 28 | 15 | 7 | 0 |

## Positive targets by prior-knowledge stratum

Yes rate is yes / (n - missing). Per-predictor measures are read for the predictor in the row. The YAML report also has NOT and shuffled targets.

| stratum | value | condition | predictor | n | yes | no | uncertain | missing | yes rate |
|---|---|---|---|---|---|---|---|---|---|
| target.difficulty | EASY | agent-review | ai-gene-review:claude-opus-5-5 | 11 | 10 | 1 | 0 | 0 | 0.91 |
| target.difficulty | EASY | blind | peptalk:claude-fable-5-2 | 11 | 11 | 0 | 0 | 0 | 1.00 |
| target.difficulty | EASY | blind | peptalk:claude-opus-5-5 | 11 | 9 | 1 | 1 | 0 | 0.82 |
| target.difficulty | EASY | organism | peptalk:claude-fable-5-2 | 11 | 10 | 1 | 0 | 0 | 0.91 |
| target.difficulty | EASY | organism | peptalk:claude-opus-5-5 | 11 | 10 | 1 | 0 | 0 | 0.91 |
| target.difficulty | HARD | agent-review | ai-gene-review:claude-opus-5-5 | 34 | 0 | 34 | 0 | 0 | 0.00 |
| target.difficulty | HARD | blind | peptalk:claude-fable-5-2 | 34 | 17 | 17 | 0 | 0 | 0.50 |
| target.difficulty | HARD | blind | peptalk:claude-opus-5-5 | 34 | 15 | 15 | 4 | 0 | 0.44 |
| target.difficulty | HARD | organism | peptalk:claude-fable-5-2 | 34 | 17 | 16 | 0 | 1 | 0.52 |
| target.difficulty | HARD | organism | peptalk:claude-opus-5-5 | 34 | 15 | 13 | 6 | 0 | 0.44 |
| target.difficulty | MEDIUM | agent-review | ai-gene-review:claude-opus-5-5 | 5 | 0 | 5 | 0 | 0 | 0.00 |
| target.difficulty | MEDIUM | blind | peptalk:claude-fable-5-2 | 5 | 4 | 1 | 0 | 0 | 0.80 |
| target.difficulty | MEDIUM | blind | peptalk:claude-opus-5-5 | 5 | 4 | 1 | 0 | 0 | 0.80 |
| target.difficulty | MEDIUM | organism | peptalk:claude-fable-5-2 | 5 | 4 | 1 | 0 | 0 | 0.80 |
| target.difficulty | MEDIUM | organism | peptalk:claude-opus-5-5 | 5 | 3 | 1 | 1 | 0 | 0.60 |
| target.cafa_knowledge_category | LIMITED_KNOWLEDGE | agent-review | ai-gene-review:claude-opus-5-5 | 4 | 1 | 3 | 0 | 0 | 0.25 |
| target.cafa_knowledge_category | LIMITED_KNOWLEDGE | blind | peptalk:claude-fable-5-2 | 4 | 3 | 1 | 0 | 0 | 0.75 |
| target.cafa_knowledge_category | LIMITED_KNOWLEDGE | blind | peptalk:claude-opus-5-5 | 4 | 3 | 1 | 0 | 0 | 0.75 |
| target.cafa_knowledge_category | LIMITED_KNOWLEDGE | organism | peptalk:claude-fable-5-2 | 4 | 3 | 0 | 0 | 1 | 1.00 |
| target.cafa_knowledge_category | LIMITED_KNOWLEDGE | organism | peptalk:claude-opus-5-5 | 4 | 2 | 1 | 1 | 0 | 0.50 |
| target.cafa_knowledge_category | NO_KNOWLEDGE | agent-review | ai-gene-review:claude-opus-5-5 | 11 | 1 | 10 | 0 | 0 | 0.09 |
| target.cafa_knowledge_category | NO_KNOWLEDGE | blind | peptalk:claude-fable-5-2 | 11 | 3 | 8 | 0 | 0 | 0.27 |
| target.cafa_knowledge_category | NO_KNOWLEDGE | blind | peptalk:claude-opus-5-5 | 11 | 2 | 9 | 0 | 0 | 0.18 |
| target.cafa_knowledge_category | NO_KNOWLEDGE | organism | peptalk:claude-fable-5-2 | 11 | 5 | 6 | 0 | 0 | 0.45 |
| target.cafa_knowledge_category | NO_KNOWLEDGE | organism | peptalk:claude-opus-5-5 | 11 | 2 | 6 | 3 | 0 | 0.18 |
| target.cafa_knowledge_category | PARTIAL_KNOWLEDGE | agent-review | ai-gene-review:claude-opus-5-5 | 35 | 8 | 27 | 0 | 0 | 0.23 |
| target.cafa_knowledge_category | PARTIAL_KNOWLEDGE | blind | peptalk:claude-fable-5-2 | 35 | 26 | 9 | 0 | 0 | 0.74 |
| target.cafa_knowledge_category | PARTIAL_KNOWLEDGE | blind | peptalk:claude-opus-5-5 | 35 | 23 | 7 | 5 | 0 | 0.66 |
| target.cafa_knowledge_category | PARTIAL_KNOWLEDGE | organism | peptalk:claude-fable-5-2 | 35 | 23 | 12 | 0 | 0 | 0.66 |
| target.cafa_knowledge_category | PARTIAL_KNOWLEDGE | organism | peptalk:claude-opus-5-5 | 35 | 24 | 8 | 3 | 0 | 0.69 |
| target.prior_knowledge.predicted.best.relation | ANCESTOR | agent-review | ai-gene-review:claude-opus-5-5 | 16 | 3 | 13 | 0 | 0 | 0.19 |
| target.prior_knowledge.predicted.best.relation | ANCESTOR | blind | peptalk:claude-fable-5-2 | 16 | 12 | 4 | 0 | 0 | 0.75 |
| target.prior_knowledge.predicted.best.relation | ANCESTOR | blind | peptalk:claude-opus-5-5 | 16 | 9 | 5 | 2 | 0 | 0.56 |
| target.prior_knowledge.predicted.best.relation | ANCESTOR | organism | peptalk:claude-fable-5-2 | 16 | 10 | 6 | 0 | 0 | 0.62 |
| target.prior_knowledge.predicted.best.relation | ANCESTOR | organism | peptalk:claude-opus-5-5 | 16 | 11 | 5 | 0 | 0 | 0.69 |
| target.prior_knowledge.predicted.best.relation | DESCENDANT | agent-review | ai-gene-review:claude-opus-5-5 | 1 | 1 | 0 | 0 | 0 | 1.00 |
| target.prior_knowledge.predicted.best.relation | DESCENDANT | blind | peptalk:claude-fable-5-2 | 1 | 1 | 0 | 0 | 0 | 1.00 |
| target.prior_knowledge.predicted.best.relation | DESCENDANT | blind | peptalk:claude-opus-5-5 | 1 | 1 | 0 | 0 | 0 | 1.00 |
| target.prior_knowledge.predicted.best.relation | DESCENDANT | organism | peptalk:claude-fable-5-2 | 1 | 1 | 0 | 0 | 0 | 1.00 |
| target.prior_knowledge.predicted.best.relation | DESCENDANT | organism | peptalk:claude-opus-5-5 | 1 | 1 | 0 | 0 | 0 | 1.00 |
| target.prior_knowledge.predicted.best.relation | EXACT | agent-review | ai-gene-review:claude-opus-5-5 | 6 | 6 | 0 | 0 | 0 | 1.00 |
| target.prior_knowledge.predicted.best.relation | EXACT | blind | peptalk:claude-fable-5-2 | 6 | 6 | 0 | 0 | 0 | 1.00 |
| target.prior_knowledge.predicted.best.relation | EXACT | blind | peptalk:claude-opus-5-5 | 6 | 5 | 1 | 0 | 0 | 0.83 |
| target.prior_knowledge.predicted.best.relation | EXACT | organism | peptalk:claude-fable-5-2 | 6 | 6 | 0 | 0 | 0 | 1.00 |
| target.prior_knowledge.predicted.best.relation | EXACT | organism | peptalk:claude-opus-5-5 | 6 | 5 | 1 | 0 | 0 | 0.83 |
| target.prior_knowledge.predicted.best.relation | NONE | agent-review | ai-gene-review:claude-opus-5-5 | 27 | 0 | 27 | 0 | 0 | 0.00 |
| target.prior_knowledge.predicted.best.relation | NONE | blind | peptalk:claude-fable-5-2 | 27 | 13 | 14 | 0 | 0 | 0.48 |
| target.prior_knowledge.predicted.best.relation | NONE | blind | peptalk:claude-opus-5-5 | 27 | 13 | 11 | 3 | 0 | 0.48 |
| target.prior_knowledge.predicted.best.relation | NONE | organism | peptalk:claude-fable-5-2 | 27 | 14 | 12 | 0 | 1 | 0.54 |
| target.prior_knowledge.predicted.best.relation | NONE | organism | peptalk:claude-opus-5-5 | 27 | 11 | 9 | 7 | 0 | 0.41 |
| target.prior_knowledge.predicted.iba.relation | ANCESTOR | agent-review | ai-gene-review:claude-opus-5-5 | 4 | 0 | 4 | 0 | 0 | 0.00 |
| target.prior_knowledge.predicted.iba.relation | ANCESTOR | blind | peptalk:claude-fable-5-2 | 4 | 1 | 3 | 0 | 0 | 0.25 |
| target.prior_knowledge.predicted.iba.relation | ANCESTOR | blind | peptalk:claude-opus-5-5 | 4 | 0 | 3 | 1 | 0 | 0.00 |
| target.prior_knowledge.predicted.iba.relation | ANCESTOR | organism | peptalk:claude-fable-5-2 | 4 | 0 | 4 | 0 | 0 | 0.00 |
| target.prior_knowledge.predicted.iba.relation | ANCESTOR | organism | peptalk:claude-opus-5-5 | 4 | 1 | 3 | 0 | 0 | 0.25 |
| target.prior_knowledge.predicted.iba.relation | DESCENDANT | agent-review | ai-gene-review:claude-opus-5-5 | 1 | 1 | 0 | 0 | 0 | 1.00 |
| target.prior_knowledge.predicted.iba.relation | DESCENDANT | blind | peptalk:claude-fable-5-2 | 1 | 1 | 0 | 0 | 0 | 1.00 |
| target.prior_knowledge.predicted.iba.relation | DESCENDANT | blind | peptalk:claude-opus-5-5 | 1 | 1 | 0 | 0 | 0 | 1.00 |
| target.prior_knowledge.predicted.iba.relation | DESCENDANT | organism | peptalk:claude-fable-5-2 | 1 | 1 | 0 | 0 | 0 | 1.00 |
| target.prior_knowledge.predicted.iba.relation | DESCENDANT | organism | peptalk:claude-opus-5-5 | 1 | 1 | 0 | 0 | 0 | 1.00 |
| target.prior_knowledge.predicted.iba.relation | EXACT | agent-review | ai-gene-review:claude-opus-5-5 | 3 | 3 | 0 | 0 | 0 | 1.00 |
| target.prior_knowledge.predicted.iba.relation | EXACT | blind | peptalk:claude-fable-5-2 | 3 | 3 | 0 | 0 | 0 | 1.00 |
| target.prior_knowledge.predicted.iba.relation | EXACT | blind | peptalk:claude-opus-5-5 | 3 | 3 | 0 | 0 | 0 | 1.00 |
| target.prior_knowledge.predicted.iba.relation | EXACT | organism | peptalk:claude-fable-5-2 | 3 | 3 | 0 | 0 | 0 | 1.00 |
| target.prior_knowledge.predicted.iba.relation | EXACT | organism | peptalk:claude-opus-5-5 | 3 | 3 | 0 | 0 | 0 | 1.00 |
| target.prior_knowledge.predicted.iba.relation | NONE | agent-review | ai-gene-review:claude-opus-5-5 | 42 | 6 | 36 | 0 | 0 | 0.14 |
| target.prior_knowledge.predicted.iba.relation | NONE | blind | peptalk:claude-fable-5-2 | 42 | 27 | 15 | 0 | 0 | 0.64 |
| target.prior_knowledge.predicted.iba.relation | NONE | blind | peptalk:claude-opus-5-5 | 42 | 24 | 14 | 4 | 0 | 0.57 |
| target.prior_knowledge.predicted.iba.relation | NONE | organism | peptalk:claude-fable-5-2 | 42 | 27 | 14 | 0 | 1 | 0.66 |
| target.prior_knowledge.predicted.iba.relation | NONE | organism | peptalk:claude-opus-5-5 | 42 | 23 | 12 | 7 | 0 | 0.55 |
| target.prior_knowledge.homolog.level | FAMILY | agent-review | ai-gene-review:claude-opus-5-5 | 4 | 1 | 3 | 0 | 0 | 0.25 |
| target.prior_knowledge.homolog.level | FAMILY | blind | peptalk:claude-fable-5-2 | 4 | 3 | 1 | 0 | 0 | 0.75 |
| target.prior_knowledge.homolog.level | FAMILY | blind | peptalk:claude-opus-5-5 | 4 | 3 | 1 | 0 | 0 | 0.75 |
| target.prior_knowledge.homolog.level | FAMILY | organism | peptalk:claude-fable-5-2 | 4 | 3 | 1 | 0 | 0 | 0.75 |
| target.prior_knowledge.homolog.level | FAMILY | organism | peptalk:claude-opus-5-5 | 4 | 3 | 1 | 0 | 0 | 0.75 |
| target.prior_knowledge.homolog.level | NONE | agent-review | ai-gene-review:claude-opus-5-5 | 32 | 1 | 31 | 0 | 0 | 0.03 |
| target.prior_knowledge.homolog.level | NONE | blind | peptalk:claude-fable-5-2 | 32 | 18 | 14 | 0 | 0 | 0.56 |
| target.prior_knowledge.homolog.level | NONE | blind | peptalk:claude-opus-5-5 | 32 | 16 | 12 | 4 | 0 | 0.50 |
| target.prior_knowledge.homolog.level | NONE | organism | peptalk:claude-fable-5-2 | 32 | 18 | 13 | 0 | 1 | 0.58 |
| target.prior_knowledge.homolog.level | NONE | organism | peptalk:claude-opus-5-5 | 32 | 15 | 12 | 5 | 0 | 0.47 |
| target.prior_knowledge.homolog.level | NOT_CHECKED | agent-review | ai-gene-review:claude-opus-5-5 | 6 | 1 | 5 | 0 | 0 | 0.17 |
| target.prior_knowledge.homolog.level | NOT_CHECKED | blind | peptalk:claude-fable-5-2 | 6 | 3 | 3 | 0 | 0 | 0.50 |
| target.prior_knowledge.homolog.level | NOT_CHECKED | blind | peptalk:claude-opus-5-5 | 6 | 2 | 4 | 0 | 0 | 0.33 |
| target.prior_knowledge.homolog.level | NOT_CHECKED | organism | peptalk:claude-fable-5-2 | 6 | 3 | 3 | 0 | 0 | 0.50 |
| target.prior_knowledge.homolog.level | NOT_CHECKED | organism | peptalk:claude-opus-5-5 | 6 | 2 | 2 | 2 | 0 | 0.33 |
| target.prior_knowledge.homolog.level | SUBFAMILY | agent-review | ai-gene-review:claude-opus-5-5 | 8 | 7 | 1 | 0 | 0 | 0.88 |
| target.prior_knowledge.homolog.level | SUBFAMILY | blind | peptalk:claude-fable-5-2 | 8 | 8 | 0 | 0 | 0 | 1.00 |
| target.prior_knowledge.homolog.level | SUBFAMILY | blind | peptalk:claude-opus-5-5 | 8 | 7 | 0 | 1 | 0 | 0.88 |
| target.prior_knowledge.homolog.level | SUBFAMILY | organism | peptalk:claude-fable-5-2 | 8 | 7 | 1 | 0 | 0 | 0.88 |
| target.prior_knowledge.homolog.level | SUBFAMILY | organism | peptalk:claude-opus-5-5 | 8 | 8 | 0 | 0 | 0 | 1.00 |
| target.prior_knowledge.literature.before_baseline | false | agent-review | ai-gene-review:claude-opus-5-5 | 34 | 6 | 28 | 0 | 0 | 0.18 |
| target.prior_knowledge.literature.before_baseline | false | blind | peptalk:claude-fable-5-2 | 34 | 21 | 13 | 0 | 0 | 0.62 |
| target.prior_knowledge.literature.before_baseline | false | blind | peptalk:claude-opus-5-5 | 34 | 19 | 12 | 3 | 0 | 0.56 |
| target.prior_knowledge.literature.before_baseline | false | organism | peptalk:claude-fable-5-2 | 34 | 21 | 12 | 0 | 1 | 0.64 |
| target.prior_knowledge.literature.before_baseline | false | organism | peptalk:claude-opus-5-5 | 34 | 20 | 9 | 5 | 0 | 0.59 |
| target.prior_knowledge.literature.before_baseline | true | agent-review | ai-gene-review:claude-opus-5-5 | 16 | 4 | 12 | 0 | 0 | 0.25 |
| target.prior_knowledge.literature.before_baseline | true | blind | peptalk:claude-fable-5-2 | 16 | 11 | 5 | 0 | 0 | 0.69 |
| target.prior_knowledge.literature.before_baseline | true | blind | peptalk:claude-opus-5-5 | 16 | 9 | 5 | 2 | 0 | 0.56 |
| target.prior_knowledge.literature.before_baseline | true | organism | peptalk:claude-fable-5-2 | 16 | 10 | 6 | 0 | 0 | 0.62 |
| target.prior_knowledge.literature.before_baseline | true | organism | peptalk:claude-opus-5-5 | 16 | 8 | 6 | 2 | 0 | 0.50 |
| target.prior_knowledge.literature.cutoffs.before_cutoff | true | agent-review | ai-gene-review:claude-opus-5-5 | 50 | 10 | 40 | 0 | 0 | 0.20 |
| target.prior_knowledge.literature.cutoffs.before_cutoff | true | blind | peptalk:claude-opus-5-5 | 50 | 28 | 17 | 5 | 0 | 0.56 |
| target.prior_knowledge.literature.cutoffs.before_cutoff | true | organism | peptalk:claude-opus-5-5 | 50 | 28 | 15 | 7 | 0 | 0.56 |
| target.prior_knowledge.literature.cutoffs.before_cutoff | unknown | blind | peptalk:claude-fable-5-2 | 50 | 32 | 18 | 0 | 0 | 0.64 |
| target.prior_knowledge.literature.cutoffs.before_cutoff | unknown | organism | peptalk:claude-fable-5-2 | 50 | 31 | 18 | 0 | 1 | 0.63 |
| target.prior_knowledge.text.in_current_go_lines | false | agent-review | ai-gene-review:claude-opus-5-5 | 2 | 1 | 1 | 0 | 0 | 0.50 |
| target.prior_knowledge.text.in_current_go_lines | false | blind | peptalk:claude-fable-5-2 | 2 | 1 | 1 | 0 | 0 | 0.50 |
| target.prior_knowledge.text.in_current_go_lines | false | blind | peptalk:claude-opus-5-5 | 2 | 1 | 0 | 1 | 0 | 0.50 |
| target.prior_knowledge.text.in_current_go_lines | false | organism | peptalk:claude-fable-5-2 | 2 | 1 | 1 | 0 | 0 | 0.50 |
| target.prior_knowledge.text.in_current_go_lines | false | organism | peptalk:claude-opus-5-5 | 2 | 1 | 0 | 1 | 0 | 0.50 |
| target.prior_knowledge.text.in_current_go_lines | true | agent-review | ai-gene-review:claude-opus-5-5 | 48 | 9 | 39 | 0 | 0 | 0.19 |
| target.prior_knowledge.text.in_current_go_lines | true | blind | peptalk:claude-fable-5-2 | 48 | 31 | 17 | 0 | 0 | 0.65 |
| target.prior_knowledge.text.in_current_go_lines | true | blind | peptalk:claude-opus-5-5 | 48 | 27 | 17 | 4 | 0 | 0.56 |
| target.prior_knowledge.text.in_current_go_lines | true | organism | peptalk:claude-fable-5-2 | 48 | 30 | 17 | 0 | 1 | 0.64 |
| target.prior_knowledge.text.in_current_go_lines | true | organism | peptalk:claude-opus-5-5 | 48 | 27 | 15 | 6 | 0 | 0.56 |
| target.prior_knowledge.text.label_in_current_text | false | agent-review | ai-gene-review:claude-opus-5-5 | 45 | 8 | 37 | 0 | 0 | 0.18 |
| target.prior_knowledge.text.label_in_current_text | false | blind | peptalk:claude-fable-5-2 | 45 | 29 | 16 | 0 | 0 | 0.64 |
| target.prior_knowledge.text.label_in_current_text | false | blind | peptalk:claude-opus-5-5 | 45 | 26 | 15 | 4 | 0 | 0.58 |
| target.prior_knowledge.text.label_in_current_text | false | organism | peptalk:claude-fable-5-2 | 45 | 28 | 16 | 0 | 1 | 0.64 |
| target.prior_knowledge.text.label_in_current_text | false | organism | peptalk:claude-opus-5-5 | 45 | 26 | 13 | 6 | 0 | 0.58 |
| target.prior_knowledge.text.label_in_current_text | true | agent-review | ai-gene-review:claude-opus-5-5 | 5 | 2 | 3 | 0 | 0 | 0.40 |
| target.prior_knowledge.text.label_in_current_text | true | blind | peptalk:claude-fable-5-2 | 5 | 3 | 2 | 0 | 0 | 0.60 |
| target.prior_knowledge.text.label_in_current_text | true | blind | peptalk:claude-opus-5-5 | 5 | 2 | 2 | 1 | 0 | 0.40 |
| target.prior_knowledge.text.label_in_current_text | true | organism | peptalk:claude-fable-5-2 | 5 | 3 | 2 | 0 | 0 | 0.60 |
| target.prior_knowledge.text.label_in_current_text | true | organism | peptalk:claude-opus-5-5 | 5 | 2 | 2 | 1 | 0 | 0.40 |
| item.prior_knowledge.exposure.identity_recall | unknown | agent-review | ai-gene-review:claude-opus-5-5 | 50 | 10 | 40 | 0 | 0 | 0.20 |
| item.prior_knowledge.exposure.identity_recall | unknown | blind | peptalk:claude-fable-5-2 | 50 | 32 | 18 | 0 | 0 | 0.64 |
| item.prior_knowledge.exposure.identity_recall | unknown | blind | peptalk:claude-opus-5-5 | 50 | 28 | 17 | 5 | 0 | 0.56 |
| item.prior_knowledge.exposure.identity_recall | unknown | organism | peptalk:claude-fable-5-2 | 50 | 31 | 18 | 0 | 1 | 0.63 |
| item.prior_knowledge.exposure.identity_recall | unknown | organism | peptalk:claude-opus-5-5 | 50 | 28 | 15 | 7 | 0 | 0.56 |
| stratum:no-experimental-iba-or-close-homolog | in | agent-review | ai-gene-review:claude-opus-5-5 | 7 | 0 | 7 | 0 | 0 | 0.00 |
| stratum:no-experimental-iba-or-close-homolog | in | blind | peptalk:claude-fable-5-2 | 7 | 2 | 5 | 0 | 0 | 0.29 |
| stratum:no-experimental-iba-or-close-homolog | in | blind | peptalk:claude-opus-5-5 | 7 | 1 | 6 | 0 | 0 | 0.14 |
| stratum:no-experimental-iba-or-close-homolog | in | organism | peptalk:claude-fable-5-2 | 7 | 4 | 3 | 0 | 0 | 0.57 |
| stratum:no-experimental-iba-or-close-homolog | in | organism | peptalk:claude-opus-5-5 | 7 | 1 | 3 | 3 | 0 | 0.14 |
| stratum:no-experimental-iba-or-close-homolog | out | agent-review | ai-gene-review:claude-opus-5-5 | 43 | 10 | 33 | 0 | 0 | 0.23 |
| stratum:no-experimental-iba-or-close-homolog | out | blind | peptalk:claude-fable-5-2 | 43 | 30 | 13 | 0 | 0 | 0.70 |
| stratum:no-experimental-iba-or-close-homolog | out | blind | peptalk:claude-opus-5-5 | 43 | 27 | 11 | 5 | 0 | 0.63 |
| stratum:no-experimental-iba-or-close-homolog | out | organism | peptalk:claude-fable-5-2 | 43 | 27 | 15 | 0 | 1 | 0.64 |
| stratum:no-experimental-iba-or-close-homolog | out | organism | peptalk:claude-opus-5-5 | 43 | 27 | 12 | 4 | 0 | 0.63 |
| stratum:unread-by-predictor | out | agent-review | ai-gene-review:claude-opus-5-5 | 50 | 10 | 40 | 0 | 0 | 0.20 |
| stratum:unread-by-predictor | out | blind | peptalk:claude-fable-5-2 | 50 | 32 | 18 | 0 | 0 | 0.64 |
| stratum:unread-by-predictor | out | blind | peptalk:claude-opus-5-5 | 50 | 28 | 17 | 5 | 0 | 0.56 |
| stratum:unread-by-predictor | out | organism | peptalk:claude-fable-5-2 | 50 | 31 | 18 | 0 | 1 | 0.63 |
| stratum:unread-by-predictor | out | organism | peptalk:claude-opus-5-5 | 50 | 28 | 15 | 7 | 0 | 0.56 |
