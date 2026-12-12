# CS review notes

## Seed and family

- Seed: human CS / UniProtKB:O75390, Swiss-Prot, no pre-existing `genes/human/CS/CS-ai-review.yaml` on `origin/main`.
- PANTHER family: PTHR11739, type I citrate synthase and 2-methylcitrate synthase.
- Human reviewed family members: CS only, in PTHR11739:SF8 (`CITRATE SYNTHASE, MITOCHONDRIAL`).
- The family review already existed for yeast and bacterial citrate synthases. This PR only adds human CS as an SF8 representative and cross-checks that the PAINT rows for matrix localization, citrate synthase activity, TCA-cycle participation, and the overly broad carbohydrate-metabolism process agree with the human CS review.
- `just paint-losses human CS` reports no IRD or IKR loss on the human CS lineage.

## Research inputs

- `just fetch-gene human CS` fetched a non-empty GOA file with 27 annotation rows and seeded all 27 as distinct `existing_annotations`, preserving separate Reactome rows and all PAINT `WITH/FROM` values.
- `just deep-research human CS --provider perplexity` failed because only the `claude_code` deep-research provider is available in this checkout. I did not spawn an extra provider session; this notes file records the manual literature and family synthesis instead.
- UniProt curates human CS as the EC 2.3.3.1 mitochondrial citrate synthase precursor, with direct evidence from PMID:31141475 for the Rhea citrate synthase reaction and homodimeric mature enzyme.
- PMID:31141475 is abstract-only in the cache, but the abstract states that human citrate synthase and *A. fumigatus* 2-methylcitrate synthase were studied in parallel and reports the first human CS crystal structures.
- PMID:9543345 is abstract-only in the cache and supports CS activity/content as a human cardiac mitochondrial enzyme. It is too generic for the GO:0005975 carbohydrate metabolic process row, but compatible with the directly supported matrix and citrate synthase rows.
- The human production GO-CAM `696022cd00000603` contains a CS activity (`gomodel:696022cd00000603/696022cd00000641`) with GO:0036440 in GO:0006099, occurring in GO:0005759. `just gocam-compartments 696022cd00000603` found the model's locations and direct edges resolved, so I left a GO-CAM reference rather than adding a review.

## Annotation calls

- Core retained rows: GO:0036440 citrate synthase activity, GO:0006099 tricarboxylic acid cycle, GO:0006101 citrate metabolic process, mitochondrial and mitochondrial matrix locations, and GO:0042802 identical protein binding for the CS homodimer.
- GO:0005975 carbohydrate metabolic process is marked `MARK_AS_OVER_ANNOTATED` on both the PAINT IBA and the old human-heart IDA row. CS catalyzes acetyl-CoA entry into the TCA cycle; the carbon can come from carbohydrate, fatty-acid or amino-acid metabolism, so the carbohydrate parent is a historical overstatement.
- GO:0046912 is `TOO_GENERAL`: it is an acyltransferase parent of the exact GO:0036440 citrate synthase activity already accepted from direct and Rhea-backed evidence.
- High-throughput RNA binding, sperm-nucleus, and extracellular-exosome hits are `MARK_AS_OVER_ANNOTATED` because they are single survey hits without a reproducible CS role outside the mitochondrial matrix.
- The Reactome CLPXP/LONP1 matrix-protein events correctly assert mitochondrial matrix localization but their cached summaries do not name CS. I did not infer CS-specific degradation or binding functions from them.

## Modules

- `modules/tca_cycle.yaml` already models PTHR11739:SF8 as the type I mitochondrial citrate synthase implementation of the acetyl-CoA entry reaction.
- The CS review agrees with that module: GO:0036440, GO:0006099 and GO:0005759 are all accepted core functions.
- No one-step CS-specific module was added; the TCA-cycle module is the multi-step module that contains this family.
