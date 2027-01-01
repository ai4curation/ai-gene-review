# SERPIND1 (heparin cofactor II) — curation notes

Human SERPIND1, UniProtKB:P05546. Anticoagulants batch of the RGD_PATHWAY_ONTOLOGY campaign.
Research by hand.

## Core function

[source: file:human/SERPIND1/SERPIND1-uniprot.txt "FUNCTION: Thrombin inhibitor activated by the glycosaminoglycans, heparin or dermatan sulfate. In the presence of the latter, HC-II becomes the predominant thrombin inhibitor in place of antithrombin III"]

Two things distinguish it from antithrombin, and both follow from that sentence. It is
essentially thrombin-specific rather than broad. And **dermatan sulfate** works as well as
heparin — dermatan sulfate being abundant in the vessel wall and extravascular connective
tissue rather than on the endothelial surface, which is why heparin cofactor II is thought to
act chiefly outside the lumen, where it displaces antithrombin as the predominant thrombin
inhibitor.

The activation mechanism is its own: glycosaminoglycan binding displaces an acidic
N-terminal extension that then engages thrombin's exosite I. No other serpin works this way,
and it explains the thrombin specificity.

## What the annotations do not say

Only 13 GOA rows, and **nothing records the glycosaminoglycan dependence** — no heparin
binding, no glycosaminoglycan binding, no term for the dermatan sulfate preference that is
the protein's defining feature. SERPINA5, reviewed in the previous batch, does carry `GO:0008201` heparin binding, so the absence here is not a
convention. (Correction, 2026-12-27: this previously ended "Raised as a `suggested_questions` entry". The review
no longer only asks the question - it asserts `GO:0008201` as a NEW row, grounded on the mutagenesis and variant
features of the UniProt record and on PMID:1939083.)

Also absent: [source: file:human/SERPIND1/SERPIND1-uniprot.txt "FUNCTION: Peptides at the N-terminal of HC-II have chemotactic activity for both monocytes and neutrophils."] — an experimentally supported activity of a
cleavage fragment, with no GOA counterpart. Raised as a second question, since how to
annotate a fragment's activity on the parent gene is a genuine curatorial choice rather than
something to assert.

## The unsigned coagulation row

`GO:0007596` blood coagulation (IEA, InterPro) is `MODIFY`ed laterally to `GO:0030195`
negative regulation of blood coagulation, as on SERPINA10 in this batch. The InterPro mapping
assigns the serpin signature an unsigned coagulation role; this serpin inhibits thrombin
rather than taking part in clotting.

The ER lumen row is a Reactome plasma-protein secretion event — transit, not residence.
