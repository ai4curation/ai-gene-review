# Sigma-factor evidence reconciliation: batch 6

Date: 2026-12-17. Organism: Pseudomonas putida KT2440 (NCBITaxon:160488).

| Gene | Accession | Biological outcome |
| --- | --- | --- |
| rpoD / PP_0387 | Q88QU7 | Retain primary sigma-factor activity and initiation. Refine the TF parent to sigma-factor activity and DNA binding to sequence-specific DNA binding, using the distinct GO hierarchies. Keep promoter-consensus evidence separate from demonstrated target binding. |
| rpoH / PP_5108 | Q7CCA6 | Retain the heat-shock sigma role, distinguish KT2442 chaperone-perturbation physiology from KT2440 conserved-function inference, and remove an unsupported allegation that the preserved research report gave the wrong PMID. |
| fliA / PP_4341 | Q88EW1 | Retain sigma-28 promoter selection, replace the earlier physical-assembly proposal with an inferred positive-regulation-of-assembly annotation, and record activation of the bifA promoter with unresolved physical directness. |

## Evidence boundaries

QuickGO ancestry checked on 2026-12-17 places sigma-factor activity (GO:0016987) below DNA-binding transcription factor activity (GO:0003700), but not below DNA binding (GO:0003677). Core promoter sequence-specific DNA binding (GO:0001046) refines the binding claim through GO:0043565. Sigma-specific UniRule/InterPro assignments and retained HAMAP promoter-recognition features support these refinements. Broad expression-regulation rows refine to the already asserted regulation of transcription initiation (GO:2000142), a descendant of both GO:0006355 and GO:0010468.

[PMID:36748579](https://pmc.ncbi.nlm.nih.gov/articles/PMC9993120/) maps KT2440 secretion-system promoter features; it does not demonstrate direct RpoD binding or an RpoD perturbation. No RpoD target edge or secretion-process annotation is added. [PMID:25303383](https://pubmed.ncbi.nlm.nih.gov/25303383/) studies sigma-32 abundance and heat-shock expression in KT2442 chaperone mutants, not a KT2440 rpoH knockout. Motif candidates are not promoted to established RpoH targets.

[PMID:27663176](https://pmc.ncbi.nlm.nih.gov/articles/PMC5300878/) supports FliA-dependent bifA promoter activity in KT2440. The -10 and spacer mutations lose their effect in the fliA deletion background; the -35 mutation has no obvious effect. No physical binding assay is reported, so the LinkML sidecar uses `directness: unresolved`. The downstream gene is bifA/PP_0914, supported by the primary identification in [PMID:25870874](https://pubmed.ncbi.nlm.nih.gov/25870874/), whose cached abstract is sufficient for this identity claim. That earlier study used KT2442. FliA overexpression affects c-di-GMP through BifA, whereas deletion alone did not measurably change the bulk pool. BifA enzymatic activity and flagellum assembly are not assigned to the sigma factor.

## Validation and preservation

All three reviews and the regulatory sidecar pass scoped validation. The initial 64 review quotations verified against their sources; the revised reviews verify 74 quotations; the sidecar validator also checks its quotations. An independent read-only annotation-reviewer consultation found no biological blockers. No incoming review-file citations were found in tracked gene, module or GO-CAM YAML. All 26 original annotation payloads and all 19 protected source/artifact files match the retained baseline. Provider reports and their artifacts were reused verbatim. FEBA retrieval found no available local or remote source for these genes; no phenotype conclusion was inferred from that failure.

The retained Python 3.12 runtime produces version warnings against the project's 3.13 request. RpoD and RpoH also have an advisory that annotation decisions cite primary/curated sources rather than their available research reports. No full-corpus validation pass is claimed. The shared census and top-level project status are reserved for a separate status update after content merges.

## Worktree and storage

One writer uses an Orca-managed checkout from main at 3f409e4d73a84a71b5ed43eeb030206e23463637, with the retained runtime and immutable source caches. The previous three delivered PR workspaces were retired through Orca after verifying merged history and retaining unique evidence. Before this batch, campaign allocation was 17,276,028 KiB (17.69 GB), with one unfinished coordinator. Including this checkout, measured allocation is approximately 18,715,744 KiB (19.17 GB), counting shared Git once, with two unfinished workstreams. These are allocated-file measurements, not APFS physical free-space recovery.

## 2026-12-18 review follow-up

Refined the binding replacement to GO:0001046, restored gene-specific function quotes, and made the RpoH feature caution explicit in the binding row. Added FliA NEW/IC GO:1902210 from Leal-Morales et al. (PMID:34859548), preserving the KT2442 experimental context and distinguishing regulation from physical assembly. The prior source cache and provider reports remain unchanged. New append-only histories record this follow-up.
