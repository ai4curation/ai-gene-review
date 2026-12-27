# lexA2 (PP_3116, P59479) curation notes

- Status set to COMPLETE during ImuABC module curation. All rows already carried vetted
  quotes from the UniProt record, PMID:15458417, PMID:17933893 and the falcon deep-research
  report; the terse cross-reference reasons were expanded to state the argument.
- LexA2 is not the canonical SOS repressor of KT2440: LexA1 controls 18 transcriptional
  units, LexA2 only its own lexA2-imuA-imuB-dnaE2 operon plus the prophage-associated
  PP_3901. That is why GO:0009432 (SOS response) is MARK_AS_OVER_ANNOTATED here while it is
  ACCEPTed on recA and kept as non-core on imuA.
- The serine-type endopeptidase activity (GO:0004252) rests on the curated HAMAP rule
  MF_00015 (the LexA autocleavage reaction, EC 3.4.21.88); no KT2440 cleavage assay exists.


## 2026-11-07 — comparative ImuABC annotation audit

Direct KT2440 promoter-binding and regulon experiments support repression by a narrow SOS branch; they do not justify excluding SOS merely because LexA1 controls more genes. SOS and functional operator-bound complex are core. Curated LexA-family autoproteolysis remains explicitly inferred; no purified target cleavage experiment was identified. The scoped primary-reading file records full-source access separately from unchanged abstract-only caches.

The genuine existing provider research was read and preserved unchanged; primary sources control conclusions where reports are stale. PAINT-loss checking completed sequentially, but the target is not a leaf in the available cached family tree: loss status is unavailable, not demonstrated absent. Original ordered annotation payloads and historical NEW actions are preserved; no new row is added. Existing notes above are historical and superseded only where this dated audit explains a correction. All original raw, provider and publication bytes remain unchanged.

## 2026-11-07 PR6169 review follow-up

Refine the original GO:0006508 proteolysis row to GO:0016540 protein autoprocessing, and associate the already-supported autoprotease core with this specific process. Fresh QuickGO definition and is_a/part_of ancestry establish the refinement. Original source payload and quote support are unchanged; no new annotation is created. The narrow regulon participates in SOS signaling, so the family cross-reference must no longer say this review rejects SOS response.

## 2026-12-13 — TF calibration batch 3

Reused the ImuABC review and added two regulatory relationships. For PP_3901,
the [primary article](https://journals.asm.org/doi/full/10.1128/JB.01213-07)
provides specific-competition EMSA and mutant expression measurements in Figures
2–3. The broader prophage response is not an additional direct target.
The existing source analysis documents PlexA2 binding and promoter substitutions
in PMID:15458417. Sidecar quotations use the unchanged abstract caches; full-text
assay detail was checked separately. Direct PMC retrieval was intermittent and
Europe PMC XML timed out; indexed publisher text supplied the PP_3901 evidence.

No new GO assertion is needed for these edges. The existing distinction between
SOS participation, regulation of damage-tolerance machinery and inferred
LexA-family autocleavage remains appropriate. The earlier notes claiming no
KT2440 cleavage assay exists remain superseded by the qualified November audit.

## 2026-12-13 — PR #8464 binding-evidence follow-up

Both direct relationships now include an additional evidence item citing the exact binding quotation in the declared primary-regulon source analysis. Rechecked the 2004 publisher/author manuscript and the 2007 publisher Results/Figure 2. The former establishes sequence-dependent LexA2 binding to its promoter; the latter explicitly reports specific PP_3901 binding by both LexA proteins. The existing PMID evidence supplies functional regulation. Existing abstract-only publication caches and provider research remain unchanged. Directness is retained on primary binding plus functional evidence, rather than inferred from the abstract's regulation statement alone.
