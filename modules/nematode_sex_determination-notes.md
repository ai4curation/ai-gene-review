# Nematode sex determination module — drafting notes

## 2026-12-12 (DRAFT)

No equivalent module existed at drafting time: `ls modules/ | grep -i sex`
returned only `sex_steroid_biosynthesis.yaml` (vertebrate steroidogenesis,
unrelated). Format follows `modules/hedgehog_signaling.yaml`,
`modules/wnt_signaling.yaml` and `modules/dmel_hedgehog_signaling.yaml`;
schema is `ModuleReview` in `src/ai_gene_review/schema/gene_review.yaml`;
conventions per `modules/README.md`.

### Design decisions

- **Boundary at her-1.** The X:A readout (xol-1, sdc genes, her-1 repression
  in XX) and dosage compensation are inputs, not parts. The module is the
  autosomal double-negative cascade HER-1 -| TRA-2 -| FEM -| TRA-1 -| male
  targets, which is the reusable mechanism.
- **TRA-1 as repressor only.** Function is GO:0001227 (DNA-binding
  transcription repressor activity, RNA polymerase II-specific), matching the
  tra-1 gene review's core function. Direct-target evidence (egl-1
  PMID:10458607, mab-3 PMID:11003845, dmd-3 PMID:18550714, ceh-30
  PMID:18056429, fog-3 PMID:10862749) is uniformly derepression on TRA-1
  loss; no activation claim is made, despite GLI-family activator relatives
  and UniProt "by similarity" activator statements for fog-3.
- **Two variant axes.** (1) Sexual state: XX hermaphrodite vs XO male,
  EXACTLY_ONE / ROUTE — two stable states of one cascade differing only in
  the HER-1 input. (2) Tissue outputs: soma vs germ line, ONE_OR_MORE —
  both run in parallel in one animal; neither REALIZER nor ROUTE, so
  `variant_kind` is deliberately omitted with the reasoning in `notes`.
- **FEM complex as one annoton** with `active_units` (fem-1 substrate
  adaptor GO:1990756 per the fem-1 review core function, fem-2, fem-3,
  cul-2), rather than four separate steps, because the degradation claim
  belongs to the assembled CBC(FEM-1) ligase (PMID:17609115).
- **TRA-2's two edges kept separate**: TRA-2 -| FEM ligase (via FEM-3,
  PMID:10364161) and TRA-2 -> TRA-1 (direct binding enhances TRA-1A,
  PMID:11124807 / PMID:11250902). Collapsing them would lose the
  germline spermatogenesis-onset phenotype of tra-2(mx).

### Evidence

