# EGD1 curation notes

## 2026-10-01 current-GOA / IBA review

- Refreshed EGD1 from current UniProt/GOA before editing. Current GOA has 17
  live rows after the header; the refresh materialized a ComplexPortal
  `GO:0005854` IPI row from PMID:26618777 and a second SGD
  `GO:0006613` IGI row from PMID:10518932 with `SGD:S000002660` as the
  supporting entity.
- Checked the PAINT export for `PANTHER:PTHR10351`: both EGD1 IBA rows trace
  to `PANTHER:PTN000039173`. The node-level assertions for cytosol and
  nascent-polypeptide-associated-complex membership are consistent with direct
  yeast NAC evidence, so both rows remain `ACCEPT` with `NO_FAILURE_CORE`
  propagation reviews.
- The refreshed GOA no longer emits the broad UniProt keyword
  `GO:0015031 protein transport`, the older IntAct/Xeno interaction
  `GO:0005515 protein binding` rows from PMID:16554755 and PMID:27107014, or
  obsolete `GO:0051082 unfolded protein binding` from PMID:9482879. These rows
  were kept for source preservation and marked `retired: true`.
- Live IntAct `GO:0005515 protein binding` rows from PMID:16926149,
  PMID:18719252, and PMID:37968396 were changed from
  `MARK_AS_OVER_ANNOTATED` to `REMOVE`: generic protein binding is a root-level
  molecular-function assertion, and EGD1's specific molecular role is the NAC
  chaperone activity at cytosolic ribosomes.
- The retired `GO:0051082` annotation had been the review's only explicit
  molecular-function bridge to chaperone activity, so I added a conservative
  `NEW` row for the existing term `GO:0044183 protein folding chaperone`
  supported by direct NAC ribosome/nascent-chain evidence from PMID:10219998
  and PMID:26618777.
- Checked newer NAC literature cached locally. PMID:38177147 supports keeping
  mitophagy as a non-core phenotype for EGD1. PMID:39426497 mainly dissects
  Btt1/Nac-beta2 specialization relative to abundant Egd1/Nac-beta1, and
  PMID:42538864 links NAC/Ssb to mitochondrial-surface misfolded-protein
  control; neither changed the GO action set for EGD1.

## 2026-10-05 PR #3747 reviewer follow-up

- Demoted the retired `GO:0015031 protein transport` keyword row from `ACCEPT`
  to `KEEP_AS_NON_CORE`. The 1998 NAC targeting paper supports a broad
  targeting phenotype, but the stale root transport term is not core when the
  live, more specific `GO:0006613` membrane-targeting rows are already non-core.
- Added direct support to the retained non-core nucleus and macroautophagy rows.
  The `GO:0016236` row comes from the 2009 selective-mitophagy screen in SGD;
  because the cached PMID:19793921 text is abstract-only and does not name EGD1,
  the row remains a conservative non-core retention rather than a mechanistic
  macroautophagy assertion.
- Replaced generic ribosome/nascent-chain quotes for `GO:0044183` and
  `GO:0051083` with PMID:26618777 chaperone and aggregation text, and made the
  three live `GO:0005515 protein binding` removals name the EGD2 partner hit
  they are intentionally collapsing into NAC complex membership.
- Recorded the old GAL4 DNA-binding/transcriptional activity as a suggested
  question instead of a proposed term; the signal is in UniProt and the gene
  name, but there is not enough current evidence in this review to make a new
  nuclear MF or BP assertion.

## 2026-12-03 PR #3747 reviewer follow-up (second pass)

- Dropped the `finding_review` on PMID:9482879. It had marked the 1998
  targeting finding `DISPUTED`/`superseded_by: [PMID:10219998]` on the quote
  "In vivo, however, the lack of NAC does not cause secretion of signal-less
  invertase in yeast." That sentence is a negative result on *mis*targeting of a
  signal-less reporter, framed against the "NAC prevents inappropriate
  targeting" hypothesis stated in the sentence before it
  (`publications/PMID_10219998.md:47-50`). It does not contest PMID:9482879's
  claim of *slight defects in correct targeting* to ER and mitochondria, so the
  two statements address different models and the paper was not disputed. The
  curation argument that previously sat in `review_notes` now sits in the
  `GO:0015031` row's `review.reason`, where the decision belongs.
- Removed the "is no longer live" clause from the two retired `GO:0005515`
  removal reasons (PMID:16554755, PMID:27107014). Per
  `docs/goa_source_refresh.md:50-51`, retirement "records disappearance from the
  current annotation snapshot; it is not a biological REMOVE judgment", so
  `retired: true` and the action are orthogonal. Both reasons now rest on
  uninformativeness of the root molecular-function term alone, which is the
  actual ground for the removal.
