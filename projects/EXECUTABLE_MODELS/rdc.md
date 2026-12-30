---
title: "Executable models: could rdc run our spatial models?"
maturity: SCOPING
tags: [PIPELINE]
species: [DICDI]
autolink_gene_symbols: false
---

# Could rdc run our spatial models?

Part of [EXECUTABLE_MODELS](../EXECUTABLE_MODELS.md). Assessed 2026-12-30, at rdc
revision `7ba49fd`.

[rdc](https://github.com/ihh/rdc) is Ian Holmes's compiler for models in which cells or
molecules sit on a grid and react with their neighbours at random times. You write a few
rules in Prolog; it produces a small WebAssembly program that runs in a browser or in
Node.js.

## Recommendation

**Prototype only, for now.** rdc does something none of our engines can: signals that
travel through space. It is worth keeping as an optional tool for the few modules where
that matters. It should not become a dependency of validation or of the site yet, for
three reasons:

1. **It is new.** Its history starts in November 2026 and it went public on 2026-12-30 (UTC).
2. **One question about rates is open.** Two one-cell reactions with equal rates count only
   once, so a rate can be halved with no warning ([details](#notes-for-ian)). We have a
   workaround, but need to know whether this is intended.
3. **Few modules need it.** For pathways inside one cell, the engines we have are simpler
   and exact.

Reconsider when that question is settled and we have a second module that needs space.

## What we tried

Everything here ran with rdc as an outside tool. `run.py` fetches a pinned revision into a
git-ignored folder; the repository gains no dependency.

### 1. Our existing Boolean models, translated automatically

`run.py` turns a module's Boolean network into rdc rules with no hand editing. Each grid
site is one independent cell, and each step switches on or off after a random wait.

All 16 curated scenarios for the p38, ERK and JAK-STAT modules behaved as they do in our
own engine. No simulated cell was ever found in a state our exact method rules out.

This shows the translation works. It is not a reason to switch: our method checks every
possible state, while a simulation only samples them (it visited 164 of the 188 states in
the ERK cycle). What a simulation adds is proportions, such as 27% of cells having ERK on at
a given moment, but those depend on rates we made up (every step at rate 1).

### 2. A model where space matters: cAMP waves in *Dictyostelium*

Starving *Dictyostelium* amoebae gather by passing pulses of cAMP from cell to cell. Our
module [`dicty_extracellular_camp_relay`](../../modules/dicty_extracellular_camp_relay.html)
describes this, but as a Boolean network it cannot show it: with cAMP breakdown on,
everything is off, and with breakdown off, the relay is stuck either on or off. There are no
pulses and no waves.

We wrote the module as an rdc model by hand ([`camp_relay.pl`](https://github.com/ai4curation/ai-gene-review/blob/main/projects/EXECUTABLE_MODELS/rdc/camp_relay.pl)).
Cells stay still, cAMP spreads between them, and one edge is stimulated twice. We then
removed one gene at a time, changing nothing else, with ten random runs each.

![Snapshots of the simulated field for wild type and mutants](rdc/waves.png)

| Case | What the model does | What is reported for cells | Match |
|---|---|---|---|
| Wild type | One wave per stimulus, then quiet (9 of 10 runs; in one, firing continued) | Waves of cAMP | Yes |
| *carA* null | Nothing is passed on | The module's premise; no paper quoted here | Not tested |
| *acaA* null | Stimulated cells respond, but nothing is passed on | Fails to aggregate | Consistent |
| *pdsA* null | One front, then cAMP stays high and cells fire out of step | Fails to aggregate unless the enzyme is added back | Consistent |
| *regA* null, our reading of the module | **Every cell locks on** | **Still makes waves, with too many spiral centres** | **No** |
| *regA* null, with a second off-switch added | Cells keep firing in disorganised bursts | As above | Closer |

"Consistent" is deliberately weak. The papers report whether cells aggregate, and our
cells do not move, so the model only shows whether the signal would reach them.

The model also makes a prediction no other engine here could: waves need enough cells.
They crossed the field in all runs with 40% or more of sites filled, in 7 of 10 at 30%, and
in none at 20% or below. The threshold depends on our made-up rates; that there is one
does not.

### What this says about the module

**The module cannot describe a *regA* null at all.** It puts two enzymes that break down cAMP
into one step: PdsA, which works outside the cell, and RegA, which works inside it. Removing
only RegA is therefore not possible in the module or its Boolean version. To model it, we had
to separate the two, so the *regA* result above depends on **our reading of the module**.

We gave each enzyme the job the module's text gives it. PdsA clears cAMP outside the cell. RegA
resets the cell,
[source: file:modules/dicty_extracellular_camp_relay.yaml "letting the oscillator reset rather than saturate"].
Read that way, RegA is the only thing that can turn off a cell that is making cAMP, and
without it cells stay on for good. PdsA cannot do it instead: such a cell makes cAMP faster than
PdsA clears it. We checked this by also letting cells switch off whenever the cAMP around
them ran low, and they still locked on in all 10 runs (a one-off test, not part of `run.py`).

Real cells do not lock on. *regA* mutants show
[source: PMID:17659086 "crowded-wave phenotypes due to the emergence of abnormally large numbers of spiral cores"].
So either our reading is wrong, or something else also switches cells off. For a curator to
check:

- whether PdsA and RegA should be separate steps in the module;
- whether the receptor adapts to a steady signal, which the module does not mention;
- whether the other enzyme that breaks down cAMP inside the cell, DdPDE6, takes over
  [source: PMID:17040207 "Intracellular cAMP is degraded by the DdPDE2, a class I enzyme regulated by histidine kinase/phospho-relay, and by the cAMP-/cGMP-stimulated class II DdPDE6."].
  DdPDE2 is another name for RegA.

The module also has no recovery period after a pulse. We had to add one, because a wave
needs it. We have not changed the module; that needs its own evidence and its own pull
request.

### How far to trust it

- **The rates are invented.** We tuned the wild type until it gave clean repeated waves;
  only 4 of the first 16 settings did, all with a long recovery. The mutants were not tuned.
- **Time and distance have no units**, so wave speed and period cannot be compared with
  real cells.
- **The *regA* result follows from how we read the module**, not from the rates: with the
  only off-switch gone, nothing can switch off.
- **We did not count spiral centres**, so "closer" is a judgement from the pictures and
  from cells not locking on.

## Where rdc fits beside the other engines

| Question | Engine to use |
|---|---|
| Does this wiring switch on, off, or cycle? | Boolean (exact) |
| How much, how fast, inside one well-mixed cell? | Kinetic equations, usually a published model |
| Which route does metabolism take? | Flux balance |
| How does cargo split between routes? | Our agent-based cohort model |
| Does a signal travel, form a pattern, or need neighbours? | **rdc** |
| Do small numbers of molecules at one place matter? | **rdc** |

**What rdc adds:** diffusion, neighbours, chance, crowding, chains and flexible membranes,
and a viewer where you can paint on the running model and edit its rules.

**What it does not do:**

- It works on a flat, wrap-around grid. There is no 3D, and no cell shapes unless you
  build them from sites.
- A rule changes one site or two neighbouring sites. Bigger complexes need several steps
  or a slower general rule.
- A site holds a small fixed set of states, so concentrations must be counted in coarse
  steps (0 to 7 here).
- It samples behaviour. It cannot prove that something never happens, and it does not
  fit rates to data.
- It does not read or write SBML, the usual exchange format for kinetic models.

Compartments can be drawn as regions of the grid with different site types. We did not
try this.

## Can a module be translated automatically?

**On/off behaviour: yes**, as shown above. **Spatial behaviour: only partly.** The wiring carries
over, but a module lacks several things a spatial model needs.

| In the module | In rdc | Automatic? |
|---|---|---|
| Step or gene product | A field of the site's state, on or off | Yes |
| `POSITIVELY_REGULATES`, `NEGATIVELY_REGULATES`, `activation_logic` | A condition on the rule that switches the step | Yes |
| Knockout or removed connection in a scenario | The rule is left out | Yes |
| `PROVIDES_INPUT_FOR` | One rule makes the substance, another needs it | Only if the substance is named |
| Whether a substance leaves the cell | A diffusion rule | No: the module says this only in prose |
| Location (membrane, cytosol, outside) | A type of site, or a layer | No: needs a layout |
| Rates and thresholds | Numbers on the rules | No: modules have none |
| Recovery times | Extra states | No: often missing from the module too |

Rates should come from a published model or measurement, each with a citation. Where
there is none, use round numbers, say so, and claim only results that survive changing
them. GO-CAMs have the same gaps.

## How it would plug in, if we adopt it

- **Schema.** No new model type is needed: `AGENT_BASED` already covers "cells or
  molecules". Add one optional `engine` field (`rdc`) with a pinned revision. The
  prototype's [scenario file](https://github.com/ai4curation/ai-gene-review/blob/main/projects/EXECUTABLE_MODELS/rdc/camp_relay.yaml) already validates
  as an `ExecutableModel`, with one gap: scenarios can say a step is on, off or changing,
  but not "a wave crosses the field" or "the field settles again". Those need a small
  list of named measurements, plus settings that are numbers, such as cell density.
- **Hand-written models.** Our rule is that a derived model is never edited by hand. A
  spatial model contains choices the module cannot hold, so it should be marked `EXTERNAL`
  and treated as a test of the module, not as the module itself.
- **Checking scenarios.** It runs without a browser. Compiling takes about a second per
  model, and this whole prototype (26 models, 222 runs) takes about 30 seconds on a laptop.
- **CI: add nothing.** rdc needs SWI-Prolog and Node.js. Run it on demand, commit the results
  file with the revision that made it, and let ordinary validation check only the
  YAML. If we adopt it, a separate job that runs only when a spatial model changes would
  be enough. Results are random, so expectations should be "at least 8 of 10 runs", not
  exact numbers.
- **On the website.** A compiled model is small (about 40 KB), and so is the code that runs it
  (40 KB); the full viewer with its in-browser compiler is about 6 MB. We could host a
  compiled model with our own simple page. Hosting his runtime
  or viewer would need a licence, which does not matter while we are exploring. Linking to
  Ian's viewer works today only for models bundled in his repository; it cannot load one
  from a web address.

## Notes for Ian

Item 1 was checked again at the same revision, still the latest, and filed as
[an issue on rdc](https://github.com/ihh/rdc/issues/1), which also asks about a licence. The
rest are not filed.

1. **Equal rates are counted once: a bug, or intended?** If two one-cell reactions have the
   same outcome and the same rate, only one counts. `on => off @ 0.5.` written twice gives a rate
   of 0.50 instead of 1.00, with no warning; 0.4 and 0.6 give 1.00, and so do equal rates
   in two-cell reactions. The language guide says separate clauses add, but in its section on
   two-cell reactions, and the formal definition does not settle it for one-cell reactions. The cause
   is the `sort(Raw1, Raw)` at line 333 of `lib/rd_site.pl`: keeping duplicates there
   gives 1.00. `--check` does not notice, because it compares only two-cell reactions.
2. **Wish: open a model from a web address** in the viewer (`?model=https://...`). That
   would let our pages link to a live model with no copying.
3. **Wish: one-cell reactions in the command-line simulator.** `rdsim.pl` prints counts over
   time, but it ignores one-cell reactions without a warning, so it cannot run our
   models. We wrote our own runner on rdc's documented JavaScript interface.
4. **Small:** `tools/demo.sh` fails if the shell sets `CDPATH`.

## Run it

Needs `swipl` and `node`.

```bash
uv run python projects/EXECUTABLE_MODELS/rdc/run.py install   # fetch the pinned rdc
uv run python projects/EXECUTABLE_MODELS/rdc/run.py run       # about 30 seconds
```

This rewrites [`results.yaml`](https://github.com/ai4curation/ai-gene-review/blob/main/projects/EXECUTABLE_MODELS/rdc/results.yaml) and the figure.

### Browser demo

```bash
uv run python projects/EXECUTABLE_MODELS/rdc/run.py demo      # build it, then run the command it prints
```

This builds a page in `~/.cache/aigr-rdc-demo` (27 MB, not committed) that runs the cAMP relay
and the p38 cascade in rdc's viewer, with their mutants beside them and a note on what is
curated and what is invented. The relay models there have one extra rule, rare spontaneous
firing, so that waves start without painting. The results above do not use it.
