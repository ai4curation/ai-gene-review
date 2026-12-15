# Small-GTPase Policy Options

The inventory below compares the three options considered before the decision. On December 3, 2026, cmungall chose a version of option C that preserves named pathways. The draft comment at the end gives the recommendation for GO. [Project decision](../SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION.md#decision)

## Local Count Basis

The value-loss buckets are heuristic triage strata: a same-gene downstream BP match is evidence that a target row may be redundant, not proof that it is; absence of a same-gene match is a lead to inspect, not proof that the target row is unique.

- Existing local reviewed target rows: 404 of 422 local target-branch rows
- `NEW` target-branch proposals: 18
- Bucket-retained existing rows: 377 (rows that are not `superseded_too_general`, `not_retained`, `undecided`, or `NEW`; this includes 62 `MODIFY` rows, 8 with explicit outside-branch replacements)
- Existing rows already covered by an outside-branch replacement or a likely same-gene downstream BP: 300
- Retained existing rows still carrying likely unique target-branch process information: 77
- Likely-downstream rows with exactly one distinct same-gene candidate term: 64 of 292

| Bucket | Rows | Share |
| --- | --- | --- |
| explicit_downstream_replacement | 8 | 1.98% |
| likely_downstream_present | 292 | 72.28% |
| opposite_sign_downstream_present | 3 | 0.74% |
| target_branch_refinement | 9 | 2.23% |
| role_mf_but_no_likely_downstream_bp | 42 | 10.40% |
| only_other_bp | 18 | 4.46% |
| no_other_bp | 5 | 1.24% |
| not_retained | 22 | 5.45% |
| undecided | 5 | 1.24% |

## Global Count Composition

Global exact QuickGO rows were downloaded at 2026-11-29T06:18:18+00:00.

| Evidence bucket | Global rows | Share |
| --- | --- | --- |
| IEA | 477,178 | 98.26% |
| IBA | 6,031 | 1.24% |
| other | 1,474 | 0.30% |
| experimental | 932 | 0.19% |

| Role | Global rows | Global share |
| --- | --- | --- |
| gtpase | 20,972 | 4.32% |
| gef | 68,273 | 14.06% |
| gap | 24,779 | 5.10% |
| gdi | 1,692 | 0.35% |
| effector | 3,669 | 0.76% |
| scaffold | 2,024 | 0.42% |
| other | 364,206 | 75.00% |

The global role projection is a coarse footprint that includes symbol-pattern fallback, so do not compare its percentages directly to the local MF/PANTHER-reviewed role calls; globally, 364,206 rows (75.00%) are still role-`other`. The local family set also has 0 Ran rows, 0 Ral rows, and 10 ARF rows; `GO:0032012` alone contributes 49,393 exact global rows.

## Consequences By Role

| Role | Current | Retained | Covered | Likely unique | Superseded | Not retained | Undecided |
| --- | --- | --- | --- | --- | --- | --- | --- |
| gtpase | 85 | 80 | 75 | 5 | 0 | 3 | 2 |
| gef | 122 | 119 | 78 | 41 | 0 | 3 | 0 |
| gap | 55 | 53 | 42 | 11 | 0 | 2 | 0 |
| gdi | 3 | 3 | 3 | 0 | 0 | 0 | 0 |
| effector | 14 | 14 | 14 | 0 | 0 | 0 | 0 |
| scaffold | 6 | 5 | 5 | 0 | 0 | 1 | 0 |
| other | 119 | 103 | 83 | 20 | 0 | 13 | 3 |

Role calls are provisional. The `other` row is the unclassified residual and currently contains 119 of 404 existing rows. Local roles are projected from unreviewed `*-goa.tsv` MF rows, with PANTHER/symbol fallbacks, so they do not honor local MF review actions and do not by themselves show that the regulator acts on the target row's Ras/Rac/Rho/Rab/ARF family. For example, human ARHGDIB/RhoGDI2 has 4 retained Rho-family rows under `gtpase`, not under `gdi`, because a `GO:0003924` MF row that the review already `MODIFY`s to `GO:0005094` drives the raw role projection. Audit role-family agreement before using the role axis for policy rewrites.

## Options Compared Before the Decision

### Option A - GEFs Stay, GAPs/GDIs Become Negative Regulation

This puts 119 bucket-retained GEF rows in scope for staying in a family switch pathway and puts 56 retained GAP/GDI rows in scope for a possible terminator rule. Those GAP/GDI rows are a manual triage set, not a mechanically safe negative-regulation mapping. Of the GEF rows, 45 are `MODIFY` rows and their proposed replacements are 45 in-branch and 0 outside-branch replacement rows; 39 landed in `likely_downstream_present` before 6 landed in `target_branch_refinement` because the value-loss cascade checks likely downstream coverage first.

| Family | Role | Rows | Covered | Likely unique | Current signs |
| --- | --- | --- | --- | --- | --- |
| small_GTPase | gap | 10 | 6 | 4 | negative: 1, regulation: 9 |
| small_GTPase | gdi | 2 | 2 | 0 | base: 2 |
| Ras | gap | 32 | 26 | 6 | base: 10, negative: 18, regulation: 4 |
| Rho | gap | 7 | 6 | 1 | base: 5, negative: 1, positive: 1 |
| Rac | gap | 2 | 2 | 0 | negative: 2 |
| ARF | gap | 2 | 2 | 0 | regulation: 2 |
| Rab | gdi | 1 | 1 | 0 | base: 1 |

Rab/ARF trafficking-cycle rows in this stratum include 3 retained GDI rows on Rab-cycle genes (human `CHM`, human `GDI1`; target-family split Rab: 1, small_GTPase: 2) and 2 retained ARF GAP rows (DROME `Git`). All GDI rows in the stratum today are therefore Rab-cycle rows. GDP extraction or GTP hydrolysis in trafficking can complete or recycle a route rather than oppose the route, so these rows need target-process inspection before any negative-regulation rewrite. The RhoGDI case, human ARHGDIB/RhoGDI2, is outside this stratum because a rejected `GO:0003924` MF row places 4 retained Rho-family rows under `gtpase`; RhoGDI sequestration opposes Rho signaling, making negative regulation the right sign.

| GAP/GDI stratum | Rows |
| --- | --- |
| explicit or likely downstream BP already present | 45 |
| likely unique after same-gene triage | 11 |

Of the 11 likely-unique GAP/GDI rows, 5 have no kept or proposed non-target BP on the same reviewed gene.

Current signs among the retained GAP/GDI target rows:

| Current target sign | Rows |
| --- | --- |
| base | 18 |
| negative | 22 |
| positive | 1 |
| regulation | 15 |

The 22 already-negative rows would need output-term substitution after role-family audit, the 15 unsigned-regulation rows and 18 base rows would need a sign choice, and 1 positive row inherits a rejected GAP role-source MF annotation.
The positive-signed retained GAP/GDI row (rat `Arrb1`) inherits a GAP role call from an MF source its own review already rejects: its `GO:0005096` row is `MARK_AS_OVER_ANNOTATED` because the evidence shows RhoA activation, not GAP activity.

| Organism | Gene | Family | Target term | Evidence | Role source |
| --- | --- | --- | --- | --- | --- |
| rat | Arrb1 | Rho | positive regulation of Rho protein signal transduction | ISO | local_mf:GO:0005096 |

This option also leaves 202 retained rows outside the GEF/GAP/GDI split for a second policy rule.

### Option B - Keep Involved-In For All Switch Components

This leaves the branch available for all 377 bucket-retained existing rows and permits the 18 current `NEW` target-branch proposals. That bucket-retained set includes 62 `MODIFY` rows, 8 of them with explicit outside-branch replacements. It also leaves 300 rows that already have an outside replacement or likely downstream same-gene candidate, so a large share of the branch would need redundancy review if the current family terms stay available.

### Option C - Drop The Branch And Annotate Specific Outputs

This can use explicit local replacements for 8 rows and flags 292 rows with likely same-gene downstream candidates. It still needs manual curation for 77 retained rows in the likely-unique buckets, a decision on 18 `NEW` target-branch proposals, and resolution of 5 `UNDECIDED` rows; 22 rows were already locally judged over-annotated or removable.

## Candidate Family Mappings

| Family | Current | Covered | Likely unique | Superseded | Not retained | Undecided | Candidate replacement area |
| --- | --- | --- | --- | --- | --- | --- | --- |
| small_GTPase | 95 | 68 | 22 | 0 | 4 | 1 | the specific Ras/Rab/Rho/Rac/Ran/Rap/Ral/ARF downstream process |
| Ras | 137 | 92 | 34 | 0 | 11 | 0 | MAPK/ERK, TOR/nutrient, cAMP/PKA, polarity/adhesion, junction remodeling, immune/platelet activation, or vesicle-traffic output |
| Rho | 96 | 77 | 13 | 0 | 4 | 2 | actin cytoskeleton organization, polarity, adhesion/junction remodeling, MAPK/TOR output, cytokinesis, or vesicle traffic |
| Rac | 35 | 31 | 2 | 0 | 2 | 0 | actin cytoskeleton organization, migration, adhesion/junction remodeling, immune-effector activation, MAPK/TOR output, or phagocytosis |
| Cdc42 | 10 | 10 | 0 | 0 | 0 | 0 | actin cytoskeleton organization, polarity, adhesion/junction remodeling, MAPK/TOR output, cytokinesis, or vesicle traffic |
| ARF | 10 | 8 | 1 | 0 | 1 | 0 | vesicle-mediated transport, Golgi traffic, secretion, or endocytosis |
| Rab | 4 | 4 | 0 | 0 | 0 | 0 | vesicle-mediated transport, organelle localization, or autophagy |
| Ran | 0 | 0 | 0 | 0 | 0 | 0 | nucleocytoplasmic transport |
| Ral | 0 | 0 | 0 | 0 | 0 | 0 | vesicle trafficking, exocytosis, or cytoskeleton organization |
| Rap | 5 | 1 | 2 | 0 | 0 | 2 | integrin or cell-cell adhesion signaling, immune/platelet activation, MAPK-linked output, or vesicle traffic |
| septation | 12 | 9 | 3 | 0 | 0 | 0 | septation-initiation-network control of cytokinesis |

## Likely-Unique Rows By Family, Role, And Bucket

| Family | Role | Bucket | Rows |
| --- | --- | --- | --- |
| small_GTPase | gef | target_branch_refinement | 4 |
| small_GTPase | gef | role_mf_but_no_likely_downstream_bp | 13 |
| small_GTPase | gap | target_branch_refinement | 1 |
| small_GTPase | gap | no_other_bp | 3 |
| small_GTPase | other | only_other_bp | 1 |
| Ras | gtpase | role_mf_but_no_likely_downstream_bp | 2 |
| Ras | gef | role_mf_but_no_likely_downstream_bp | 16 |
| Ras | gap | opposite_sign_downstream_present | 2 |
| Ras | gap | role_mf_but_no_likely_downstream_bp | 3 |
| Ras | gap | no_other_bp | 1 |
| Ras | other | target_branch_refinement | 1 |
| Ras | other | only_other_bp | 9 |
| Rho | gtpase | role_mf_but_no_likely_downstream_bp | 2 |
| Rho | gtpase | only_other_bp | 1 |
| Rho | gef | target_branch_refinement | 2 |
| Rho | gef | role_mf_but_no_likely_downstream_bp | 5 |
| Rho | gap | no_other_bp | 1 |
| Rho | other | only_other_bp | 2 |
| Rac | other | only_other_bp | 2 |
| ARF | gef | role_mf_but_no_likely_downstream_bp | 1 |
| Rap | other | target_branch_refinement | 1 |
| Rap | other | only_other_bp | 1 |
| septation | other | opposite_sign_downstream_present | 1 |
| septation | other | only_other_bp | 2 |

## Example Rows To Inspect Before Mapping

Up to 3 rows are shown per likely-unique bucket, deduped by gene inside each bucket, so the largest bucket does not hide the smaller ones.

| Bucket | Organism | Gene | Family | Role | Target term |
| --- | --- | --- | --- | --- | --- |
| opposite_sign_downstream_present | SCHPO | cdc2 | septation | other | positive regulation of septation initiation signaling |
| opposite_sign_downstream_present | human | RASAL1 | Ras | gap | negative regulation of Ras protein signal transduction |
| opposite_sign_downstream_present | human | RASAL3 | Ras | gap | negative regulation of Ras protein signal transduction |
| target_branch_refinement | DROME | cyst | Rho | gef | regulation of Rho protein signal transduction |
| target_branch_refinement | human | ABR | small_GTPase | gef | small GTPase-mediated signal transduction |
| target_branch_refinement | human | ARHGAP23 | small_GTPase | gap | regulation of small GTPase mediated signal transduction |
| role_mf_but_no_likely_downstream_bp | DROME | Sos | Ras | gef | Ras protein signal transduction |
| role_mf_but_no_likely_downstream_bp | DROME | cyst | Rho | gef | positive regulation of Rho protein signal transduction |
| role_mf_but_no_likely_downstream_bp | EQUAS | RASGEF1A | Ras | gef | Ras protein signal transduction |
| only_other_bp | SCHPO | pab1 | septation | other | negative regulation of septation initiation signaling |
| only_other_bp | SCHPO | ppa2 | septation | other | regulation of septation initiation signaling |
| only_other_bp | human | CDK2 | Ras | other | Ras protein signal transduction |
| no_other_bp | DROME | raskol | Ras | gap | negative regulation of Ras protein signal transduction |
| no_other_bp | human | ARHGAP29 | Rho | gap | Rho protein signal transduction |

## Draft go-ontology#20864 Comment

> We recommend obsoleting small GTPase-mediated signal transduction (`GO:0007264`),
> its regulation (`GO:0051056`), positive regulation (`GO:0051057`) and negative
> regulation (`GO:0051058`), and the Ras, Rho, Rac, Cdc42, Rab, Ran, Rap, Ral
> and Arf signaling and regulation classes. Keep named pathways that use a GTPase.
> Where should septation initiation signaling (`GO:0031028`) and its regulation
> terms sit once their generic parents are retired? [Full list of target terms](https://github.com/ai4curation/ai-gene-review/blob/main/projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/target_terms.tsv)
>
> Our QuickGO inventory at 2026-11-29T06:18:18+00:00 found
> 485,615 exact, non-negated annotation rows across
> 33 terms, including 477,178 electronic
> (IEA), 6,031 phylogenetically inferred (IBA) and 932
> experimental rows. Of the total, 3,917 use the 4 terms for the
> septation initiation network (SIN) that we would keep, and 481,698 use generic terms.
> Of the 932 experimental rows, 881
> are on generic terms and 51 are on SIN terms. The former need
> individual assessment for migration. [Inventory](https://github.com/ai4curation/ai-gene-review/blob/main/projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/summary.md) ·
> [Experimental audit](https://github.com/ai4curation/ai-gene-review/blob/main/projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/experimental_summary.md)
>
> Of the 481,698 generic rows, InterPro2GO assigned 196,957
> (40.89%), PANTHER TreeGrafter assigned 192,055
> (39.87%), and UniProt electronic methods assigned 70,725
> (14.68%). Review the InterPro mappings, TreeGrafter annotations
> and UniProt rules (UniRule and ARBA) at source. For combined UniProt annotations,
> the With/From field identifies the contributing methods. [Mapping sources](https://github.com/ai4curation/ai-gene-review/blob/main/projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/mapping_sources.tsv) ·
> [Combined annotation method](https://geneontology.org/GO_REF/0000120.html)
>
> PAINT accounts for 5,982 IBA rows on generic terms and 49 on SIN terms.
> Which downstream processes can PAINT curators support at the ancestral node,
> and what should they propagate when the evidence supports only the switch activity?
> [PAINT node audit](https://github.com/ai4curation/ai-gene-review/blob/main/projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/paint_iba.md)
>
> In our pre-rework sample of 404 existing rows,
> 8 already proposed a process outside the branch and
> 292 had a plausible same-gene process that still needed
> checking against the row's own evidence. Of these, 64
> had just one candidate. Prioritize the 60 on generic terms
> for evidence checks. We flagged 77 for
> possible loss of information, including 3 SIN rows. A further
> 5 were undecided and 22 had already been
> judged over-annotated or removable. Our reviewers also proposed 18
> new annotations to generic terms. We will withdraw those proposals and retain
> any specific process their evidence supports. [Same-gene analysis](https://github.com/ai4curation/ai-gene-review/blob/main/projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/local_value_loss_analysis.md)
>
> In that local sample, the 45 retained GEF rows
> marked for modification had 45
> replacements inside the branch and 0
> outside it. The family-level replacements would themselves be retired.
> Recheck the original evidence for a specific downstream process. We identified GEFs
> from source molecular-function annotations before
> local review, with PANTHER and gene-name fallbacks. Globally, 75.00%
> of rows fell in the residual `other` role, which limits extrapolation from this sample.
>
> For each GEF or GAP, name the GTPase substrate with `has_input` and link the
> activity to the downstream process with `part_of`. Annotate the supported process
> directly. Assign the sign of regulation from the effect of losing the regulator
> on that process. A change in GTP loading alone leaves the downstream sign open.
> A Rab or Arf regulator can help complete a transport step or recycle the switch
> for another round. PomBase records Gap1 acting on Ras1 in **positive regulation
> of mating projection assembly**
> (`GO:1902917`). Rga4 acts as a GAP for both Cdc42 and Rho2. The Cdc42 study
> and PomBase's separate mutant-phenotype BP annotation support positive regulation of
> establishment of bipolar cell polarity (`GO:0061173`). PomBase explicitly links
> the Rho2 GAP activity to negative regulation of cell integrity MAPK cascade
> (`GO:1903138`). The same GAP thus promotes one process and restrains the other.
> [PomBase annotations](https://github.com/ai4curation/ai-gene-review/blob/main/projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/group_practice_pombase_case_study_terms.tsv) ·
> [Cdc42 study](https://pubmed.ncbi.nlm.nih.gov/18328707/) · [Rho2 study](https://pubmed.ncbi.nlm.nih.gov/20164182/)
>
> Review each affected annotation against its source before migration. For Ran,
> look for a nucleocytoplasmic transport step. For Rab or Arf, look for a
> vesicle trafficking route. Rho, Rac, Cdc42 and Ral evidence can identify
> cytoskeletal, polarity or trafficking processes. Ras and Rap evidence can
> identify particular kinase pathways or adhesion processes. Family membership
> alone cannot select a replacement. [Candidate family mappings](https://github.com/ai4curation/ai-gene-review/blob/main/projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/policy_options.md#candidate-family-mappings)
>
> Where a paper establishes only a switch or effector interaction, preserve that
> relationship and leave the downstream process undecided. For individual Rab and Arf
> GAPs, which transport step can the mapped cargo, route or compartment establish?
> Which switch–effector relationships need a GO-CAM model to preserve the mechanism?
> For Reactome TAS projections, can curators map each RHO/RAS source event to the
> downstream process supported by that event? [Reactome projection audit](https://github.com/ai4curation/ai-gene-review/blob/main/projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/reactome_tas.md)
