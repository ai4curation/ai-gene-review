---
title: "Which modules can poplar run? The same check on a second plant"
species: [POPTR]
autolink_gene_symbols: false
---

# Which modules can poplar run?

[parent project ← Pathway satisfiability](../../PATHWAY_SATISFIABILITY.md) ·
[the Arabidopsis run](../arath_proteome/README.md)

The Arabidopsis check was written as two scripts for one organism. It is now a package with a config file per organism,
so the second plant needed a [config.yaml](config.yaml) and no new code. *Populus trichocarpa* is a useful second
subject: it is a woody rosid with a published genome, it shares most of its pathways with Arabidopsis, and its
annotation is far thinner, so the difference between the two runs measures what the check is actually sensitive to.

## Result

228 of the 230 plant-run modules also apply to poplar. The two that do not, `folate_uptake_transport` and
`urease_biogenesis_urea_hydrolysis`, declare no taxon and entered the Arabidopsis run only because they name
Arabidopsis proteins; they name no poplar protein, so for poplar they fall to the controls.

| Scope (group in `results.yaml`) | Modules | Full support | Unconfirmed | By function only | Not testable | Fail |
|---|--:|--:|--:|--:|--:|--:|
| Declared for plants (`LINEAGE_SCOPED`) | 31 | 10 | 13 | 5 | 2 | 1 |
| Declared for eukaryotes (`EUKARYOTE_SCOPED`) | 72 | 19 | 24 | 5 | 1 | 23 |
| No taxon, names plants (`UNSCOPED_LINEAGE_EVIDENCE`) | 36 | 15 | 5 | 7 | 3 | 6 |
| No taxon, conserved process (`UNSCOPED_CONSERVED`) | 61 | 14 | 9 | 12 | 1 | 25 |
| Declared for another taxon, on the pathway map (`MAPPED_OTHER_TAXON`) | 23 | 1 | 8 | 1 | 0 | 13 |
| Plant outgroups (`OUTGROUP`) | 5 | 0 | 1 | 0 | 2 | 2 |
| **Plant run** | **228** | **59** | **60** | **30** | **9** | **70** |
| Controls (all other modules) | 890 | 78 | 59 | 57 | 49 | 647 |

Poplar reaches full support on 59 modules where Arabidopsis reaches it on 100, and fails 70 where Arabidopsis fails 58.
**Almost none of that gap is biology.** [comparison.yaml](comparison.yaml) sets the runs side by side: of the 46 modules
whose verdict differs, 27 only drop a grade from full support to unconfirmed, which means the carrier is there and GOA
does not annotate it to the step's function. 41 more modules fail in both organisms at the same steps, and those
failures already have a reading in the [Arabidopsis adjudications](../arath_proteome/adjudications.yaml).

The scope groups shift for the same reason: 20 of the modules that declare *Arabidopsis thaliana* as their taxon are
"another taxon" for poplar, and land in `MAPPED_OTHER_TAXON` because the Arabidopsis pathway map lists them. They are
not poplar-specific failures; they are Arabidopsis-specific modules read against a relative.

## What the second organism exposed

**1. PANTHER's ortholog table has holes, and they are not random.** Eleven modules go from full support to failure. Seven
of the failed steps have a reciprocal best hit in the poplar proteome, which means the protein is there and PANTHER
simply does not place it as an ortholog of the Arabidopsis protein the module names:

| Module | Step | Poplar protein found by search |
|---|---|---|
| `plant_circadian_clock_oscillator` | LHY, PRR7 | POPTR_002G180800, POPTR_008G046200 |
| `floral_organ_identity_abce` | AGAMOUS | POPTR_004G064300 |
| `floral_meristem_identity`, `photoperiodic_flowering_co_ft`, `vernalization_flc_silencing` | SOC1 | POPTR_014G074200 |
| `shoot_meristem_clv_wus_feedback` | WUSCHEL | POPTR_005G114700 |
| `stomatal_lineage_development` | ICE1 | POPTR_015G105200 |
| `trichome_initiation_mbw` | TRY | POPTR_012G031200 |

Every one is a plant transcription factor in a large, fast-evolving family (MADS-box, MYB, homeobox, bHLH), which is
exactly where one-to-one orthology is hardest to call. PANTHER's own web service returns no poplar ortholog for LHY or
AGAMOUS either, while it does for PHYB and GAI, so this is the archive's reading and not a parsing fault on our side.
The run now reports this directly: `closed_by_reciprocal_hits` in [absence_check.yaml](absence_check.yaml) lists the
16 failures that would close if every reciprocal hit counted as a carrier, against 7 in Arabidopsis.

