# TF calibration batch 08: RsmE, KsgA and plasmid XylR

## Biological result

| Record | Calibration outcome | Curation |
| --- | --- | --- |
| Q88G93 / PP_3832 / RsmE (UniProt csrA) | Post-transcriptional RNA regulator | Review all eight original GO rows; add RNA-element-binding translation-repressor activity and a direct negative cfcR translation edge. Preserve redundancy, start-codon and indirect residual-effect limits. |
| Q88QT6 / PP_0401 / KsgA (UniProt rsmA) | Ribosomal RNA enzyme, not a TF | Review all eight original rows. Resolve the name collision with the CsrA-family RsmA at PP_4472 and refine methylation claims through their original KsgA source chains. |
| P06519 / pWW0 XylR | Plasmid TF outside the native KT2440 chromosome | Preserve identity/alternative-record evidence; withdraw the two authored catabolic-process proposals, retain activation and add Pr autorepression. |

The two new reviews use stable-locus directories to avoid symbol collisions. RsmE is not the PP_4985 methyltransferase. KsgA is not the PP_4472 RNA regulator. XylR's taxon remains 303; it is not coerced into the KT2440-only sidecar identity schema.

## Evidence and limits

RsmE cfcR binding and repression use the full primary [PMID:28677348](https://pmc.ncbi.nlm.nih.gov/articles/PMC6849547/). The target region spans the translation start; RsmA dominates the start-site effect, and residual RsmE-dependent repression after motif-B mutation is likely indirect. [PMID:33693029](https://pmc.ncbi.nlm.nih.gov/articles/PMC7937890/) adds direct RsmY binding and a wider RNA-association survey. Binding-only candidates and triple-mutant nutrient-growth phenotypes are not converted into signed RsmE edges or specific RNA-decay claims.

KsgA function is conserved catalytic inference, not a claimed KT2440 biochemical experiment. The original IPR011530 source includes HAMAP MF_00607 and TIGR00755, supporting A1518/A1519 specificity. Methylation is a current descendant of rRNA processing and modification. Yeast Dim1 and mitochondrial TFB functions are not transferred as separate bacterial functions.

For XylR, [PMID:9489676](https://pubmed.ncbi.nlm.nih.gov/9489676/) supports Pr autorepression alongside Pu/Ps activation. The preserved cache is abstract-only, and its in vitro construct is XylRdeltaA. Provider syntheses are not independent experiments. Toluene/xylene remain regulated-pathway context, not reactions executed by XylR.

## Validation and preservation

All three scoped gene validations pass, the RsmE LinkML sidecar passes, and all **102 review quotations** verify. Independent annotation-reviewer QA found no material biological blocker. All **19 original annotation payloads** are retained, and **21 protected source files** match their recorded hashes. XylR alternative_records are unchanged. Local validation resolved GO:0052908 and verified it against QuickGO. The generated shared-cache delta is retained locally and excluded from this content PR under the dedicated-refresh policy. No full-corpus validation pass is claimed. Existing Python-version/runtime advisories remain; no local environment or lockfile was changed.

Missing research was requested from Falcon with perplexity-lite fallback for both new genes; authentication and quota failures produced no report. Manual source research is recorded in notes, not attributed to a provider. Existing research/publication artifacts were not overwritten. FEBA sources were unavailable; no negative phenotype was inferred. The PSEPK MOD-description request correctly skipped. New-gene source records were obtained by the repository fetch workflow; existing publication caches were reused verbatim.

Before intake, two merged workspaces were retired after ancestry, source-retention and runtime-reference checks. Allocation was 19.33 GB across two unfinished workstreams; after this sparse checkout the checkouts/shared Git account for approximately **20.80 GB across three** (coordinator, sigma PR #8807, this batch), counting shared Git/runtime once. Allocation is not a measurement of APFS physical free-space recovery. This checkout began at 0d1253ed777af234f53b7cd955111984e680788e. Top-level project/census progress follows separately after content merges.


The final primary-text follow-up restored RsmE carbohydrate regulation to ACCEPT using the 2016 single-mutant evidence, preserving the assay’s mechanistic limits. Earlier reviewer clearance had overlooked this result; the updated row and notes supersede that initial assessment.

The expanded storage audit also counts four retained research-client cache environments (1,168,864 KiB total, shared stores counted once). Including these raises measured campaign allocation to approximately **22.00 GB**, still across three unfinished workstreams; no cache environment was deleted.

## 2026-12-21 review follow-up

Retained bacterial cytoplasm as core for RsmE and KsgA. RsmE carbohydrate regulation remains supported but is now non-core, superseding the earlier ACCEPT decision above. The Figure 6B excerpt cites PMID:27422830 directly as uncached full text; automatic cached-quote validation cannot verify that excerpt. Named the existing binding and repression GO annotations underlying the RsmE IC proposal and removed curation framing from the KsgA description.
