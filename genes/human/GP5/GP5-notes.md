# GP5 (glycoprotein V) — curation notes

Human GP5, UniProtKB:P40197. Platelet-receptor batch of the RGD_PATHWAY_ONTOLOGY campaign. Research by hand.

## The loosest subunit

GPV joins the GPIbα/GPIbβ/GPIX assembly non-covalently and, unlike the other three, is **not required for
surface expression**. Its distinguishing feature is that it is the major thrombin substrate on the intact
platelet, cleaved during thrombin-induced aggregation — which makes soluble GPV a used marker of platelet
activation.

## A contested result I first asserted as fact

An earlier version of this review said flatly that loss of GPV "increases thrombin responsiveness", put
`GO:0010572` **positive** regulation of platelet activation in `core_functions`, and cited nothing at all —
this file had **zero** provenance markers, against CLAUDE.md's requirement to record provenance for
assertions. A reviewer caught all three. The literature is split:

[source: PMID:10557321 "GP V -/- platelets were hyperresponsive to thrombin, resulting in increased fibrinogen binding and an increased aggregation response."] — Ramakrishnan et al., PNAS 1999, which concludes GPV is a
negative modulator of platelet activation.

[source: PMID:10590056 "Platelet aggregation and ATP secretion in response to low and high concentrations of thrombin were not decreased in GPV-deficient platelets compared with wild-type."] — Kahn et al., Blood
1999, which concludes GPV is not necessary for robust thrombin signalling.

Both are 1999 knockout papers in strong journals and they disagree directly. The review now cites both and
asserts neither side; the `description` says the question is contested.

## The contradiction, and why it mattered

`GO:0010572` was `ACCEPT`ed and placed in `core_functions.directly_involved_in` on the reasoning that GPV
"is cleaved from the surface by thrombin, which is itself a marker of platelet activation". That is wrong
twice:

- **Being a cleavage substrate and a marker is not positive regulation.** This is the same
  participation-versus-necessity distinction the batch applies carefully when proposing `GO:0070527` on
  ITGA2B — and then violated here.
- **It contradicted this review's own description**, which argues GPV *restrains* GPIbα signalling.

Now `KEEP_AS_NON_CORE`: GPV is part of a complex that drives platelet activation, which is not in doubt, but
the positive sign is not asserted as this subunit's core contribution and no signed term stands in
`core_functions`.

## No molecular function at all

Once bare protein binding goes, GPV's only non-process statement is membership of the complex. If the
negative-modulator reading is right, that role is neither a binding nor a structural activity — raised as
the gene's suggested question.
