---
title: "Which modules can Arabidopsis run? A whole-proteome satisfiability check"
species: [ARATH]
autolink_gene_symbols: false
---

# Which modules can Arabidopsis run?

[parent project ← Pathway satisfiability](../../PATHWAY_SATISFIABILITY.md)

We evaluated 230 plant-relevant modules against the complete *Arabidopsis thaliana* Col-0 proteome
(27,636 genes, chloroplast and mitochondrial genomes included), and 888 other modules as controls. The same check now
runs on [poplar](../poptr_proteome/README.md) from a config file of its own, and
[comparison.yaml](../poptr_proteome/comparison.yaml) sets the two runs side by side.

## Result

- **163 of 230 modules pass**: 100 with full support, 63 with weaker support.
- **58 fail.** In 16 the process really is missing from Arabidopsis. In the other 42 the failure does not show
  that a pathway is missing. Mostly the module leaves out the plant version of a step or cannot find the plant protein.
- **9 cannot be tested**, among them photosynthesis and oxidative phosphorylation, because key steps name no
  protein or family.
- **A failure is a reason to look at the module first.** Of the 83 modules that the
  [Arabidopsis pathway map](../../ARATH/ARATH-pathway-map.yaml) lists as running in Arabidopsis, 6 fail, and none
  of the 6 is evidence that Arabidopsis lacks the pathway.
- **A pass on a plant module often tells us little.** Of the 51 modules scoped to plants, 48 pass. Only 23 pass when
  the Arabidopsis proteins they name are ignored.

| Scope (group in `results.yaml`) | Modules | Full support | Unconfirmed | By function only | Not testable | Fail |
|---|--:|--:|--:|--:|--:|--:|
| Declared for plants (`LINEAGE_SCOPED`) | 51 | 42 | 2 | 4 | 2 | 1 |
| Declared for eukaryotes (`EUKARYOTE_SCOPED`) | 72 | 23 | 20 | 5 | 1 | 23 |
| No taxon, names plants or Arabidopsis (`UNSCOPED_LINEAGE_EVIDENCE`) | 38 | 19 | 2 | 10 | 3 | 4 |
| No taxon, conserved process (`UNSCOPED_CONSERVED`) | 61 | 16 | 8 | 12 | 1 | 24 |
| Declared for another taxon, but on the Arabidopsis map (`MAPPED_OTHER_TAXON`) | 3 | 0 | 0 | 0 | 0 | 3 |
| Plant outgroups, tobacco, rice, C4, CAM, *Chlamydomonas* (`OUTGROUP`) | 5 | 0 | 0 | 0 | 2 | 3 |
| **Plant run** | **230** | **100** | **32** | **31** | **9** | **58** |
| Controls (all other modules) | 888 | 73 | 53 | 73 | 47 | 642 |

[module-table.md](module-table.md) lists every module. [adjudications.yaml](adjudications.yaml) gives the reading and
evidence for every module that fails or cannot be tested.

## Why 58 modules fail

| Cause | Modules | Examples |
|---|--:|---|
| Arabidopsis does not run the process | 16 | cilium (4 modules), phagocytosis (4), carnitine shuttle, animal GPCR signalling, 3 outgroups |
| The Arabidopsis protein exists, the module cannot find it | 13 | ISD11, securin, CDK inhibitor, ND6, SDH4 |
| The plant uses another route that is not modelled (`LINEAGE_ROUTE_NOT_MODELLED`) | 9 | thiamine, phosphatidylserine, ubiquinone, nucleoside breakdown |
| A step from another lineage is required (`STEP_NOT_UNIVERSAL`) | 9 | antizyme, GCLM, Polo kinase |
| No Arabidopsis protein is known for the step (`CARRIER_UNKNOWN`) | 5 | siroheme (precorrin-2 dehydrogenase), dolichol (DHRSX steps) |
| Nothing found, but the protein is too short to rule out (`ABSENCE_UNRESOLVED`) | 5 | human complex I and IV accessory subunits |
| The reference accession carries an inactive allele (`REFERENCE_NULL_ALLELE`) | 1 | FRI in vernalization |

If the three module-side causes were fixed, 22 of the 42 modules would pass, 2 would become untestable and 18
would still fail.

### Modules fixed after the first run

The first run had 61 failures. Three were faults in the modules, which are now fixed. The other verdicts did not change.

