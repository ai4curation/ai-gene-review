# ITGB3 (integrin beta-3) — curation notes

Human ITGB3, UniProtKB:P05106. Platelet-receptor batch. **291 GOA rows** — the largest single gene in this
campaign so far. Research by hand.

## One gene, two receptors

The fact that governs every reading of this gene: beta-3 pairs with **two** alpha subunits.

- With **alpha-IIb** it is the platelet fibrinogen receptor, the effector of aggregation.
- With **alpha-V** it is a vitronectin receptor on endothelium, osteoclasts and much else — and a
  **coreceptor for growth-factor receptors**, found in complexes with PKC-alpha (`GO:0035866`), IGF-1 and
  IGF1R (`GO:0035867`) and HMGB1 (`GO:0035868`), binding VEGFR2, IGF-I, neuregulin, FGF and fractalkine.

Roughly half the process rows on this gene belong to the alphaV partnership, not the platelet receptor.
Both complexes are recorded as cellular components, but **the process rows don't say which heterodimer they
came from** — raised as the first suggested question. The review takes the platelet receptor as core and
keeps the alphaV programme as non-core, saying so explicitly rather than silently.

## A thiol isomerase activity from papers about a different protein

`GO:0003756` **protein disulfide isomerase activity** on an integrin, by IDA ×2. Both references are about
something else:

- PMID:12204115 — "Functional analysis of human **P5**, a protein disulfide isomerase homologue."
- PMID:15466936 — "A role for the thiol isomerase protein **ERP5** in platelet function."

P5 and ERP5 are the same protein, **PDIA6** — a genuine thiol isomerase that associates with
alphaIIb-beta3 on activated platelets. The activity looks like the partner's, assigned to the integrin it
binds.

The record doesn't support it either. Searching this entry for "isomerase" or "thiol" returns **exactly two
hits, neither functional**: the ERP5 paper's title in the reference list, and the `DR GO` line restating
this very annotation — which is circular. No curated FUNCTION, CATALYTIC ACTIVITY or ACT_SITE, and no
thioredoxin fold.

The comparator is positive and so informative: `GO:0003756` has 216 human annotations and every gene
product returned is a recognised disulfide isomerase (P4HB, PDIA4, CRELD1). No integrins.

**But deliberately not a confident removal.** A separate, contested literature proposes that beta-3's own
CXXC motifs have intrinsic thiol isomerase activity. These two papers are not evidence for that, and both
are abstract-only in our cache, so I have not read what else they assay. `MARK_AS_OVER_ANNOTATED` with a
`WRONG_GENE_PRODUCT` defect at `PROBABLE` and `requested_change: CHECK`, naming PDIA6 as a candidate — as a
candidate. The second question asks whether the intrinsic claim has been adjudicated.

## The synaptic arm is real

`GO:0098978` glutamatergic synapse (EXP + IDA ×3 + IEA + IMP) and `GO:0099149` regulation of postsynaptic
neurotransmitter receptor levels are **not noise**. Integrin beta-3 sets AMPA receptor surface levels and
is required for homeostatic synaptic scaling, and it modulates the serotonin transporter. Genuine
pleiotropy, kept as non-core with that said plainly — it would merit its own treatment.

`GO:0005634` nucleus (IDA) is marked over-annotated: a type I membrane protein with an extracellular
ligand-binding head has no route to the nuclear interior.
