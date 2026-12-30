---
title: "Executable models: can rdc test methods that infer cell signalling from spatial data?"
maturity: SCOPING
tags: [PIPELINE]
species: [human]
autolink_gene_symbols: false
---

# Can rdc test methods that infer cell signalling from spatial data?

Part of [EXECUTABLE_MODELS](../EXECUTABLE_MODELS.md). Explored 2026-12-30, at rdc revision
`7ba49fd`. A companion to the
[first look at rdc](https://github.com/ai4curation/ai-gene-review/pull/11191).

Spatial transcriptomics measures genes in cells whose positions are known. Several methods
use it to infer which cells signal to which. They are hard to test, because in real tissue
nobody knows the right answer. In a simulated tissue we do. We used
[rdc](https://github.com/ihh/rdc), a compiler for models of cells on a grid, to make tissues
where we decided who signals to whom and how far.

## Answer

**Yes, it works as a test, and it separates methods clearly.**

- **Comparing a ligand with its receptor did not find the signal.** The signal changes the
  receiving cell's target genes, not where the receptor is.
- **Comparing a ligand with the target gene in nearby cells did.** It found the contact
  signal in 10 of 10 runs, and got its range right: touching cells only. For the diffusing signal
  it needed more cells: 6 of 10 runs with about 2,200 cells, 10 of 10 with about 8,800.
- **A test that ignores positions cannot tell signalling from no signalling.** It reported the
  planted pair in every run, including every run where nothing signalled.
- **Genes that each occupy their own patch of tissue fool the spatial tests.** This is
  the main source of false findings.

All rates and gene counts are invented. The results show how methods behave on these tissues, not
how accurate they are on real ones.

## What we planted

![Simulated tissues with and without signalling](spatial_ccc_benchmark/tissues.png)

| Tissue | What happens in the model | True range |
|---|---|---|
| Contact | Notch-Delta lateral inhibition: a cell high in Delta switches on HES1 in the cells it touches, and HES1 switches Delta off | Touching cells |
| Diffusing ligand | A few source cells release a ligand that spreads and decays; cells with the receptor switch on a target gene | Fades over about 5 cells |
| No signalling, mixed | The same cells, swapping places at random | None |
| No signalling, patches | The same cells, dividing into their neighbours' places, so each type forms patches | None |

Each tissue is a hexagonal sheet with 48 sites on a side, about 2,200 cells. Each condition was run ten times
with different random seeds.

Each cell then gets random counts for 56 genes, with averages set by its state. The list of
candidate pairs has the planted ones (DLL1 or JAG1 with NOTCH1, or TGFB1 with TGFBR2) and
decoys:

- a **twin** pair, expressed exactly like the planted pair, whose target gene never responds;
- two **patch** pairs, whose genes each fill their own unrelated patches;
- three **flat** pairs with no pattern.

Every cell in the contact tissue has NOTCH1, as lateral inhibition assumes.

## What was recovered

Share of ten runs in which each method reported the planted pair (DLL1 or TGFB1):

| Method | Contact | Diffusing | No signalling (four cases) |
|---|---|---|---|
| Ligand vs target gene, touching cells (LIANA+) | 100% | 60% | 0% |
| Ligand vs receptor, touching cells (LIANA+) | 0% | 0% | 0% |
| Cell-type test, no positions (squidpy `ligrec`) | 100% | 100% | **100%** |

The cell-type test was given the true cell states, which is better than any real analysis could do.
It also always reported the twin decoy.

![Recovery as the signal weakens, counts drop and cells thin out, and the recovered range](spatial_ccc_benchmark/recovery.png)

**Range.** We repeated the ligand-target test at each distance from 1 to 8 cells. The contact
signal showed at distance 1 only in all ten runs. The diffusing signal faded with distance
just as the simulated cells did. In the larger tissue it was detectable out to 5 cells in the
typical run, but single runs varied from 2 to 8. With 2,200 cells the range was too noisy to
use. No tissue without signalling gave a range, in 80 runs.

## Where methods fail

- **Few senders.** Only 1.5% of cells make the diffusing ligand, about 33 per tissue. This limits
  recovery more than anything else we varied. The contact signal, with many senders, survived
  everything except the lowest counts (8 of 10 runs at 5% of full counts).
- **Weak signals.** At a tenth of full strength or less, the diffusing signal was never found.
- **Patches.** LIANA+ reported a patch decoy in 20-30% of cases. In the larger tissue this rose to
  40-55% for ligand against target and fell to 15% or less for ligand against receptor. Its
  test shuffles single cells, so two unrelated patchy genes can look related. More cells do not
  reliably cure this.
- **Receptor tests work only if signalling changes the receptor.** When we made signalling raise
  NOTCH1, the ligand-receptor test found the contact pair in 10 of 10 runs. It found the twin
  decoy in all of them too.

## COMMOT: a smaller test

COMMOT estimates how much signal each cell receives, sharing out ligand among nearby receptors.
It took minutes per tissue, so we ran it on three seeds of the main cases only, without varying signal, counts or
density. COMMOT does not itself say which pairs are real. We added that step: does the received signal go with the
pair's target gene? The table counts runs where it did, out of three, with a distance limit of 4 cells.

| Pair | Readout | Signalling | None, mixed | None, patches |
|---|---|---|---|---|
| DLL1 (contact) | Plain | 0 | 0 | 0 |
| DLL1 (contact) | Adjusted | 3 | 0 | 0 |
| JAG1 (contact) | Adjusted | 3 | **3** | **2** |
| TGFB1 (diffusing) | Plain | 3 | **3** | **3** |
| TGFB1 (diffusing) | Adjusted | 3 | **2** | 0 |

COMMOT's received signal depends on the cell's own ligand and receptor, and these already go with its
target gene whether or not anyone signals. "Adjusted" allows for them, but gene counts are too noisy to
remove the effect fully. So this readout cannot be trusted without a no-signalling
comparison, which a simulation supplies. The scores were similar with limits of 1.5 and 4 cells, so they did
not reveal the range either. This is a verdict on our added step, not on COMMOT's own estimates.

## Does the simulated pattern look like real tissue?

We compared it with a public mouse embryo measured by seqFISH, from
"Integration of spatial and single-cell transcriptomic data elucidates mouse organogenesis" (PMID:34489600).
We chose it over Xenium or MERFISH because it is small and includes *Dll1* and *Notch1*. The table shows how
often two *Dll1*-high cells touch, compared with chance.

| Tissue | Touching *Dll1* pairs vs chance |
|---|---|
| Simulated lateral inhibition | 0.33 times |
| Simulated, no signalling, mixed | 0.99 times |
| Simulated, no signalling, patches | 2.2 times |
| Embryo spinal cord | 1.27 times |
| Embryo brain | 1.29 times |
| Embryo presomitic mesoderm | 1.15 times |

**The embryo does not show the lateral-inhibition pattern.** *Dll1* cells sit together there, over
long distances, as in the patches tissue. That does not mean lateral inhibition is absent.
*Dll1* is detected in 38-84% of cells in these tissues, broad regions differ in their *Dll1* level, and cells with
more counts overall detect more of every gene. Any of these could hide a cell-by-cell pattern. The usual
readouts, *Hes1* and *Hes5*, were not measured. A fair comparison needs a tissue known to
use lateral inhibition, and a model with regions as well as signalling.

## What this says about rdc for benchmarking

**Good for it:**

- The truth is known for every cell, and range comes from the mechanism, not from a formula we
  drew the data from.
- The tissues without signalling keep the same mix of cells. They were the most useful part: they
  exposed the cell-type test at once.
- It is fast. Simulating and scoring 440 tissues took under two minutes.

**Limits:**

- One cell per grid site, all the same size, no cell shapes and no errors in assigning
  RNA to cells, which are a real problem in imaging data.
- Gene counts are added afterwards by our own script, so conclusions about noise depend on it.
- We changed the rates until each signal had a clear spatial pattern, before running the
  scoring. With our first rates nearly every cell responded and there was little left to find.

## Next steps

1. Use a shuffle that keeps patches intact, and check that the patch decoys disappear.
2. Test methods that look at target genes or whole neighbourhoods by design, such as NicheNet
   and MISTy.
3. Add regions, uneven cell sizes and RNA assigned to the wrong cell.
4. Take the wiring from a curated module, so that a benchmark tests a pathway we have reviewed.
5. Compare with a tissue where lateral inhibition is established and *Hes1* or *Hes5* is measured.

## Run it

Needs `git`, `swipl`, `node` and `uv`. The Python packages live in their own environment;
nothing is added to this repository's, and nothing runs in CI.

```bash
just spatial-ccc-benchmark install   # fetch the pinned rdc
just spatial-ccc-benchmark run       # about 2 minutes
just spatial-ccc-benchmark commot    # about 20 minutes on a busy laptop
just spatial-ccc-benchmark embryo    # downloads 32 MB once
just spatial-ccc-benchmark figures
```

For a browser demo, with the models running live and a slider through the results:

```bash
just spatial-ccc-benchmark demo                                       # build it (15 seconds)
projects/EXECUTABLE_MODELS/spatial_ccc_benchmark/serve_demo.sh        # http://127.0.0.1:8071/
```

Models, scripts, full results and two small example tissues (`.h5ad`) are in
[`spatial_ccc_benchmark/`](https://github.com/ai4curation/ai-gene-review/tree/main/projects/EXECUTABLE_MODELS/spatial_ccc_benchmark).
Full-size tissues are written to the git-ignored `.cache/`.