| Module | Fault | Fix | Arabidopsis now |
|---|---|---|---|
| TCA cycle | malate dehydrogenase and malate:quinone oxidoreductase were both required | either is enough; plant SDH4 family added | passes, unconfirmed |
| Lysine | only the bacterial succinylase route | LL-diaminopimelate aminotransferase route added | full support |
| Methionine | only acylated homoserine | O-phosphohomoserine route added | full support |

TCA is unconfirmed because GOA does not annotate SDH3-1 and SDH3-2 to succinate dehydrogenase activity.

Three steps of the methionine module also named GO terms as broad as "sulfurtransferase activity". We checked the fixes
in [13 proteomes](../proteome_scan/README.md#checking-a-module-edit), and all 13 satisfy those terms. The steps are now
identified by protein family, and human, *Rickettsia*, *Chlamydia* and *Buchnera* no longer pass the homocysteine step.

### Changes that would help most

1. **Photosynthesis, Calvin cycle and oxphos:** name a family or protein at the empty steps. Oxphos could refer to
   the five mitochondrial complex modules.
2. **PANTHER families:** add the ones that hold the plant proteins. PANTHER files several plant proteins apart from their
   animal counterparts: ISD11 (PTHR47158), ND6 (PTHR33269), SDH4 (PTHR36358, now in `tca_cycle` but not in
   `mitochondrial_complex_ii`, which also needs SDHAF1, PTHR13675), COX6B (PTHR46281), complex III subunit 8
   (PTHR34559), NDUFB8 (PTHR36401), PIGP (PTHR47681) and PIGQ (PTHR47555).
3. **Arabidopsis pathway map:** review three rows. `eukaryotic_thiamine_biosynthesis` and
   `cdp_dag_phospholipid_synthesis` model the yeast route, and `galactose_leloir_pathway` is discussed below.

## Passes that do not hold

- **Galactose (Leloir) pathway.** It passes only because InterPro2GO gives At5g18200
  galactose-1-phosphate uridylyltransferase activity (`GO:0008108`). UniProt says that the protein (Q9FK51) does
  not have this activity and is an ADP-glucose phosphorylase (PMID:16519510). The annotation should be
  reported upstream.
- **Tetrahydrofolate.** It passes through a *Plasmodium* variant whose general "aldehyde-lyase activity" any aldolase
  fits. Without that variant it fails at a phosphatase step with no known carrier.
- **Fatty acid synthesis (type I).** Separate plastid enzymes fill a fused fungal enzyme.
- **Contractile vacuole.** Arabidopsis has none, but every part is shared machinery.
- **Peroxisomal beta-oxidation.** The verdict is right, but the SCP2 step is filled by two chlorophyll *b* reductases.

These five were found by reading the weaker passes. The 99 fully supported passes were not each reviewed.

## How far to trust a verdict

- **Full support is fairly specific.** Of 484 control modules declared for animals, 47 (10%) reach it. Judging by their
  titles, these are conserved machinery such as COPI, Arp2/3, the exosome and cohesin.
- **The two weaker levels are not specific.** Another 50 animal modules reach them, including necroptosis, NMDA receptor
  gating and prostanoid synthesis. Use these levels to find annotation gaps, not to claim that a pathway runs.
- **Gene content does not show use.** C4 and CAM photosynthesis are not blocked by any missing gene. Only untestable
  steps stop them from passing, although Arabidopsis is a C3 plant.
- **"No family member" is weak evidence of absence.** We searched the proteome again with phmmer for 161 failed steps.
  14 had a reciprocal best hit, and counting those as carriers would close 7 of the 58 failures
  (`closed_by_reciprocal_hits` in [absence_check.yaml](absence_check.yaml)). UniProt or the literature supplied more,
  such as securin and GET2, which sequence search cannot find. Not every reciprocal hit is a real carrier, so each one
  was read.
- **PANTHER keeps accessions UniProt has retired.** 1,977 Arabidopsis genes are classified in PANTHER 19 under an
  accession that is no longer in the proteome, and another 103 cannot be matched at all. Until this was fixed by
  looking the genes up by name, those proteins silently lost their families and ortholog rows. The same fault costs
  poplar 1,926 genes.
- **The reference proteome needed a repair.** UniProt's `UP000006548` now holds nuclear genes only, although it still
  reports 100% BUSCO. We added the 194 organelle proteins from `UP001984100`. Without them photosynthesis lacks PsaC.
- **The cut-off for "by function" matters little.** The plant run has 58, 58 and 57 failures at limits of 25, 100
  and 400 genes per function.

## Leads for annotation

- **Unknown enzymes:** precorrin-2 dehydrogenase (siroheme), and the polyprenol dehydrogenase and dolichal
  reductase steps of dolichol synthesis. These may be real knowledge gaps. One literature search was done for the
  first and none for the others.
- **31 modules** pass only through a protein that GOA does not annotate to the step's function. Examples are CBF5,
  MCCA, MCCB, SDH3-1 and SDH3-2. [curation-leads.yaml](curation-leads.yaml) turns these into a queue, one row per
  step, saying which gene carries it, what GOA says instead, and whether the gene already has a review; 37 of the 43
  single-gene leads had none.
- **Five leads have been curated** so far, three of them from this queue:
  [At5g18200](../../../genes/ARATH/AT5G18200/AT5G18200-ai-review.yaml) (the Leloir false pass below),
  [At5g61220](../../../genes/ARATH/AT5G61220/AT5G61220-ai-review.yaml) (ISD11, which had only a "no data" function row
  although the Arabidopsis protein has been assayed), [RID2](../../../genes/ARATH/RID2/RID2-ai-review.yaml) (the BUD23
  methyltransferase), [TUN](../../../genes/ARATH/TUN/TUN-ai-review.yaml) (ALG1) and, from the poplar run,
  [GT43B](../../../genes/POPTR/GT43B/GT43B-ai-review.yaml). Between them they remove four wrong InterPro2GO rows,
  refine six propagated terms, retire one stale "no data" row and add five annotations.

## Method

Each module is compiled to a boolean circuit by `src/ai_gene_review/module_logic.py`. A step counts as present when
an Arabidopsis protein meets one of these tests:

| Evidence | Test |
|---|---|
| Named | the module names the Arabidopsis protein |
| Family | the protein is in the step's PANTHER, InterPro, Pfam or NCBIfam family, with any required domain |
| Ortholog | PANTHER 19 calls it an ortholog of a protein the module names, following renamed accessions |
| Subfamily | it shares a PANTHER subfamily with a named protein that has no ortholog row |
| Function | GOA gives it the step's catalytic or transporter activity, and at most 100 genes have that activity |

| Verdict | Meaning |
|---|---|
| `SATISFIED` | every required step has a sequence match that is also annotated to the function, or that is named |
| `SATISFIED_UNCONFIRMED` | some step has a sequence match that GOA does not annotate to the function |
| `SATISFIED_BY_FUNCTION` | some step is reached only through its GOA function |
| `UNEVALUABLE` | the only steps that fail have nothing to test |
| `UNSATISFIED` | a required step has no support |

In [module-table.md](module-table.md), "Without named proteins" repeats the check ignoring Arabidopsis accessions in the
module. "If the module were fixed" counts a step as present when its adjudicated cause is one of the three
module-side causes.

**Scope.** The plant run holds modules that declare a taxon in the Arabidopsis lineage. It also holds modules without a
taxon that name an Arabidopsis protein or are on the pathway map. [scope.yaml](scope.yaml) adds 74 by hand, each with a
reason. The 61 conserved ones are a judgement call: most were modelled on human proteins, which is why 24 of them fail.

**Basis of the readings.** Each reading in `adjudications.yaml` says what it rests on. Seven steps rest partly on
background knowledge that was not checked against a source here, and the ones about cilia, phagocytosis and the
outgroups have no step-level evidence beyond the missing proteins.

**Snapshot.** GOA of 2026-12-02, PANTHER 19.0, modules as of this branch. The first run used `4d80d88947` and 787
controls. It counted 404 animal modules from a short list of taxa; the counts above use the full lineage. The rise from
229 to 230 modules and from 820 to 888 controls is new modules on `main`, not a change of method; the verdicts did not
move when the organism-specific scripts were replaced by the shared package.

## Reproduce

```bash
just proteome-check projects/PATHWAY_SATISFIABILITY/arath_proteome
```

The run takes a few minutes once the source files are in `.cache/proteome_check/`, most of it the phmmer searches for
the absent steps (`--no-search` skips them). It writes `results.yaml`, `module-table.md`, `curation-leads.yaml` and
`absence_check.yaml` beside [config.yaml](config.yaml), which names the proteome, the annotation source, the PANTHER
slug and the curated files. The code is `src/ai_gene_review/proteome_check/`; the hand-written inputs are described by
`src/ai_gene_review/schema/proteome_check.yaml` and checked with:

```bash
just validate-proteome-checks
```
