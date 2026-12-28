---
title: "Ligands in signaling pathways"
maturity: IN_PROGRESS
tags: [PIPELINE]
species: [human, DANRE, DROME, SCHPO]
genes:
  - NTN1
  - NTN3
  - DCC
  - VEGFA
  - KITLG
  - kitlga
  - EFNB1
  - MIF
  - IL34
  - IL21
  - IL22
  - FASLG
  - CXCL8
  - C5
  - C3
  - TSHB
  - CGA
  - GRP
  - NMB
  - COL1A1
  - DDR1
  - Ddr
  - NT1
  - spz5
  - Toll-6
  - kek6
  - EDN1
  - EDN3
  - GAL
  - GALP
  - PENK
  - PDYN
  - EDN2
  - PNOC
  - CCL19
  - APOA1
  - CCL21
  - CCR7
  - DLL4
  - FLT1
  - JAG1
  - COL1A2
  - COL2A1
  - COL3A1
  - PGF
  - VEGFB
  - VEGFC
  - VEGFD
  - POMC
  - COL4A1
  - COL10A1
  - FGF1
  - FGF2
  - FGF3
  - FGF7
  - FGF8
  - FGF9
  - FGF10
  - FGF19
  - FGF21
  - FGF23
  - EGF
  - EREG
  - PDGFA
  - PDGFB
  - TGFB1
  - TGFA
  - AREG
  - BTC
  - HBEGF
  - EPGN
  - PDGFC
  - PDGFD
  - TGFB2
  - TGFB3
  - BMP2
  - BMP7
  - MSTN
  - GDF11
  - GDF15
  - INHBB
  - NODAL
  - NRG4
  - BMP3
  - BMP5
  - GDF1
  - GDF5
  - GDF6
  - GDF9
  - BMP15
  - GDF10
manifest:
  artifacts:
    - href: https://claude.ai/artifact/J3MezLgjhawKdowHbNDKRJ
      title: Ligand gap check
      description: AI generated
index_group: CROSS_CUTTING
---

# Ligands in signaling pathways

**Status: incomplete, handed off mid-way.** See [Handoff](#handoff) for what is done, what is
next, and how to rerun everything.

**Bottom line:** GO treats a protein ligand as part of the signaling pathway it starts, and
human and fly curators annotate it that way. That gives a simple completeness test: every
receptor-initiated pathway an organism annotates should contain at least one gene with
receptor ligand activity. Run on ten GO Consortium GAFs, the test fails for a third or more
of the pathway terms in every organism. Most failures have no protein ligand to find (small
molecules, light, microbial products, antigens). The rest are real gaps: ligands missing from
their pathway, ligands placed only on a neighbouring term, and ligands that carry a
receptor-specific binding term (such as "Roundabout binding") instead of a ligand-activity term.

Knowing that *some* ligand is missing needs only GOA. Knowing *which* ligand is missing is
curated knowledge, and the curated module is the place to keep it with its evidence. We
therefore started curating pan-species signaling modules whose first step is the ligand, so
that generic pathway hole-filling can report the gaps. Three new two-step modules are done
(netrin, Slit-Robo, and MIF-CD74/CD44) and two existing modules with open ligand gaps were upgraded
to family-level ligand steps (Kit signaling and Ephrin-Eph signaling).

## 1. Are ligands part of the pathway in GO?

Yes, in standard annotation and in the ontology.

- **Annotations.** A hand-picked sample of textbook ligands was checked against QuickGO
  ([results/ligand_survey.json](LIGANDS_IN_SIGNALING/results/ligand_survey.json),
  [script](LIGANDS_IN_SIGNALING/scripts/survey/ligand_pathway_survey.py)). 23 of 24 human
  ligands (plus 4 of 5 receptor comparators) and all 14 fly ligands are annotated `involved_in`
  the pathway they activate, mostly
  with experimental evidence (FlyBase almost entirely so). Human KITLG is the exception: it has
  no Kit signaling pathway annotation. Receptors are annotated the same way, except the
  inhibitory receptors PTCH1 and ptc, which carry only regulation terms.
- **Fission yeast is different.** PomBase annotates the pheromones map2 and mfm1-3, the
  receptors mam2 and map3, and the G-alpha gpa1 alike to *positive regulation of pheromone
  response MAPK cascade*; only the kinases are `involved_in` the cascade. The old pathway term
  (pheromone-dependent signal transduction involved in conjugation with cellular fusion) is
  obsolete. We want one convention across GO, so this is a convention to raise, not to model
  around.
- **Ontology.** *Receptor ligand activity* (GO:0048018) is `part_of` *signal transduction*
  (GO:0007165), whose definition says it "begins with reception of a signal (e.g. a ligand
  binding to a receptor…)". The GO-CAM signaling receptor guideline (reviewed 2023-07-20) says
  a ligand "'enables' receptor ligand activity (GO:0048018) or a child" and is "'part of' the
  process in which the ligand participates".