**2. One failure is real, and it is the one a plant biologist would predict.** `camalexin_biosynthesis` fails at both
PAD3 steps with only a one-way hit. Camalexin is a Brassicaceae phytoalexin, and poplar is a Salicaceae, so the
pathway is genuinely absent. The check does not know that, which is the point of the control: the same kind of
evidence, a missing family member, means something different here than it does for SOC1.

**3. PANTHER keeps accessions UniProt has retired, and it costs poplar more than Arabidopsis.** 1,926 poplar genes are
classified under an accession no longer in the proteome, and 1,173 cannot be matched at all, against 1,977 and 103 for
Arabidopsis. Before the package looked these genes up by name they silently lost their families and ortholog rows.
Poplar's worse unplaced count reflects a proteome that has been renumbered more than once, which is also why
[config.yaml](config.yaml) needs a locus pattern that accepts `Potri.007G050600`, `POPTR_007G050600` and
`POPTR_007G050600v4` as the same gene.

**4. Poplar improves on Arabidopsis twice.** `cdp_dag_phospholipid_synthesis` rises from failure to support by function,
because a poplar protein carries the CHO1-type annotation that the Arabidopsis route lacks; the Arabidopsis failure is
adjudicated as an unmodelled plant route, and the poplar result supports that reading. `rice_momilactone_biosynthesis`
rises to unconfirmed support, which is a false pass to adjudicate rather than a discovery: poplar is not expected to
make momilactones.

**5. The reference proteome has no mitochondrial genome.** `UP000006729` contributes 88 chloroplast proteins and no
mitochondrion-encoded ones, although it reports 99% BUSCO. The run warns about the missing organelle rather than
silently treating its proteins as absent; the Arabidopsis run needed a second proteome component for the same reason.

## Curation leads

[curation-leads.yaml](curation-leads.yaml) holds 183 leads, 61 where a protein outside the step's family carries the
function and 122 where a family member carries no such annotation. 41 are single-gene leads and 40 of those had no
review. The first curated from this queue is
[GT43B](../../../genes/POPTR/GT43B/GT43B-ai-review.yaml), a wood-forming xylan xylosyltransferase whose only function
annotation was an animal proteoglycan activity mapped from a family signature shared with the animal
glucuronosyltransferases.

The larger `FUNCTION_NOT_ANNOTATED` count compared with Arabidopsis (122 against 60) is the same annotation-depth gap
seen in the verdicts, and it is where this run is most useful: each lead names a poplar gene whose family says what it
does and whose GOA row does not.

## What is not here

- **No adjudications file.** Poplar's 70 failures have no curated readings of their own. 41 of them fail at the same
  steps as in Arabidopsis and are covered by that file; the rest, chiefly the PANTHER blind spots above, need one
  reading each, and writing them is the next piece of work.
- **No pathway map of its own.** The run borrows the Arabidopsis map
  ([ARATH-pathway-map.yaml](../../ARATH/ARATH-pathway-map.yaml)) to decide which modules to include, which is why the
  `MAPPED_OTHER_TAXON` group is large. A poplar map would need its own curation, and wood formation in particular has
  no module yet.
- **No check of the full-support passes.** As in Arabidopsis, the passes were not each reviewed; the Leloir-type false
  pass that the Arabidopsis run turned up is a reminder that a pass can rest on a wrong annotation.

## Reproduce

```bash
just proteome-check projects/PATHWAY_SATISFIABILITY/poptr_proteome
```

```bash
just proteome-compare projects/PATHWAY_SATISFIABILITY/arath_proteome projects/PATHWAY_SATISFIABILITY/poptr_proteome
```

The first writes `results.yaml`, `module-table.md`, `curation-leads.yaml` and `absence_check.yaml` beside
[config.yaml](config.yaml); the second writes `comparison.yaml` into the second folder. Downloads are shared between
organisms in `.cache/proteome_check/` (the poplar sources are about 480 MB, most of it PANTHER's all-genome ortholog
archive, which poplar needs because it is not one of the twelve reference genomes). `just validate-proteome-checks`
checks the hand-written inputs of every organism against
`src/ai_gene_review/schema/proteome_check.yaml`.

**Snapshot.** UniProt `UP000006729` of 2026-07-07 (77,340 entries, 44,376 genes), annotations from QuickGO for taxon
3694, PANTHER 19.0, modules as of this branch.
