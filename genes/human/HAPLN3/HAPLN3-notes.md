# HAPLN3 (hyaluronan and proteoglycan link protein 3) — curation notes

Human Q96S86. Reviewed 2026-12-16.

No provider deep-research file is available for this gene (no research-provider
credentials in this environment); this is the hand-written substitute, provenance inline.

## What is known, which is little

HAPLN3 has the complete family architecture — signal peptide 1-17, Ig V-set domain
48-164, link modules 166-261 and 266-358
[source: file:human/HAPLN3/HAPLN3-uniprot.txt "DOMAIN 166..261"] — and nothing beyond
that has been measured. UniProt's function statement is a hedged author statement from
the family paper
[source: file:human/HAPLN3/HAPLN3-uniprot.txt "FUNCTION: May function in hyaluronic acid binding."].
It is the widely expressed member of the family
[source: PMID:12663660 "Two of the four link protein genes (HAPLN2 and HAPLN4) were restricted in expression to the brain/central nervous system, while one of the four genes (HAPLN3) was widely expressed."],
with highest levels in spleen and placenta, and its product has been recovered from the
aqueous phase of human colostrum
[source: PMID:16502470 "We have investigated the low abundance proteins in the aqueous phase of human colostrum, after depletion of the major proteins secretory IgA, lactoferrin, alpha-lactalbumin and HSA by immunoabsorption, using 2-D LC and gel-based proteomic methods."].

No hyalectan partner has been identified, and no loss-of-function phenotype is recorded.
Every GO row on the gene is either an InterPro domain mapping or a propagation from a
paralogue. This is recorded as a BIOLOGY knowledge gap in the review, with two
experiments that would close it.

## Not a proteoglycan

UniProt records no carbohydrate attachment feature of any kind on Q96S86, and in
particular no `O-linked (Xyl...)` serine. The absence is informative, because UniProt
records such sites with experimental evidence where they exist
[source: file:human/ACAN/ACAN-uniprot.txt "/note= ... O-linked (Xyl...) (chondroitin sulfate) serine"].
So the `GO:0140150` gel-phase rows, which assert membership of a hydrogel defined as
composed of proteoglycans, cannot stand.

## Why this gene is moved to GO:0140149 and the brain paralogues are not

Unlike HAPLN2 and HAPLN4, HAPLN3 is a widely expressed, non-neural secreted protein, so
the interstitial matrix is the right branch for it and the glycoprotein sibling term
`GO:0140149` is a sound destination. The qualification, stated in the review, is that
the matrix half of the claim rests on family membership, the by-similarity UniProt
location and the expression pattern; the only direct human localisation datum is
recovery from a body fluid, which shows secretion, not matrix retention. If the curators
prefer not to assert interstitial matrix on that basis, removing the rows and relying on
`GO:0005576` is the alternative. See `issues/go-annotation/6734/shadow.md`.

## ARBA rule behind the IEA row

`ARBA:ARBA00096892`, fetched from https://rest.uniprot.org/arba/ARBA00096892 on
2026-12-16: 18 condition sets, one annotation (`GO:0140150`). Q96S86 satisfies set 17
(FunFam `2.60.40.10:FF:000845` AND taxon Euarchontoglires) and set 2 (`IPR007110` AND
`IPR016186` AND Primates). No set tests for a glycosaminoglycan attachment site.
