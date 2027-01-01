# KLKB1 (plasma prekallikrein / plasma kallikrein) — curation notes

Human KLKB1, UniProtKB:P03952. Fibrinolysis-surfaces batch of the RGD_PATHWAY_ONTOLOGY
campaign. Included because plasma kallikrein activates single-chain urokinase and
contributes to plasminogen activation, so it feeds the system reviewed in PR #9649 from
upstream; its partner KNG1 was reviewed earlier in the campaign.

## Deep research

None available (perplexity unavailable project-wide, asta off-topic, openscientist failed
for this batch). Research by hand.

## Core function

[source: file:human/KLKB1/KLKB1-uniprot.txt "FUNCTION: Participates in the surface-dependent activation of blood coagulation. Activates, in a reciprocal reaction, coagulation factor XII/F12 after binding to negatively charged surfaces. Releases bradykinin from HMW kininogen"], and
[source: file:human/KLKB1/KLKB1-uniprot.txt "converting prorenin into renin."]

Three things follow from that: the reciprocal activation with factor XII is the
amplification step of the contact system; the release of bradykinin from its own carrier is
what makes the cascade a kinin cascade; and the activation of urokinase is what connects it
to fibrinolysis.

## The primary evidence, now quoted

An earlier version of these notes cited no primary literature at all — only UniProt quotes —
even though the IDA source for both `GO:0031639` plasminogen activation and `GO:0051919`
positive regulation of fibrinolysis was cached and available. It concludes that
[source: PMID:89876 "the Hageman-factor-dependent plasminogen proactivator previously reported to be present in the gamma-globulin fraction of normal human plasma is a function of prekallikrein and factor XI"].

Its title foregrounds **factor XI**, which is exactly the paralog-foregrounding shape the
project warns about — and here the abstract itself clears it: the factor XI activity is
reported as functionally and antigenically distinct from prekallikrein, so both were
measured and prekallikrein was assayed in its own right. Recorded in the `reference_review`
so the next reviewer does not re-litigate it.

## The same term, right here and wrong there

`GO:0051919` positive regulation of fibrinolysis is carried on three rows (IDA, IEA, IBA)
and is **accepted**. That is worth stating alongside the previous batch, where two rows
carrying this exact term were *removed* from PLG: there the regulatory role belonged to a
binding partner — thrombospondin-1 — and plasminogen is the substrate of fibrinolysis
rather than its regulator. Here the gene genuinely is a regulator: plasma kallikrein acts on
the activators, upstream of plasmin, so promoting fibrinolysis is something it does rather
than something done to it.

A term can be correct on one gene and misattributed on another in the same pathway. That is
the whole reason each row was traced to what its own evidence shows rather than pattern-
matched against the batch's earlier findings.

## A NEW term I almost proposed, and the check that stopped it

The gene's most famous function — releasing bradykinin — appears nowhere in its
annotations. Its only cascade row is `GO:0002542` Factor XII activation, which concerns the
reciprocal activation rather than the kininogen cleavage. GO has a term named after this
very enzyme, `GO:0002353` plasma kallikrein-kinin cascade, and the comparator check looked
decisive: **F12 carries `GO:0002353` by both IDA and TAS** (a positive result, so the query
works), while KLKB1 carries only `GO:0002542`. KNG1, the substrate, carries neither — which
matches the substrate-is-not-a-participant convention this campaign documented on AGT.

So the gap looked real and the term looked obvious. It is not, and the entailment check is
what stopped me: **`GO:0002542` is a descendant of `GO:0002353`**. Adding the cascade term
would be adding an ancestor of a term the gene already carries, which the project's `NEW`
rules reject as redundancy rather than coverage. No `NEW` row is proposed.

What survives is a narrower and more accurate observation, recorded as a
`suggested_questions` entry: there is no term for the kininogen-cleaving step specifically,
and the enzyme the cascade is named for reaches that cascade only through a descendant about
a different substrate, while F12 asserts it directly. Whether GO needs a term for the
bradykinin-release step is a question for a curator, not something to manufacture here.

## Other rows

- `GO:0006508` proteolysis is marked too general: `GO:0031639` plasminogen activation is a
  descendant (checked) and is asserted on three rows.
- `GO:0031638` zymogen activation is kept at its own grain. `GO:0031639` is its descendant,
  but for this gene the reciprocal zymogen activation *is* the mechanism, so the general
  term carries content of its own rather than merely restating a more specific claim.
- `GO:0005886` plasma membrane (TAS ×6) is kept as non-core. Prekallikrein is not a membrane
  protein; it is recruited to surfaces as part of the kininogen-bound contact complex, and
  assembly on a negatively charged surface is what triggers activation — a real and
  important pool, but the enzyme acts in the fluid phase.
- 12 bare `GO:0005515` rows are removed under the protein-binding policy.
