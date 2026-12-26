# SERPINA5 (protein C inhibitor, PCI) — curation notes

Human SERPINA5, UniProtKB:P05154. Fibrinolysis-surfaces batch of the RGD_PATHWAY_ONTOLOGY
campaign. Reviewed here because PLAT's record names it as a tPA inhibitor, which puts it in
the same regulatory layer as SERPINE1 and SERPINF2 from PR #9649.

## Deep research

None available: perplexity is unavailable project-wide, asta returned off-topic retrieval
for the whole previous batch, and openscientist failed outright for this batch. Research by
hand; no `-deep-research-*` file exists for this gene.

## What the protein is

PCI is a heparin-dependent serpin with an unusually broad target range, acting in
secretions as well as in plasma: [UniProtKB:P05154 "FUNCTION: Heparin-dependent serine
protease inhibitor acting in body fluids and secretions. Inactivates serine proteases by
binding irreversibly to their serine activation site."]

Its targets cross both arms of haemostasis, and UniProt is unusually explicit that the same
protein pulls in opposite directions. It is procoagulant because
[UniProtKB:P05154 "Acts as a procoagulant and pro-inflammatory factor by inhibiting the
anticoagulant activated protein C factor as well as the generation of activated protein C
factor by the thrombin/thrombomodulin complex."], and simultaneously
[UniProtKB:P05154 "Acts as an anticoagulant factor by inhibiting blood coagulation factors
like prothrombin, factor XI, factor Xa, plasma kallikrein and fibrinolytic enzymes such as
tissue- and urinary-type plasminogen activators."] That last clause is why it belongs in
this batch.

## The finding: ten complexes, no process

The annotation set has a striking shape. **Ten** cellular-component rows are named
`protein C inhibitor–X complex`, one per target protease, each by direct assay:

| complex term | target |
|---|---|
| `GO:0036026` | PLAT |
| `GO:0036027` | PLAU |
| `GO:0036028` | thrombin |
| `GO:0036030` | plasma kallikrein |
| `GO:0097181` / `GO:0097182` / `GO:0097183` | factor V / factor Xa / factor XI |
| `GO:0036029` | KLK3 |
| `GO:0036024` / `GO:0036025` | TMPRSS7 / TMPRSS11E |

That is a more complete record of a serpin's target range than most genes have. And yet the
gene has **only four biological-process rows**, every one of them reproductive:
spermatogenesis (ISS, IEA), fusion of sperm to egg (NAS), and seminal clot liquefaction
(IMP). There is nothing at all for haemostasis — no regulation of coagulation, no
regulation of fibrinolysis, nothing.

So the structural fact that PCI traps tPA and uPA is documented twice over by direct assay,
while nothing states what that does.

## Proposing one NEW row, and which one

**Narrowed after review.** The first version of this review proposed `GO:0051918` negative
regulation of fibrinolysis. That was one inferential step too far, and — worse —
inconsistent with this batch's own CPB2 review, which declines the exact mirror-image step.
The reference behind the row assays PCI's inhibitory activity toward uPA and tPA, the
formation of PCI–uPA and PCI–tPA complexes, and activator activity in *seminal* plasma. It
never touches fibrin, clot lysis or plasmin. What it shows directly is inhibition of the
plasminogen activators, which is `GO:0010757`; fibrinolysis is the step beyond.

So `GO:0010757` negative regulation of plasminogen activation is the asserted row, and
`GO:0051918` has moved to `suggested_questions` — where the comparator convention can argue
for it without this gene's evidence being made to carry it. The two terms are independent
(checked: neither is an ancestor or descendant of the other), so this is a substitution
rather than a generalisation.

### The bar, worked in order

`GO:0010757` negative regulation of plasminogen activation is proposed, worked through the
project's `NEW` bar in order. **This section originally argued for `GO:0051918` negative
regulation of fibrinolysis**; the first review found that term one step beyond the
evidence — PMID:10340997 assays activator inhibition and PCI–activator complex formation,
and never touches fibrin, clot lysis or plasmin — so the row was retargeted and the
fibrinolysis term moved to `suggested_questions`. The retarget is recorded here rather
than overwritten, because the two claims are not the same claim.

- **Which entity does the work?** PCI. It traps the activators itself; the PLAT and PLAU
  complex rows are the evidence. This is direct inhibition, not an indirect or pleiotropic
  effect.
- **Comparator check**, run so that it returns positives rather than a false absence.
  Re-run by term id against `GO:0010757` after the retarget, because the first revision of
  the review substituted the new id into this result without re-querying — the counts and
  wording were left identical, which reported a query that had never been run. The measured
  result: `GO:0010757` has **15** human annotations in total, so the query returns
  positives; **SERPINE1 carries it on 5 rows** (IBA, IDA, IMP, NAS), **SERPINF2 on 1** (IDA,
  which is worth noting since α2-antiplasmin inhibits plasmin rather than the activators,
  and the annotation exists anyway), and **SERPINA5 on 0** — the gap. For the superseded
  term `GO:0051918`, SERPINE1 carries 3 and SERPINF2 carries 2.
  The figures of 14 and 4 below were counts across a *set* of haemostatic regulation terms,
  not for any single term. SERPINC1 returns **0** for that term set, which at
  first looked like a convention against annotating these processes at all — but its own GOA
  file carries `GO:0030193` regulation of blood coagulation and `GO:0007596` blood
  coagulation, so it is annotated for its process too, just with an unsigned term. The
  convention is to annotate the process; SERPINA5 is the anomaly.
- **The term's parents.** `GO:0010757` sits under `GO:0045861` negative regulation of
  proteolysis, carried by inhibitors rather than participants — which is what PCI is. It is
  neither ancestor nor descendant of anything else this review carries or proposes, and it
  is independent of `GO:0051918`: neither entails the other, verified against the ontology,
  so the retarget was a substitution rather than a generalisation.
- **Human evidence**, not just the curated statement. The attached reference measured it:
  in two men whose PCI is functionally inactive, [PMID:10340997 "In contrast, uPA and tPA
  proteolytic activities in these two samples were 20-60-fold higher than that from normal
  volunteers."] and [PMID:10340997 "Similarly, >90% of PCI-tPA complex was formed after 30
  min of heparin stimulation in normal seminal plasma but no response was observed in the
  two patient samples."] Loss of the inhibitor raises activator activity, measured in
  humans.

**Deliberately not proposed: a coagulation term.** PCI's coagulation effects point both
ways — procoagulant against activated protein C, anticoagulant against thrombin and the
contact factors — so which term fits, and with which sign, is a genuine curatorial
judgement. SERPINC1's unsigned `GO:0030193` is one precedent. Raised as a
`suggested_questions` entry rather than asserted, since the project's rule is to use `NEW`
conservatively and the fibrinolytic direction is the only unambiguous one.

## Other rows

- `GO:0008201` heparin binding is **accepted as part of the core mechanism** rather than
  kept as generic binding: UniProt names the protein a heparin-dependent inhibitor in its
  first clause, and glycosaminoglycan binding accelerates serpin–protease association by
  orders of magnitude. `GO:0005539` glycosaminoglycan binding is its genus (checked) and is
  kept at its own grain, since PCI also binds heparan sulfate.
- `GO:0032991` protein-containing complex is the clearest `TOO_GENERAL` in the batch: ten
  named complexes are asserted on their own rows and each entails it.
- `GO:0016020` membrane is likewise too general, with `GO:0002080` acrosomal membrane (a
  descendant, checked) asserted on two IDA rows.
- `GO:0001972` retinoic acid binding is directly assayed and kept as non-core: the
  hydrophobic pocket is a real structural feature but no function has ever been attached to
  it, which is raised as a third suggested question rather than resolved here.
