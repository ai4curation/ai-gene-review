# APP proteolytic processing — curation notes

Companion notes for `modules/app_proteolytic_processing.yaml`. Built for the reusable-module
task of [the Alzheimer disease project](../projects/ALZHEIMER_DISEASE.md) (issue 4035).

## Why the module is split the way it is

The module has three parts, and the split is substrate-driven rather than enzyme-driven:

1. **Ectodomain shedding** is the commitment step. Gamma-secretase cannot cleave full-length
   APP, so the choice of sheddase, not the intramembrane cut, decides whether amyloid-beta can
   be produced at all.
2. **Holoenzyme assembly** is separated out because it is a prerequisite for part 3 and is
   reused by every other substrate of the same complex — the subunit roles stated here are
   the same ones `modules/notch_signaling.yaml` asserts, so the two modules describe one
   machine acting on two substrates.
3. **Intramembrane proteolysis** is the reaction itself, which is two cuts over: the epsilon
   cut near the cytoplasmic boundary, then processive trimming.

APP has no annoton of its own anywhere in the module. It is the substrate — like
angiotensinogen in the worked example in `CLAUDE.md`, it supplies the bond that is cut and
performs none of the work — so by the participation rule it gets no process term here. GO's
own practice agrees: `CLAUDE.md` records APP as absent from the annotations of `GO:0034205`
amyloid-beta formation.

## ROUTE versus REALIZER

`app_shedding_route` is a ROUTE set because the two sheddases are not interchangeable
carriers of one activity: different chemistry (zinc metalloprotease versus aspartyl protease),
different cut sites, and opposite consequences for amyloid-beta. `ONE_OR_MORE`, because both
run at once on the same APP pool.

`presenilin_paralog` and `aph1_paralog` are REALIZER sets with `EXACTLY_ONE`, because a single
holoenzyme contains one presenilin and one APH-1. A cell expresses up to four distinct complex
species in parallel. The presenilin choice is not purely redundant: PSEN2-containing complexes
are confined to late endosomes and lysosomes.

## Term choices worth recording

- **BACE1 `GO:0004190`, PSEN1/PSEN2 `GO:0042500`.** Both production GO-CAMs stop at the general
  `GO:0004175` endopeptidase activity for these two. The gene reviews support the
  mechanism-specific children, so the module uses them. Recorded as a source observation in
  the module's `notes`, not filed as a correction request: `GO:0004175` is general, not wrong.
- **The four accessory subunits carry one uniform process set** (`GO:0031293`, `GO:0042987`,
  `GO:0034205`). Their reviews each carry five terms; `GO:0007220` Notch receptor processing is
  the other substrate (modelled in the Notch module) and `GO:0016485` protein processing adds
  nothing once `GO:0031293` is asserted. PSENEN additionally carries `GO:0010950`, which is the
  process counterpart of its activator activity rather than a claim about the substrate.
- **PEN-2 is modelled as promoting, not licensing, presenilin endoproteolysis.** The siRNA
  result (PMID:12522139) reads as "no PEN-2, no cut", but PMID:24941111 — which the module also
  cites for the stabilising role — shows minor PS1 endoproteolysis in the complete absence of
  Pen-2. The node, its connection and the holoenzyme description all say "promotes".
- **Both presenilins are listed as PEN-2 targets.** The endoproteolysis experiments were done on
  PSEN1; PSEN2 is included because PEN-2 is a component of PS2 as well as PS1 complexes
  (PMID:12198112), and the module says so explicitly rather than implying PSEN2 was assayed.
- **Abeta43 and Abeta38.** The two product lines are Abeta49 → Abeta43 → Abeta40 and
  Abeta48 → Abeta42 → Abeta38. Abeta40 and Abeta42 are the species modelled as products, but
  the descriptions name the minor ones so they are not silently dropped.

## GO-CAM grounding

Three annotons are grounded on production GO-CAM activities; the earlier version of this module
wrongly stated that no production model covered any of these gene products.

| Module annoton | Model | Activity |
|---|---|---|
| `adam10_alpha_secretase` | `693b3c0900002985` GDPD5 regulates amyloid-beta processing | `/693b3c0900003107` ADAM10 |
| `bace1_beta_secretase` | `693b3c0900002985` | `/693b3c0900003179` BACE1 |
| `gamma_secretase_app_cleavage` | `67086be200002981` Negative regulation of APP processing by SORL1 | `/671ae02600000732` PSEN1 |

No production model covers PSEN2, NCSTN, APH1A or APH1B. PSENEN's only model
(`698e557b00000391`) is the metformin/mTORC1 one and is unrelated to proteolysis. APP's other
two index rows (`5fce9b7300002436`, and its node in `67086be200002981`) are its receptor-ligand
activity, which is outside this module.

**The topology is still anchored on Reactome**, because neither model draws an edge between the
two sheddases. `693b3c0900002985` models the route relationship as product feedback instead:
ADAM10 `RO:0002629` the sAPPalpha peptidase-inhibitor activity, and that activity `RO:0002630`
BACE1. That is a stronger claim than this module's substrate competition and is not asserted
here — the sAPPalpha-inhibits-BACE1 edge rests on one paper (PMID:22491325, not cached here),
the ADAM10-to-sAPPalpha edge carries an `ECO:0000314` code with no reference at all in the
cached model, and the claim sits closer to regulation of BACE1 than to APP cleavage. Worth a
reviewer's attention.

## Boundary

Deliberately outside: APP synthesis, glycosylation and sorting (SORL1, the retromer, AP-4);
amyloid-beta clearance, degradation, aggregation and fibril formation; AICD–Fe65–Tip60 nuclear
signalling; eta-secretase (MT5-MMP), meprin-beta and caspase cleavages; and the other
substrates of the same holoenzyme. The module is scoped as normal biology — familial Alzheimer
mutations, the Abeta42:Abeta40 ratio as a disease readout and secretase inhibitors stay on the
project page.

## Not done

- **PANTHER family ids are prose-only** in the module's `notes` (seven families, each read from
  the gene's own UniProt `DR PANTHER` line). `notch_signaling.yaml` asserts four of them as
  validated `term` ids with representative members and PTN nodes. Asserting them here too would
  make the cross-module "one machine" claim machine-readable; left as prose for now, per
  `CLAUDE.md`'s preference for saying nothing over asserting an id that has not been checked
  against the member index.
- **No provider deep research.** No API keys in the build environment, and nothing was
  hand-written in place of a `-deep-research-*.md` file.
