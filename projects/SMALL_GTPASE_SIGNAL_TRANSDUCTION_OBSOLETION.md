---
title: "Small-GTPase Signal Transduction BP - Obsoletion & Rework"
maturity: IN_PROGRESS
tags: [OBSOLETION]
species: []
genes: []
manifest:
  artifacts:
    - href: https://claude.ai/artifact/4vnQ1QAThkiV2Sp1G4buTt
      title: PomBase case study
index_group: GO_TRACKER_BACKLOG
---

# Small-GTPase Signal Transduction BP - Obsoletion & Rework

**Bottom line:** GO is considering whether `GO:0007264 small
GTPase-mediated signal transduction` and its Ras/Rab/Ran/Rap/Ral/Rho/Rac/ARF
and septation initiation signaling children describe real pathway classes, or
whether the information belongs in the process served by each GTPase: nuclear
transport for Ran, intracellular trafficking for Rab/ARF, actin cytoskeleton
organization for Rho/Rac/Cdc42, and TOR or other named signaling systems for
Rag/Rheb and related switches. This project inventories the branch's current
annotation footprint so the rework can avoid losing useful statements,
especially for GAPs, GDIs, GEFs, effectors, and scaffolds that are currently
annotated only to a generic small-GTPase process.

## Upstream Tickets And Decision Records

- Ontology ticket: geneontology/go-ontology#20864 - open; asks whether the
  small-GTPase-mediated signal transduction branch and its family children are
  true pathways.
- Related ontology tickets: geneontology/go-ontology#21049,
  geneontology/go-ontology#26558, and geneontology/go-ontology#26557.
- go-cdr RS-2 - proposed; says a GEF is part of the pathway its GTPase
  transduces.
- go-cdr RS-9 - proposed in the 2025 PAINT minutes; says
  signal-terminating enzymes, such as phosphodiesterases, receive negative
  regulation of the pathway.

The immediate trigger in this repository was the TSC2/RALGAPA1 discussion in
PR #7282. GAPs clearly act on small GTPases, and the question was
whether that should be represented as involvement in
`GO:0007264`/`GO:0032484`, as negative regulation of a downstream process, or
only as the molecular function plus the biological process being switched.

## Status

