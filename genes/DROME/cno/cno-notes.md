# cno review notes

## Session 1 (initial review)

- fetch-gene resolved A0A0B4KF82 (FlyBase FBgn0259212, GeneID 40620) as requested; 21 GOA rows.
- Deep research API unavailable; manual summary in cno-deep-research-manual.md.
- Key paper PMID:22024168 (Wee et al. 2011) read in full: Canoe PBD (aa 1755-1950) directly binds
  Pins TPR [source: PMID:22024168 "We conclude that the CanoePBD directly binds the PinsTPR domain"]; RA
  domains bind RanGTP; Canoe/RanGTP required for Mud cortical recruitment and Pins(TPR)/Mud spindle
  orientation in S2 induced-polarity assay.
- Supporting entities: FBgn0020255 = Ran, FBgn0040080 = pins, FBgn0000229 = bsk,
  FBgn0025743 = mbt (FlyBase API).
- GO:0008536 Ran GTPase binding is merged into GO:0031267 small GTPase binding (QuickGO); used the
  latter for both Ran and Rap1 binding.
- PMID:19596848 (Sawyer 2009) full text: F-actin cosedimentation and PDZ-DEcad pulldown support
  actin filament binding and cadherin binding as NEW MF rows (direct biochemical evidence).
- PMID:23970418 abstract only; the abstract is about Ser in glia; glial proliferation and
  "second mitotic wave involved in compound eye morphogenesis" rows could not be verified -> UNDECIDED.
- Embryonic morphogenesis (Sawyer IMP) refined to ventral furrow formation, head involution,
  dorsal closure (all is_a/part_of descendants of GO:0048598 per QuickGO).
- Did not add NEW BP rows for apical-basal polarity or germband extension (mutant phenotype
  evidence only).

## Rap1 and Ran binding in the fly embryo and S2 cells

The IPR000159 mapping assigns signal transduction (GO:0007165) as non-core context. The partner and process
come from experiments on Canoe. Boettner et al. showed that Canoe binds active Rap1 and
that dorsal closure requires their interaction. Under the project's option C decision, the
review declines GO:0032486 (Rap protein signal transduction) as a replacement or a NEW row.
The experimentally demonstrated effector relationship is recorded as small GTPase binding
with Rap1 as partner and dorsal closure as its process. The JNK effect in that paper was
Rap1-independent. [Project decision](../../../projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION.md#decision) · [Boettner et al., 2003](https://pubmed.ncbi.nlm.nih.gov/14504224/)

Sawyer et al. found that Rap1 is required for junctional recruitment of Canoe and that
loss of Canoe disrupts coupling of actomyosin to junctions during ventral furrow formation.
Wee et al. identified a distinct RanGTP interaction required for recruitment of Mud and
spindle orientation in polarized S2 cells. Their binding assays separated two activities in the
same cortical machinery. Canoe's Pins-binding domain recognizes the TPR domain of Pins, while its
RA domains bind RanGTP. In neuroblasts Canoe associates with Pins in vivo and contributes to spindle
orientation. [Speicher et al., 2008](https://pubmed.ncbi.nlm.nih.gov/18499457/) ·
[Sawyer et al., 2009](https://pubmed.ncbi.nlm.nih.gov/19596848/) and [Wee et al., 2011](https://pubmed.ncbi.nlm.nih.gov/22024168/)
