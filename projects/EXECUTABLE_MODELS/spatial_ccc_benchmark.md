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

- **A better notion of chance removes most false findings.** Genes that each fill their own patch of
  tissue used to fool the LIANA+ tests in 20-30% of cases. Shifting the whole tissue, rather than
  shuffling single cells, cuts that to 0-5%. For MISTy and COMMOT there was little to remove.
- **That costs some sensitivity.** The contact signal is still found in 10 of 10 runs. The diffusing
  signal drops from 6 to 3 of 10 with about 2,200 cells, and stays at 10 of 10 with about 8,800.
- **MISTy is careful but less sensitive.** It found the contact signal in 10 of 10 runs and placed it
  correctly, but the diffusing one in only 2 of 10 (7 of 10 in the larger tissue), and never saw that it
  reaches beyond touching cells.
- **COMMOT cannot tell signalling from no signalling by itself.** It reported about as much signal
  for the planted pair in tissues where nothing signals.
- **A test that ignores positions reports the planted pair every time**, signalling or not.

**All rates and gene counts are invented.** The results show how methods behave on these tissues, not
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
with different random seeds (COMMOT: three).

Each cell then gets random counts for 56 genes, with averages set by its state. The list of
candidate pairs has the planted ones (DLL1 or JAG1 with NOTCH1, or TGFB1 with TGFBR2) and
decoys:

- a **twin** pair, expressed exactly like the planted pair, whose target gene never responds;
- two **patch** pairs, whose genes each fill their own unrelated patches;
- three **flat** pairs with no pattern.

Every cell in the contact tissue has NOTCH1, as lateral inhibition assumes.

## Judging chance without breaking up patches

To decide whether a ligand and a target gene are related, these tests compare the real tissue with
tissues where any relation has been destroyed. The usual way is to shuffle single cells. That also
destroys each gene's own patches, so two unrelated patchy genes look related by comparison.

Instead we slide one gene's whole map across the tissue by a random distance, wrapping at the edges. Every
patch survives; only the match between the two genes is lost. The score itself does not change, and both ways use
the same one-sided test, so the only difference is what counts as chance.

![False reports of patch decoys under each way of judging chance](spatial_ccc_benchmark/nulls.png)

Share of patch decoys falsely reported, before and after:

| Test | Contact | Diffusing | No signal, mixed | No signal, patches |
|---|---|---|---|---|
| Ligand vs target gene (LIANA+) | 25% → 0% | 25% → 0% | 25% → 0% | 20% → 0% |
| Ligand vs receptor (LIANA+) | 30% → 5% | 25% → 5% | 30% → 5% | 30% → 5% |
| MISTy, touching cells | 5% → 0% | 5% → 0% | 3% → 0% | 3% → 0% |
| MISTy, cells further out | 0% → 0% | 5% → 0% | 5% → 0% | 3% → 0% |
| COMMOT signal vs target gene (3 runs) | 17% → 0% | 17% → 0% | 17% → 17% | 17% → 0% |

**Only the LIANA+ rows show a clear gain.** The MISTy and COMMOT rows rest on one or two decoys each (5% is 1 of 20, 17% is 1 of 6),
too few to credit to the new null.

The larger tissue made the old problem worse: 40-55% for ligand against target. With the shift it is 0-5%.

The price is sensitivity. Across the diffusing settings the ligand-target test found the planted pair in up to 3 fewer runs of
ten, though in two settings it found it in one more.

The shift works neatly here because our simulated sheet wraps around. Real tissue has edges and
holes, so it would need a version that keeps only the overlap or shifts within regions. Even here the match is not perfect: the
shift wraps around the edges, but the scores treat the edges as real, so a few neighbours at the seam differ. And where a
cell lands on an empty site the nearest cell stands in, which repeats about 12% of cells (37% in the sparsest tissue). We rescale every shifted
map to allow for that.

## What was recovered

Share of runs in which each method reported the planted pair (DLL1 or TGFB1), judged with shifted
tissue except for the cell-type test:

| Method | Contact | Diffusing | Diffusing, larger tissue | No signal, mixed | No signal, patches |
|---|---|---|---|---|---|
| Ligand vs target gene, touching cells (LIANA+) | 100% | 30% | 100% | DLL1 0%, TGFB1 10% | 0% |
| MISTy, touching cells | 100% | 20% | 70% | 0% | 0% |
| MISTy, cells further out | 0% | 0% | 0% | 0% | 0% |
| Ligand vs receptor, touching cells (LIANA+) | 0% | 0% | 0% | 0% | 0% |
| COMMOT signal vs target gene (3 runs) | 100% | 100% | not run | DLL1 0%, **TGFB1 67%** | 0% |
| Cell-type test, no positions (squidpy `ligrec`) | 100% | 100% | 100% | **100%** | **100%** |