All `supporting_text` quotes are verbatim from cached `publications/`
files (tra-1/fem-1/egl-1 gene-folder caches plus publications added
concurrently by other workers; no dependence on unfinished gene reviews —
tra-2/fog-3/mab-3 accessions were read from their initialized review
headers and cross-checked against search results, claims rest on primary
PMIDs). Accessions: her-1 P34704, tra-2 P34709, fem-1 P17221, fem-2
P49594, fem-3 P34691, cul-2 Q17390, tra-1 P34708, mab-3 O18214, ceh-30
Q22909, egl-1 O61667, fog-3 G5EDX7. fog-1 and dmd-3 were gene-level only
at drafting; both are now pinned (PR #8406 yellow-item pass): fog-1 to
UniProtKB:G5EBS6 (unreviewed TrEMBL, official SubName 'FOG-1 protein') and
dmd-3 to UniProtKB:Q9XWN9 (Doublesex- and mab-3-related transcription
factor dmd-3), verified against their UniProt records. This branch adds
tra-2/fem-3/fog-3/ceh-30 reviews; her-1/fem-2/tra-3/tra-1/fog-1/mab-3/
dmd-3 reviews are in sibling PRs, not this branch.

### Known gaps / not modeled

- Upstream X:A sensing (xol-1/sdc) and dosage compensation.
- Modulators not modeled: TRA-1 nuclear
  export (PMID:11703944), sex-specific TRA-1 proteolysis beyond FEM-CUL-2
  (PMID:17084364), WDR-5.1/5.2 dependence of germline repression
  (PMID:24682813), NOS-3/MPK-1 reuse of FEM-CUL-2-TRA-1 in oogenesis
  (PMID:21571224).
- Additional DM-domain output mab-23 (PMID:24046365) and the wider TRA-1
  ChIP-seq target set; mab-3/dmd-3 redundancy in tail-tip morphogenesis is
  noted in prose, not as logic.
- Taxon scope is C. elegans only. Caenorhabditis conservation is plausible
  but unmodeled; other nematode lineages diverge (e.g. fem-3/tra-2 rapid
  coevolution, PMID:12477393), so no pan-nematode variant is asserted.
- No executable/Boolean model yet; the signed connections are suitable for
  `module-to-bnet` once the XX germline temporal switch is represented
  (a static Boolean model cannot capture sperm-then-oocyte ordering without
  a time/stage input).

### Related assessments (report only, not drafted)

- **DMRT family review**: mab-3/dmd-3/mab-23 in this module plus
  Drosophila dsx and vertebrate DMRT1 make a family review attractive, but
  no DMRT family review or module exists in the repo yet, the relevant
  worm gene reviews (mab-3) are still being drafted, and a defensible
  family review needs PANTHER family grounding checked against
  `interpro/panther/panther.obo` rather than asserted from memory. Defer
  until mab-3 review lands.
- **Hedgehog/Wnt module updates**: both modules are already extensive
  DRAFTs (hedgehog 1908 lines, wnt 828 lines) with variant axes; the
  hedgehog module already notes nematode divergence (PMID:16204193: no
  recognizable Hh/Smo in C. elegans). TRA-1 is a GLI-family protein, so a
  cross-reference from this module to hedgehog_signaling's Ci/GLI
  repressor-processing step is the only obvious link, and it is an analogy
  (FEM-CUL-2 degradation vs PKA/CK1/GSK3-Slimb processing), not shared
  wiring. No update drafted.

## 2026-12-31 update: TRA-3 modeled

TRA-3 is no longer a modulator note only. Following the tra-3 gene review
(PR #11309), it is modeled as an optional part (order 3, `tra3_modulator`)
with a POSITIVELY_REGULATES connection to `tra2_receptor`: the format supports
modulators cleanly via `optional: true` on a part (precedent:
`wnt_signaling` regulatory interface), and TRA-3 is dispensable in XO males,
so optional is the honest strength. Function GO:0004198 matches the tra-3
review core. Quotes are from the abstract of PMID:10783162, which is already
on main, so no publication file is added to this PR; the full-text upgrade of
that file rides on PR #11309 and is not duplicated here. Endogenous TRA-2A
cleavage in the worm remains genetically inferred, not directly detected,
and the part description states this.

## 2026-12-31 completeness audit: upstream switch modeled

Chris: modules should include all relevant genes, not just reviewed ones.
Audit of the upstream boundary found xol-1 and sdc-1/2/3 central to sex
determination (they directly repress her-1 in XX animals) and previously
excluded as "inputs". All four were absent on main and in open PRs, so they
were curated in full for this PR (xol-1, sdc-1, sdc-2, sdc-3 reviews ride
here) and modeled as parts 1-2: XOL-1 switch with FOX-1 input annoton
(fox-1 review already on main), then the SDC complex with one annoton per
sdc gene. Existing parts renumbered 3-8.

Boundary decisions:
- **Dosage compensation complex proper excluded** (dpy-27/26/28, dpy-21,
  dpy-30, mix-1, capg-1): chromosome-wide X repression machinery, not sex-fate
  specification; rare dpy XX escapers develop as hermaphrodites
  (PMID:11937488). The sdc genes are in for her-1 repression, with their
  dosage-compensation role stated on their annotons.
- **Other X-signal inputs named, not modeled**: sex-1 and ceh-39 (repress
  xol-1 transcription) and sea-1 (activates it) have no gene reviews yet;
  fox-1 is modeled because its review is on main. Curating sex-1/ceh-39/
  sea-1 is the remaining upstream gap.
- XOL-1 annoton asserts no molecular function: GHMP fold, does not bind
  ATP (PMID:12672694), mechanism unknown (knowledge gap in its review).
- mab-23 and other dimorphic DMRTs are in the companion DMRT module
  (PR #8473), cross-referenced in notes.

## 2026-12-31 boundary re-audit (second pass)

Verified annotons present for fem-1, fem-2, fem-3, cul-2 (FEM complex active
units), tra-1, her-1, tra-2, tra-3 (optional modulator), fog-1 and fog-3, plus
fox-1/xol-1/sdc-1/sdc-2/sdc-3 upstream and mab-3/dmd-3/ceh-30/egl-1 outputs:
23 annotons in 8 parts. Boundary completed: dpy-30 added to the excluded DCC
list (regulatory subcomplex with sdc-1/2/3 and dpy-21, but no her-1 role), and
the germline sperm/oocyte-switch modulators gld-1, mog-1..mog-6 and
fbf-1/fbf-2 named as unmodeled (they tune tra-2/fem-3 translation in the germ
line; no reviews yet), alongside the already-named sex-1/ceh-39/sea-1 X-signal
inputs. No new curation: the remaining unmodeled genes are inputs/modulators,
not cascade steps.

## 2026-12-31 sea-2 completion (last cloned signal element)

sea-2, previously named-but-not-modeled pending a gene review, is now curated
(17 GOA rows: 12 ACCEPT, 1 KEEP_AS_NON_CORE, 2 TOO_GENERAL, 1
MARK_AS_OVER_ANNOTATED, 1 REMOVE, plus 2 NEW) and modeled as the SEA-2
annoton in part 1, bringing the module to 27 annotons (including active units
and the two variant-state annotons) in 8 parts. Every cloned X:A signal
element is now modeled; the remaining boundary inputs are sea-3 (genetically
defined, not molecularly cloned) and sex-2 (partially characterized).
SEA-2 is an autosomal signal element activator of xol-1, cumulative with
SEA-1 and opposite in sign to SEX-1/CEH-39/FOX-1 (PMID:23666922). Its annoton
asserts transcription coactivator activity (GO:0003713), not DNA-binding
activator activity: SEA-2 associates with xol-1 in vivo but purified SEA-2
failed xol-1 EMSA. GO:0042464 is not asserted on the annoton
(MARK_AS_OVER_ANNOTATED in the review, on sign, as for SEA-1/XOL-1); the
Mediator complex IBA was removed as a MED15 paralog over-transfer (worm
MED15 is MDT-15). SEA-2's second core function, RNA-binding repression of
lin-28 in heterochronic timing and lifespan (PMID:21471153), is outside this
module's boundary.