On 2026-12-03, cmungall chose a practical version of **option C** for gene
reviews in this repository and as the position to take to GO. The inventory,
same-gene value-loss analysis and focused audits are complete. Row-level
rework is in progress. The decision was relayed through Ros-orchestrate and
applied in the [first row-rework PR](https://github.com/ai4curation/ai-gene-review/pull/7543).
GO tracks the upstream ontology question separately.

## Decision

Keep named pathways that use a GTPase, including septation initiation signaling
(`GO:0031028`) and its regulation. Drop small GTPase mediated signal transduction
(`GO:0007264`) and regulation of that process (`GO:0051056`), including positive
(`GO:0051057`) and negative (`GO:0051058`) regulation. The TSC2 and RALGAPA1
reviews both carry a `GO:0051056` row marked `UNDECIDED` pending rework. Also drop the generic
Ras, Rho, Rac, Cdc42, Rab, Ran, Rap, Ral and Arf signal-transduction classes
and their regulation terms. The table below covers existing rows during rework.
Apply the same rule to family-level rows on Rheb or Rag proteins. The
[inventoried terms](SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/target_terms.tsv)
include no separate Rheb or Rag class. Retain TOR signaling where the gene's
evidence supports it.

Use each gene's evidence to annotate the specific downstream process directly.
For the GTPase itself, retain its GTPase activity and annotate the transport
step, cytoskeletal process or named pathway in which the evidence places it.
For example, the RHOA review maps one experimental Rho signaling row to
Roundabout signaling and negative regulation of cell migration. Family
membership alone leaves the choice of process open.

For a GEF or GAP, keep the molecular activity, identify its GTPase with
`has_input`, and connect the activity to the supported process with `part_of`.
For a GEF, GAP or GDI, assign the sign for each substrate and downstream process
in the assayed context. If loss of the regulator decreases the process, the
regulator **positively regulates** it. If loss of the regulator increases the
process, the regulator **negatively regulates** it.
A change in GTP loading alone leaves the direction of the downstream effect open.

The family-level rule applies to GDIs, effectors and scaffolds too. For a GDI,
retain the demonstrated activity and GTPase partner. Annotate recycling or a
particular transport step when the evidence places the GDI in it. A signed
regulation term requires evidence of the direction of the effect on that step.
For an effector, record the activity it executes and the process it serves.
For a scaffold, record the partners it brings together and the process that
assembly supports. Binding alone leaves the downstream process unresolved.

Withdraw local `NEW` proposals for the dropped classes. When the proposal's
own evidence identifies a specific downstream process, propose that process if
it is missing, or cite the existing process row. Preserve any supported switch
relationship in the activity and its substrates. This also applies to a
family-level term listed under `core_functions.directly_involved_in`.

| Evidence for an incoming family-level BP row | Review action |
|---|---|
| The row's own evidence identifies a specific downstream process. | `MODIFY` and name the supported process in `proposed_replacement_terms`. A lateral replacement, such as Rho signaling to Roundabout signaling, can carry the experimental result. |
| The term is true but imprecise, and a more specific process retained on the same gene entails it through GO `is_a` or `part_of`. | `TOO_GENERAL`. Check entailment before considering over-annotation. For example, retained septation initiation signaling entails the generic parent. A downstream effect alone does not establish entailment. |
| The source supports a role in the GTPase cycle, and the family-level pathway claim exceeds that evidence, as with the SOS1 InterPro2GO RasGEF mapping. | `MARK_AS_OVER_ANNOTATED`. Record what the source establishes and where the review preserves it. |
| The source identifies the switch or its effector. The review preserves that relationship and its demonstrated outputs, and the family-level BP row adds no distinct process claim. | `MARK_AS_OVER_ANNOTATED`. RHOA retains its switch activity and stress-fiber and migration roles. ROCK1 and ROCK2 retain their Rho-effector kinase activity and cytoskeletal outputs. This applies even to an experimental row, as in the ROCK2 IDA. |
| The paper establishes a switch interaction but leaves the downstream process unresolved. | `UNDECIDED`. Keep the original row, its evidence and the unresolved question for follow-up. |

Reserve `REMOVE` for an independently supported judgment that the annotation
is incorrect. The local policy alone does not justify that action.

For an IBA marked `MARK_AS_OVER_ANNOTATED` or `REMOVE`, run
`just phylo ORGANISM GENE` and quote the relevant term's node summary from
`GENE-phylo.yaml` in `review.supported_by`. Include any evidence favoring
transfer, such as the gene being a seed or lying within the seed clade. Explain
what the placement supports. When transfer is sound and only the family-level
BP is over-annotated, record `propagation_review.root_cause: TERM_SCOPING_PROBLEM`
and `failure_modes: [GRANULARITY_MISMATCH]`, as in the human SOS1 review.
The RHOA, ROCK1 and ROCK2 `GO:0007266` IBA rows marked `MARK_AS_OVER_ANNOTATED`
above still need their gene-specific `just phylo` extracts and node-summary quotes.

KCTD10's existing `GO:0035024` IBA is marked `KEEP_AS_NON_CORE` and awaits
rework. Drop the family-level BP term and preserve the PAINT evidence for the
CUL3 adaptor's Rho-family substrate relationship in the review's account of
its mechanism. Separate human IDA rows already record RHOB ubiquitination
and establishment of the endothelial barrier (`GO:0061028`).

| Fission yeast regulator | Molecular activity and input | Downstream process supported by PomBase |
|---|---|---|
| Scd1 | GEF acting on Cdc42 | Establishment of cell polarity (`GO:0030010`). PomBase records both the activity extension and a direct process annotation. |
| Gap1 | GAP acting on Ras1 | Positive regulation of mating projection assembly (`GO:1902917`). The negative Ras-signaling row in the inventory is a GO_Central IBA. |
| Rga4 | GAP acting on Cdc42 or Rho2 | The Cdc42 link to positive regulation of establishment of bipolar cell polarity (`GO:0061173`) is inferred from the Cdc42 study and PomBase's separate IMP row ([PMID:18328707](https://pubmed.ncbi.nlm.nih.gov/18328707/)). The GAP activity extension explicitly pairs Rho2 with negative regulation of the cell integrity MAPK cascade (`GO:1903138`). |

The [PomBase case table](SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/group_practice_pombase_case_study_terms.tsv)
lists the evidence codes, activity extensions, assigning groups and publications for these examples.

## Inventory

[Generated inventory summary](SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/summary.md)
is regenerated by:

```bash
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
  projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/inventory.py
```

The script writes large exact QuickGO downloads to the ignored
`.cache/projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/quickgo/`
directory and commits only compact derived tables under
`projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/`.

### Data Sources

- Live QuickGO ontology endpoints discover the exact target set:
  `GO:0007264` and its `is_a` descendants for the small-GTPase families, plus
  `GO:0051056 regulation of small GTPase mediated signal transduction` and its
  `is_a` descendants for the regulation side.
- Live QuickGO `downloadSearch` calls fetch direct `goUsage=exact`
  annotation rows for each target term.
- Local `genes/*/*/*-goa.tsv` rows provide the current repo sample and
  same-gene molecular-function signals for role classification.
- Local `genes/*/*/*-ai-review.yaml` files provide the review action currently
  assigned to each target row in this repo.
- Local `interpro/panther/*/*-entries.csv` files supply PANTHER family and
  subfamily labels for role fallback.
- `role_overrides.yaml` is reserved for hand-reviewed accession or symbol role
  calls that cannot be recovered from a local MF row, a cached PANTHER label,
  or an obvious symbol.

Global role calls are provisional. The script classifies by local same-gene MF
rows where the gene is reviewed here, by locally cached PANTHER labels, by
`role_overrides.yaml`, and then by obvious GTPase/GEF/GAP/GDI/scaffold/effector
symbol patterns. Rows that cannot be safely classified stay in `other`, and
`effector` is currently only the residual `small GTPase binding` signal once a
gene has not already been classified as a GEF, GAP, GDI, GTPase, or scaffold.
The `quickgo_role_examples.tsv` sample should be audited before using the role
axis for a policy decision.

### Current Footprint

The 2026-11-29 inventory found 485,615 direct, exact QuickGO rows to 33 target
terms after excluding `NOT`-qualified rows. The branch is almost entirely
mapping-driven: 477,178 rows (98.26%) are IEA, 6,031 (1.24%) are IBA, 932
(0.19%) use experimental evidence codes, and 1,474 (0.30%) use other
non-experimental codes such as TAS, ISO, or ISS. The largest direct term loads
are:

- `GO:0007264 small GTPase-mediated signal transduction`
- `GO:0007265 Ras protein signal transduction`
- `GO:0007266 Rho protein signal transduction`
- `GO:0051056 regulation of small GTPase mediated signal transduction`
- `GO:0032012 regulation of ARF protein signal transduction`

The clearest per-term anomaly is `GO:0032012 regulation of ARF protein signal
transduction`: it has 49,393 direct rows, whereas `GO:0032011 ARF protein
signal transduction`, the process it regulates, has only 17. The top source is
`InterPro`/`GO_REF:0000002` with 39,988 rows, followed by `UniProt`
`GO_REF:0000120` with 5,415 rows.

The local cached GOA sample is much smaller: 410 exact rows across 198 gene
directories. The reviewed YAML footprint has 404 existing rows plus 18 `NEW`
proposals across 210 gene directories, because a few rows have drifted between
the last fetch and the current review state.

## Value-Loss Questions

For each family term and role class, the analysis asks what content would be
lost if the row vanished:

| Current term family | GTPase itself | GEF | GAP/GDI | Effector/scaffold |
|---|---|---|---|---|
| Ran | likely replace with nucleocytoplasmic transport terms | ask which cargo transport step the exchange factor enables | ask whether negative regulation of transport is real or whether only the cycle MF is captured | capture nuclear import/export activity or adapter/scaffold role |
| Rab/ARF | vesicle-mediated or organelle-specific trafficking | a GEF catalyzes nucleotide exchange in the trafficking route it activates | a GAP may terminate a Rab/ARF switch without being a negative regulator of the whole traffic route | keep effector/adaptor terms only when binding recruits or tethers cargo/coat machinery |
| Rho/Rac/Cdc42 | actin cytoskeleton organization or named polarity/morphogenesis process | positive regulation of the downstream actin or polarity process may fit | GAP/GDI rows need the strongest scrutiny because "turns the GTPase off" can either terminate one process or prime recycling for another | use actin nucleation, kinase cascade, or scaffold process terms when the effector executes them |
| Ras/Ral/Rap/Rheb/Rag | named kinase/TOR/integrin cascades where known | RS-2 suggests the GEF belongs in the pathway it activates | apply the downstream-process and sign rules separately to TSC2 and RALGAPA1 | many rows may be ordinary downstream kinase or scaffold activities rather than a GTPase pathway |
| Septation initiation signaling | spindle pole body/septation initiation network process | check Schizosaccharomyces-specific switch terms | check whether GAP rows carry process information beyond SIN regulation | likely model as the mitotic exit/septation network rather than a GTPase family pathway |

### Local Existing-Annotation Review

[Generated local review summary](SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/local_review_summary.md)
is regenerated by:

```bash
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
  projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/inventory.py
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
  projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/review_existing_annotations.py
```

This pass joins the 422 reviewed local target rows back to their structured
YAML reviews and records replacement terms for every `MODIFY` action. It found
404 existing rows, of which 196 are `ACCEPT`, 119 are `KEEP_AS_NON_CORE`, 62
are `MODIFY`, 19 are `MARK_AS_OVER_ANNOTATED`, 3 are `REMOVE`, and 5 are
`UNDECIDED`; the same reviews also propose 18 `NEW` target-branch rows. The
62 `MODIFY` rows contain 65 proposed replacement terms, with 9 replacement
terms on 8 rows leaving the current small-GTPase target branch.

### Local Same-Gene Value-Loss Triage

[Generated same-gene value-loss analysis](SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/local_value_loss_analysis.md)
is regenerated after the inventory and review-action passes by:

```bash
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
  projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/value_loss.py
```

This pass compares each target-branch row with reviewed non-target BP rows,
outside-branch `MODIFY` replacements, and core-function process terms on the
same gene to triage where the target term carries process information not
already captured elsewhere in the same review.

### Focused Value-Loss Audits

The focused follow-up passes pulled out the cases named in the first triage:

- [Only-BP audit](SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/only_bp.md):
  1 of 203 local raw GOA snapshots with a target-branch BP row had only
  target-branch BP rows; this later BP-only denominator is separate from the
  198-gene inventory snapshot. The reviewed same-gene table has 7 rows on 3
  genes with no retained or proposed non-target BP replacement or coverage.
- [Experimental exact-term audit](SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/experimental_summary.md):
  932 exact global QuickGO rows use experimental evidence; 122 rows are
  reviewed locally, and 15 remain likely unique after same-gene triage.
- [GAP/GDI small-GTPase cycle audit](SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/gap_gdi_cycle.md):
  47 of 56 bucket-retained GAP/GDI rows are already covered by an
  outside-branch replacement, a sign-compatible downstream BP row, or a
  sign-flipped downstream row in which GAP/GDI switch inactivation explains the
  sign. Excluding those 2 sign-flipped Ras GAP rows, as in the policy-options
  page, leaves 45 covered and 11 likely unique.
- [Reactome TAS projection audit](SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/reactome_tas.md):
  105 human TAS rows come from 2 Reactome events; 24 rows are reviewed
  locally, and 5 still carry likely unique switch-process information after
  same-gene triage.
- [PAINT IBA small-GTPase audit](SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/paint_iba.md):
  6,031 exact GO_Central IBA rows span 86 PAINT nodes; 65 target rows are
  reviewed locally, with 17 rows where the PAINT row may still be the only
  switch-process statement on the gene.
- [Group practice comparison](SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/group_practice.md):
  current exact QuickGO rows show PomBase has kept experimental use almost
  entirely to the SIN/septation branch, mostly on negative-regulation rows,
  whereas MGI and FlyBase retain experimental rows to both direct signal and
  regulation terms for Ras/Rho/Rac/Rab/small-GTPase families; the PomBase GAF
  case study shows Ras/Rho regulators and several Rab/ARF switches represented
  as GTPase/GEF/GAP MFs plus specific downstream BPs. The detailed case table
  also records Etd1, an Spg1 activator, with `GO:0005096 GTPase activator
  activity`, which looks like a molecular-function error, and shows that
  gap1's only `GO:0046580 negative regulation of Ras protein signal
  transduction` row is a GO_Central IBA rather than a PomBase manual row.

## Options Compared Before The Decision

[Generated policy option counts](SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/policy_options.md)
record consequences rather than deciding among the options:

- Option A keeps 119 bucket-retained GEF rows in the pathway and puts
  56 GAP/GDI rows in scope for a possible negative-regulation rule; that
  GAP/GDI set needs row-level checks before any mechanical rewrite.
- Option B retains or documents `involved_in` for all switch components,
  leaving the branch available for all 377 bucket-retained existing rows and
  the 18 current `NEW` target-branch proposals.
- Option C drops the branch and annotates specific outputs; it can use explicit
  outside-branch replacements for 8 rows and flags 292 more rows with likely
  same-gene downstream candidates, but still needs manual curation for 77
  retained rows in the likely-unique buckets, a decision on 18 `NEW` proposals,
  and resolution of 5 `UNDECIDED` rows.

## Draft Comment For go-ontology#20864

The [policy-options page](SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/policy_options.md)
includes a draft comment for geneontology/go-ontology#20864 that summarizes the
2026-11-29 exact QuickGO footprint, the local value-loss counts, the focused
GAP/GDI, Reactome TAS, experimental, only-BP, and PAINT IBA audits, and the
three A/B/C policy choices.

## Questions For Upstream Implementation

- If GO obsoletes the family-level parent, where should septation initiation
  signaling and its regulation attach in the ontology?
- Which transport steps can be assigned to individual Rab/Arf GAPs from
  evidence identifying the cargo, route or membrane compartment?
- Can the family-level process terms be replaced by a small number of
  downstream BP mappings, or are several rows irreducible without GO-CAM?
- Does PAINT need new node-level guidance for IBA rows whose support is a
  GTPase-cycle MF but whose BP is a generic small-GTPase pathway?
- Should existing Reactome pathway-projection TAS rows be remapped from the
  RHO/RAS cycle parents to the named Reactome pathway's actual downstream
  process?