- The no-signal columns cover both sets of cell types. The 10% is one run of ten.
- **COMMOT's false reports go beyond the table.** It also reported JAG1 in all 3 mixed contact tissues without signalling
  and in 2 of 3 patches ones. Shifting the tissue does not help, because the cause is not patches: a cell's
  COMMOT signal is built from its own ligand and receptor, which go with its target gene anyway.
- **Ligand vs receptor scores 0% by design.** In our models the receptor carries no spatial
  information, so no such test could succeed. When we made signalling raise the
  receptor, it found the contact pair in 10 of 10 runs, and the twin decoy too.
- **The cell-type test** was given the true cell states, which no real analysis has. It always
  reports the twin decoy. It also reports 20-30% of the flat decoys, even after correcting for the number of
  comparisons, and 53-67% in the larger tissue. The cause is mostly scaling each cell to the same
  total count, which makes flat genes look different between cell types. Without scaling the average falls from
  23% to 6%, and from 59% to about 10% in the larger tissue (`ligrec_unscaled` in `results.yaml`).
- **A fifth no-signal case** is the contact model with signal strength 0. It is not like for like: without inhibition, 84% of
  its cells are senders. JAG1, the weaker of the two contact
  ligands, was still reported there by the ligand-target test, in 3 of 10 runs with shuffled cells and 2 of 10 with shifted tissue. DLL1 was not.

### Contact or diffusing?

We repeated the ligand-target test at each distance from 1 to 8 cells and called a signal "diffusing" if it
reached past touching cells.

| Method | Contact called contact | Diffusing called diffusing | Same, larger tissue |
|---|---|---|---|
| Ligand vs target gene (LIANA+) | 10 of 10 | 4 of 10 | 10 of 10 |
| MISTy | 10 of 10 | 0 of 10 | 0 of 10 (7 called contact) |

In the larger tissue the ligand-target test saw the diffusing signal out to 2-8 cells, typically 4 or 5. One of 80 runs without
signalling gave a false range of 1 cell. COMMOT has to be told the range, so it cannot answer this.

### Which cells signal to which?

Only COMMOT scores pairs of cells. We ranked all ordered pairs of cells up to 4 cells apart by its score. A
true pair is a sender and a cell with its target gene on, touching (contact) or within 3.5 cells (diffusing).
Average precision is 1 for a perfect ranking.

| Ranking | Contact | Diffusing |
|---|---|---|
| By chance | 0.02 | 0.005 |
| COMMOT, told the true range | 0.52 | 0.14 |
| Ligand count times receptor count, within the true range | 0.63 | 0.39 |
| Ligand count times target count, within the true range | 0.82 | 0.73 |

COMMOT is far better than chance but did worse than simply multiplying ligand by receptor. It did hold up
better when told the wrong range: 0.54 for the contact signal when told 4 cells, against 0.07 for the simple
product. The last row has an unfair advantage, because a true pair is defined partly by its target gene.

COMMOT's total signal for the planted pair says nothing about whether cells signal: 1,359 with contact signalling, 1,335
and 1,326 in the same mix of cells without it, and 2,422 at signal strength 0, where most cells make ligand. For the diffusing
signal it is 476 with signalling, 479 and 509 without. It shares out ligand among
receptors, whether or not anything happened as a result.

## How strong and how far must a signal be?

![Recovery as signal strength and range change](spatial_ccc_benchmark/sweeps.png)

- **Contact.** The ligand-target test found it at 2% of full strength, MISTy at 20%. COMMOT found it at 20% and
  missed it at 5%, the only two weaker settings we ran.
- **Diffusing.** Nothing found it reliably with 2,200 cells except COMMOT, and COMMOT also reported it in 2 of 3 mixed
  tissues with no signal, so its line here should not be read as skill.
- **Range.** The diffusing signal was easiest to find when it reached about 2.4 cells. At 6.9 cells the ligand is
  nearly everywhere, so little gradient is left: LIANA+ found it in 1 of 10 runs and MISTy in none. We changed range through the ligand's loss rate,
  so a longer range also means more ligand.

