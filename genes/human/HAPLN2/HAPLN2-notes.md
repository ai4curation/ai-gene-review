# HAPLN2 (hyaluronan and proteoglycan link protein 2, BRAL1) — curation notes

Human Q9GZV7. Reviewed 2026-12-16.

No provider deep-research file is available for this gene (no research-provider
credentials in this environment); this is the hand-written substitute, provenance inline.

## What the protein is

A secreted link protein of the CNS: signal peptide 1-26, mature chain 27-340, one
Ig V-set domain and two link modules
[source: file:human/HAPLN2/HAPLN2-uniprot.txt "DOMAIN 148..242"].
Its curated activity is to lock versican V2 onto hyaluronan
[source: file:human/HAPLN2/HAPLN2-uniprot.txt "FUNCTION: Mediates a firm binding of versican V2 to hyaluronic acid."]
and so to build the hyaluronan-associated matrix of the CNS
[source: file:human/HAPLN2/HAPLN2-uniprot.txt "May play a pivotal role in the formation of the hyaluronan-associated matrix in the central nervous system (CNS) which facilitates neuronal conduction and general structural stabilization."].
Its characteristic compartment is the node of Ranvier (`GO:0033268`, located_in). Expression
is confined to adult brain
[source: file:human/HAPLN2/HAPLN2-uniprot.txt "TISSUE SPECIFICITY: Expressed only in adult brain."],
consistent with the family paper
[source: PMID:12663660 "Two of the four link protein genes (HAPLN2 and HAPLN4) were restricted in expression to the brain/central nervous system, while one of the four genes (HAPLN3) was widely expressed."].

## Not a proteoglycan, and not in interstitial matrix

The `GO:0140150` gel-phase rows fail twice over.

1. **Not a proteoglycan.** UniProt records no carbohydrate attachment feature of any
   kind on Q9GZV7 — no `CARBOHYD` lines at all, and in particular no `O-linked (Xyl...)`
   serine. The absence is informative: UniProt does record such sites with experimental
   evidence when they exist
   [source: file:human/ACAN/ACAN-uniprot.txt "/note= ... O-linked (Xyl...) (chondroitin sulfate) serine"].
   HAPLN2 acts *on* a proteoglycan (versican V2) without being one. The PANTHER family
   name "AGGRECAN/VERSICAN PROTEOGLYCAN" and the gene's position beside the brevican gene
   are homology and synteny.
2. **Not in interstitial matrix.** `GO:0005614` interstitial matrix is defined as the
   matrix of interstitial connective tissue characterised by fibronectins and fibrillar
   collagens (OLS, 2026-12-16). The node of Ranvier and the perineuronal net sit under
   `GO:0031012` extracellular matrix but **not** under interstitial matrix (QuickGO
   ancestors, 2026-12-16). A brain-only link protein therefore gains nothing from
   `GO:0140149` either — that term's examples are fibronectin and elastin.

So the review marks both rows `MARK_AS_OVER_ANNOTATED` rather than moving them to
`GO:0140149`, which is a deliberate divergence from the upstream request; see
`issues/go-annotation/6734/shadow.md`.

## The 43 protein-binding rows

All 43 bare `GO:0005515` rows come from one HuRI screen (PMID:32296183). The partner
list is dominated by keratins, keratin-associated proteins, PNMA proteins and
zinc-finger transcription factors — intracellular proteins a signal-peptide-bearing
secreted protein cannot meet. Removed under the project's protein-binding policy, with
the compartment mismatch noted as a second reason.

## ARBA rule behind the IEA row

`ARBA:ARBA00096892`, fetched from https://rest.uniprot.org/arba/ARBA00096892 on
2026-12-16: 18 condition sets, one annotation (`GO:0140150`). Q9GZV7 satisfies set 18
(FunFam `2.60.40.10:FF:000846`, **with no taxon condition at all**) and set 2
(`IPR007110` Ig-like domain AND `IPR016186` C-type lectin-like/link superfamily AND
Primates). No set tests for a glycosaminoglycan attachment site.
