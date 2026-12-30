# HAPLN4 (hyaluronan and proteoglycan link protein 4, BRAL2) — curation notes

Human Q86UW8. Reviewed 2026-12-16.

No provider deep-research file is available for this gene (no research-provider
credentials in this environment); this is the hand-written substitute, provenance inline.

## What the protein is

The brevican-partnering link protein of the brain: signal peptide 1-29, mature chain
30-402, Ig-like C2-type domain 46-161, link modules 163-268 and 273-365
[source: file:human/HAPLN4/HAPLN4-uniprot.txt "DOMAIN 163..268"].
Its curated function is strict: brevican does not deposit correctly without it
[source: file:human/HAPLN4/HAPLN4-uniprot.txt "Essential for the proper localization of brevican (BCAN), mainly as a perineuronal nets (PNNs)-type deposition in the brainstem and cerebellum thereby playing a key role in the formation and structural organization of PNNs"],
and downstream of that structural role it contributes to inhibitory GABAergic
transmission between Purkinje cells and deep cerebellar nuclei neurons
[source: file:human/HAPLN4/HAPLN4-uniprot.txt "Contributes to the formation and transmission of inhibitory GABAergic synapses between Purkinje cells and deep cerebellar nuclei neurons"].
Expression is predominantly in brain
[source: file:human/HAPLN4/HAPLN4-uniprot.txt "TISSUE SPECIFICITY: Expressed predominantly in brain."],
[source: PMID:12663660 "Two of the four link protein genes (HAPLN2 and HAPLN4) were restricted in expression to the brain/central nervous system, while one of the four genes (HAPLN3) was widely expressed."].

Note that `GO:0150043` structural constituent of synapse-associated extracellular matrix
is already annotated here — the structural molecular function in the right compartment,
the brain counterpart of the compression-resistance term HAPLN1 carries for cartilage.

## Not a proteoglycan, and not in interstitial matrix

Same two independent objections as for HAPLN2.

1. **Not a proteoglycan.** The only carbohydrate feature on Q86UW8 is one predicted
   N-glycosylation site
   [source: file:human/HAPLN4/HAPLN4-uniprot.txt "/note= ... N-linked (GlcNAc...) asparagine"];
   there is no `O-linked (Xyl...)` glycosaminoglycan serine, which UniProt records with
   experimental evidence where it exists
   [source: file:human/ACAN/ACAN-uniprot.txt "/note= ... O-linked (Xyl...) (chondroitin sulfate) serine"].
2. **Not in interstitial matrix.** `GO:0005614` interstitial matrix is the matrix of
   interstitial connective tissue, characterised by fibronectins and fibrillar collagens
   (OLS, 2026-12-16); the perineuronal net sits under `GO:0031012` extracellular matrix
   but not under interstitial matrix (QuickGO ancestors, 2026-12-16).

So the review marks both gel-phase rows `MARK_AS_OVER_ANNOTATED` rather than moving them
to `GO:0140149` — a deliberate divergence from the upstream request, recorded in
`issues/go-annotation/6734/shadow.md`. The perineuronal net location is already asserted
on three rows of this record, so nothing is lost.

## ARBA rule behind the IEA row

`ARBA:ARBA00096892`, fetched from https://rest.uniprot.org/arba/ARBA00096892 on
2026-12-16: 18 condition sets, one annotation (`GO:0140150`). Q86UW8 satisfies set 10
(FunFam `2.60.40.10:FF:000536` AND FunFam `3.10.100.10:FF:000001` AND taxon Vertebrata)
and set 2 (`IPR007110` AND `IPR016186` AND Primates). No set tests for a
glycosaminoglycan attachment site.
