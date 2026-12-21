# Nitrogen-regulation evidence: batch 9

Date: 2026-12-19. Reference organism: Pseudomonas putida KT2440.

| Regulator | Review outcome | Target evidence |
| --- | --- | --- |
| NtrC / GlnG / PP_5048 / Q88CY1 | Retain response-regulator, activator and repressor functions. Refine the electronic transcription-regulation row only to activation, matching its own sigma54-interaction-domain source. | Four direct relationships: activates glnK, codB and ureD; represses gdhA. |
| RpoN / PP_0952 / P0A171 | Retain sigma54 activity. Refine experimental promoter binding to core-promoter binding; the generic electronic DNA-binding row is TOO_GENERAL because its own IPR007046 source describes core-RNAP association. Re-anchor the inherited core-RNAP-binding proposal as IC rather than unspecified ISS. | The ADP-derived PatzR assay supports the P. putida protein mechanism, not a native KT2440 target assignment. |

The NtrC sidecar distinguishes the KT2442 reporter background from KT2440 reference-locus coordinates. Purified constitutive NtrC and promoter-open-complex assays are not described as wild-type full-length transcription assays. Binding-only dppA evidence is excluded from the signed target set. The gdhA repression mechanism need not require phosphorylation. Nitrogen utilization is regulated by NtrC; downstream uptake and metabolic reactions are not assigned to the regulator.

The five generic protein–DNA-complex rows are marked over-annotated under the GO:0032993 comment excluding transcription-factor complexes merely interacting with DNA. The binding experiments and their molecular-function claims remain supported. This is an ontology-scope decision, not an accusation of wrong-gene attribution.

RpoN's TOL-plasmid examples are distinguished from native chromosomal regulation, and the P. aeruginosa crcZ study remains comparative context. No broad regulon or pathway-execution annotations are inferred from these examples. Primary-source links and exact excerpts are retained in the gene notes; existing research reports and downloaded publication records are preserved.

## Validation and limits

Both scoped gene validations and the four-relationship LinkML sidecar pass. All **80 quotations** verify, with none unchecked or missing. All **31 original annotation payloads** and **19 protected source/artifact files** match the retained baseline. Gene identities, shared caches, the lockfile and the shared runtime are unchanged. Three append-only history records accompany this batch.

The shared Python 3.12 runtime produces compatibility advisories against the project's 3.13 request. RpoN also has an action-consistency advisory for ACCEPT versus MODIFY on the same binding term: the experimental row supports the more specific core-promoter term, while the ARBA row is retained at its own supported granularity, following the source-specific refinement rule. This is documented rather than erased by substituting evidence between rows. FEBA retrieval was unavailable for both genes; no fitness artifact or phenotype inference was manufactured. No full-corpus validation pass is claimed.

An independent annotation-reviewer consultation checked both genes and corrected the initial RpoN signature attribution before delivery. Shared project/census status will be updated separately after content merges.

## Capacity

The merged batch-6 checkout was verified and retired through Orca before intake. Allocation before this batch was approximately **20.58 GB**, with two unfinished workstreams. This batch uses one new Orca-managed sparse checkout based on `b8ff6e9f12dc20ae01bb3e74d8ed6a018661f3ed`, bringing the count to **three** (coordinator, calibration PR, nitrogen batch). Shared Git and the retained runtime are counted once; these are allocated-file measurements, not APFS physical free-space recovery.

At delivery, allocation is **22,457,272 KiB (23.00 GB)** across those three workstreams, including the complete research-client checkout and four retained uvx client environments as a conservative accounting boundary.

## 2026-12-21 review follow-up

The RpoN core-RNAP-binding proposal now uses IDA, superseding the IC decision above: purified KT2440-sequence sigmaN and core RNAP reconstitute functional holoenzyme. Its full-text excerpt cites PMID:19570137 directly. Database excerpts cite InterPro/GO directly; cached-quote validation no longer treats locally copied notes as source verification. Restored the closed-complex mechanism and broader lineage-bounded flagellar and plasmid-associated aromatic outputs. Added nitrogen acquisition/assimilation pathway context to the NtrC sidecar and corrected the RpoN history sections list, which never represented a sidecar edit.

The ACCEPT/MODIFY advisory comes from the `inconsistent_review_actions` check in `src/ai_gene_review/validation/validator.py`, not the declarative action-consistency YAML. Original evidence-source specificity remains the reason for the differing actions. Generic DNA-complex assignments remain over-annotated rather than removed; no wrong-gene allegation follows. The IPR007046 mapping is not declared defective merely because its diagnostic domain binds RNAP.

Revalidation: both genes and the expanded sidecar pass; 69 cached quotations verify, with seven externally checked GO/InterPro excerpts reported unchecked and no failed or missing-source quotes. The uncached PMID:19570137 full-text excerpt is separately marked and not included in that automated count.
