# Iron- and zinc-responsive regulators: batch 13

Date: 2026-12-23 UTC. Reference organism: Pseudomonas putida KT2440.

| Regulator | Annotation outcome | Target and pathway evidence |
| --- | --- | --- |
| Fur / PP_4730 / Q88DT9 | Review all ten original rows. Keep zinc binding UNDECIDED and propose ferrous-ion binding separately by inference. Refine secondary-metabolite regulation to the existing siderophore-specific term, with homolog scope explicit. | Two native bacterioferritin expression relationships: bfralpha/PP_0482 and bfrbeta/PP_1082, positive gene-expression effects with both regulatory level and directness unresolved. The KT2440 repression reporter uses an introduced E. coli fepA-fes promoter. |
| PP_0119 / Q88RL0, predicted Zur | Review all nine seeded rows. Accept inferred zinc binding and transcriptional repression; mark secondary-metabolite regulation over-annotated. Preserve the conflicting unreviewed fur alias as an identity caveat. | RegPrecise and PRECISE321 support inferred zinc-homeostasis regulation. Their proposed targets are predictions and are not entered as experimental regulatory relationships. |

These proteins are separate loci. Iron responsiveness does not disprove zinc binding in Fur, and a Zur assignment does not establish conservation of the P. aeruginosa Np20 secondary-metabolite phenotype. The latter homolog is itself a seed behind the broad pathway transfer, so the transfer is not reported as a simple wrong-gene error.

Fur positively influences bacterioferritin expression; the reported absence of recognizable Fur boxes is consistent with indirect control but does not identify a mediator. Its downstream proteins perform iron storage. The siderophore repression evidence comes from P. aeruginosa Fur and the existing TreeGrafter inference, not from the bacterioferritin study.

## Evidence and validation

Independent annotation-reviewer consultation assessed all nineteen original rows and the Fur target evidence. Primary papers, database inferences and transcriptome predictions are distinguished in both reviews. Existing provider research, downloaded records and cached publications are preserved verbatim.

Both scoped gene validations and the Fur regulatory sidecar pass. All **30 quotations** match local sources with no missing or unchecked quotes. **58 regulatory-format tests** and targeted lint pass, including full-record/snippet acceptance of unresolved gene-expression effects and rejection of misleading target/effect combinations. The LinkML format now represents these effects explicitly; binding uncertainty alone does not resolve the regulatory level. Independent final review approved the corrected biological claims. History records accompany the gene, batch, schema and documentation changes, including review follow-up and re-scaffolded unmerged records with consistent Codex provenance.

The PP_0119 provider job is terminally cancelled and produced no report; its review is COMPLETE from the separately checked primary and comparative sources. No provider result was fabricated, overwritten or relaunched. Known validation warnings concern the retained Python 3.12 runtime versus the project 3.13 request and Fur annotations citing primary sources rather than the provider synthesis. No full-corpus validation is claimed.

## Capacity and isolation

The earlier calibration, nitrogen, aromatic and carbon PRs merged before intake, and their four worktrees were retired through Orca after retained-history and source checks. Status reconciliation is tracked in [PR #9473](https://github.com/ai4curation/ai-gene-review/pull/9473).

This batch uses one writer in an Orca-managed sparse checkout based on `b24df245cda2bd8da3793ac1786e171dea770fb6`. Allocation measured after intake is **25,222,300 KiB (25.83 GB)** across three unfinished workstreams (coordinator, status PR, metal batch), including shared Git and all discovered research-client runtimes counted once. This measures allocated files, not APFS physical free space. No local environment or lockfile change occurred.

## PR review follow-up

The accessible 2010 full text confirms the bfr::rluc reporters and Fur-positive/deleted strain comparison; the protected cache remains abstract-only and the sidecar now links verified primary-text provenance in notes. Fur zinc binding remains UNDECIDED because the primary homolog studies conflict, including a non-cysteine high-affinity zinc site and later revised site assignments; absence of cysteine does not establish surrogate-only occupancy. PP_0119 DE/GN naming conflicts are captured as two PROBABLE/CHECK UniProt source-text queries. Biological descriptions no longer contain source-provenance commentary. The explicit unresolved gene-expression level also accepts supported operon targets, with an evidence-scope caveat.
