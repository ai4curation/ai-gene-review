# TSKU (tsukushi) — curation notes

Human Q8WUA8. Reviewed 2026-12-16.

The Affinage provider record for this gene is in TSKU-deep-research-affinage.md,
fetched 2026-06-10 and preserved verbatim. These notes are written alongside it and
carry their provenance inline.

## What the protein is

A 353-residue secreted leucine-rich-repeat protein (signal peptide 1-16, mature chain
17-353) named for the horsetail-shaped expression pattern of its chick ortholog
[source: file:human/TSKU/TSKU-uniprot.txt "This factor is named 'Tsukushi' because its expression"].
It is classified as a small leucine-rich proteoglycan (SLRP) family member
[source: PMID:30232710 "Tsukushi (TSK), which belongs to the Small Leucine-Rich Proteoglycan (SLRP) family"].

Its characterised activity is to bind and sequester extracellular signalling
molecules and receptors. UniProt records interactions with FZD4 (competing with WNT2B),
TGFB1, netrin and CCN2
[source: file:human/TSKU/TSKU-uniprot.txt "Interacts with FZD4 (via FZ domain); competes with WNT2B for"],
and the CCN2 interaction is the only interaction measured on the human protein itself
[source: PMID:30232710 "Co-precipitation assay and Surface Plasmon Resonance measurement showed their direct binding with the Kd value 15.3 nM."].
The authors describe both partners as extracellular signalling modulators
[source: PMID:30232710 "These two secreted molecules are expressed in similar tissues and involved in several biological events by functioning as extracellular signaling modulators."].

Almost every functional GO annotation on Q8WUA8 is a transfer (ISS `GO_REF:0000024`,
IEA `GO_REF:0000107`) from mouse Q8CBR6; the human record's own experimental references
are cDNA sequencing plus PMID:30232710. The transfers are legitimate - mouse and human
tsukushi are one-to-one orthologs - but this review flags that the mouse phenotypes,
not human data, carry the functional claims.

## Is tsukushi a proteoglycan? The cited source says no.

The `GO:0140150` gel-phase-of-interstitial-matrix row on Q8WUA8 is a TAS citing
PMID:25701227, the Iozzo and Schaefer proteoglycan nomenclature review. Reading that
review settles the question against the annotation:

- Tsukushi is placed in **Class IV**, one of the two non-canonical SLRP classes
  [source: PMID:25701227 "This non-canonical class of SLRPs includes chondroadherin [577], nyctalopin [578,579] and tsukushi [580]."].
- The review states plainly that the non-canonical members carry no glycosaminoglycan
  chains, and that they are in the nomenclature by homology
  [source: PMID:25701227 "Although eight non-canonical members do not carry glycosaminoglycan side chains, they have been included because they share close structural homology and several functional properties with the full-time proteoglycans."].

So the paper the annotation cites is the paper that says tsukushi is not a
glycosaminoglycan-bearing proteoglycan. UniProt agrees: the only carbohydrate features
on Q8WUA8 are two predicted N-glycosylation sites
[source: file:human/TSKU/TSKU-uniprot.txt "/note= ... N-linked (GlcNAc...) asparagine"],
with no `O-linked (Xyl...)` attachment serine of the kind recorded with experimental
evidence on true proteoglycans such as decorin
[source: file:human/DCN/DCN-uniprot.txt "/note= ... O-linked (Xyl...) (glycosaminoglycan) serine"].

Note the name trap: the FunFam and the UniProt reference titles call tsukushi a "small
leucine rich proteoglycan"
[source: file:human/TSKU/TSKU-uniprot.txt "FunFam; 3.80.10.10:FF:000609; Tsukushi, small leucine rich proteoglycan; 1."],
which is the family eponym, not a statement about glycanation.

## But GO:0140149 is not established either

The upstream request moves these rows to `GO:0140149` non-collagenous component of
interstitial matrix. That is the right **class** (glycoprotein, not proteoglycan), but
it is also a claim that tsukushi is a resident constituent of interstitial matrix, and
nothing in the record supports that. Tsukushi's characterised behaviour is diffusible
ligand and receptor sequestration, not structural matrix architecture, and its only
localisation evidence is "Secreted" (`GO:0005576`, already annotated with its own ISS
and IEA rows). GO:0140149 is exemplified by fibronectin and elastin - structural matrix
glycoproteins (OLS, 2026-12-16).

This review therefore marks both gel-phase rows over-annotated rather than moving them,
and says so in `issues/go-annotation/6734/shadow.md`. A `GO:0140149` row would become
appropriate if endogenous tsukushi were shown in an ECM-enriched fraction or by matrix
immunostaining, as it has been for ABI3BP in this corpus.

## ARBA rule behind the IEA row

The electronic `GO:0140150` row is `GO_REF:0000117` with `ARBA:ARBA00096892`. The rule
was fetched from https://rest.uniprot.org/arba/ARBA00096892 on 2026-12-16: 18 condition
sets, one annotation (`GO:0140150`). Q8WUA8 satisfies set 16 - FunFam
`3.80.10.10:FF:000308` AND FunFam `3.80.10.10:FF:000609` AND taxon Eutheria - and
carries both FunFams. Every set is a conjunction of fold/family signatures with a
taxon; none tests for a glycosaminoglycan attachment site, so the rule cannot separate
a glycanated proteoglycan from a homologous non-canonical family member. Unless the
rule is restricted, correcting the curated row leaves the IEA row re-asserting the
same claim at the next release.
