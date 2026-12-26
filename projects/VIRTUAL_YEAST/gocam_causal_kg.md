# GO-CAM is the causal KG the virtual-yeast Perspective asked for

**Workstream #1.** Script: [`extract_gocam_causal_graph.py`](extract_gocam_causal_graph.py) ·
Data: [`yeast_gocam_causal_edges.tsv`](yeast_gocam_causal_edges.tsv)

## The gap this closes

The "virtual yeast" Perspective (Nature 655, 2026) asks, verbatim, for *"ontologies and
knowledge graphs encoding causal relationships among genes, pathways and organelles"* to
constrain its model routing and verifiable-reward loop — then reaches for **text-mined**
assemblies (BioGPT, INDRA) and **never mentions GO-CAM**, the hand-curated causal-activity
ontology that already encodes exactly this. This workstream materializes the yeast GO-CAM
causal graph from the repo's cached models to show what the paper left on the table.

## What a GO-CAM already encodes

Each GO-CAM activity is a typed causal unit:

```
(gene product) --enabled_by--> (molecular function) --occurs_in--> (cellular location)
                                        |
                                        +--part_of--> (biological process)
```

and activities are linked by **formal RO causal relations** carrying **ECO evidence** and
**PMID provenance**. That is a gene→pathway→organelle causal KG with belief metadata — the
thing the Perspective says it needs.

## What the extraction found (taxon NCBITaxon:559292)

| quantity | value |
|---|---|
| yeast GO-CAM models (cached) | 199 |
| models with ≥1 causal activity→activity edge | 39 |
| causal edges | 112 |
| distinct (gene, predicate, gene) causal triples | 89 |
| edges carrying a PMID reference | **106 / 112 (95%)** |

Causal predicate distribution (RO labels **resolved via the OLS MCP, not guessed**):

| n | sign | predicate | meaning |
|---|---|---|---|
| 70 | neutral | RO:0002411 | causally upstream of |
| 31 | + | RO:0002629 | directly positively regulates |
| 5 | + | RO:0002413 | provides input for |
| 2 | + | RO:0002304 | causally upstream of, positive effect |
| 1 | − | RO:0002630 | directly negatively regulates |
| 1 | − | RO:0002305 | causally upstream of, negative effect |
| 1 | − | RO:0012010 | removes input for |
| 1 | + | RO:0012009 | constitutively upstream of |

Every edge also carries the upstream MF, downstream MF, cellular location, ECO code, and
PMID — see the TSV.

## Worked example: the ergosterol C-4 demethylation module

From the "Yeast ergosterol" model, the extractor recovers a complete curated causal module
(gene-level, each edge PMID+ECO backed):

```
ERG28 --directly positively regulates--> ERG25   (molecular adaptor → C-4 methylsterol oxidase)
ERG28 --directly positively regulates--> ERG26
ERG28 --directly positively regulates--> ERG27
ERG29 --causally upstream of, positive effect--> ERG25
ERG26 --provides input for--> ERG27   (3β-hydroxysteroid dehydrogenase/decarboxylase → C3 ketoreductase)
```

This is precisely a "causal relationship among genes within a pathway, in an organelle" —
the ER membrane demethylation complex scaffolded by the Erg28 adaptor — expressed with
formal predicate semantics and evidence. A text-mining pipeline would recover, at best, a
belief-scored sentence; GO-CAM gives the typed, located, evidenced edge.

## Why this is the right prior for an AIVC (the closed-world point)

Earlier analysis ([RESULTS §6](RESULTS.md)) showed the danger of using an incomplete
curated KG as a naive verifiable-reward oracle, and that text-mined/LLM predictions import
biases (e.g. localization-to-cytosol). GO-CAM edges are the antidote because each carries
the **belief/provenance metadata** an RLVR reward actually needs to avoid penalizing correct
novel predictions:

- **formal causal semantics** — a predicate with an OLS-resolvable definition (direction +
  sign), not a free-text relation;
- **ECO evidence code** — how the causal link was established;
- **PMID provenance** — 95% of edges, so a reward can weight by evidence strength;
- **cellular location** — the compartment context the virtual yeast's spatial pillar needs,
  which the BioReason-style predictors systematically get wrong.

## Honest caveats

1. **Causal coverage is sparse.** Only **39 of 199** yeast models carry explicit
   activity→activity causal edges; the other 160 are activity collections (enabled_by +
   MF + location + BP) without curated causal wiring. GO-CAM's causal backbone is deep for
   well-studied pathways (ergosterol, peroxisomal import, RQC/ribosome quality control,
   folate/chorismate/NAD superpathways) and absent elsewhere. It is a high-precision,
   low-recall prior — the inverse of a text-mined KG.
2. **Exact-match gene resolution.** 6 of 112 edges have an unlabeled endpoint (a bare MF
   node not enabled by a gene product); these are retained in the TSV with the raw term id.
3. The cached models are a snapshot; production GO-CAM continues to grow.

## Reproduce

```bash
python3 projects/VIRTUAL_YEAST/extract_gocam_causal_graph.py \
    --out-edges projects/VIRTUAL_YEAST/yeast_gocam_causal_edges.tsv
```

## Remaining in workstream #1

- Curate `GoCamReview` (`gocams/<id>/<id>-review.yaml`) for the highest-value yeast models
  (the gocam-curation skill) — assess molecular-function typing, causal relations, and
  consistency with the gene reviews.
- Merge the causal graph with the typed annotation tiers from workstream #2 (trusted-core /
  over-annotated / negative) to produce a single evidence-weighted causal-prior export.
