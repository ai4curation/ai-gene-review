# Nitrogen-regulation evidence: batch 9

Date: 2026-12-19. Reference organism: Pseudomonas putida KT2440.

| Regulator | Review outcome | Target evidence |
| --- | --- | --- |
| NtrC / GlnG / PP_5048 / Q88CY1 | Retain response-regulator, activator and repressor functions. Refine the electronic transcription-regulation row only to activation, matching its own sigma54-interaction-domain source. | Four direct relationships: activates glnK, codB and ureD; represses gdhA. |
| RpoN / PP_0952 / P0A171 | Retain sigma54 activity. Refine experimental promoter binding to core-promoter binding; the generic electronic DNA-binding row is TOO_GENERAL because its own IPR007046 source describes core-RNAP association. Re-anchor the inherited core-RNAP-binding proposal as IDA from purified holoenzyme reconstitution rather than unspecified ISS. | The ADP-derived PatzR assay supports the P. putida protein mechanism, not a native KT2440 target assignment. |

The NtrC sidecar distinguishes the KT2442 reporter background from KT2440 reference-locus coordinates. Purified constitutive NtrC and promoter-open-complex assays are not described as wild-type full-length transcription assays. Binding-only dppA evidence is excluded from the signed target set. The gdhA repression mechanism need not require phosphorylation. Nitrogen utilization is regulated by NtrC; downstream uptake and metabolic reactions are not assigned to the regulator.

The five protein–DNA-complex rows are ACCEPT for functional DNA-containing assemblies: NtrC with promoter DNA, and RpoN with core RNAP and promoter DNA. The GO:0032993 comment excludes protein-only TF complexes classified solely by DNA-binding activity, not assemblies whose DNA is a constituent. GO:0034206 enhanceosome is an is_a child explicitly including TFs and enhancer DNA, confirming this distinction without assigning a bacterial enhanceosome annotation.

RpoN's TOL-plasmid examples are distinguished from native chromosomal regulation, and the P. aeruginosa crcZ study remains comparative context. No broad regulon or pathway-execution annotations are inferred from these examples. Primary-source links and exact excerpts are retained in the gene notes; existing research reports and downloaded publication records are preserved.

## Validation and limits

Both scoped gene validations and the four-relationship LinkML sidecar pass. **79 cached quotations** verify, with seven external GO/InterPro excerpts unchecked and no failed or missing-source quotations. The uncached primary full-text excerpt is separately marked. All **31 original annotation payloads** and **20 protected source/artifact files**, including the additional cached reference restored during review match the retained baseline. Gene identities, shared caches, the lockfile and the shared runtime are unchanged. Twelve append-only history records accompany this batch, including the review follow-ups.

The shared Python 3.12 runtime produces compatibility advisories against the project's 3.13 request. RpoN also has an action-consistency advisory for ACCEPT versus MODIFY on the same binding term: the experimental row supports the more specific core-promoter term, while the ARBA row is retained at its own supported granularity, following the source-specific refinement rule. This is documented rather than erased by substituting evidence between rows. FEBA retrieval was unavailable for both genes; no fitness artifact or phenotype inference was manufactured. No full-corpus validation pass is claimed.

An independent annotation-reviewer consultation checked both genes and corrected the initial RpoN signature attribution before delivery. Shared project/census status will be updated separately after content merges.

## Capacity

The merged batch-6 checkout was verified and retired through Orca before intake. Allocation before this batch was approximately **20.58 GB**, with two unfinished workstreams. This batch uses one new Orca-managed sparse checkout based on `b8ff6e9f12dc20ae01bb3e74d8ed6a018661f3ed`, bringing the count to **three** (coordinator, calibration PR, nitrogen batch). Shared Git and the retained runtime are counted once; these are allocated-file measurements, not APFS physical free-space recovery.

At delivery, allocation is **22,457,272 KiB (23.00 GB)** across those three workstreams, including the complete research-client checkout and four retained uvx client environments as a conservative accounting boundary.

## 2026-12-21 review follow-up

The RpoN core-RNAP-binding proposal now uses IDA, superseding the IC decision above: purified KT2440-sequence sigmaN and core RNAP reconstitute functional holoenzyme. Its full-text excerpt cites PMID:19570137 directly. Database excerpts cite InterPro/GO directly; cached-quote validation no longer treats locally copied notes as source verification. Restored the closed-complex mechanism and broader lineage-bounded flagellar and plasmid-associated aromatic outputs. Added nitrogen acquisition/assimilation pathway context to the NtrC sidecar and corrected the RpoN history sections list, which never represented a sidecar edit.

The ACCEPT/MODIFY advisory comes from the `inconsistent_review_actions` check in `src/ai_gene_review/validation/validator.py`, not the declarative action-consistency YAML. Original evidence-source specificity remains the reason for the differing actions. At that stage generic DNA-complex assignments remained over-annotated rather than removed; the 2026-12-22 correction below supersedes this interpretation. No wrong-gene allegation follows. The IPR007046 mapping is not declared defective merely because its diagnostic domain binds RNAP.

Revalidation: both genes and the expanded sidecar pass; 69 cached quotations verify, with seven externally checked GO/InterPro excerpts reported unchecked and no failed or missing-source quotes. The uncached PMID:19570137 full-text excerpt is separately marked and not included in that automated count.

## 2026-12-22 ontology-scope correction

Re-examination prompted by the PcaR review distinguishes a protein-only DNA-binding complex from a functional assembly containing DNA. All three NtrC and both RpoN GO:0032993 rows are now ACCEPT with primary footprinting or closed-complex evidence. NtrC promoter backgrounds and the ADP-derived PatzR experimental boundary remain explicit. This corrects the earlier blanket exclusion consistently across the open PcaR, CatR, NtrC and RpoN reviews.

Both gene validations and the existing LinkML sidecar pass. Current quote validation reports 79 cached matches, seven external excerpts unchecked, and no failed or missing-source quotations. Independent annotation-reviewer consultation found no substantive biological or evidence-attribution blocker. Original source rows and immutable research/publication artifacts remain preserved.

## 2026-12-22 evidence and provenance follow-up

After biological approval, corrected the two 04:36 history records' section lists: neither session edited a sidecar. Those labels were never true, so the correction preserves each target and session identifier rather than recording a fictitious historical sidecar edit. This follow-up has its own records with the actual changed sections.

The RpoN core-RNAP-binding proposal explicitly uses enables and carries a full-text verification request for Table 2's pVI903/KT2440 sigmaN provenance and the Methods reconstitution assay. NtrC core support now cites the UniProt CC:FUNCTION statement rather than a protein-name label, beside the existing primary evidence. The NtrC sidecar identifies the regulated process as GO:0019740 nitrogen utilization; GO:0006808 remains NtrC's own regulation annotation. A suggested question retains the GO:0032993 comment ambiguity without asserting a source defect or contacting an upstream resource.

Both scoped validations and the NtrC LinkML sidecar pass; the quote count remains 79 cached matches and seven external excerpts unchecked, with zero failed or missing sources. The full-text request makes independent verification targets explicit and does not certify the uncached excerpt. All 31 original source assertions and 20 protected source/artifact files remain unchanged. Independent annotation-reviewer consultation found no biological or evidence-attribution blocker.
