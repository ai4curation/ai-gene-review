---
title: "Enzyme Specificity Project"
maturity: MATURE
last_reviewed: 2026-12-31
tags: [PIPELINE, FLAGSHIP]
species: [CANAL, human, SACEN]
genes: [LPL1, GND1, PHYKPL, eryCIII, ACADVL, ACAD9, ACADM, ACADS, HADHA, HADHB, ECHS1, HADH, ACAT1, ACAA2]
manifest:
  slides:
    - href: ENZYME_SPECIFICITY/slides/ENZYME_SPECIFICITY-slides.html
      description: AI generated
  artifacts:
    - href: https://claude.ai/artifact/16YgnHyBS1PjY9QWUZgZwZ
      title: Project brief
    - href: https://claude.ai/artifact/GHRaq9M5SJkRknTDVgUFt6
      title: Cutoff check
      description: AI generated
index_group: CROSS_CUTTING
---

# Enzyme Specificity Project

**Bottom line:** a GO molecular-function term can name the right kind of
enzyme and still get the substrate, the cofactor or the reaction wrong, and
those errors spread through pathway reconstruction and IBA. We reviewed 14
genes chosen to show each kind of error: four single-gene exemplars (LPL1 and
GND1 from *C. albicans*, human PHYKPL, EryCIII from *Saccharopolyspora
erythraea*) and all ten human mitochondrial fatty acid β-oxidation enzymes,
a paralog set where chain-length specificity decides the term. The errors
caught include a too-narrow substrate (LPL1 `GO:0004622` MODIFY to
phospholipase B `GO:0102545`), a wrong reaction from family membership
(PHYKPL `transaminase activity` REMOVE), a wrong sugar donor (EryCIII
`UDP-glycosyltransferase activity` REMOVE), a wrong chain length (HADH
long-chain `GO:0016509` MARK_AS_OVER_ANNOTATED), a thiolase activity on the
wrong subunit (HADHA `GO:0003985` REMOVE) and an activity the cited assays do
not show (ACAT1 `cholesterol O-acyltransferase activity` REMOVE). GND1 served
as a negative control: a coenzyme-motif script confirmed its NADP+-specific
term. All 14 genes are reviewed and no annotation row is pending; eight reviews
still have validation warnings (see [Review status](#review-status)).

We did this because specificity is where family-based annotation is most
confidently wrong: the fold and even the enzyme class are right, so nothing
looks amiss until someone checks the substrate, cofactor or subunit.

## Overview

This project tracks GO molecular-function annotations that name the right broad
enzyme family but miss a decisive specificity axis:

1. **Substrate range or chain length**: an annotation names one substrate when
   the enzyme has a broader range, or transfers a term from the wrong acyl-chain
   paralog.
2. **Reaction mechanism**: a domain-family hit supplies the wrong catalytic
   type, as in a PLP enzyme that is a phospho-lyase rather than a transaminase.
3. **Cofactor or donor specificity**: the enzyme belongs to the right
   transferase or dehydrogenase class, but the GO term names the wrong sugar
   nucleotide or redox cofactor.
4. **Subunit, paralog or name-collision transfer**: a catalytic term belongs to
   another subunit, paralog or historical synonym rather than the reviewed gene.

A related problem, catalytic terms on homologs that may have lost activity, is
covered as category 5 below and in [Contested Function](CONTESTED_FUNCTION.md).

Enzyme specificity is crucial for accurate functional annotation. Misannotated specificity can:
- Mislead metabolic pathway reconstruction
- Cause errors in drug target identification
- Propagate incorrect annotations via IBA

**Source**: Presented at Gene Ontology Consortium Meeting, October 2025, Cambridge UK. See [ai4curation/ai-gene-review](https://github.com/ai4curation/ai-gene-review).

## Categories

### 1. Substrate Specificity Errors

**The Problem**: Enzyme annotated to a substrate term that is too narrow for
the branch or belongs to the wrong ortholog/paralog.

**Example - LPL1 (C. albicans)**:
- Annotated: `GO:0004622` (phosphatidylcholine lysophospholipase A1 activity)
- Review conclusion: Candida LPL1 belongs to the phospholipase B branch,
  not a phosphatidylcholine-only or monoacylglycerol lipase branch. The purified
  *S. cerevisiae* homolog Lpl1 acts on all glycerophospholipids, mainly at sn-2
  and later at sn-1 (PMID:25014274).
- **Action**: MODIFY → `GO:0102545` (B-type glycerophospholipase activity)

### 2. Reaction Mechanism Errors

**The Problem**: Wrong reaction type inferred from domain classification.

**Example - PHYKPL (human)**:
- Domain: Aminotransferase III family
- Annotated: `GO:0008483` (transaminase activity)
- Actual: Phospho-lyase (EC 4.2.3.134), NOT a transaminase
- Evidence: "Unlike AGXT2, AGXT2L1 and AGXT2L2 did not act as transaminases"
- **Action**: REMOVE transaminase; ADD `GO:0016838` (carbon-oxygen lyase activity, acting on phosphates)

### 3. Cofactor or Donor Specificity Errors

**The Problem**: Enzyme annotated with the wrong cofactor or activated donor.

**Example - eryCIII (*S. erythraea*)**:
- Annotated: `GO:0008194` (UDP-glycosyltransferase activity)
- Actual: transfers desosamine from TDP-D-desosamine, not a UDP-sugar (PMID:15303858)
- **Action**: REMOVE; the accurate `GO:0016758` (hexosyltransferase activity) is already annotated

NAD+ versus NADP+ dehydrogenases are the other common case; GND1 below is a
checked example with no error.

### 4. Subunit, Paralog or Name-Collision Transfer

**The Problem**: The activity is real but belongs to another subunit, paralog or
similarly named protein.

**Example - HADHA (human)**:
- Annotated: `GO:0003985` (acetyl-CoA C-acetyltransferase activity)
- Actual: the α subunit carries the hydratase and dehydrogenase; thiolase
  activity sits on the β subunit, HADHB
- **Action**: REMOVE, without moving the term to HADHB: it names the C4 reaction,
  which is UNDECIDED there

LPL1 `GO:0047372` (a term from the ROG1 paralog) is another example, and *E. coli*
yjdM, under [Promiscuous and residual activities](#promiscuous-and-residual-activities),
involves a name collision.

### 5. Homologs That May Not Be Enzymes

**The Problem**: Enzymatic activity annotated to proteins that have, or may have,
lost catalytic function.

**Example - Epe1 (S. pombe)** (see [Contested Function](CONTESTED_FUNCTION.md)):
- Annotated: histone demethylase, oxidoreductase, dioxygenase
- Evidence: the JmjC iron-binding site is degenerate, and catalysis is unmeasured
  or disputed rather than refuted
- **Action**: REMOVE the four electronic (IBA/IEA) catalytic rows; the two
  experimental H3K9 demethylase rows (IDA, EXP) stay UNDECIDED

## Featured Examples

### LPL1 (Candida albicans)

**UniProt**: Q5AMS2
**Species**: CANAL
**Status**: reviewed

**Specificity Issue**:
- `GO:0004622` (phosphatidylcholine lysophospholipase A1) - too narrow
- The purified *S. cerevisiae* homolog acts on all glycerophospholipids, not just PC
- It removes the sn-2 and then the sn-1 acyl chain (PMID:25014274). A third,
  transacylase, activity is described for other fungal phospholipase B enzymes;
  the abstract cached here does not report it for Lpl1

**Also**: `GO:0047372` (monoacylglycerol lipase activity, IBA) marked REMOVE
- Wrong-paralog transfer: the IBA source is S. cerevisiae ROG1 (`PANTHER:PTN000773837`), a monoacylglycerol lipase, while Candida LPL1 sits in the LPL1 phospholipase B branch

### PHYKPL (Homo sapiens)

**UniProt**: Q8IUZ5
**Species**: human
**Status**: reviewed

**Specificity Issue**:
- Classified in aminotransferase family → annotated with transaminase activity
- Biochemically demonstrated to be a phospho-lyase
- Different reaction mechanism entirely

**Proposed New Terms**:
- `5-phosphooxy-L-lysine phospho-lyase activity` - specific MF for PHYKPL
- `5-phosphohydroxy-L-lysine catabolic process` - specific BP

### GND1 (Candida albicans) — cofactor-specificity control

**UniProt**: A0A1D8PFS4
**Species**: CANAL
**Status**: reviewed

**Specificity check (category 3, cofactor)**: `GO:0004616` (phosphogluconate
dehydrogenase (decarboxylating) activity) is defined as the **NADP+**-dependent
reaction (EC 1.1.1.44), but 6PGDHs also occur as NAD+-specific and dual-specificity
forms (EC 1.1.1.343) in bacteria (PMID:35234135). The C. albicans sequence carries
both NADP+-specificity determinants described from the sheep structure and by
mutagenesis — the Gly-X-Ala-X-Met-Gly fingerprint (residues 13-18) and the
Asn-Arg-Thr 2'-phosphate-binding turn (residues 36-38), coinciding with the UniProt
NADP(+) binding features — and lacks the Asp-Arg-Asp motif of NAD+-preferring
enzymes (`genes/CANAL/GND1/GND1-bioinformatics/RESULTS.md`). Oxidative-PPP NADPH
production with NADP+ as acceptor has been measured in C. albicans lysates
(PMID:40183578). **Verdict: annotation is at the correct cofactor specificity — no error.**
A negative control for the project: the specific term was checked, not assumed.

**Specificity error caught (category 1, substrate)**: `GO:0019521` D-gluconate
metabolic process (IEA, keyword "Gluconate utilization"; the row has since been
retired from GOA). UniProt applies this keyword
to 6-phosphogluconate-metabolising enzymes irrespective of pathway context — on this entry
it is attached by an automated family rule (`ECO:0000256|ARBA:ARBA00023064`, RuleBase
RU000485) that travels with 6PGDH sequence membership, and human PGD and the bacterial
ortholog PSEPK/gntZ carry it alike — so it does not
establish that free D-gluconate is metabolised. The fungal enzyme's substrate is
**6-phospho-D-gluconate** supplied by Zwf1/6-PGL from glucose 6-phosphate, and no
C. albicans evidence for free-gluconate assimilation via Gnd1 was found.
**Action: MARK_AS_OVER_ANNOTATED.** The human PGD review keeps the same term as
KEEP_AS_NON_CORE, but its current GOA row comes from an Ensembl ortholog transfer
(`GO_REF:0000107`), not from the keyword. PSEPK/gntZ carries the keyword, and its
UniProt record still lists `GO:0019521` from it, but GOA has no such row. The three
orthologs therefore no longer test how keyword-derived substrate terms should be handled.

**Also**: minor peroxisomal PTS2 splice isoform (~5% of protein) kept as non-core;
biofilm-matrix proteomic detection kept as non-core.

### Mitochondrial fatty acid β-oxidation (acyl-chain-length specificity)

**Species**: human · **Status**: all ten reviewed · **Module**: `MODULE:fatty_acid_beta_oxidation`

A clean, paralog-rich worked example of **substrate (acyl-chain-length)
specificity**. The four-step β-oxidation spiral (dehydrogenase → hydratase →
3-hydroxyacyl-CoA dehydrogenase → thiolase) is run by families of chain-length-
specific isozymes; the curation principle is **use the chain-length-specific MF
term where one exists, and fall back to the general term where it does not**
("not all MF have them"). The MF term is the one each review uses in
`core_functions`; narrower accepted terms are named in the last column:

| Step | Gene | UniProt | Core MF term | Chain-length specificity |
|------|------|---------|---------|--------------------------|
| ① dehydrogenase | ACADVL | P49748 | `GO:0004466`, `GO:0017099` | long-chain (assayed on C16) and very-long-chain (C24); GO sets the boundary at more than 22 carbons |
| ① dehydrogenase | ACAD9 | Q9H845 | `GO:0004466` | long-chain FAO + complex I assembly factor |
| ① dehydrogenase | ACADM | P11310 | `GO:0070991` | medium-chain-specific |
| ① dehydrogenase | ACADS | P16219 | `GO:0016937` | short-chain-specific |
| ② hydratase | HADHA | P40939 | `GO:0004300` | long-chain (no LC-specific MF; in MTP); the (2E)-specific child `GO:0018812` is also accepted |
| ② hydratase | ECHS1 | P30084 | `GO:0004300` | short/medium; `GO:0018812` and its C4-specific child `GO:0120092` (crotonyl-CoA) are also accepted |
| ③ 3-OH-acyl-CoA DH | HADHA | P40939 | `GO:0016509` | long-chain-specific (in MTP) |
| ③ 3-OH-acyl-CoA DH | HADH | Q16836 | `GO:0003857` | short/medium (no SC-specific MF) |
| ④ thiolase | HADHB | P55084 | `GO:0003988` | medium/long-chain (in MTP); the C14/C16-specific descendant `GO:0050633` is also accepted |
| ④ thiolase | ACAA2 | P42765 | `GO:0003988` | medium/long straight-chain (its review has no narrower thiolase row) |
| ④ thiolase | ACAT1 | P24752 | `GO:0003985` | acetoacetyl-CoA (C4; ketone-body/Ile, not the spiral) |

**Specificity errors caught:**
- **Too broad → specific (MODIFY)**: HADHA's generic 3-hydroxyacyl-CoA
  dehydrogenase annotations modified to the long-chain-specific `GO:0016509`.
- **Wrong chain-length (over-annotation)**: long-chain `GO:0016509` annotated on
  **HADH**, which is the *short/medium*-chain enzyme. Pig HADH does act on
  long-chain substrates in vitro, but no long-chain role is established for human
  HADH, and HADHA supplies that step.
- **Wrong subunit and chain length (REMOVE)**: `GO:0003985` on **HADHA**. The cited
  paper shows the α-cDNA yields only hydratase + dehydrogenase; thiolase activity is
  on HADHB. The term also names the C4 (acetoacetyl-CoA) reaction, so it should not
  simply move to **HADHB**, where the evidence on C4 conflicts and the same term is
  UNDECIDED.
- **Activity not shown by the cited assays (REMOVE)**: cholesterol O-acyltransferase
  activity and ER localization on **ACAT1**. The paper (PMID:32944968) reads out lipid
  droplets, surface cholesterol and viral entry after knockdown, which establishes
  neither claim for mitochondrial ACAT1. An earlier version of this page blamed the
  shared "ACAT1" nickname of SOAT1. The review has withdrawn that explanation,
  because the paper's shRNA sequence matches mitochondrial ACAT1.
- **Evidence-scope correction (MODIFY)**: three very-long-chain `GO:0017099`
  rows on **ACAD9** (two IDA, one IEA) were refined to long-chain `GO:0004466`
  because the substrates tested are C16 to C22, within GO's long-chain range.
- **Unresolved cross-species regulatory transfers (UNDECIDED)**: ACADVL
  receives mouse VLCAD/P50544-derived fatty-acid oxidation regulation rows
  whose donor identity is now clear but whose direct transferability still
  needs full-text resolution.

**Reaction specificity: use the (2E) term for step ②.** The GO→RHEA chaining check
on the module flags ① → ② as a break: step ① makes (2E)-enoyl-CoA, but the hydratase
term the module uses, `GO:0004300`, maps to RHEA:20724, the (3E)-enoyl-CoA variant.
This page used to call that a gap in GO's mapping. It is a choice of term: the child
term `GO:0018812` (3-hydroxyacyl-CoA dehydratase activity) maps to the canonical (2E)
reaction, RHEA:16105, and the HADHA and ECHS1 reviews already accept it. Swapping it
into a copy of the module closes the break.

The narrower term is not right for every hydratase. The bacterial module
(`modules/bacterial_fatty_acid_beta_oxidation.yaml`) uses the most specific term that
covers an enzyme's *supported* reactions. UniProt lists both the (2E) and the (3E)
hydration (RHEA:20724) for *B. subtilis* and *E. coli* FadB, so the listing alone does not
decide the term. The *B. subtilis* enzyme gets `GO:0018812` because only (2E) hydration
was assayed directly. The *E. coli* enzyme keeps `GO:0004300` because its review counts
the (3E) reaction as part of its repertoire. For HADHA and ECHS1, UniProt does not list
the (3E) reaction at all.

The human module, its `modules/fatty_acid_beta_oxidation/RESULTS.md` and the example in
`modules/README.md` still describe a mapping gap (see
[Open follow-ups](#open-follow-ups)). GO→RHEA mapping questions in general are tracked in
[RHEA/EC specificity](RHEA/RHEA-EC-SPECIFICITY.md).

## Genes for Review

### Priority 1: Completed
| Gene | Species | Issue | Status |
|------|---------|-------|--------|
| LPL1 | CANAL | Substrate specificity too narrow | reviewed |
| PHYKPL | human | Wrong reaction mechanism | reviewed |
| eryCIII | SACEN | Wrong donor: `GO:0008194` UDP-glycosyltransferase, but uses **TDP**-D-desosamine | reviewed |
| GND1 | CANAL | Cofactor specificity verified (NADP+-specific `GO:0004616`, no error); keyword-derived `GO:0019521` D-gluconate over-annotation flagged | reviewed |

**eryCIII (cofactor/donor specificity error, BGC project):** the desosaminyl transferase
EryCIII (EC 2.4.1.278) was IEA-annotated `GO:0008194` UDP-glycosyltransferase activity, but it
transfers **TDP-D-desosamine** (a dTDP-sugar), not a UDP-sugar (PMID:15303858). REMOVE: the
accurate `GO:0016758` hexosyltransferase activity is already annotated (IEA + IDA), so a MODIFY
would only duplicate it. See `genes/SACEN/eryCIII/`.

### Priority 1: Reviewed — fatty acid β-oxidation (acyl-chain-length specificity)
| Gene | Species | Issue | Status |
|------|---------|-------|--------|
| ACADVL | human | Chain-length-specific MF; mouse VLCAD/P50544 regulatory transfers unresolved | reviewed |
| ACAD9 | human | Long-chain dehydrogenase + complex I assembly factor | reviewed |
| ACADM | human | Medium-chain-specific MF (`GO:0070991`) | reviewed |
| ACADS | human | Short-chain-specific MF (`GO:0016937`) | reviewed |
| HADHA | human | Generic→long-chain-specific MODIFY; C4 thiolase MF removed | reviewed |
| HADHB | human | Long-chain thiolase (MTP β subunit); C4 thiolase `GO:0003985` unresolved | reviewed |
| ECHS1 | human | General hydratase MF, with (2E)- and C4-specific child terms also accepted | reviewed |
| HADH | human | Short/medium MF; long-chain `GO:0016509` over-annotation flagged | reviewed |
| ACAT1 | human | Unsupported cholesterol O-acyltransferase and ER rows removed | reviewed |
| ACAA2 | human | Straight-chain 3-ketoacyl-CoA thiolase | reviewed |

### Priority 2: Pending
| Gene | Species | Issue | Status |
|------|---------|-------|--------|
| _none_ | | All listed genes reviewed | |

## Curation Principles

1. **Verify substrate range**: Don't assume specificity from one characterized reaction
2. **Check reaction mechanism**: Domain family doesn't guarantee mechanism
3. **Distinguish promiscuity from core function**: see the three tiers below
4. **Propose specific terms**: When existing terms are too broad or narrow
5. **Check family membership against a trusted cutoff**: For electronic enzyme rows,
   score the protein against the NCBIfam family models for the annotated reaction
   (`just enzyme-cutoff-check ACC --go GO:...`). A score below the trusted cutoff,
   especially when a family for a different reaction passes, is the overprediction
   pattern of Schnoes et al. 2009 [PMID:20011109]. Add `--library` to see the protein's
   closest families from the whole NCBIfam library. See the
   [trusted-cutoff check](ENZYME_SPECIFICITY/cutoff-check/RESULTS.md).
6. **Check a specificity fingerprint where one is curated**: In superfamilies where
   close paralogs catalyse different reactions, family membership does not fix the
   substrate. `just enzyme-fingerprint-check ACC` reads the residues at positions an
   alanine scan showed to decide the reaction, as in the histidinol-phosphate
   phosphatase fingerprint of Kinateder et al. 2024 [PMID:38284491]. Fingerprints
   are curated in `conf/specificity_fingerprints.yaml` from mutagenesis papers only.

### Promiscuous and residual activities

A measured activity is not automatically a function. The question is whether
the protein evolved to catalyse the reaction, not whether it can be made to do
so in a test tube. There is no numeric cutoff; it is a judgement call, made
from the criteria below and stated in the `reason`. The tiers follow the
categories of de Crécy-Lagard et al. 2025 (PMID:40703034).

| Tier | Action | When |
|---|---|---|
| Genuine secondary activity | `KEEP_AS_NON_CORE` | Respectable efficiency, and a plausible physiological substrate or an in vivo phenotype; no other enzyme in the cell clearly owns the reaction |
| In vitro activity, relevance unknown (their UNC) | `MARK_AS_OVER_ANNOTATED` | Activity is real but nothing shows it is used, and nothing else in the cell can be named as the enzyme that does the job |
| Promiscuous noise (their PLI/NPI) | `REMOVE` | Most of: a dedicated enzyme for the same reaction exists in the same organism (ideally essential or non-redundant); the activity is orders of magnitude below it (as a guide, about 10³-fold or more); the protein sits in a different subfamily or lacks the specificity determinants; no in vivo phenotype for the reaction |

`REMOVE` in the third tier does not doubt the assay. It accepts the
measurement and argues that the activity is not the gene's function, which is
the "genuinely contradicted function" case that permits removing an
experimental annotation.

Worked pair (both from the same ML-prediction paper, PMID:37963869):
- **ECOLI/yciO**, TC-AMP synthase (`GO:0061710`): `REMOVE`. TsaC is the
  essential dedicated enzyme, YciO's rate is about 10⁴-fold lower, and YciO
  lacks the KRSN tetrad and sits in a different subfamily.
- **ECOLI/yjdM**, phosphonoacetate hydrolase (`GO:0047400`):
  `MARK_AS_OVER_ANNOTATED`. The link to phosphonates is a name collision
  (positional `phnA` synonym) and YjdM is a zinc-ribbon protein, but E. coli has
  no dedicated phosphonoacetate hydrolase, so the activity cannot be assigned
  elsewhere.

---

# STATUS

## Completed Reviews
- [x] CANAL/LPL1 - Phospholipase B specificity
- [x] human/PHYKPL - Phospho-lyase vs transaminase
- [x] SACEN/eryCIII - TDP- vs UDP-sugar donor specificity
- [x] human β-oxidation acyl-chain-length set (ACADVL, ACAD9, ACADM, ACADS, HADHA, HADHB, ECHS1, HADH, ACAT1, ACAA2)
- [x] CANAL/GND1 - 6-phosphogluconate dehydrogenase (cofactor-specificity control; D-gluconate keyword over-annotation)

## Pending Reviews
- (none)

## Review status

`COMPLETE` and `DRAFT` are computed, not editorial. With no pending rows, a review is
`COMPLETE` if validation gives no warnings and `DRAFT` if it gives any, so `DRAFT` here does
not mean unfinished. `UNDECIDED` rows do not affect it. The result can change when a
validation check changes. Checked on 2026-12-31:

| Gene | Stored | Computed | Warnings |
|------|--------|----------|----------|
| ACADM, ACADVL, ACAD9, ACAT1, GND1, PHYKPL | COMPLETE | COMPLETE | none |
| ACAA2 | COMPLETE | DRAFT | 1 protein-binding row |
| ACADS | COMPLETE | DRAFT | 1 quote that is only an EC number |
| eryCIII | COMPLETE | DRAFT | core process and complex terms that match no annotation row |
| LPL1 | COMPLETE | DRAFT | 3 accepted ND rows that cite no literature search; 1 quote of an unvetted prediction |
| ECHS1 | DRAFT | DRAFT | 3 protein-binding rows |
| HADHA | DRAFT | DRAFT | 10 protein-binding rows; manual research file not cited |
| HADHB | DRAFT | DRAFT | 2 protein-binding rows; 1 accepted row with no quote; a retired row whose action differs from a live row's |
| HADH | DRAFT | DRAFT | accepted cytoplasm row; manual research file not cited; core term `GO:0004857` matches no annotation row |

ECHS1, HADHA and HADHB cannot reach `COMPLETE` under the current rules. The
[ClinGen Mendelian instructions](CLINGEN_MENDELIAN.md#curation-instructions) let them keep
supported protein-binding rows as non-core, and validation warns about every such row.

To recompute one review without changing it:

```bash
uv run ai-gene-review update-status --dry-run genes/human/HADH/HADH-ai-review.yaml
```

## Open follow-ups

None of these is decided here; each needs a change to a gene review, the module or a rule.

- **Off-length substrates of paralogs.** HADH's long-chain row is
  MARK_AS_OVER_ANNOTATED, while the off-length rows on ACADM (`GO:0004466`,
  `GO:0016937`), ACADS (`GO:0070991`) and ACADVL (`GO:0070991`) are KEEP_AS_NON_CORE.
  The tiers above have no row for a real activity whose main job belongs to a
  dedicated paralog.
- **Generic dehydrogenase term.** `GO:0003995` is ACCEPT on ACADM and MODIFY on
  ACADS, ACADVL and ACAD9.
- **LPL1.** `GO:0004622` (PC) is MODIFY for being too narrow, while the equally narrow
  `GO:0120559` (PE) is ACCEPT. The review's reasoning also cites the transacylase
  activity.
- **Module step ②.** Decide whether the module and the HADHA and ECHS1
  `core_functions` should use `GO:0018812` instead of `GO:0004300`, applying the
  bacterial module's convention. If so, also update the module's `RESULTS.md` and the
  example in `modules/README.md`, which still describe a mapping gap.
- **Reactions listed in UniProt.** When does a listed reaction count as supported? For the
  same (3E) hydration, the *B. subtilis* FadB review changes the electronic `GO:0004300` row
  to `GO:0018812` and the *E. coli* FadB review accepts it. Settle this before applying the
  bacterial convention to the human module.
- **Stored status.** ACAA2, ACADS, eryCIII and LPL1 are stored as `COMPLETE` but compute to
  `DRAFT`. Either clear their warnings or update the stored value.
- **Project maturity.** Decide whether the project is `COMPLETE` once every row is reviewed,
  or only when every review is free of warnings. It stays `MATURE` until then.

Last updated: 2026-12-31

# NOTES

## 2026-12-31

**Corrected how review status is described.**

The 2026-12-24 correction listed HADHA, HADHB, ECHS1 and HADH as pending because their
`status` is `DRAFT`. That was misleading: status is computed from validation warnings, and
`DRAFT` is the right value for all four. Recomputing all 14 also showed that four reviews
stored as `COMPLETE` have warnings. Per-gene status is now in one dated table under
[Review status](#review-status). Three open questions were added to
[Open follow-ups](#open-follow-ups). No review action or stored status changes.

## 2026-12-24

**Brought the page and slides back in line with the gene reviews.**

An audit compared every claim here with the current reviews and with GO in QuickGO.
Corrected: the status of four β-oxidation reviews (`DRAFT`, not complete); the ACAT1
explanation (the review withdrew the SOAT1 nickname account); the claimed
`GO:0004300` → RHEA mapping gap (the child term `GO:0018812` carries RHEA:16105); the
statements that no chain-specific term exists for HADHB and ECHS1; the HADHA thiolase
wording; the Epe1 actions; and the transacylase activity attributed to yeast Lpl1. The
error categories now match the overview. Inconsistencies between reviews are listed under
[Open follow-ups](#open-follow-ups). No review action changes.

The 2026-11-22 entry's counts were superseded on 2026-12-18, when `TOO_GENERAL` rows began
to count as kept: 81% of 1025 kept rows now pass, and still 47% of 169 removed rows (see
the [sweep results](ENZYME_SPECIFICITY/cutoff-check/sweep/RESULTS.md)). Older entries below
are left as written.

## 2026-11-24

**Extended the NCBIfam check through Rhea and triaged its class-term leads.**

GO now cross-references many reaction terms only to Rhea, so the [release-table
check](ENZYME_SPECIFICITY/ncbifam-metadata/RESULTS.md) maps them to EC numbers through Rhea's
own EC table. It uses the route only when a term's Rhea reactions reach exactly one complete
EC and the term has no EC cross-reference of its own, so generic terms such as ATP hydrolysis
activity (nine ECs) and the NAD(P)-dependent CH-OH oxidoreductase class term (partial EC
1.1.1.-) are left out. That makes 72 more pairs comparable; 68 agree with the model's EC and
the 4 that do not are triaged (one new wrong-reaction entry, on two acetyl-CoA transferase
models carrying the Kce term). The adenosine deaminase models now list GO:0004000 as their
replacement candidate. All 84 class-term leads are now triaged. These are the pairs whose GO
term carries only a partial EC, such as hydrolase activity, whose class neither contains nor
lies inside the model's EC and is not a GO ancestor of a term for it, or else is narrower than
a partial model EC (the other 695 of the 779 class-term pairs are true but broad): 31 pairs
name the wrong kind of reaction, mostly following the protein family's fold rather than its
reaction (glycoside hydrolase terms on the branching enzyme GlgB, aminoacyl-tRNA ligase on the
EF-P modifier EpmA); 2 keep the reaction but name the wrong donor or acceptor (the BchX iron
protein, which takes electrons from ferredoxin rather than NAD(P)H, and the CYP152
peroxygenases, which use H₂O₂ rather than O₂ with a paired reductant); 35 are acceptable,
mostly EC cross-reference artifacts; and 16 need the family's literature. The 49 pairs that
are not acceptable (41 entries) are listed in
[FEEDBACK.md](ENZYME_SPECIFICITY/ncbifam-metadata/FEEDBACK.md) beside the earlier change list;
the acceptable ones are recorded in `triage.yaml` only. No review action changes.

## 2026-11-23

**Checked the whole NCBIfam release table for GO terms that contradict the model's own
reaction.**

The [release-table check](ENZYME_SPECIFICITY/ncbifam-metadata/RESULTS.md) extends the
sweep's six models to all of NCBIfam 20.0. Of 18691 (model, GO term) pairs, 2847 have EC
numbers on both sides and 263 of those disagree. The 231 that are not simply broader
terms, together with four models from the sweep that are not among them, were triaged by hand
in 134 entries, each grouping one or more models that share a term: 64 entries name another
enzyme's reaction (PurK carrying PurE's AIR carboxylase, adenosine deaminase carrying adenine
deaminase), 11 a different cofactor, 4 point to a
wrong EC number, 32 need family knowledge and 23 are acceptable as stated. The change list for
NCBIfam curators is [FEEDBACK.md](ENZYME_SPECIFICITY/ncbifam-metadata/FEEDBACK.md), ranked
by RefSeq reach. Verdicts come from names and GO definitions, not literature. GO terms with
no EC cross-reference, often Rhea-only, are not compared, and 84 class-term leads are
listed in [CANDIDATES.md](ENZYME_SPECIFICITY/ncbifam-metadata/CANDIDATES.md) untriaged. No
review action changes.

## 2026-11-22

**Swept the cutoff check, with a whole-library scan, over the KT2440 and E. coli reviews.**

The check now scans each protein against every function-level NCBIfam model, so a
below-cutoff verdict comes with the families the protein does fit. The
[sweep](ENZYME_SPECIFICITY/cutoff-check/sweep/RESULTS.md) covers 1306 live electronic
enzyme rows on 1043 proteins. 82% of the 1014 kept rows pass a family carrying the
activity, but so do 47% of the 169 removed rows. The removed rows that pass are subunit
models carrying the complex's EC number, pseudoenzymes and paralogs the reviews identified,
broader substrate terms, and six NCBIfam models whose GO metadata names the sister
reaction (models for PurT, ADP-glucose glycogen synthase, PS synthase and NrdG). The kept rows that fit
another family are mostly partial reactions, cofactor variants and complex activities on a
subunit. The ranked lists are in
[DISAGREEMENTS.md](ENZYME_SPECIFICITY/cutoff-check/sweep/DISAGREEMENTS.md). No review
action changes.

## 2026-11-21

**Followed up the UNDECIDED rows the cutoff check placed below cutoff; none is decided by it.**

The 2026-11-18 re-run listed four UNDECIDED rows as reviews to revisit. A follow-up
([followup_scan.py](ENZYME_SPECIFICITY/cutoff-check/followup_scan.py)) found that each
flag said less than claimed. ptxD was scored only against GhrA, but it resembles GhrB;
against NCBIfam's GhrB model, which carries no EC number and so was never a target, it
scores 418.1 / 492, and no KT2440 protein passes that model, so its substrate stays open.
PP_4638 fails the canonical MetF models that KT2440's own MetF passes, which the review
already records; its open question, noncanonical folate chemistry, is outside what those
models test. PP_0556's NAD+ kinase row is retired from GOA, and the runner now skips retired
rows. No review action changes. RESULTS.md now states the sister-family limitation.

## 2026-11-11

**Added a specificity-fingerprint check from Kinateder et al. 2024 [PMID:38284491].**

`ai_gene_review.validation.specificity_fingerprint` aligns a protein to a
characterized reference and reads the residues at curated function-deciding positions.
The first fingerprint is the HAD-superfamily histidinol-phosphate phosphatase of
*P. aeruginosa* PA0335 (DxD at 16/18 and Y47 required; Y57 and T113 supporting), which
separates it from the phosphoserine phosphatases many of its homologues are annotated
as. *P. putida* PP_5147 (68% identical to PA0335) carries all five residues. A protein
below the fingerprint's identity floor (45%) is reported as LOW_IDENTITY rather than
given residue calls from an unreliable alignment.

## 2026-10-24

**Added tiers for promiscuous and residual activities (Curation Principle 3).**

The old rule ("secondary activities → KEEP_AS_NON_CORE") did not separate a
real secondary activity from noise-level in vitro activity, and would have
kept E. coli yciO's TC-AMP synthase activity as non-core. Replaced it with three
tiers aligned to de Crécy-Lagard et al. 2025 (PMID:40703034), with no numeric
cutoff. Prompted by OpenScientist function-assignment runs on seven bacterial
REMOVE/over-annotated calls (yciO, yjdM, traB, glpK, PP_3195, mdcD, kguE); all
seven supported the direction of the existing calls. yciO stays REMOVE and
yjdM stays MARK_AS_OVER_ANNOTATED, as in the worked pair above.

## 2026-10-18

**Added a trusted-cutoff check from Schnoes et al. 2009 [PMID:20011109].**

`ai_gene_review.validation.enzyme_family_cutoff` scores a protein against the NCBIfam
models for an annotated EC/GO activity and compares each score with the model's
trusted and noise cutoffs (Schnoes steps 2 and 4). It also reports function-level
families for other reactions that the protein passes. On 37 live electronic enzyme
rows from 20 *P. putida* reviews plus human HADH, 11 of 12 ACCEPT rows with a model
passed and 10 of 13 REMOVE rows with a model failed (counts as of the 2026-11-21
re-run, which skips retired rows; see the 2026-11-21 note on the UNDECIDED rows). The
three passing REMOVE rows were a
pseudoenzyme (pyrC′, which needs a residue check), overlapping MetX donor families
(metXS) and a paralog with ortholog biochemistry (PP_2325). The failing ACCEPT row was
human HADH, below prokaryote-calibrated cutoffs. Details:
[cutoff-check/RESULTS.md](ENZYME_SPECIFICITY/cutoff-check/RESULTS.md).

## 2026-10-04

**Project audit confirmed the 14-review set remains complete.**

Rechecked the three frontmatter species and 14 listed genes against the current
`*-ai-review.yaml` files. All 14 reviews are `COMPLETE`; LPL1, PHYKPL, eryCIII,
GND1, HADHA, HADH, ACAT1, ACAD9 and ACADVL still carry the specificity actions
summarized above. No pending genes remain. The overview taxonomy was refreshed
so the older substrate/reaction/mechanism framing also names the cofactor,
donor, subunit, paralog and name-collision errors that were added later. The
ACAD9 and ACADVL beta-oxidation rows, slide text and SVG were brought into line
with the current reviews: ACAD9 now points to long-chain GO:0004466, and the
mouse VLCAD/P50544-derived ACADVL regulatory rows are UNDECIDED rather than a
removed paralog-transfer example.

## 2026-09-04

**Revisited the project; closed out the last pending gene, CANAL/GND1.**

GND1 was framed as a **cofactor-specificity (category 3) control**: `GO:0004616`
is NADP+-specific by definition, and NAD+-specific / dual-specificity 6PGDHs exist
(EC 1.1.1.343). Rather than accept the term on family membership, added a small
reproducible check (`GND1-bioinformatics/check_coenzyme_motifs.py`) that locates
the coenzyme-specificity determinants from Hanau & Helliwell 2022 (PMID:35234135)
in the C. albicans sequence: the Gly-X-Ala-X-Met-Gly fingerprint and the
Asn-Arg-Thr 2'-phosphate turn are both present (13-18, 36-38, matching UniProt
NADP(+) binding features) and the NAD+-type Asp-Arg-Asp is absent. Together with
the NADP+-acceptor lysate assay in Garg et al. 2025 (PMID:40183578), the
NADP+-specific term stands. Outcome: no cofactor error — a useful negative
control showing the specific term was verified rather than assumed.

One substrate-level over-annotation was flagged: `GO:0019521` D-gluconate
metabolic process, mapped from the keyword "Gluconate utilization", names free
D-gluconate whereas the enzyme acts on 6-phospho-D-gluconate supplied from
glucose 6-phosphate in the fungal oxPPP. The keyword itself is pathway-agnostic
(human PGD carries it too), so the case rests on the substrate class alone.
Changed KEEP_AS_NON_CORE → MARK_AS_OVER_ANNOTATED.
This is the same "keyword mapping imports a substrate class the enzyme does not
use" pattern seen elsewhere in the project.

Added two PubMed-verified references (PMID:34065948 yeast PPP review; PMID:35234135
6PGDH structural review), populated `supported_by` quotes throughout, wrote
`GND1-notes.md`, set status COMPLETE. No pending genes remain; project maturity
stays COMPLETE. Candidate follow-ups if the project is extended: other keyword-
derived substrate-class terms on PPP enzymes (e.g. ZWF1), and NAD/NADP-specific
dehydrogenase pairs where GO has both cofactor-specific terms.

## 2026-01-22

**Project Creation**

Created project to track enzyme specificity annotation issues.

**LPL1 Key Points**:
- Phospholipase B enzymes have three activities in one protein
- Current annotation (`GO:0004622`) captures only lysophospholipase on PC
- Better term: `GO:0102545` (phospholipase B activity)
- Also: `GO:0047372` (monoacylglycerol lipase) was initially kept as non-core,
  then changed to REMOVE once the IBA source was traced to the ROG1 paralog

**PHYKPL Key Points**:
- Domain classification misleading (aminotransferase family)
- Biochemically: "did not act as transaminases"
- Functions as phospho-lyase (EC 4.2.3.134)
- Needs specific GO term for its reaction

## 2026-06-30

**Added the mitochondrial fatty acid β-oxidation acyl-chain-length specificity set.**

Reviewed all ten human β-oxidation enzymes as a paralog-rich worked example of
substrate-chain-length specificity (a flavour of categories 1 "too broad" and
"wrong substrate"). Curation principle confirmed: use the chain-length-specific
MF where it exists (VLCAD `GO:0017099`, MCAD `GO:0070991`, SCAD `GO:0016937`,
long-chain 3-OH-acyl-CoA DH `GO:0016509`) and fall back to the general term where
none exists (the hydratases ECHS1/HADHA → `GO:0004300`; the straight-chain
thiolases HADHB/ACAA2 → `GO:0003988`; short/medium HADH → `GO:0003857`).

Specificity errors removed/modified: ACAD9 very-long-chain→long-chain MODIFY,
HADHA generic→long-chain MODIFY and the mis-attributed thiolase MF removed; the
long-chain `GO:0016509` over-annotation on short-chain HADH flagged; ACAT1's
SOAT1/cholesterol terms removed (nickname collision); ACADVL's mouse
VLCAD/P50544-derived regulatory transfers left UNDECIDED.

Cross-link: the cross-species `MODULE:fatty_acid_beta_oxidation` and its
GO→RHEA chaining check (now generalized into the module tooling) surface a
reaction-specificity mapping gap — `GO:0004300` maps to RHEA:20724 (the (3E)
variant) rather than the canonical (2E) crotonase RHEA:16105. Logged for the
RHEA project (`projects/RHEA/RHEA-EC-SPECIFICITY.md`).
