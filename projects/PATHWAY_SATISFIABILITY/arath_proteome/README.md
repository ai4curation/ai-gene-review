---
title: "Which modules can Arabidopsis run? A whole-proteome satisfiability check"
species: [ARATH]
autolink_gene_symbols: false
---

# Which modules can Arabidopsis run?

[parent project ← Pathway satisfiability](../../PATHWAY_SATISFIABILITY.md)

We evaluated 229 plant-relevant modules against the complete *Arabidopsis thaliana* Col-0 proteome
(27,636 genes, chloroplast and mitochondrial genomes included), and 820 other modules as controls.

## Result

- **162 of 229 modules pass**: 99 with full support, 63 with weaker support.
- **58 fail.** In 16 the process really is missing from Arabidopsis. In the other 42 the failure does not show
  that a pathway is missing. Mostly the module leaves out the plant version of a step or cannot find the plant protein.
- **9 cannot be tested**, among them photosynthesis and oxidative phosphorylation, because key steps name no
  protein or family.
- **A failure is a reason to look at the module first.** Of the 83 modules that the
  [Arabidopsis pathway map](../../ARATH/ARATH-pathway-map.yaml) lists as running in Arabidopsis, 6 fail, and none
  of the 6 is evidence that Arabidopsis lacks the pathway.
- **A pass on a plant module often tells us little.** Of the 51 modules scoped to plants, 48 pass. Only 22 pass when
  the Arabidopsis proteins they name are ignored.

| Scope | Modules | Full support | Unconfirmed | By function only | Not testable | Fail |
|---|--:|--:|--:|--:|--:|--:|
| Declared for plants | 51 | 42 | 2 | 4 | 2 | 1 |
| Declared for eukaryotes | 71 | 23 | 19 | 5 | 1 | 23 |
| No taxon, names plants or Arabidopsis | 38 | 18 | 2 | 11 | 3 | 4 |
| No taxon, conserved process | 61 | 16 | 8 | 12 | 1 | 24 |
| Declared for another taxon, but on the Arabidopsis map | 3 | 0 | 0 | 0 | 0 | 3 |
| Plant outgroups (tobacco, rice, C4, CAM, *Chlamydomonas*) | 5 | 0 | 0 | 0 | 2 | 3 |
| **Plant run** | **229** | **99** | **31** | **32** | **9** | **58** |
| Controls (all other modules) | 820 | 63 | 49 | 62 | 42 | 604 |

[module-table.md](module-table.md) lists every module. [adjudications.yaml](adjudications.yaml) gives the reading and
evidence for every module that fails or cannot be tested.

## Why 58 modules fail

| Cause | Modules | Examples |
|---|--:|---|
| Arabidopsis does not run the process | 16 | cilium (4 modules), phagocytosis (4), carnitine shuttle, animal GPCR signalling, 3 outgroups |
| The Arabidopsis protein exists, the module cannot find it | 13 | ISD11, securin, CDK inhibitor, ND6, SDH4 |
| The plant uses another route that is not modelled | 9 | thiamine, phosphatidylserine, ubiquinone, nucleoside breakdown |
| A step from another lineage is required | 9 | antizyme, GCLM, Polo kinase |
| No Arabidopsis protein is known for the step | 5 | siroheme (precorrin-2 dehydrogenase), dolichol (DHRSX steps) |
| Nothing found, but the protein is too short to rule out | 5 | human complex I and IV accessory subunits |
| Col-0 carries an inactive allele | 1 | FRI in vernalization |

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
  Of the 77 in modules whose process Arabidopsis does have, 12 had a reciprocal best hit. UniProt or the literature
  supplied more, such as securin and GET2, which sequence search cannot find. Not every reciprocal hit is a real
  carrier, so each one was read.
- **The reference proteome needed a repair.** UniProt's `UP000006548` now holds nuclear genes only, although it still
  reports 100% BUSCO. We added the 194 organelle proteins from `UP001984100`. Without them photosynthesis lacks PsaC.
- **The cut-off for "by function" matters little.** The plant run has 58, 58 and 57 failures at limits of 25, 100
  and 400 genes per function.

## Leads for annotation

- **Unknown enzymes:** precorrin-2 dehydrogenase (siroheme), and the polyprenol dehydrogenase and dolichal
  reductase steps of dolichol synthesis. These may be real knowledge gaps. One literature search was done for the
  first and none for the others.
- **At5g61220** is the reciprocal best hit of human ISD11, but GOA has only a "no data" function row for it.
- **31 modules** pass only through a protein that GOA does not annotate to the step's function. Examples are RID2
  (the BUD23 methyltransferase), CBF5, TUN (ALG1), MCCA, MCCB, SDH3-1 and SDH3-2. `results.yaml` lists the steps.

## Method

Each module is compiled to a boolean circuit by `src/ai_gene_review/module_logic.py`. A step counts as present when
an Arabidopsis protein meets one of these tests:

| Evidence | Test |
|---|---|
| Named | the module names the Arabidopsis protein |
| Family | the protein is in the step's PANTHER, InterPro, Pfam or NCBIfam family, with any required domain |
| Ortholog | PANTHER 19 calls it an ortholog of a protein the module names |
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

**Snapshot.** GOA of 2026-12-02, PANTHER 19.0, modules at commit `9b5366e151` plus the three fixes above. The first run
used `4d80d88947` and 787 controls. It counted 404 animal modules from a short list of taxa; the count above uses the
full lineage.

## Reproduce

```bash
uv run python projects/PATHWAY_SATISFIABILITY/arath_proteome/proteome_check.py
uv run --script projects/PATHWAY_SATISFIABILITY/arath_proteome/absence_check.py
```

Each takes under a minute once the source files are in `.cache/arath_proteome/`. The first writes `results.yaml` and
`module-table.md`, the second `absence_check.yaml`. The curated files are checked with:

```bash
S=projects/PATHWAY_SATISFIABILITY/arath_proteome
uv run linkml-validate -s $S/arath_proteome.schema.yaml -C AdjudicationFile $S/adjudications.yaml
uv run linkml-validate -s $S/arath_proteome.schema.yaml -C ScopeFile $S/scope.yaml
```