- Recoded the `NEW GO:0044183` row from `IDA` to `IMP`. PMID:26618777's assays
  are plasmid-borne expression of individual NAC subunits in a `nacΔssbΔ`
  deletion background scored by aggregation and by growth on L-canavanine or
  hygromycin B — mutant-phenotype evidence, not a direct assay of chaperone
  activity on a substrate. Dropped the ribosome-dependence quote from that row's
  `supported_by`, since it speaks to ribosome association rather than to the
  chaperone claim.
- Replaced the two paraphrased `file:` quotes against
  `EGD1-deep-research-falcon.md` with verbatim text from that file; the previous
  string ("Falcon literature synthesis supports EGD1 as beta-NAC ...") did not
  occur in it.
- Re-pointed the ComplexPortal `GO:0005854` quote at subunit composition and
  heterodimer dominance, which is what the membership row asserts; the previous
  quote supported transient ribosome binding instead.

### Why this review and `genes/yeast/EGD2` diverge on GO:0044183

EGD1 carries both the `MODIFY` on the retired `GO:0051082` row *and* a separate
`NEW GO:0044183` row; EGD2 carries the `MODIFY` alone. This is deliberate: a
`proposed_replacement_terms` entry on a retired row never materialises as an
annotation, because the row it replaces is no longer in the snapshot, so the
chaperone activity would otherwise have no live molecular-function route on
EGD1. A future re-review should not "fix" either gene toward the other without
deciding that question for both.

## 2027-01-02 PR #3747 review follow-up: cytoplasm rows and missing supporting text

Addresses the first two bullets of the 2026-12-14 pre-review on head `bce478`.

**Cytosol excerpt.** The `GO:0005829` row's only quote was the PMID:10219998 result that
NAC binds ribosomes via its beta subunits, which establishes the association but never
names the compartment. The row now leads with the Falcon report's explicit statement
[source: file:yeast/EGD1/EGD1-deep-research-falcon.md "**NAC is present on cytosolic ribosomes and on ribosomes associated with mitochondria**"]
and keeps the PMID:10219998 result for the ribosome-binding half, with the division
spelled out in the `reason`.

**Cytoplasm rows.** Both `GO:0005737` rows were `ACCEPT` alongside that accepted cytosol
row. Since GO places cytosol under cytoplasm, the broader term adds nothing once cytosol
is asserted, so both are now `KEEP_AS_NON_CORE`. Neither is refined: the electronic row
maps from the UniProt subcellular-location vocabulary and stops at cytoplasm by
construction, and the direct row rests on PMID:10219998, which does not name the
compartment. The direct row also gains that paper's quote, which it previously lacked.

The reviewer asked for `TOO_GENERAL`, which is the correct action. It cannot be written
on this branch: the merge base predates that value and the `ActionEnum` here is `ACCEPT`,
`KEEP_AS_NON_CORE`, `REMOVE`, `MODIFY`, `MARK_AS_OVER_ANNOTATED`, `UNDECIDED`, `PENDING`,
`NEW`. Each `reason` records `TOO_GENERAL` as intended so the rows can be relabelled in
one pass.

**All five unsupported rows now carry quotes.**

- The ARBA `GO:0005854` row and the IDA `GO:0005854` row are both anchored on the
  primary characterization naming EGD1 as a subunit gene
  [source: PMID:10219998 "The three subunits of the nascent polypeptide-associated complex (alpha, beta1, beta3) in Saccharomyces cerevisiae are encoded by three genes (EGD2, EGD1, BTT1)"].
  The ARBA `reason` now says the membership comes from that paper and not from the rule,
  which is an unvetted prediction.
- Both `GO:0006613` IGI rows cite the targeting result in their own PMID:10518932,
  together with the sentence recording that the lysates used were depleted of the beta
  subunits, EGD1 among them.
- The `GO:0051082` MODIFY row now separates the two kinds of evidence, as asked.
  PMID:9482879 is a targeting experiment and is quoted as such; the chaperone claim that
  motivates `GO:0044183` rests on the independent PMID:26618777 result that beta-NAC
  reduces aggregation and is the only single subunit restoring growth of nacΔssbΔ cells.

**Not done here.** The batch-wide `projects/IBA_REVIEW/rereview-2026-09-20/` report
changes are outside the shepherd's edit scope.