- **The "cellular response to X" question is open.** Since 2014 pathway terms are `part_of`
  the matching *cellular response to X stimulus* term, so a ligand in the pathway is, by
  inference, in the response. Whether ligands should carry the response term is unresolved in
  [go-ontology#15477](https://github.com/geneontology/go-ontology/issues/15477) (2018); R.
  Lovering and P. Gaudet said there that the ligand belongs in the pathway. The link is applied
  unevenly: for example *vascular endothelial growth factor signaling pathway* is part of the
  VEGF response, but *vascular endothelial growth factor receptor signaling pathway* is not.
  Earlier history: [#5890](https://github.com/geneontology/go-ontology/issues/5890) (2009),
  [#10067](https://github.com/geneontology/go-ontology/issues/10067) (2012, is_a), then a
  2014-12-20 move to part_of.

## 2. Ligand activity versus receptor binding terms

A background research pass (go-ontology issues, GO docs, QuickGO term history) found that
annotating ligands only with "X receptor binding" terms is history, not policy:

- GO's written guidance is to annotate a ligand to *receptor ligand activity* or a child. No
  guideline gives the receptor-specific binding terms a role for ligands.
- In January 2026
  ([go-ontology#31015](https://github.com/geneontology/go-ontology/issues/31015), PR #31370)
  *receptor ligand activity* changed from "a kind of *signaling receptor binding*" to "has
  *signaling receptor binding* as a part", so that ligand activity is "classed as an activity
  rather than binding only" (V. Wood). Since then a ligand annotated only to, say, *Roundabout
  binding* no longer counts as a ligand. That is why these gaps are now visible.
- The receptor-specific terms (*Notch binding*, *frizzled binding*, *patched binding* date from
  2001) are old and not scheduled for replacement; a 2022 request for a ligand-binding branch
  ([#23891](https://github.com/geneontology/go-ontology/issues/23891)) was closed as not planned.
- They are noisy: *netrin receptor binding* is annotated only to receptor-side proteins (DSCAM,
  tubulins) and to no netrin; *Notch binding* sits on ADAM17, DTX1 and numb; *patched binding*
  on SMO.
- The comment on *signaling receptor binding* (GO:0005102) still points to "receptor agonist
  activity", a name retired in 2017. No open issue covers this.
- Hedgehog is an awkward case: Hh binding inhibits Patched, while *receptor ligand activity* is
  now classed as an activator. [#14275](https://github.com/geneontology/go-ontology/issues/14275)
  (open since 2017, agonist vs antagonist ligand terms) is the natural place to raise it.
  **Undecided; parked.**

**Decisions taken (C. Mungall, this session):**

1. A module's ligand step uses *receptor ligand activity* or a fitting child (for example
   *chemorepellent activity*), not the receptor-specific binding term.
2. Keep the PANTHER family and PAINT ancestral node on the ligand step with the correct term,
   and record in the family review that the PAINT node's binding term should be the
   ligand-activity term.
3. Modules are pan-species; species proteins are representative examples only.
4. Receptor-specific binding terms in gene reviews should generally be MODIFY. The replacement
   depends on the protein: ligands go to receptor ligand activity or a child; non-ligands that
   bind a receptor need their real activity (adaptor, enzyme, and so on). Adaptor terms that GO
   places under signaling receptor binding (such as *transmembrane receptor protein tyrosine
   kinase adaptor activity*) are already activities and are excluded.

**Proposed carve-out, pending curator sign-off:** a ligand's binding row whose partner is a
non-signaling co-receptor (first case: TGFB1 binding betaglycan, GO:0034714, #8097) is kept
as a non-core binding term rather than modified, because the ligand does not change that
partner's activity. This keys on the partner, not on the annotated protein, so it is a new
axis beside decision 4 rather than part of it. Details in next step 9.

Batches 9 and 10 (#9503, #9531) applied the carve-out across the TGF-beta superfamily and
sharpened it to **two prongs**: a partner is a carve-out co-receptor only if (i) it has no
signaling kinase domain of its own *and* (ii) it does not define a named GO signaling pathway
with the ligand. The co-receptors kept non-core on this basis are betaglycan/TGFBR3 and the RGM
family (hemojuvelin/HJV, RGMA, DRAGON/RGMB; co-receptor binding GO:0039706). Endoglin/ENG was
identified as a further candidate partner, but its only rows on these ligands (BMP7, TGFB3) are
bare GO:0005515 protein binding, removed under the protein-binding policy, so it is not kept
non-core; it is flagged for the carve-out should that ever extend to bare GO:0005515 rows.
The second prong is what excludes GDF15-GFRAL: GFRAL lacks a kinase domain but GO names
GO:0160144 (GDF15-GFRAL signaling) for the pair, so GDF15's GFRAL-binding rows are MODIFY to
receptor ligand activity, not kept. The carve-out stays a proposal for curator sign-off; the
BMP2 and BMP7 reviews carry one intentional action-consistency warning each on GO:0070700,
where the betaglycan row is non-core while the signaling-receptor rows are MODIFY.

## 3. The ligand gap check

**Rule.** For each organism, every pathway term P under *cell surface receptor signaling
pathway* (GO:0007166) or *G protein-coupled receptor signaling pathway* (GO:0007186) that the
organism's GAF uses directly must contain a gene that is `involved_in` P (or a subterm) and
`enables` *receptor ligand activity* (or a subterm). GPCR pathways are added separately because
they are not under cell surface receptor signaling. The check uses only GOA and the ontology:
no modules, no hand-picked lists.

Full output: [results/RESULTS.md](LIGANDS_IN_SIGNALING/results/RESULTS.md) (generated). Summary
for the GAFs dated 2026-05-21 and GO release 2026-07-26:

| Organism | Pathway terms used | No ligand gene |
|---|---|---|
| human | 237 | 78 |
| mouse | 234 | 86 |
| rat | 231 | 79 |
| zebrafish | 145 | 91 |
| fly | 74 | 39 |
| worm | 62 | 46 |
| budding yeast | 6 | 6 |
| fission yeast | 4 | 4 |
| Arabidopsis | 11 | 10 |
| Dictyostelium | 16 | 7 |

**Triage.** [scripts/triage.py](LIGANDS_IN_SIGNALING/scripts/triage.py) sorts each failure.
Where a term passes in another species of the same lineage (the four vertebrates form one
lineage; every other organism is its own), that species' ligands are looked up by gene symbol in
the failing species. Where no species passes, an expected-ligand list is used.
Both curated inputs are explicit files, so the prior knowledge is visible and reviewable:

- [curated/term_labels.yaml](LIGANDS_IN_SIGNALING/curated/term_labels.yaml): terms with no host
  protein ligand (X: small molecule, light, microbial; Y: antigen, contact, ligand-independent).
- [curated/expected_ligands.yaml](LIGANDS_IN_SIGNALING/curated/expected_ligands.yaml): expected
  ligands per term. Each entry is a candidate ligand step for a module.
- [curated/organism_flags.yaml](LIGANDS_IN_SIGNALING/curated/organism_flags.yaml): suspect
  over-annotations (O) and misapplied or generic terms (G).

| Category | human | mouse | rat | zebrafish | fly | worm | budding yeast | fission yeast | Arabidopsis | Dictyostelium |
|---|---|---|---|---|---|---|---|---|---|---|
| A: ligand counterpart not on the pathway | 11 | 9 | 12 | 27 | 5 | 5 | 1 | 1 | 1 | 0 |
| B: ligand only on a related pathway term | 8 | 9 | 9 | 7 | 1 | 3 | 0 | 0 | 0 | 0 |
| C: ligand on the pathway but no ligand-activity MF | 4 | 4 | 4 | 8 | 2 | 3 | 0 | 0 | 0 | 0 |
| X/Y: no host protein ligand expected | 48 | 52 | 46 | 41 | 22 | 21 | 2 | 2 | 4 | 3 |
| O: suspect over-annotation | 0 | 1 | 1 | 0 | 6 | 5 | 1 | 0 | 3 | 3 |
| Other (N, U, G) | 7 | 11 | 7 | 8 | 3 | 9 | 2 | 1 | 2 | 1 |

Examples (human unless noted). A: KITLG, IL21, IL22, CXCL8, C5, MIF, FASLG and the netrins are
not on their pathways. B: VEGFA/VEGFB/PGF are on VEGF receptor signaling but not the VEGFR-1
subterm; the FGFs are on FGF receptor signaling but not its "involved in X" subterms; fly spz5
and NT1 are only on Toll signaling, not neurotrophin signaling. C: IL34 and the collagens are in
their pathways without a ligand MF; fly Ephrin and sli likewise. O (fly; from background
knowledge, not checked): NGF, neurotrophin TRK, G-CSF, adiponectin, TLR4 and LPS-mediated
signaling terms in a genome without those ligands or receptors.

Beyond the vertebrates and fly (counts from the table above):

- **Yeasts.** Both place their pheromones outside any pathway term (A on GPCR signaling): budding
  yeast MFA1, MFA2, MF(ALPHA)1 and MF(ALPHA)2, and fission yeast map2 and mfm1-3, all with
  mating pheromone activity, are `involved_in` only generic signal transduction, while the
  receptors are in the GPCR pathway. The adenylate cyclase GPCR terms are glucose sensing (X),
  except budding yeast's adenylate cyclase-inhibiting term, which holds only the Ras GAPs IRA1
  and IRA2 (G).
- **Worm.** Netrin (unc-6), the ephrins and the DSL Notch ligands (lag-2, dsl-1) are in their
  pathways without a ligand MF (C); the Wnts sit on Wnt signaling, not the non-canonical or
  spindle-positioning subterms (B). Smoothened, NGF, adiponectin, TLR4 and LPS terms name
  pathways worms lack (O).
- **Arabidopsis.** The receptor serine/threonine kinase term holds receptor-like kinases (BRL2,
  FLS2, SERK1) but none of TAIR's peptide ligands (PSK, CLE, CEP, GLV/RGF, RALF, EPFL), which
  are `involved_in` only generic signal transduction or downstream processes (A). Three GPCR
  terms rest on heterotrimeric G-protein genes, and a canonical plant GPCR is contested (O). Two
  terms are G: the phospholipase C GPCR term holds only the diacylglycerol kinases DGK1-7, by IEA
  alone, which points at an annotation rule rather than a curator; and the innate immune
  activating term mixes the chitin receptors CERK1 and LYK3 with the intracellular NLRs RPS2 and
  RPS5.
- **Dictyostelium.** Its GPCR pathways pass, but falsely: the cAMP receptor carA-1 carries
  *pathogen-derived receptor ligand activity*, so the receptor itself counts as the ligand.
- **A suspect human pass.** Human *G protein-coupled acetylcholine receptor signaling pathway*
  passes only on AGRN; agrin signals through MuSK, not a muscarinic receptor. The term is now
  labelled X, so the mouse, rat and zebrafish failures no longer borrow agrin as a donor.

Before the triage was automated, 28 human and fly failures were sorted by hand into A, B or C.
The automatic lookup agrees on 21. The differences: three FGF "involved in X" subterms have no
donor (U); the FGF receptor apoptotic signaling term comes out C because FGFR3 itself carries a
ligand-activity MF in another species; and three fly cases that are really B (egr, Ilps,
spz5/NT1 sit on a sibling pathway) come out A because the sibling shares only generic ancestors.
(X, Y, O and G agree by construction, since the hand labels are the curated inputs.)

**Reverse check.** Ligand-activity genes in no signaling pathway: 22 of 571 in human (mostly
chemokines such as CCL17, CCL27, CCL28, CXCL2, CXCL3, CXCL16, PPBP, PF4V1, and beta-defensins;
ALKBH1 and DPP4 look like MF over-annotation), 1 in fly (orion), none in either yeast (only
because an automatic MF-to-process inference puts the pheromones in generic signal transduction).
In budding yeast the receptors STE2/STE3 are in the pheromone pathway but the pheromones are not.
Arabidopsis has 22 of 95 (mostly CEP and GLV peptides), worm 2 of 61, Dictyostelium 1 of 6.

**Relaxing the rule does not work.** Counting genes with a *signaling receptor binding* MF plus
an extracellular CC annotation as ligands makes 31 more human terms and 3 more fly terms pass,
almost all falsely: G-protein alphas, LYN and IRAK4 qualify through exosome or extracellular
annotations, and netrin signaling "passes" on DSCAM and tubulin. Only IL34 (human) and sli
(fly) are real. The ligand step has to come from curated modules.

Caveats: symbol matching stands in for orthology, so a ligand named differently in another
species is missed (mouse Fasl, Kitl and Hc for human FASLG, KITLG and C5 make mouse Fas, Kit
and C5a signaling N rather than A); every ligand gene of a passing species is offered as a
donor, except Complex Portal entries, which can never match a gene symbol; fly, worm, the yeasts, Arabidopsis and Dictyostelium have no same-lineage
donor (each is its own lineage), so their lookups rest on curated/expected_ligands.yaml and
unlisted terms fall into U; gene counts are of GAF object ids, so a gene listed under two ids
(CERK1 in Arabidopsis, carA-1 in Dictyostelium) counts twice;
go-basic omits MF-to-BP part_of links, which is harmless here because only BP annotations
place genes in pathways.

## 4. Curated modules

All eighteen modules have family-grounded pan-species ligand steps and pass the schema and module
validators.

- **[Netrin signaling](../modules/netrin_signaling.yaml)** (*netrin-activated signaling
  pathway*). Ligand: netrin family (PANTHER netrin/laminin family `PTHR10574`, restricted to
  canonical secreted netrins under PAINT node PTN008501429 and excluding netrin-G1/G2,
  netrin-4, and netrin-5), *receptor ligand activity* (netrins both attract and repel, so neither
  child fits). Receptor: attraction through the DCC family (no PANTHER id; DCC and Frazzled sit
  in different subfamilies of a broad family) or repulsion through the UNC5 family. GOA gaps
  recorded in the notes: no netrin and not DCC is on the netrin pathway in human; fly NetA/NetB
  are only on axon guidance terms and have no MF.
- **[Slit-Robo signaling](../modules/slit_robo_signaling.yaml)** (*Roundabout signaling
  pathway*). Ligand: Slit subfamilies of PTHR45836, *chemorepellent activity*, with PAINT node
  PTN002911633 kept. The module validator warns that this node's IBD rows are *heparin binding*
  and *Roundabout binding* (`GO:0048495`) only, so the node cannot be the evidence for the step's
  *chemorepellent activity*, location or process terms; the mismatch is intentional (Decision 2)
  and documented in the PTHR45836 family review. Receptor: Robo receptors (no PANTHER id; they span three
  families). GOA gaps in the notes: human SLIT1 and ROBO2, fly robo2 and robo3 are not on the
  pathway.
- **[Kit signaling](../modules/kit_signaling.yaml)** (*Kit signaling pathway*, `GO:0038109`).
  Upgraded the ligand step (`kitlg_scf_ligand`) from a single-gene `GENE_PRODUCT` selector to `FAMILY`
  (`PANTHER:PTHR11574` `KIT LIGAND`, PAINT node `PTN002611905`, *cytokine activity*
  `GO:0005125`) with representative members in human (`KITLG`) and zebrafish (`kitlga`; the
  `PTHR11574` family review also covers mouse `Kitlg` and zebrafish `kitlgb`). GOA gaps resolved
  in gene reviews: human `KITLG` and zebrafish `kitlga` lacked `GO:0038109` *Kit signaling
  pathway* (added as `NEW` in both reviews).
- **[Ephrin-Eph signaling](../modules/ephrin_receptor_signaling.yaml)** (*ephrin receptor
  signaling pathway*, `GO:0048013`). Upgraded the ligand step (now `ephrin_ligand_family`, formerly
  the EFNB2-specific `efnb2_efnb2_ligand`) from a single-gene `GENE_PRODUCT` selector using *ephrin
  receptor binding* (`GO:0046875`) to `FAMILY`
  (`PANTHER:PTHR11304` `EPHRIN`, PAINT node `PTN000885159`, *receptor ligand activity*
  `GO:0048018`) with representative members on the module step for human (`EFNB2`, `EFNB1`) and
  zebrafish (`efnb2a`), while the `PTHR11304` family review spans GPI-anchored ephrin-A
  (`EFNA1`–`EFNA5`), transmembrane ephrin-B (`EFNB1`–`EFNB3`), *C. elegans* (`efn-4`), and
  *Drosophila* (`Ephrin`). `PTN000885159` is kept on the ligand step although its IBD MF is
  `GO:0046875` rather than `GO:0048018` (Decision 2); the mismatch is documented in
  `interpro/panther/PTHR11304/PTHR11304-review.yaml`. The module validator does not flag it. Ephrin
  reverse signaling (into the ephrin-expressing cell) is outside the module boundary.
- **[MIF-CD74/CD44 signaling](../modules/mif_signaling.yaml)** (*macrophage migration inhibitory
  factor signaling pathway*, `GO:0035691`). Two-step module scoped to Euteleostomi, the clade where
  both receptor subunits exist (the CD74 and CD44 PAINT nodes `PTN002679661` and `PTN002566805` are
  both placed there); the MIF ligand family is older (Bilateria node `PTN000237513`, Eukaryota root
  `PTN000237510`). Ligand: MIF / D-dopachrome tautomerase family (`PANTHER:PTHR11954`), *cytokine
  activity* (`GO:0005125`, a child of *receptor ligand activity* `GO:0048018`). Receptor: the
  *macrophage migration inhibitory factor receptor complex* (`GO:0035692`), *cytokine receptor
  activity* (`GO:0004896`), with CD74 (`PANTHER:PTHR14093:SF17`) as the MIF-binding unit
  (*macrophage migration inhibitory factor binding*, `GO:0035718`) and CD44
  (`PANTHER:PTHR10225:SF6`) as the signaling unit; CD74 alone binds MIF but cannot signal. GOA gap resolved in the new human `MIF` gene
  review: in GOA only the receptor `CD74` carried `GO:0035691`, while human `MIF` carried
  `GO:0005125` *cytokine activity* and the parent term `GO:0007166` *cell surface receptor
  signaling pathway* (`IDA`, `PMID:12782713`), which is refined via `MODIFY` to `GO:0035691`
  *macrophage migration inhibitory factor signaling pathway*.
- **[IL-34-CSF1R signaling](../modules/il34_signaling.yaml)** (*interleukin-34-mediated signaling
  pathway*, `GO:0061514`). Two-step pan-species module (IL-34 ligand step, CSF1R receptor step).
  *Macrophage colony-stimulating factor signaling pathway* (`GO:0038145`) is not a module concept,
  because it is defined by CSF1 binding; downstream CSF1R effectors (GRB2, PI3K, PLCG2, MAPK,
  STAT3) are left for a future CSF1R module. Ligand: IL-34 family (`PANTHER:PTHR28606`, PAINT
  node `PTN002823014`), *cytokine activity* (`GO:0005125`). Receptor: CSF1R subfamily
  (`PANTHER:PTHR24416:SF47`, PAINT nodes `PTN001230349` and `PTN002814394`), *macrophage
  colony-stimulating factor receptor activity* (`GO:0005011`). GOA Category C gap resolved in the
  new human `IL34` gene review: in GOA `IL34` was annotated to `GO:0038145` (`NAS`, modified to
  `GO:0061514`) and `GO:0061514` (`IDA`), while its only MF terms were `GO:0005157` (*macrophage
  colony-stimulating factor receptor binding*, `IBA`/`IDA`/`IEA`) and `GO:0005515` (*protein
  binding*, `IPI`); `GO:0005157` is modified to `GO:0005125` (*cytokine activity*) per Decision 2.
- **[IL-21 signaling](../modules/il21_signaling.yaml)** (*interleukin-21-mediated signaling
  pathway*, `GO:0038114`). Three-step pan-species module. Ligand: IL-21 subfamily
  (`PANTHER:PTHR14356:SF2`, within `PANTHER:PTHR14356` `INTERLEUKIN-15-RELATED`, PAINT nodes
  `PTN002682898` and `PTN007637558`, which attest only biological-process terms, so they do not
  ground the step's MF or location; `PTN002682898` has no taxon in `PTHR14356-paint.tsv`),
  *cytokine activity* (`GO:0005125`). Receptor: IL21R subfamily (`PANTHER:PTHR23037:SF7`, PAINT
  node `PTN000547990`), *interleukin-21 receptor activity* (`GO:0001532`), paired with the common
  gamma chain (`IL2RG`, `PANTHER:PTHR23037:SF47`, PAINT nodes `PTN002745476` and `PTN008588077`),
  *cytokine receptor activity* (`GO:0004896`). GOA Category A gap resolved in the human `IL21`
  gene review: `IL21` lacked `GO:0038114` and carried `GO:0007165` (*signal transduction*, `NAS`,
  refined via `MODIFY` to `GO:0038114`) alongside `GO:0007259` (*cell surface receptor signaling
  pathway via JAK-STAT*, `NAS`, `ACCEPT`), and its receptor-binding annotations (`GO:0005126`,
  `GO:0005134`) are modified to `GO:0005125` (*cytokine activity*).
- **[IL-22 signaling](../modules/il22_signaling.yaml)** (*interleukin-22-mediated signaling
  pathway*, `GO:0140865`). Pan-species module. Ligand: IL-22 family (`PANTHER:PTHR48488`,
  PAINT node `PTN009232695`), *cytokine activity* (`GO:0005125`). Receptor: IL22RA1 subfamily
  (`PANTHER:PTHR20859:SF53`, PAINT node `PTN000466212`), *interleukin-22 receptor activity*
  (`GO:0042018`), paired with the shared `IL10RB` beta chain (`PANTHER:PTHR20859:SF50`), *cytokine
  receptor activity* (`GO:0004896`). The soluble decoy receptor `IL22RA2` (`PANTHER:PTHR20859:SF51`)
  is outside the module boundary and recorded in a boundary note, not as a part. GOA Category A
  gap resolved in the human `IL22` gene review: `IL22` lacked `GO:0140865` and carried only
  `GO:0007165` (*signal transduction*, `IEA`), refined via `MODIFY` to `GO:0140865` (with `NEW`
  `GO:0007259` *cell surface receptor signaling pathway via JAK-STAT* retained alongside it), and
  `GO:0045518` (*interleukin-22 receptor binding*, `NAS`) is modified to `GO:0005125` (*cytokine
  activity*).
- **[Death receptor / Fas signaling](../modules/death_receptor_apoptotic_signaling.yaml)** (*Fas
  signaling pathway*, `GO:0036337`, and *extrinsic apoptotic signaling pathway via death domain
  receptors*, `GO:0008625`). Converted the three remaining single-gene `GENE_PRODUCT` selectors to
  `FAMILY`, so every step is family-grounded. Ligand: Fas ligand subfamily (`PANTHER:PTHR11471:SF33`, within `PANTHER:PTHR11471`
  `TUMOR NECROSIS FACTOR FAMILY MEMBER`, PAINT node `PTN000895255`), *cytokine activity*
  (`GO:0005125`). Receptor: FAS (`PANTHER:PTHR46874:SF1`); DISC adaptor: FADD
  (`PANTHER:PTHR15077:SF10`); initiator protease: CASP8 (`PANTHER:PTHR10454`, PAINT node
  `PTN000047947`).
  GOA Category A gap resolved in the human `FASLG` gene review: `FASLG` carried `GO:0008625`
  (*extrinsic apoptotic signaling pathway via death domain receptors*) and `GO:0005125` (*cytokine
  activity*) but lacked `GO:0036337` (*Fas signaling pathway*), added as `NEW` (`PMID:7826947`).
- **[Chemokine / Interleukin-8 signaling](../modules/chemokine_signaling.yaml)**
  (*chemokine-mediated signaling pathway*, `GO:0070098`, and *interleukin-8-mediated signaling
  pathway*, `GO:0038112`). Converted the four remaining single-gene `GENE_PRODUCT` selectors to
  `FAMILY`, so every step is family-grounded. Ligand: Interleukin-8 subfamily (`PANTHER:PTHR12015:SF200`, within `PANTHER:PTHR12015`
  `SMALL INDUCIBLE CYTOKINE A`, PAINT node `PTN002564680`), *chemokine activity* (`GO:0008009`).
  Receptor: CXCR2 (`PANTHER:PTHR10489:SF689`, PAINT nodes `PTN001628461` and `PTN002573743`) and
  CCR5 (`PANTHER:PTHR10489:SF686`, PAINT node `PTN001628461`). In the new human `CXCL8` gene
  review, `CXCL8` already carries `GO:0038112` (*interleukin-8-mediated signaling pathway*, `IDA`,
  `PMID:8399143`) and `GO:0008009` (*chemokine activity*) in GOA, both of which are `ACCEPT`ed;
  broader or sibling signaling rows (`GO:0007165`, `GO:0007186`, `GO:0035556`, `GO:0019722`) are
  refined via `MODIFY` to `GO:0038112`, `GO:0005125` (*cytokine activity*) is modified to
  `GO:0008009` (*chemokine activity*), and `GO:0005153` (*interleukin-8 receptor binding*) is
  `ACCEPT`ed (with `GO:0045236` *CXCR chemokine receptor binding* modified to `GO:0005153`).
- **[Complement component C5a signaling](../modules/c5a_signaling.yaml)** (*complement component
  C5a signaling pathway*, `GO:0038178`). Three-step pan-species module. Ligand: Complement C5
  subfamily (`PANTHER:PTHR11412:SF83`, within `PANTHER:PTHR11412` `MACROGLOBULIN / COMPLEMENT`,
  PAINT node `PTN002605305`), *G protein-coupled receptor binding* (`GO:0001664`). Receptors: C5AR1
  (`PANTHER:PTHR24225:SF29`) and C5AR2 (`PANTHER:PTHR24225:SF1`), *complement receptor activity*
  (`GO:0004875`). GOA Category A gap resolved in the new human `C5` gene review: `C5` lacked
  `GO:0038178` in GOA (added via `NEW` with `PMID:36806352` and `MODIFY` on `GO:0007166`
  `PMID:10820279` and `GO:0007186` `PMID:8898085`), `GO:0001664` (*G protein-coupled receptor
  binding*) is `ACCEPT`ed as the core MF (with `GO:0005102` modified to `GO:0001664`), while the
  mis-curated `PINC` `TAS` `GO:0008009` (*chemokine activity*, `PMID:10820279`) and InterPro2GO
  `IEA` `GO:0004866` (*endopeptidase inhibitor activity*, also over-propagated at PAINT node
  `PTN000892454`) are removed (`REMOVE`, with `source_defects` on `GO:0008009`).
- **[Thyroid-stimulating hormone (TSH) signaling](../modules/tsh_signaling.yaml)** (*thyroid-stimulating
  hormone signaling pathway*, `GO:0038194`). Two-step pan-species module. Ligand: TSH
  heterodimer composed of TSHB (`PANTHER:PTHR11515:SF5`, within `PANTHER:PTHR11515` `GLYCOPROTEIN
  HORMONE BETA CHAIN`, PAINT node `PTN000162063`) and CGA (`PANTHER:PTHR11509:SF0`, within
  `PANTHER:PTHR11509` `GLYCOPROTEIN HORMONES ALPHA CHAIN`, PAINT node `PTN002608947`), *hormone
  activity* (`GO:0005179`) and *signaling receptor binding* (`GO:0005102`). Receptor: TSHR
  (`PANTHER:PTHR24372:SF0`), *thyroid-stimulating hormone receptor activity* (`GO:0004996`). GOA
  Category A gap resolved in the new human `TSHB` and `CGA` gene reviews (`NEW` `GO:0038194` on
  both subunits and `MODIFY` on `GO:0007186` → `GO:0038194` on `TSHB`).
- **[Bombesin receptor signaling](../modules/bombesin_receptor_signaling.yaml)** (*bombesin receptor
  signaling pathway*, `GO:0031989`). Two-step pan-species module. Ligands: GRP
  (`PANTHER:PTHR16866:SF2`) and NMB (`PANTHER:PTHR16866:SF3`, within `PANTHER:PTHR16866`
  `GASTRIN-RELEASING PEPTIDE`, PAINT node `PTN008565241`), *neuropeptide hormone activity*
  (`GO:0005184`; with receptor-specific binding terms *gastrin-releasing peptide receptor binding*
  `GO:0031709` and *neuromedin B receptor binding* `GO:0031710` under *bombesin receptor binding*
  `GO:0031705`). Receptors: GRPR (`PANTHER:PTHR45695:SF7`), NMBR (`PANTHER:PTHR45695:SF8`), and BRS3
  (`PANTHER:PTHR45695:SF6`), *bombesin receptor activity* (`GO:0004946`). GOA Category A gap
  resolved in the new human `GRP` and `NMB` gene reviews (`NEW` `GO:0031989` on both genes,
  retaining complementary `GO:0007218` *neuropeptide signaling pathway* as `ACCEPT`, plus `MODIFY` on
  `GO:0007165` → `GO:0031989` and `GO:0007218` on both genes, `MODIFY` on `GO:1900738` → `GO:0007200`
  on `GRP`, and `MODIFY` on `GO:0005179` → `GO:0005184` on `NMB`).
- **[Collagen-DDR signaling](../modules/collagen_ddr_signaling.yaml)** (*collagen-activated
  tyrosine kinase receptor signaling pathway*, `GO:0038063`). Scoped to Eumetazoa, the taxon of
  the receptor PAINT node. Ligand: a variant set by collagen class, each with *receptor ligand
  activity* (`GO:0048018`), since no child term fits a structural collagen acting as a ligand:
  fibrillar collagens I-III for both receptors and collagen IV for DDR1 (both in
  `PANTHER:PTHR24023` `COLLAGEN ALPHA`, restricted to these chains), collagen X for DDR2
  (`PANTHER:PTHR15427:SF48`). Drosophila Multiplexin, known only from a genetic interaction, is in
  the notes and the knowledge gap, not a ligand variant (the same bar that keeps Toll-2 out of
  the neurotrophin module). Receptor: DDR1 and DDR2
  (DDR subfamilies of `PANTHER:PTHR24416`, PAINT node `PTN002400507`), *protein tyrosine
  kinase collagen receptor activity* (`GO:0038062`). Fly Ddr is not a representative: its gene
  review finds dipteran Ddr is a predicted pseudokinase (lost catalytic lysine, catalytic-loop
  asparagine and DFG aspartate) with an unconserved collagen pocket, while Tribolium DDR and
  *C. elegans* ddr-2 keep all three kinase residues (the honeybee model keeps two; *C. elegans* ddr-1 one). Downstream effectors and the other collagen
  receptors (integrins, GP6, LAIR1, which belong to *collagen-activated signaling pathway*) are
  boundary notes. GOA gaps recorded in the notes: in human only COL4A2 and COL4A6 are on the
  pathway (IBA) and no collagen has a ligand-activity MF in GOA (resolved for human `COL1A1` in its
  updated gene review via `NEW` `IC` annotations and a second core function for `GO:0048018` and
  `GO:0038063` backed by `Reactome:R-HSA-2327738` and `Reactome:R-HSA-2465890`, alongside
  `interpro/panther/PTHR24023/PTHR24023-review.yaml`); in fly no collagen is on the pathway.
  No paper shows that fly collagen IV activates Ddr, which is recorded as a biology knowledge gap.
- **[Neurotrophin signaling through Toll-family receptors](../modules/neurotrophin_toll_signaling.yaml)**
  (*neurotrophin signaling pathway*, `GO:0038179`). Scoped to Drosophila melanogaster, because no
  cached paper tests the ligand-receptor pairing in other insects. Ligand: the neurotrophins DNT1
  (NT1) and DNT2 (spz5) (`PANTHER:PTHR23199` `NEUROTROPHIN 1-RELATED`, PAINT node `PTN002354018`),
  *growth factor activity* (`GO:0008083`, a child of receptor ligand activity). Receptor: Toll-6 and
  Toll-7, *neurotrophin receptor activity* (`GO:0005030`); no PANTHER id, as they sit in different
  families. Optional co-receptor: Kek-6 (`PANTHER:PTHR24366:SF87`, PAINT node `PTN008615184`).
  Adaptors (MyD88, Wek, Sarm) and JNK/NF-kB outputs are a boundary note, as is the immune
  Spaetzle-Toll-1 pathway (`dmel_toll_signaling`). GOA gap recorded in the notes: NT1 and spz5 are
  annotated only to *Toll signaling pathway*, not to the neurotrophin pathway. The notes also flag
  that Toll-6 inherits Roundabout binding and axon-guidance IBAs from the Slit PAINT nodes, the
  over-propagation the PTHR45836 family review already records for its Toll-6 subfamily.
- **[Endothelin receptor signaling](../modules/endothelin_receptor_signaling.yaml)** (*endothelin
  receptor signaling pathway*, `GO:0086100`, and *phospholipase C-activating endothelin receptor
  signaling pathway*, `GO:0160135`). Two-step pan-species module. Ligands: EDN1
  (`PANTHER:PTHR13874:SF10`), EDN2 (`PANTHER:PTHR13874:SF9`), and EDN3 (`PANTHER:PTHR13874:SF11`,
  within `PANTHER:PTHR13874` `ENDOTHELIN`, PAINT node `PTN000356323`), *hormone activity*
  (`GO:0005179`; `PTN000356323` also propagates *endothelin B receptor binding*, `GO:0031708`).
  Receptors: EDNRA (`PANTHER:PTHR46099:SF2`) and EDNRB (`PANTHER:PTHR46099:SF3`), *endothelin
  receptor activity* (`GO:0004962`). GOA Category B/A gaps resolved in the new human `EDN1` and
  `EDN3` gene reviews (`EDN1` accepts existing `GO:0086100`, `GO:0005179`, `GO:0031707`, and
  `GO:0031708`, adds `NEW` `IC` `GO:0160135`, modifies `GO:0007166`, `GO:0007186`, `GO:0007267`,
  `GO:0023019`, `GO:0035556`, and `GO:0160195` → `GO:0086100` and `GO:0160135`, and modifies
  `GO:0005102` and `GO:0048018` → `GO:0005179`, `GO:0031707`, and `GO:0031708`; `EDN3` adds `NEW`
  `IDA` `GO:0086100`, `GO:0160135`, `GO:0031707`, and `GO:0007204`, accepts existing `GO:0005179`
  and `GO:0031708`, modifies `GO:0007165`, `GO:0007166`, and `GO:0007267` → `GO:0086100` and
  `GO:0160135`, and modifies `GO:0005102` → `GO:0031708` and `GO:0031707`).
- **[Galanin-activated signaling](../modules/galanin_signaling.yaml)** (*galanin-activated
  signaling pathway*, `GO:0090663`). Two-step pan-species module. Ligands: GAL
  (`PANTHER:PTHR16839:SF1`, PAINT node `PTN008359337`) and GALP (`PANTHER:PTHR20950:SF1`, PAINT node
  `PTN001463568`), *neuropeptide hormone activity* (`GO:0005184`). Receptors: GALR1
  (`PANTHER:PTHR24230:SF31`), GALR2 (`PANTHER:PTHR24230:SF13`), and GALR3
  (`PANTHER:PTHR24230:SF17`), *galanin receptor activity* (`GO:0004966`). GOA Category A gap resolved in the new human `GAL` and `GALP` gene reviews (`GAL`
  adds `NEW` `IC` `GO:0090663`, retains `GO:0005184`, `GO:0007218` *neuropeptide signaling
  pathway*, and `GO:0031764`/`GO:0031765`/`GO:0031766` as `ACCEPT`, and modifies `GO:0007165` and
  `GO:0045944` → `GO:0090663`, `GO:0005179` → `GO:0005184`, and `GO:0004966` → `GO:0005184`,
  `GO:0031764`, and `GO:0031765`; `GALP` adds `NEW` `ISS` `GO:0090663` and `GO:0005184` from rat
  `Galp` `UniProtKB:Q9QXQ6`, modifies `GO:0007165` → `GO:0090663` and `GO:0005179` → `GO:0005184`,
  and retains `GO:0005576` as `ACCEPT`).
- **[Opioid receptor signaling](../modules/opioid_receptor_signaling.yaml)** (*G protein-coupled
  opioid receptor signaling pathway*, `GO:0038003`, and *adenylate cyclase-inhibiting opioid receptor
  signaling pathway*, `GO:0031635`). Two-step pan-species module. Ligands: PENK
  (`PANTHER:PTHR11438:SF3`), PDYN (`PANTHER:PTHR11438:SF4`), and PNOC (`PANTHER:PTHR11438:SF2`,
  within `PANTHER:PTHR11438` `PROENKEPHALIN`, PAINT node `PTN000153716`), *opioid peptide activity*
  (`GO:0001515`). Receptors: OPRM1 (`PANTHER:PTHR24229:SF7`), OPRD1 (`PANTHER:PTHR24229:SF2`),
  OPRK1 (`PANTHER:PTHR24229:SF1`), and OPRL1 (`PANTHER:PTHR24229:SF11`), *G protein-coupled opioid
  receptor activity* (`GO:0004985`). GOA Category B/A gaps resolved in the new human `PENK` and `PDYN`
  gene reviews (`PENK` accepts existing `GO:0038003`, `GO:0001515`, `GO:0005184`, `GO:0031628`, and
  `GO:0007218`, adds `NEW` `IC` `GO:0031635`, and modifies `GO:0007165` → `GO:0038003` and
  `GO:0031635` and `GO:0048018` → `GO:0001515` and `GO:0005184`; `PDYN` adds `NEW` `IDA`
  `GO:0038003` and `NEW` `IC` `GO:0031635` and accepts existing `GO:0001515`, `GO:0031628`, and
  `GO:0007218`).

## 5. Other curator work in this branch

- **NTN1 and NTN3 gene reviews:** core function and MODIFY replacements changed from *netrin
  receptor binding* to *receptor ligand activity*, and `NEW` annotations for *netrin-activated
  signaling pathway* (`GO:0038007`) added to both reviews and their `core_functions`. NTN1's
  four non-verbatim deep-research quotes (listed in `conf/local_quote_baseline.yaml`) replaced
  with row-specific verbatim publication quotes and their baseline entries removed. The repo-wide
  prune would also remove 233 now-passing entries for other genes; that was left out to keep this
  change focused.
- **KITLG, kitlga, EFNB1, and MIF gene reviews:** added `NEW` `GO:0038109` (*Kit signaling
  pathway*) to human `KITLG` and zebrafish `kitlga` (in `kitlga`, *cytokine activity* is carried
  by the `MODIFY` of `GO:0005173` *stem cell factor receptor binding*, not by a separate `NEW` row);
  updated `GO:0046875` (*ephrin receptor binding*) to `MODIFY` → `GO:0048018` (*receptor ligand
  activity*) on human `EFNB1`, with the five *protein binding* rows recording EFNB1–Eph receptor
  pairs also `MODIFY` → `GO:0048018`, the ERBB2 rows → `GO:0005102` (not a ligand interaction),
  the PICK1 row → `GO:0030165` *PDZ domain binding*, and the ANKRD46 two-hybrid row `REMOVE`; and
  created the full human `MIF` review (`genes/human/MIF/MIF-ai-review.yaml`) with `MODIFY` on
  `GO:0007166` (*cell surface receptor signaling pathway*) → `GO:0035691` (*macrophage migration
  inhibitory factor signaling pathway*) and `MODIFY` on `GO:0005126` (*cytokine receptor
  binding*) → `GO:0005125` (*cytokine activity*).
- **IL34, IL21, and IL22 gene reviews:** created the human `IL34` review
  (`genes/human/IL34/IL34-ai-review.yaml`), modifying `GO:0005157` (*macrophage colony-stimulating
  factor receptor binding*) to `GO:0005125` (*cytokine activity*) and `GO:0038145` (*macrophage
  colony-stimulating factor signaling pathway*) to `GO:0061514` (*interleukin-34-mediated signaling
  pathway*), and accepting `GO:0061514`; updated `genes/human/IL21/IL21-ai-review.yaml` to modify
  `GO:0007165` (*signal transduction*) to `GO:0038114` (*interleukin-21-mediated signaling
  pathway*), retain `GO:0007259` (*cell surface receptor signaling pathway via JAK-STAT*) as
  `ACCEPT`, and modify receptor-binding rows (`GO:0005126`, `GO:0005134`) to `GO:0005125`
  (*cytokine activity*); and updated `genes/human/IL22/IL22-ai-review.yaml` to modify `GO:0007165`
  (*signal transduction*) to `GO:0140865` (*interleukin-22-mediated signaling pathway*), retain
  `NEW` `GO:0007259` (*cell surface receptor signaling pathway via JAK-STAT*), and modify
  `GO:0045518` (*interleukin-22 receptor binding*) to `GO:0005125` (*cytokine activity*).
- **FASLG, CXCL8, and C5 gene reviews:** updated `genes/human/FASLG/FASLG-ai-review.yaml` to add
  `NEW` `GO:0036337` (*Fas signaling pathway*, `PMID:7826947`) alongside existing `GO:0008625`
  (*extrinsic apoptotic signaling pathway via death domain receptors*), `GO:0005125` (*cytokine
  activity*), and `GO:0005123` (*death receptor binding*); created the full human `CXCL8` review
  (`genes/human/CXCL8/CXCL8-ai-review.yaml`), accepting `GO:0038112` (*interleukin-8-mediated
  signaling pathway*, `IDA`, `PMID:8399143`), `GO:0008009` (*chemokine activity*), and `GO:0005153`
  (*interleukin-8 receptor binding*), modifying broader/sibling signaling terms (`GO:0007165`,
  `GO:0007186`, `GO:0035556`, `GO:0019722`) to `GO:0038112`, modifying `GO:0005125` (*cytokine
  activity*) to `GO:0008009`, modifying `GO:0045236` (*CXCR chemokine receptor binding*) to
  `GO:0005153`, and removing mis-keyed `GO:0016020` (*membrane*, `PMID:25411203`, with
  `source_defects`); and created the full human `C5` review (`genes/human/C5/C5-ai-review.yaml`),
  adding `NEW` `GO:0038178` (*complement component C5a signaling pathway*, `PMID:36806352`),
  modifying `GO:0007166` (`PMID:10820279`) and `GO:0007186` (`PMID:8898085`) to `GO:0038178`,
  accepting `GO:0001664` (*G protein-coupled receptor binding*) as core MF (and modifying
  `GO:0005102` to `GO:0001664`), and removing (`REMOVE`) both the mis-curated `PINC` `TAS`
  `GO:0008009` (*chemokine activity*, `PMID:10820279`, with `source_defects`) and the InterPro2GO
  `IEA` `GO:0004866` (*endopeptidase inhibitor activity*).
- **C3, TSHB, CGA, GRP, NMB, and COL1A1 gene reviews (Tranche 4B):** updated human `C3`
  (`genes/human/C3/C3-ai-review.yaml`) so that all four UniProt `IDA` `GO:0008009` (*chemokine
  activity*) rows (`PMID:342601` previously `REMOVE`, `PMID:37169960` and `PMID:37852260` previously
  `MODIFY`, and `PMID:5778786` previously `UNDECIDED`) are uniformly `REMOVE` with `source_defects`
  (`WRONG_TERM` with `REPOINT` to `GO:0048018` on `PMID:37169960`/`PMID:37852260` and `DELETE_ROW` on
  `PMID:342601`/`PMID:5778786`), matching `C5` and `PTHR11412-review.yaml`; created the full human
  `TSHB` (`genes/human/TSHB/TSHB-ai-review.yaml`) and `CGA` (`genes/human/CGA/CGA-ai-review.yaml`)
  reviews for `GO:0038194` (*thyroid-stimulating hormone signaling pathway*); created the full human
  `GRP` (`genes/human/GRP/GRP-ai-review.yaml`) and `NMB` (`genes/human/NMB/NMB-ai-review.yaml`)
  reviews for `GO:0031989` (*bombesin receptor signaling pathway*); and updated human `COL1A1`
  (`genes/human/COL1A1/COL1A1-ai-review.yaml`) to add `NEW` `IC` annotations and a second
  `core_functions` entry for `GO:0048018` (*receptor ligand activity*) and `GO:0038063`
  (*collagen-activated tyrosine kinase receptor signaling pathway*).
- **EDN1, EDN3, GAL, GALP, PENK, and PDYN gene reviews (Tranche 4C):** created the full human `EDN1`
  (`genes/human/EDN1/EDN1-ai-review.yaml`) and `EDN3` (`genes/human/EDN3/EDN3-ai-review.yaml`)
  reviews for `GO:0086100` (*endothelin receptor signaling pathway*) and `GO:0160135` (*phospholipase
  C-activating endothelin receptor signaling pathway*), accepting existing `GO:0086100` on `EDN1`,
  adding `NEW` `IC` `GO:0160135` on `EDN1` and `NEW` `IDA` `GO:0086100`, `GO:0160135`, `GO:0031707`,
  and `GO:0007204` on `EDN3`, and refining `GO:0007166`, `GO:0007186`, `GO:0007267`, `GO:0023019`,
  `GO:0035556`, and `GO:0160195` on `EDN1` and `GO:0007165`, `GO:0007166`, and `GO:0007267` on `EDN3`
  via `MODIFY` to `GO:0086100` and `GO:0160135`; created the full human `GAL`
  (`genes/human/GAL/GAL-ai-review.yaml`) and `GALP` (`genes/human/GALP/GALP-ai-review.yaml`) reviews
  for `GO:0090663` (*galanin-activated signaling pathway*, `NEW` `IC` on `GAL` and `NEW` `ISS` on
  `GALP`) and `GO:0005184` (*neuropeptide hormone activity*, `ACCEPT` on `GAL` and `NEW` `ISS` on
  `GALP`); and created the full human `PENK` (`genes/human/PENK/PENK-ai-review.yaml`) and `PDYN`
  (`genes/human/PDYN/PDYN-ai-review.yaml`) reviews for `GO:0038003` (*G protein-coupled opioid receptor
  signaling pathway*) and `GO:0031635` (*adenylate cyclase-inhibiting opioid receptor signaling
  pathway*), accepting existing `GO:0038003` on `PENK`, adding `NEW` `IC` `GO:0031635` on `PENK` and
  `NEW` `IDA` `GO:0038003` and `NEW` `IC` `GO:0031635` on `PDYN`, and modifying `GO:0007165` to
  `GO:0038003` and `GO:0031635` on `PENK`.
- **PANTHER family reviews** (`PTHR45836`, `PTHR11574`, `PTHR11304`, `PTHR11954`, `PTHR28606`,
  `PTHR14356`, `PTHR48488`, `PTHR11471`, `PTHR12015`, `PTHR11412`, `PTHR11515`, `PTHR11509`,
  `PTHR16866`, `PTHR24023`, `PTHR13874`, `PTHR16839`, `PTHR20950`, `PTHR11438`):
  - `interpro/panther/PTHR45836/PTHR45836-review.yaml`: the `PTN002911633` assessment notes that
    its IBD should use the ligand-activity term; a new `SUBFAMILY_ONLY` assessment of
    *chemorepellent activity* covers the four Slit subfamilies.
  - `interpro/panther/PTHR11574/PTHR11574-review.yaml`: `SOUND` node assessments for
    `PTN002611905` on its two IBD terms (`GO:0005886` *plasma membrane*, `GO:0008284` *positive
    regulation of cell population proliferation*) and `FAMILY_WIDE` term assessments for
    `GO:0005125` (*cytokine activity*), `GO:0038109` (*Kit signaling pathway*), `GO:0005173`,
    `GO:0005886` and `GO:0008284`; PAINT does not place `GO:0005125` or `GO:0038109` at the node.
  - `interpro/panther/PTHR11304/PTHR11304-review.yaml`: `SOUND` node assessments on
    `PTN000885159` (`GO:0046875` *ephrin receptor binding*, `GO:0048013` *ephrin receptor
    signaling pathway*, `GO:0005886` *plasma membrane*, `GO:0007411` *axon guidance*), noting
    in `assessment_reason` that PAINT should also assert `GO:0048018` (*receptor ligand
    activity*) at `PTN000885159`, together with `FAMILY_WIDE` term assessments for `GO:0048018`
    and `GO:0048013`.
  - `interpro/panther/PTHR11954/PTHR11954-review.yaml`: `SOUND` node assessments on
    `PTN000237510` (`GO:0005576` *extracellular region*, `GO:0050178` *phenylpyruvate
    tautomerase activity*) and `PTN000237513` (`GO:0005125` *cytokine activity*), noting in
    `assessment_reason` and the `FAMILY_WIDE` term assessment for `GO:0035691` (*macrophage
    migration inhibitory factor signaling pathway*) that PAINT should also place `GO:0035691` at
    `PTN000237513`.
  - `interpro/panther/PTHR28606/PTHR28606-review.yaml`: `SOUND` node assessments on
    `PTN002823014` (`GO:0005576` *extracellular region*, `GO:0005157` *macrophage
    colony-stimulating factor receptor binding*, `GO:0008284` *positive regulation of cell
    population proliferation*, `GO:0045651` *positive regulation of macrophage differentiation*,
    `GO:0045657` *positive regulation of monocyte differentiation*), noting in `assessment_reason`
    and the `FAMILY_WIDE` term assessments for `GO:0005125` (*cytokine activity*) and `GO:0061514`
    (*interleukin-34-mediated signaling pathway*) that PAINT should also place `GO:0005125` and
    `GO:0061514` at `PTN002823014`.
  - `interpro/panther/PTHR14356/PTHR14356-review.yaml`: `SOUND` node assessments on
    `PTN002682898`, the node whose seeds span both subfamilies (`GO:0001819` *positive regulation of cytokine production*, `GO:0050778`
    *positive regulation of immune response*), `PTN002682897` (including `GO:0005125` *cytokine
    activity* and `GO:0005576` *extracellular region*) and `PTN007637558` (`GO:0045954` *positive
    regulation of natural killer cell mediated cytotoxicity*), `FAMILY_WIDE` term assessment for
    `GO:0005125` (*cytokine activity*) across IL-21 (`PTHR14356:SF2`) and IL-15 (`PTHR14356:SF3`)
    subfamilies, and `SUBFAMILY_ONLY` term assessments for `GO:0038114` (*interleukin-21-mediated
    signaling pathway* on `PANTHER:PTHR14356:SF2`) and `GO:0035723` (*interleukin-15-mediated
    signaling pathway* on `PANTHER:PTHR14356:SF3`).
  - `interpro/panther/PTHR48488/PTHR48488-review.yaml`: `SOUND` node assessments on
    `PTN009232695` (`GO:0005125` *cytokine activity*, `GO:0005576` *extracellular region*) and
    `UNRESOLVED` on `GO:0050728` (*negative regulation of inflammatory response*), plus a
    `FAMILY_WIDE` term assessment recommending `GO:0140865` (*interleukin-22-mediated signaling
    pathway*) at `PTN009232695`.
  - `interpro/panther/PTHR11471/PTHR11471-review.yaml`: `SOUND` node assessments on
    `PTN000895255` (`GO:0005125` *cytokine activity*, `GO:0005576` *extracellular region*,
    `GO:0007166` *cell surface receptor signaling pathway*, `GO:0043123` *positive regulation of
    canonical NF-kappaB signal transduction*) and on `PTN001352146`, `PTN002607429`,
    `PTN002607446` and `PTN008518640`, `TOO_DEEP` on `PTN000895255` `GO:2001238` (*positive
    regulation of extrinsic apoptotic signaling pathway*), and `SUBFAMILY_ONLY` term assessments
    for `GO:0036337` (*Fas signaling pathway* on `PANTHER:PTHR11471:SF33`) and `GO:0008625`
    (*extrinsic apoptotic signaling pathway via death domain receptors* on `SF33`, `SF27`,
    `SF23`).
  - `interpro/panther/PTHR12015/PTHR12015-review.yaml`: `SOUND` node assessments on
    `PTN002564680` (ELR+ CXC chemokines including CXCL8), `PTN000245709` (CC/XC chemokines),
    `PTN000428508` (CXCL12), and `PTN008302571` (CXCL9/10/11), `NEEDS_PRUNING` on `PTN008532501`
    `GO:0048245` (*eosinophil chemotaxis* for `SF103` CCL4), `FAMILY_WIDE` term assessments for
    `GO:0008009` (*chemokine activity*) and `GO:0070098` (*chemokine-mediated signaling pathway*),
    and a `SUBFAMILY_ONLY` term assessment for `GO:0038112` (*interleukin-8-mediated signaling
    pathway* on `PANTHER:PTHR12015:SF200`).
  - `interpro/panther/PTHR11412/PTHR11412-review.yaml`: `TOO_DEEP` assessment on `PTN000892454`
    `GO:0004866` (*endopeptidase inhibitor activity*, over-propagated into complement C3/C4/C5),
    `WRONG_NODE` assessment on `PTN008967461` `GO:0008009` (*chemokine activity*, conflating
    anaphylatoxins C3a/C5a with chemokines), `SOUND` assessments on `PTN002605305` (C5) and
    `PTN002605320` (C3), and `SUBFAMILY_ONLY` term assessments for `GO:0038178` (*complement
    component C5a signaling pathway* on `PANTHER:PTHR11412:SF83`) and `GO:0004866` (*endopeptidase
    inhibitor activity* on `SF165`, `SF182`, `SF92`, `SF116`, `SF133`, `SF170`, `SF174`).
  - `interpro/panther/PTHR11515/PTHR11515-review.yaml` and
    `interpro/panther/PTHR11509/PTHR11509-review.yaml`: `SOUND` node assessments on `PTN000162063`
    (beta chains) and `PTN002608947` (alpha chain `CGA`), `SCOPE_MISMATCH` on `PTN002608947`
    `GO:0016914` (*follicle-stimulating hormone complex*), and `SUBFAMILY_ONLY` / `FAMILY_WIDE`
    term assessments scoping `GO:0038194` (*thyroid-stimulating hormone signaling pathway*) to
    `TSHB` (`PTHR11515:SF5`), `GPHB5` (`PTHR11515:SF14`), `CGA` (`PTHR11509:SF0`), and `GPHA2`
    (`PTHR11509:SF5`).
  - `interpro/panther/PTHR16866/PTHR16866-review.yaml`: `SOUND` node assessments on `PTN008565241`
    (`GO:0005576`, `GO:0005184` *neuropeptide hormone activity*, `GO:0007218` *neuropeptide
    signaling pathway*), `PTN002704034` (`NMB`), and `PTN002704045` (`GRP`), and a `SUBFAMILY_ONLY`
    term assessment scoping `GO:0031989` (*bombesin receptor signaling pathway*) to `GRP`
    (`PTHR16866:SF2`) and `NMB` (`PTHR16866:SF3`).
  - `interpro/panther/PTHR24023/PTHR24023-review.yaml`: `SOUND` node assessments on `PTN001166351`
    (`GO:0030020`), `PTN008390299` (`GO:0031012`), `PTN009074843` (`GO:0030199` on the major
    fibrillar collagen clade), `PTN000615596` (`COL4A2`), and `PTN000615545` (`COL4A6`), plus
    `SUBFAMILY_ONLY` term assessments for `GO:0048018` (*receptor ligand activity*) and
    `GO:0038063` (*collagen-activated tyrosine kinase receptor signaling pathway*) across `COL1A1`
    (`SF1082`), `COL1A2` (`SF568`), `COL2A1` (`SF58`), and `COL3A1` (`SF604`).
  - `interpro/panther/PTHR13874/PTHR13874-review.yaml`: `SOUND` node assessments on `PTN000356323`
    (`GO:0005576` *extracellular region*, `GO:0005179` *hormone activity*, `GO:0031708` *endothelin B
    receptor binding*, `GO:0003100` *regulation of systemic arterial blood pressure by endothelin*,
    `GO:0006874` *intracellular calcium ion homeostasis*, `GO:0014826` *vein smooth muscle
    contraction*, `GO:0045987` *positive regulation of smooth muscle contraction*) and `PTN002676936`
    (`GO:0031707` *endothelin A receptor binding* on the `EDN1` clade), `FAMILY_WIDE` term
    assessments for `GO:0005179` and `GO:0005576`, and `SUBFAMILY_ONLY` term assessments for
    `GO:0086100` (*endothelin receptor signaling pathway*) and `GO:0160135` (*phospholipase
    C-activating endothelin receptor signaling pathway*) across `EDN1` (`SF10`), `EDN2` (`SF9`), and
    `EDN3` (`SF11`).
  - `interpro/panther/PTHR16839/PTHR16839-review.yaml` and
    `interpro/panther/PTHR20950/PTHR20950-review.yaml`: `SOUND` node assessments on `PTN008359337`
    (`GAL`: `GO:0005576`, `GO:0030141`, `GO:0043025`, `GO:0005184`, `GO:0007189`, `GO:0007218`) and
    `PTN001463568` (`GALP`: `GO:0042595`), plus `FAMILY_WIDE` term assessments for `GO:0005184`
    (*neuropeptide hormone activity*), `GO:0090663` (*galanin-activated signaling pathway*), and
    `GO:0005576` (*extracellular region*).
  - `interpro/panther/PTHR11438/PTHR11438-review.yaml`: `SOUND` node assessments on `PTN000153716`
    (`GO:0043025` *neuronal cell body*, `GO:0001515` *opioid peptide activity*, `GO:0031628` *opioid
    receptor binding*, `GO:0007218` *neuropeptide signaling pathway*, `GO:0019233` *sensory perception
    of pain*), `PTN002605991` (`PNOC`: `GO:0099013`), `PTN002606001` (`PENK`: `GO:0099013`), and
    `PTN002606008` (`PDYN`: `GO:0097060`, `GO:0007270`), plus `FAMILY_WIDE` term assessments for
    `GO:0001515` (*opioid peptide activity*), `GO:0038003` (*G protein-coupled opioid receptor
    signaling pathway*), `GO:0031635` (*adenylate cyclase-inhibiting opioid receptor signaling
    pathway*), and `GO:0005576` (*extracellular region*) across `PENK` (`SF3`), `PDYN` (`SF4`), and
    `PNOC` (`SF2`).
- **Corpus count of receptor-specific binding terms** in gene reviews: 820 annotation rows in
  353 reviews (489 ACCEPT, 221 KEEP_AS_NON_CORE, 13 MODIFY), plus 162 core functions. Most common:
  Notch binding (73), integrin binding (67), EGF receptor binding (36), ephrin receptor binding
  (30), FGF receptor binding (29). Not yet acted on.
- History records for every edit are under `history/`.

## Handoff

### Done

- Ligand survey, gap check, triage and the relaxed-rule experiment, all rerunnable (below).
- Research on GO policy (sections 1 and 2) and the decisions in section 2.
- Modules: `netrin_signaling`, `slit_robo_signaling`, `kit_signaling` (upgraded),
  `ephrin_receptor_signaling` (upgraded), `mif_signaling`, `il34_signaling`, `il21_signaling`,
  `il22_signaling`, `death_receptor_apoptotic_signaling` (upgraded), `chemokine_signaling`
  (upgraded), `c5a_signaling`, `tsh_signaling`, `bombesin_receptor_signaling`,
  `collagen_ddr_signaling`, `neurotrophin_toll_signaling`, `endothelin_receptor_signaling`,
  `galanin_signaling`, `opioid_receptor_signaling`, `ccl19_ccr7_signaling` (CCL19 and CCL21
  routes to CCR7), `apoa1_abca1_signaling`.
- Gene reviews: NTN1, NTN3, KITLG, kitlga, EFNB1, MIF, IL34, IL21, IL22, FASLG, CXCL8, C5, C3,
  TSHB, CGA, GRP, NMB, COL1A1, DDR1, Ddr, NT1, spz5, Toll-6, kek6, EDN1, EDN3, GAL, GALP, PENK,
  PDYN, EDN2, PNOC, CCL19, APOA1 (#6802), CCL21, CCR7, DLL4 (#7270), FLT1 (new), JAG1, COL1A2,
  COL2A1, COL3A1 (revised) (#7542), VEGFA, PGF, VEGFB, VEGFC, VEGFD (revised to decision 4)
  (#7720), VEGFA protein-binding rows, EDN1, EDN3, POMC, COL4A1, COL10A1 (revised) (#7814),
  FGF1, FGF2, FGF3, FGF7, FGF8, FGF9, FGF10, FGF19, FGF21, FGF23 (revised to decision 4) (#7891),
  EGF, EREG, PDGFA, PDGFB, TGFB1 (revised to decision 4) (#8097).
- EGFR/PDGF/TGF-beta ligand reviews, batch 8 (#9009): TGFA, AREG, BTC, HBEGF, EPGN, PDGFC,
  PDGFD, TGFB2, TGFB3. Receptor-specific binding rows MODIFY to receptor ligand activity
  (GO:0048018) per decision 4; cores are growth factor activity (EGFR ligands, PDGF-C/-D) or
  cytokine activity (GO:0005125) for the TGF-beta pair. AREG gains a NEW plasma-membrane row
  (TM segment plus endogenous surface flow cytometry lost on TACE shedding); TGFB2's IEP
  response-to-X rows were corrected per publication (expression-direction rows
  MARK_AS_OVER_ANNOTATED, matching the AREG sibling), and its experimental rows carry
  per-publication supporting quotes.
- TGF-beta superfamily ligand reviews, batch 9 (#9503): BMP2, BMP7, MSTN, GDF11, GDF15, INHBB,
  NODAL, NRG4. Decision 4 with cytokine activity as the representative core; the co-receptor
  carve-out generalized to the RGM family with the two-prong GFRAL criterion (section 2;
  endoglin/ENG flagged as a candidate partner, but its only rows are bare protein binding,
  removed). MSTN gains a NEW activin-receptor-signaling row (mirrors GDF11); GDF15 is itself
  the circulating hormone (hormone-activity core), while INHBB's endocrine role is the inhibin B
  heterodimer with INHA (a different gene product), kept non-core. BMP2's Q7TQ32
  co-receptor-binding IPI was identified as the mouse hemojuvelin (RGMC) ortholog.
- BMP/GDF ligand reviews, batch 10 (#9531): BMP3, BMP5, GDF1, GDF5, GDF6, GDF9, BMP15, GDF10.
  Uniform GO:0008083 growth-factor-activity batch rule (KEEP_AS_NON_CORE for genuine mitogens,
  MARK_AS_OVER_ANNOTATED for the non-mitogenic/antagonistic BMP3, GDF1 and GDF10); GDF6 apoptosis
  rows MODIFYed to the negative-regulation children (GO:0043066, GO:0043524); BMP15's NEW
  BMP-signaling row re-cited to Moore 2003 (PMID:12419820) and Otsuka 2000 (PMID:10998422).
- Module revisions: `fgfr_signaling` ligand steps moved from FGFR binding to growth factor
  activity (paracrine FGFs) and hormone activity (endocrine FGFs), with the FGF review
  cross-references restated (#8097).
- PANTHER override: DLL1 placed in its Delta subfamily by a reasoned row in
  `panther-members-overrides.tsv`, as for DLL4 (#7814).
- Family reviews: PTHR45836, PTHR11574, PTHR11304, PTHR11954, PTHR28606, PTHR14356, PTHR48488,
  PTHR11471, PTHR12015, PTHR11412, PTHR11515, PTHR11509, PTHR16866, PTHR24023, PTHR13874,
  PTHR16839, PTHR20950, PTHR11438. PTHR11438 was re-scoped in #7270: opioid peptide activity
  (GO:0001515) now covers only the proenkephalin and prodynorphin subfamilies, neuropeptide hormone
  activity (GO:0005184) is family-wide, the PNOC clade gets a structured ADD_IRD request, and two
  swapped clade-node labels (PNOC and PDYN) were corrected.
- Report page: [report/ligand-gap-report.html](LIGANDS_IN_SIGNALING/report/ligand-gap-report.html)
  (human, fly and fission yeast snapshot). It predates the GPCR scope and the other species, so
  its counts are lower than section 3.
- Interactive version: the [Ligand gap check](https://claude.ai/artifact/J3MezLgjhawKdowHbNDKRJ)
  artifact (AI generated, updated 2026-11-22). It covers the ten organisms of section 3 with the
  GPCR scope, and its per-organism totals match
  section 3. It is built from the committed `results/` files (gap check, triage and survey), so
  its counts and categories are the ones in section 3.

### Next steps

1. **More modules**, pan-species, ligand step first, using the decisions in section 2. All receptor
   and ligand members of the collagen-DDR and fly Toll-6/7 neurotrophin modules now have gene
   reviews (DDR1, fly Ddr, NT1, spz5, Toll-6 and kek6 were added after the modules). The NT1 and
   spz5 reviews move the ligands onto neurotrophin signaling pathway, and the Toll-6 review removes
   the Roundabout-binding IBA from the Slit PAINT node. The fly Ddr review predicts a pseudokinase
   and gives Ddr's core role as wrapping-glia axon ensheathment, so fly Ddr was dropped as a module
   representative. COL1A1, COL2A1 and COL3A1 now carry a receptor-ligand-activity core function
   for DDR signaling, and COL1A2 carries `contributes_to` it as a chain of the collagen I helix
   (the alpha-2(I) chain never forms a trimer on its own) (#7542); COL4A1 and COL10A1 now have
   DDR ligand cores too (#7814). DLL4 is a representative of the `notch_signaling` Delta ligand
   step, placed in `PTHR24044:SF320` by a reasoned row in `panther-members-overrides.tsv`
   (UniProt's PTHR24049 cross-reference is an HMM best hit); DLL1 now has the same override
   (#7814). The GPCR/hormone queue is done: POMC is reviewed and in the opioid module (#7814),
   EDN2 and PNOC are reviewed, CCL19-CCR7 (with CCL21) and apoA-I-ABCA1 have modules, and
   angiotensin was already modelled (`angiotensin_ii_receptor_signaling` has the AGT ligand
   step). Fas, CXCL8 and FGFR gaps already have modules with the ligand and need the
   hole-filling run. VEGFR-1/3 is now modelled: `vegfr_signaling` has PGF and VEGF-B ligand
   steps on VEGFR-1, VEGF-C and VEGF-D steps on VEGFR-3, and an FLT4 receptor step (#7720).
   FLT1 (VEGFR-1) has a review (#7542): VEGF and PlGF receptor activity in VEGFR-1 signaling,
   with the soluble decoy isoform modelled separately.
2. **Module-driven hole filling.** Replace `curated/expected_ligands.yaml` with the modules: an
   annotation oracle for `src/ai_gene_review/module_logic.py` that resolves each ligand annoton's
   family to members per species (PANTHER membership, as in
   `projects/PATHWAY_SATISFIABILITY/taxon_absent_component/`) and asks GOA whether they carry the
   module's pathway term. Unfilled ligand steps are the gaps.
3. **Binding-term MODIFY batch** over the 820 rows and 162 core functions: propose a replacement
   per row (ligand → receptor ligand activity or child; non-ligand → its actual activity; skip
   adaptor terms), for curator review. Consider adding the rule to CLAUDE.md.
4. **GO issues to draft for C. Mungall:** the outdated comment on *signaling receptor binding*;
   ligands annotated only with receptor-specific binding terms; PomBase's pheromone convention
   (ligand and receptor as regulators of the MAPK cascade) and budding yeast pheromones missing
   from the pathway; optionally Hedgehog/Patched on #14275.
5. **Ligands and *cellular response to* terms (GO question, #15477):** the VEGFA review once
   REMOVEd *cellular response to vascular endothelial growth factor stimulus* while ACCEPTing
   *vascular endothelial growth factor signaling pathway*, which is part_of it. #5975 resolved
   the inconsistency: all three GO:0035924 rows are now KEEP_AS_NON_CORE, because removing them
   would contradict the accepted GO:0038084. Still open is whether GO wants
   a ligand to carry the receptor-side *cellular response to* term at all; decide alongside #15477.
6. Check the fly over-annotation (O) calls against data before acting on them.
7. **Decision 4 is applied unevenly.** EDN2, CCL19, CCL21, APOA1, PNOC, DLL4, JAG1 (#7542) and
   the VEGF family (#7720) MODIFY receptor-binding MF rows to the ligand activity; EDN1 and
   EDN3 now follow it too, with hormone activity as the specific term (#7814). The VEGF family
   was reconciled in place, as the curator delegated on 2026-12-05: VEGFA, PGF, VEGFC and VEGFD
   have growth factor activity as their core MF and VEGFB has receptor ligand activity, with
   new VEGFR-1 or VEGFR-3 signaling rows where a cited paper shows the ligand activating that
   receptor. VEGFA gets no VEGFR-1 signaling row: the cached papers show binding, not
   VEGF-A-induced VEGFR-1 signaling (see VEGFA notes). The VEGFA protein-binding IPI rows that
   record a VEGFR partner now follow decision 4 as well (#7814). Still open from that batch:
   VEGFR-2 signaling rows for VEGFC and VEGFD (deferred, not judged unsupported).
8. **FGF ligands (#7891).** FGF1, FGF2, FGF3, FGF7, FGF8, FGF9, FGF10, FGF19, FGF21 and FGF23
   MODIFY FGFR-binding and FGFR/Klotho protein-binding rows to receptor ligand activity. Core MFs
   are growth factor activity for the paracrine FGFs and hormone activity for FGF19, FGF21 and
   FGF23; FGF19 gained a NEW hormone activity row. FGF11 to FGF14 are left out because they are
   intracellular and not receptor ligands. Follow-ups:
   - Done in #8097: `modules/fgfr_signaling.yaml` now gives the paracrine ligand step growth
     factor activity and the endocrine step hormone activity, and its cross-references state the
     current cores. For FGF21 and FGF23 only the binding half of the old statement was stale;
     hormone activity was already right. Receptor selectivity (FGF7 and FGF10 to FGFR2b; FGF23
     to FGFR1c with alpha-Klotho) stays in the representative-member descriptions.
   - FGF19's hormone activity row is TAS on PMID:19085950, which cites the serum measurement
     from an uncached primary paper (its reference 28); caching that paper would let the row be
     upgraded.
   - The FGF23 type 1 FGFR binding row summary still says "PAINT IBD placement within the FGF
     ligand family", while its node comment names the FGF23 orthology node PTN002608225; tighten
     it when FGF23 is next edited.
9. **EGF, PDGF and TGF-beta ligands (#8097).** EGF, EREG, PDGFA, PDGFB and TGFB1 MODIFY their
   receptor-specific binding rows to receptor ligand activity. Core MFs are growth factor
   activity for EGF, EREG, PDGFA and PDGFB. TGFB1's two receptor-binding cores are merged into
   one cytokine activity core. Points from review:
   - **First exception to decision 4.** TGFB1's three type III receptor (betaglycan,
     GO:0034714) binding rows are kept as non-core, not modified. Betaglycan has no signaling
     domain and presents the ligand to the type II receptor, so TGF-beta1 binding it does not
     change a receptor's activity in the sense of GO:0048018. The case keys on the partner
     being a non-signaling co-receptor, not on the annotated protein, so it is a new axis
     beside decision 4 rather than an application of its "replacement depends on the
     protein" clause. It is recorded under the decisions in section 2 as a proposed carve-out
     pending curator sign-off.
   - **Where receptor identity lives.** After decision 4 a ligand's MF set no longer records
     which receptor it acts on (EREG's EGFR/ERBB4 dual specificity, PDGF-AA's PDGFRalpha bias,
     FGF7/FGF10's FGFR2-IIIb selectivity). It is in the core descriptions and the module
     representative-member descriptions. Open for C. Mungall: should it be an annotation
     extension (has_input or occurs_in the receptor), left to GO-CAM models, or left to modules?
   - **Parent or child as the replacement.** Rows are modified to GO:0048018 even where the
     specific child (growth factor, hormone or cytokine activity) is accepted on the gene's own
     rows, on the grounds that binding evidence supports only the parent. A reviewer noted that
     once the protein is accepted as the activating ligand, the child is equally supported. Open:
     settle whether the replacement should be the child wherever that child is already accepted.
   - Done in batches 8-10 (#9009, #9503, #9531): the other EGFR ligands (TGFA, HBEGF, BTC, AREG,
     EPGN), PDGFC, PDGFD, TGFB2, TGFB3 (batch 8), and the TGF-beta superfamily — BMP2, BMP3,
     BMP5, BMP7, BMP15, GDF1, GDF5, GDF6, GDF9, GDF10, GDF11, GDF15, MSTN, INHBB, NODAL, NRG4
     (batches 9-10). This clears the EGFR and PDGF ligand queues and the TGF-beta-superfamily
     ligands these batches named; it is not the whole superfamily. Still unreviewed (no gene
     folder): GDF3, GDF7, BMP8A, BMP8B, LEFTY1, LEFTY2, INHA, INHBC, INHBE. Reviewed but not yet
     in this project's scope (no LIGANDS_IN_SIGNALING reference, not in the frontmatter): AMH,
     INHBA, GDF2, BMP6, BMP10, BMP4. A later pass should treat the superfamily as open, not closed.
   - **Parent-vs-child replacement, as in #8097.** The TGF-beta superfamily reviews keep the
     parent GO:0048018 on receptor-binding rows and assert the specific child (cytokine activity
     GO:0005125) on the gene's own core rows. The open question — whether the binding row should
     take the child wherever that child is already accepted — is unchanged and still for
     C. Mungall.
   - **Lateral vs refinement in MODIFY.** The sibling receptor-binding terms (GO:0070700 BMP
     receptor binding, GO:0070698 type I activin receptor binding) MODIFY *laterally* to
     GO:0048018 (the replacement is not a descendant), whereas MSTN's GO:0005102
     signaling-receptor-binding row is a true refinement to GO:0048018; both are valid MODIFY
     uses under the CLAUDE.md refinement-vs-lateral note.
   - **Carve-out generalized and sharpened (section 2).** The non-signaling-co-receptor carve-out
     now covers betaglycan/TGFBR3 and the RGM family (HJV, RGMA, RGMB), on a two-prong test (no
     signaling kinase domain, and no named GO pathway with the ligand). Endoglin/ENG was
     identified as a further candidate, but its only rows (BMP7, TGFB3) are bare GO:0005515
     protein binding, removed under the protein-binding policy, so it is not among the kept
     rows. The second prong excludes GDF15-GFRAL (GO:0160144 exists), so GDF15's GFRAL rows are
     MODIFY. The
     carve-out remains a proposal for curator sign-off; BMP2 and BMP7 each carry one intentional
     GO:0070700 action-consistency warning as a result.
   - **Follow-ups opened by the reviews (non-blocking, for a later pass):** BMP4 (already merged)
     carries the same Q7TQ32 IPI tuple as BMP2 and names mouse HJV in its summary, but lacks the
     accession-level mapping the BMP2 fix added (Q7TQ32 = RGMC_MOUSE, human HJV Q6ZVN8 on the
     sibling row), and its row is UNDECIDED rather than the carve-out KEEP_AS_NON_CORE; and
     TGFB2's two GO:0031093
     platelet-alpha-granule-lumen rows are unsupported and should gain the "no primary
     publication is attached" disclaimer clause the file's other electronic rows carry (do not
     quote Reactome R-HSA-481007, whose summary is generic "growth factors").
   - **History-record `model:` field (policy question for C. Mungall).** The batch 8-10
     review-response history records omit the `model:` field CLAUDE.md lists alongside
     `agent_tool` and `reasoning_effort` (214 existing records carry `model: claude-opus-4-8`).
     It was omitted deliberately under this session's attribution policy, which forbids writing a
     model identifier into committed artifacts; validation passes without it. Decide whether to
     backfill it on these records.

### How to rerun

```bash
# data (GAFs + go-basic.obo) into the git-ignored .cache/ligands_in_signaling
projects/LIGANDS_IN_SIGNALING/scripts/fetch_data.sh
# gap check for all ten organisms, then the relaxed-rule variant for human and fly
uv run python projects/LIGANDS_IN_SIGNALING/scripts/ligand_gap_check.py --out projects/LIGANDS_IN_SIGNALING/results
uv run python projects/LIGANDS_IN_SIGNALING/scripts/ligand_gap_check.py --out projects/LIGANDS_IN_SIGNALING/results --orgs human fly --or-receptor-binding
# triage; writes results/triage.json and results/RESULTS.md
uv run python projects/LIGANDS_IN_SIGNALING/scripts/triage.py --results projects/LIGANDS_IN_SIGNALING/results
# QuickGO survey of textbook ligands (network; a few minutes)
uv run python projects/LIGANDS_IN_SIGNALING/scripts/survey/ligand_pathway_survey.py --out projects/LIGANDS_IN_SIGNALING/results/ligand_survey.json
# data file for the Ligand gap check artifact (published beside the page as data.json)
uv run python projects/LIGANDS_IN_SIGNALING/scripts/export_artifact_data.py --out data.json
```

### Known issues

- Module validator: no errors in the eleven modules, but PANTHER family membership is **not**
  checked. The validator reports every representative member as "not in the PANTHER member index
  ... so family membership was not checked". Checked instead against each member's UniProt
  `DR PANTHER` lines: the families agree for the netrin, Slit-Robo, Kit, MIF, chemokine and C5a
  modules. The exceptions are pre-existing steps outside the ligand work. In
  `ephrin_receptor_signaling.yaml`, EPHA2 and EPHB4 sit under `PTHR24416`, but UniProt places them
  in `PTHR46877`. In `death_receptor_apoptotic_signaling.yaml`, CASP8 sits under `PTHR10454`, but
  UniProt places it in `PTHR48169`. Some STAT3, STAT1 and GRB2 subfamily ids in the IL modules
  have no matching subfamily in UniProt, which lists only the family. These are flagged here and
  not changed.
- Other advisory warnings: `PTN008501429` (netrin) seed overlap not checked, because its IBD seeds
  carry no UniProtKB accession. `slit_robo_signaling.yaml`: `PTN002911633` attests only
  `GO:0008201` and `GO:0048495`, not the step's terms (intentional, Decision 2), and a
  `FAMILY_SCOPE_RESTRICTED` warning says `GO:0045499` is `SUBFAMILY_ONLY`. The ephrin
  `PTN000885159` term mismatch is not flagged by the validator. The remaining warnings are
  PTN-aspect and family-review-conformance warnings in `kit_signaling`, `il21_signaling`,
  `il34_signaling`, `death_receptor_apoptotic_signaling`, `chemokine_signaling` and `c5a_signaling`.
- `tests/test_bioreason_benchmark_policy.py::test_argo95_exact_goa_reads_the_declared_baseline_commit`
  fails on main as well; unrelated to this work.
