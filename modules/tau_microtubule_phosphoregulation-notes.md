# Tau microtubule phosphoregulation — curation notes

Companion notes for `modules/tau_microtubule_phosphoregulation.yaml`. Built for the
reusable-module task of [the Alzheimer disease project](../projects/ALZHEIMER_DISEASE.md)
(issue 4035), which lists "tau microtubule biology" among the normal-biology modules to
curate. This is the second of those modules to be built, after
[`app_proteolytic_processing`](app_proteolytic_processing.yaml); the two share no step.

## Why the boundary is drawn here and not around "tau biology"

Tau does many things, and a module called "tau biology" would be a gene page with extra
syntax. The boundary that makes a module is the one reversible switch: tau's occupancy of
the microtubule lattice, set by a kinase arm and reset by a phosphatase arm. Everything
inside the boundary either is that occupancy or changes it; everything else is out.

Three consequences, each a deliberate exclusion:

- **The pathological arm is out.** MAPT's own review keeps self-association, paired helical
  filament assembly and neurofibrillary tangle formation as a *separate* core function
  (`GO:0042802` identical protein binding, with `GO:1902988` and `GO:0097418`). That is a
  different activity on a different substrate — tau on tau, not tau on tubulin — and folding
  it in would make the module a disease narrative rather than a normal-biology unit, which
  the project page explicitly asks us not to do.
- **Tau's lifecycle is out.** Transcription, the 3R/4R splice choice, axonal sorting,
  degradation (CHIP/Hsp70, p62, proteasome), secretion and spread, acetylation and caspase
  truncation all change how much tau is present or what state it is in. They are upstream of
  the switch, not part of it.
- **The priming kinases are out.** GSK3B's effect on microtubule binding needs a primed site,
  and PKA is the best-characterised primer. Including PKA would pull in cAMP signalling; the
  module records the dependency in the variant node's description instead.

## Why this is a REALIZER set, not a ROUTE set

Both kinase arms carry the *same* reviewed activity, `GO:0050321` tau-protein kinase activity
— it is the second core function of GSK3B and the third of CDK5 — and both act on overlapping
proline-directed sites of the same axonal tau pool. That is the definition of a realizer set:
alternative carriers of one required activity. `ONE_OR_MORE`, because in a normal neuron both
run.

The temptation is to call them routes, because they are not equivalent in detail: GSK3B needs
a primed residue and CDK5 does not, and PKA prephosphorylation moves the two in opposite
directions at several shared sites (PMID:17078951). But that is a difference in *site
preference within one chemistry*, not two chemistries with different products — unlike the
alpha/beta sheddase pair in the APP module, where zinc metalloprotease and aspartyl protease
cut at different places and give products with opposite consequences. Keeping this set as
REALIZER is what makes the gap report read correctly: if neither kinase is found, the right
reading is "the activity is required and no carrier was detected", not "none of the modelled
routes is present".

The phosphatase arm is a single carrier rather than a set. PP2A accounts for about 71% of the
brain's tau phosphatase activity, with PP1, PP5 and PP2B dividing the rest (PMID:16262633),
and none of those three has a reviewed tau role here. A four-way variant set would assert a
symmetry the numbers do not support.

## The kinases we left out, and why that is a scope decision rather than a gap

The MARK/PAR-1 family phosphorylates Ser262 in the first repeat and is the most efficient
detacher of tau from the lattice — on the biology it is a third realizer of part 2, arguably
the most important one. No MARK gene has a review in this repository, so a MARK annoton would
be a module participant whose asserted activity could not be checked against a gene review,
which is exactly the kind of claim the function-conformance check exists to catch. The same
holds for TTBK1, DYRK1A and CK1, all of which appear in MAPT's reference list. Adding MARK2
or MARK4 is the natural next extension of this module.

## The feedback edge is the non-obvious part

`tau_microtubule_stabilization --| cdk5_p35_tau_kinase` is the claim a reader is most likely
to challenge, so the evidence sits directly on the edge. Assembled microtubules, but not free
tubulin dimer, block the p35–CDK5 interaction and inhibit the holoenzyme, and a substantial
fraction of neuronal p35 is on microtubules (PMID:17491008). So a well-decorated lattice
sequesters the activator of the kinase arm that would strip it.

Two things make the edge worth asserting rather than leaving as prose. First, it is specific
to one variant: there is no counterpart on the GSK3B arm, which is why the connection targets
`cdk5_p35_tau_kinase` and not the whole `tau_phosphorylation` node. Second, it is lost in the
p25 form — p25 does not bind tubulin — so the loss of a negative feedback, not a change in
catalytic rate, is what distinguishes p25 from p35. PMID:20133653 is in the module precisely
to rule out the rate explanation: the two holoenzymes have the same kinetics on tau in vitro.

That also justifies giving p35 its own annoton in part 1 (`GO:0043014` alpha-tubulin binding,
its second reviewed core function). Without it the feedback edge would have no mechanism
anywhere in the document.

## Why the module carries both `GO:0000226` and `GO:0070507`

A process term and its "regulation of" term on the same node usually signals confusion. Here
it is the point: the module deliberately contains the organising step *and* both regulatory
arms, because without them part 1 is a single annoton and not a module at all. The root
concept's `description` says so, so a reader does not have to infer it.

## What is not recorded, and where it went instead

- **No GO-CAM associations.** No production model in `gocams/index.tsv` carries MAPT at all.
  GSK3B and PPP2CA are modelled there, but in Wnt, SCF-ligase, smoothened, mTORC2 and Pol II
  CTD contexts. Pinning one of those because it shares a function term would be false.
- **No `conforms_to: kinase_phosphatase_toggle`.** The module *is* an instance of that motif,
  but the conformance check matches tiers by molecular-function term and the template's first
  tier is a deliberately function-free substrate node, so declaring it would report a missing
  tier instead of a match. The correspondence is recorded in the module's `notes`.
- **No provider deep research.** No provider API keys are configured in this environment, so
  there is no `tau_microtubule_phosphoregulation-deep-research-*.md`; findings went here and
  into the YAML's evidence with verbatim quotes instead of into a fabricated provider file.
  The QC panel reports the absence.
- **One ontology request.** GO types the kinase half of this switch at substrate granularity
  (`GO:0050321` tau-protein kinase activity) and has no phosphatase counterpart, so part 3 can
  only be typed at `GO:0004722`, which is equally true of PP2A's hundreds of other substrates.
  That is filed as a top-level `proposed_new_terms` entry, parented at `GO:0004722` alongside
  the existing substrate-named Ser/Thr phosphatase terms `GO:0017018` (myosin phosphatase
  activity) and `GO:0004741`.

## Knowledge gaps

Three, all `BIOLOGY`, all paired with an experiment: the combinatorial site rule that actually
releases tau in a neuron; whether PP2A-B55 resets tau on the lattice or only in the cytosol;
and whether stabilisation is in fact tau's principal axonal job, given that tau is most
enriched on the *most dynamic* polymer (PMID:8642405) — a result that runs opposite to the
textbook reading and is in the module rather than quietly omitted.
