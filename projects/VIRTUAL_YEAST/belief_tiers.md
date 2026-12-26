# A typed belief/provenance layer — curated negatives a GAF cannot give

**Workstream #2.** Script: [`export_belief_tiers.py`](export_belief_tiers.py) ·
Data: [`belief_tiers.tsv`](belief_tiers.tsv)

## The closed-world trap, concretely

A gene-association file (GAF/GOA) is a list of things a protein **does**. It never records
what a protein was considered for and judged **not** to do. So a verifiable-reward oracle
(RLVR) built on a GAF operates under a closed-world assumption with only positive labels,
and has exactly two moves for any model prediction: it is in the GAF (reward) or it is not
(penalize). The second move is wrong for a virtual cell: a prediction absent from the GAF
may be a **correct novel** discovery — the very thing the model exists to make
([RESULTS §5–6](RESULTS.md) showed domain predictors make 0 correct-novel calls on curated
genes, and reasoning-LLM predictors are original but ~2.8/5 correct with a cytosol bias). A
reward that punishes everything off the GAF trains the model to reproduce the annotation,
not the biology.

## What the reviews add: a three-valued, provenanced belief layer

This repo's reviews carry a reviewer **action** per annotation, which sorts each assertion
into a tier with a polarity. Exported over reviewed yeast + pombe (195 genes, **6,445
assertions**):

| tier | polarity | n | meaning |
|---|---|---|---|
| TRUSTED_CORE | + | 4,067 | ACCEPT — core function, reward target |
| NON_CORE | + | 1,061 | KEEP_AS_NON_CORE — true but peripheral |
| NEW | + | 40 | reviewer-proposed addition |
| MODIFIED | ~ | 340 | MODIFY — original term down-weighted, replacement is + |
| OVER_ANNOTATED | **−** | 592 | MARK_AS_OVER_ANNOTATED |
| REJECTED | **−** | 307 | REMOVE |
| NEGATIVE (NOT) | **−** | 9 | explicit negated annotation |
| UNDECIDED | 0 | 29 | abstain — mask from reward |

**Positive: 5,168 · Negative: 908 · Modified: 340 · Undecided: 29.** 80% of assertions carry
a `supporting_text`/reference as provenance (evidence code is on 100%).

## The novel asset: 908 curated true-negatives

The **908 NEGATIVE assertions are the thing a GAF structurally cannot provide** — specific
GO terms that expert review determined a protein does *not* have, each with an evidence code,
a reason, and (mostly) a citation. Examples from the export:

```
yeast/ACL4   REJECTED   GO:0030150 protein import into mitochondrial matrix
yeast/ACL4   REJECTED   GO:0045039 protein insertion into mitochondrial inner membrane
yeast/ACL4   REJECTED   GO:0030943 mitochondrion targeting sequence binding
yeast/APJ1   OVER_ANNOTATED  GO:0005515 protein binding
yeast/ASF1   OVER_ANNOTATED  GO:0001932 regulation of protein phosphorylation
```

ACL4 is a cytosolic ribosomal-protein (Rpl4) assembly chaperone; the rejected mitochondrial
terms are mis-propagations that review removed. These are gold-standard negatives: a model
that predicts "ACL4 imports proteins into mitochondria" should be penalized, and only a
curated negative set can say so.

## How an RLVR reward uses this (and escapes the trap)

The belief layer makes the reward **three-valued instead of binary**:

- prediction matches a **POSITIVE** tier → reward (weight by evidence: TRUSTED_CORE >
  NON_CORE; scale by `supporting_text` presence);
- prediction matches a **NEGATIVE** tier (incl. a descendant of a rejected/over-annotated
  term, or an ancestor of a NOT term) → **penalize** — a real true-negative signal;
- prediction matches a **MODIFIED** original → down-weight; its replacement term → reward;
- prediction in the **open-world complement** (not in any tier) → **mask / zero reward**,
  not penalize — this is the fix. Novel predictions are neither rewarded nor punished, so
  the model is free to discover without being trained to the annotation.
- **UNDECIDED** → masked.

A GAF-only oracle collapses rows 2 and 4 into one "penalize" bucket; the curated layer
separates them, which is precisely what prevents the closed-world trap.

## Pairing with the causal graph (workstream #1)

The [GO-CAM causal graph](gocam_causal_kg.md) supplies typed causal *edges* (gene → regulates
→ gene) with ECO/PMID; this layer supplies typed *node* beliefs (gene → does / does-not do a
function). Joined on the gene, they form a single evidence-weighted causal-prior: edges say
how activities connect, tiers say which node annotations to trust, down-weight, or treat as
negatives — the complete prior the Perspective asked for and a GAF cannot be.

## Caveats

1. Gene sets are **non-random** (enriched for chaperones, chromatin, metabolism), so tier
   proportions are not genome-representative.
2. Most reviews are `status: DRAFT`; actions may change.
3. Negative-matching for a reward should use **ontology subsumption** (a rejected parent
   implies its children are negative; a NOT child constrains its parents) — the TSV lists
   exact terms; the subsumption closure is left to the consumer (needs an ontology graph).
4. `MODIFIED` encodes two signals in one row (original −, replacement +); consumers should
   expand `replacement_terms`.

## Reproduce

```bash
python3 projects/VIRTUAL_YEAST/export_belief_tiers.py \
    --genes-dir genes/yeast --genes-dir genes/SCHPO
```
