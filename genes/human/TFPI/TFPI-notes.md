# TFPI (tissue factor pathway inhibitor) — curation notes

Human TFPI, UniProtKB:P10646. Anticoagulants batch of the RGD_PATHWAY_ONTOLOGY campaign.
Research by hand; no deep-research provider is working for this project.

## Core function

[source: file:human/TFPI/TFPI-uniprot.txt "FUNCTION: Inhibits factor X (X(a)) directly and, in a Xa-dependent way, inhibits VIIa/tissue factor activity, presumably by forming a quaternary Xa/LACI/VIIa/TF complex. It possesses an antithrombotic action and also the ability to associate with lipoproteins in plasma."]

The Xa-dependence is the interesting part and is what the annotations do not capture. TFPI's
second Kunitz domain binds factor Xa; only once that has happened does the first domain
engage factor VIIa in the tissue factor complex. So the inhibitor locks the initiating
enzyme and its own product together, and acts as a **feedback** brake — it cannot shut down
initiation until initiation has produced some Xa.

## The unsigned coagulation row, with a replacement available

`GO:0007596` blood coagulation (TAS) gets the lateral `MODIFY` this campaign has applied
across the blood set: TFPI does not participate in coagulation, it inhibits its initiation.
Here the replacement is easy, because `GO:0030195` negative regulation of blood coagulation
is already asserted on this gene by IDA and is accepted — which is the test the project sets
for a `MODIFY`'s replacement. That is worth contrasting with PROZ in this same batch, where
the same unsigned row was **kept** as non-core precisely because no signed replacement was
available that the evidence reached.

## Three inhibitor terms at three grains

`GO:0030414` peptidase inhibitor activity, `GO:0004866` endopeptidase inhibitor activity and
`GO:0004867` serine-type endopeptidase inhibitor activity are all carried. All three are kept
at their own grain rather than relabelled: each names a real mechanism rather than leaving
the defining question open, and the project's guidance is that rows sharing or nesting a
claim reinforce each other.

## Locations

`GO:0005901` caveola (IDA) is the most precise location the gene has, and corresponds to the
GPI-anchored beta isoform held in surface microdomains — which is where tissue factor is
exposed. It is kept as non-core only because the dominant pool is the circulating,
lipoprotein-associated one that the curated function notes. The plasma-membrane and
cell-surface rows say the same thing less precisely.