![Recovery as the signal weakens, counts drop and cells thin out, and the recovered range](spatial_ccc_benchmark/recovery.png)

The contact signal survived everything except the lowest counts (8 of 10 runs at 5% of full counts). The diffusing signal
has few senders, about 30 per tissue, and that limits it more than counts or density.

## Which tools ran

- **MISTy:** the version in LIANA+, with linear models. The original R package, mistyR, could not be installed
  cleanly: its dependency `r-distances` has no conda build for Apple silicon. MISTy's usual random-forest mode gives
  importances with no significance level, so we did not score it.
- **NicheNet:** not run. It ranks ligands using a prior table of known ligand-target links for real genes, and our panel
  has only three real target genes and invented decoys, so it would test the table, not the tissue.
- **COMMOT:** 48 runs, three seeds. The step that compares its signal with target genes is ours.
- **SpatialDM:** not run separately. LIANA+'s ligand-receptor score is the same statistic.

## Does the simulated pattern look like real tissue?

We compared it with a public mouse embryo measured by seqFISH, from
"Integration of spatial and single-cell transcriptomic data elucidates mouse organogenesis" (PMID:34489600).
We chose it over Xenium or MERFISH because it is small and includes *Dll1* and *Notch1*. The table shows how
often two *Dll1*-high cells touch, compared with chance. In the embryo, "high" means any *Dll1* detected, which is
46% of spinal cord cells, so the simulated tissues are shown with that cut-off too.
z is how many standard deviations the count lies from chance.

| Tissue | Top 20% of cells | Top 46% of cells |
|---|---|---|
| Simulated lateral inhibition | 0.40 times (z = -12.9) | 0.92 times (-5.3) |
| Simulated, no signalling, mixed | 0.99 times (-0.2) | 1.02 times (1.1) |
| Simulated, no signalling, patches | 2.2 times (26.0) | 1.17 times (10.4) |
| Embryo spinal cord | | 1.27 times (5.9) |
| Embryo brain (38% detected) | | 1.29 times (5.4) |
| Embryo presomitic mesoderm (84% detected) | | 1.15 times (3.6) |

**The embryo does not show the lateral-inhibition pattern.** *Dll1* cells sit together there, about equally at every
distance we measured, up to 8 cells. In our patches tissue that fades within 5 cells, so the embryo's pattern is broader than either. That does not mean lateral inhibition is absent. With so loose a cut-off
the pattern is faint even in our simulation. Broad regions differ in their *Dll1* level, and cells with
more counts overall detect more of every gene. Any of these could hide a cell-by-cell pattern. The usual
readouts, *Hes1* and *Hes5*, were not measured. A fair comparison needs a tissue known to
use lateral inhibition, and a model with regions as well as signalling.

## What this says about rdc for benchmarking

**Good for it:**

- The truth is known for every cell, and range comes from the mechanism, not from a formula we
  drew the data from.
- The tissues without signalling were the most useful part: they exposed the cell-type test and COMMOT at
  once. The mixed ones keep exactly the same cells; in the patches ones the shares drift by about two
  percentage points at most.
- Simulating is fast. The time goes into the inference methods.

**Limits:**

- One cell per grid site, all the same size, no cell shapes and no errors in assigning
  RNA to cells, which are a real problem in imaging data.
- The simulated sheet wraps around, but the methods treat it as flat, so cells on the edges miss some neighbours.
- Gene counts are added afterwards by our own script, so conclusions about noise depend on it.
- We changed the rates until each signal had a clear spatial pattern, before running the
  scoring. With our first rates nearly every cell responded and there was little left to find.

## Next steps

1. Make the tissue shift work on real sections, with edges, holes and regions, and try it on the embryo.
2. Add regions, uneven cell sizes and RNA assigned to the wrong cell.
3. Take the wiring from a curated module, so that a benchmark tests a pathway we have reviewed.
4. Compare with a tissue where lateral inhibition is established and *Hes1* or *Hes5* is measured.

## Run it

Needs `git`, `swipl`, `node` and `uv`. The Python packages live in their own environment;
nothing is added to this repository's, and nothing runs in CI.

```bash
just spatial-ccc-benchmark install   # fetch the pinned rdc
just spatial-ccc-benchmark run       # LIANA+ and squidpy; 13 minutes on a very busy laptop
just spatial-ccc-benchmark misty     # 27 minutes on the same
just spatial-ccc-benchmark commot    # 40 minutes on the same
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
