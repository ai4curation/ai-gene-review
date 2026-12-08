---
title: "Receptor Kinase Inheritance — Proposed OBO Changes"
species: [human, HORSE, EQUAS]
autolink_exclude: [FGF, VEGF, PDGF, EGF, TGF, BMP]
---

# Proposed OBO changes

Back to [the project page](../RECEPTOR_KINASE_INHERITANCE.md).

**Bottom line.** This page holds the OBO edits behind the project's proposals, so that
they can be reviewed with the rest of the project. The same content is mirrored, with
diagrams, on the
[companion page for the GO ontology group](https://claude.ai/artifact/Nh53LRfuCneZN9LyEVYKbB).
Proposals 1 and 2 are narrow and can be decided alone. Proposal 3 is a choice between
options, and option A has a precondition on the PAINT side, set out below. Proposal 4 is
a request to InterPro and does not wait on proposal 3.

All "current" stanzas are from the GO release with `data-version: releases/2026-07-26`
(published 2026-08-05), which was still the release served by the `go.obo` PURL when it
was checked on 2026-12-07. In the diffs, `-` lines are removed, `+` lines are added and
unmarked lines are unchanged.

## Proposals 1 and 2: GO:0070123 TGF-beta receptor activity, type III

GO:0070123 is defined as facilitating ligand binding to the type I and type II
receptors, which is what betaglycan (TGFBR3) does; betaglycan has no kinase domain. Its
parent GO:0005024 has been `is_a` GO:0004675 since before GO:0070123 was created in 2008,
so the type III term has inherited serine/threonine kinase catalysis from the start;
since 2012 GO:0005024's own definition also names the catalysis. GO:0015026 *coreceptor activity* matches the definition and has no catalytic ancestor.
The TGF-beta ligand and pathway, which the term would otherwise lose with its parent,
are kept as relations, the way other ligand-named terms carry them (GO:0005007 has
`has_part GO:0017134` and `part_of GO:0008543`). The EC broadMatch names a kinase
reaction and is wrong under either parent.

```diff
  [Term]
  id: GO:0070123
  name: transforming growth factor beta receptor activity, type III
  namespace: molecular_function
  def: "Combining with transforming growth factor beta to initiate a change in cell activity; facilitates ligand binding to type I and type II TGF-beta receptors." [GOC:BHF, GOC:mah, PMID:9759503]
- is_a: GO:0005024 ! transforming growth factor beta receptor activity
+ is_a: GO:0015026 ! coreceptor activity
+ relationship: has_part GO:0050431 ! transforming growth factor beta binding
+ relationship: part_of GO:0007179 ! transforming growth factor beta receptor signaling pathway
- property_value: skos:broadMatch EC:2.7.11.30
```

These are four structured records in the project frontmatter: a `NODE_MOVE`, two
`EDGE_CREATION`s (`has_part` is `BFO:0000051`, `part_of` is `BFO:0000050`) and a
`REMOVE_MAPPING`.

Curators already treat the type III receptor as a coreceptor. Human TGFBR3 carries
GO:0015026 *coreceptor activity* by IDA from PMID:10746731 (BHF-UCL, 2008-08-20), the
same paper and group behind its GO:0070123 IDA row (2009-01-15). After the move the two
annotations would agree, since GO:0070123 would entail GO:0015026. The three TGFBR3
reviews in this repository (human, horse, donkey) already pick both terms as core
functions.

## Proposal 3: the ligand-named terms

The pattern is shown on GO:0005007 *fibroblast growth factor receptor activity*. It
applies to all 26 ligand-named terms: under GO:0004714, GO:0005003, GO:0005004,
GO:0005005, GO:0005006, GO:0005007, GO:0005008, GO:0005009, GO:0005010, GO:0005011,
GO:0005017, GO:0005018, GO:0005019, GO:0005020, GO:0005021, GO:0008288, GO:0036332,
GO:0038062 and GO:0060175; under GO:0004675, GO:0005024, GO:0005025, GO:0005026,
GO:0016361, GO:0016362, GO:0017002 and GO:0098821; and GO:0070123, which proposal 1
handles separately. Terms that are `is_a` another ligand-named term (GO:0005004 and
GO:0005005 under GO:0005003, for example) keep that link, and only the link to the
kinase class moves.

### Option A (recommended): reparent under GO:0004888

```diff
  [Term]
  id: GO:0005007
  name: fibroblast growth factor receptor activity
  def: "Combining with a fibroblast growth factor receptor ligand and transmitting the signal across the plasma membrane to initiate a change in cell activity." [GOC:mah]
- comment: Note that this term represents an activity and not a gene product, and should only be used when the receptor binds the ligand FGF. ...
+ comment: Note that this term represents an activity and not a gene product, and should only be used when the receptor binds the ligand FGF. It does not imply kinase activity; annotate a receptor tyrosine kinase to GO:0004714 as well.
- is_a: GO:0004714 ! transmembrane receptor protein tyrosine kinase activity
+ is_a: GO:0004888 ! transmembrane signaling receptor activity
  relationship: has_part GO:0017134 ! fibroblast growth factor binding
  relationship: part_of GO:0008543 ! fibroblast growth factor receptor signaling pathway
- property_value: skos:broadMatch EC:2.7.10.1
```

The receptor term then says what the protein binds and transduces, and the kinase class
says what it catalyses. This fixes the pseudokinase case exactly: EPHB6 and EPHA10 bind
and transduce but do not catalyse, so their ephrin receptor rows can stay and no longer
contradict their `NOT` *protein kinase activity* rows. It does not fix the decoys,
co-receptors and secreted proteins (FGFRL1, NRP1, NRP2, PDGFRL, TGFBR3): a reparented
ligand-named term still says, in its definition text, that the protein transmits the
signal across the plasma membrane. GO:0070123 has no such clause: it says the protein
"facilitates ligand binding to type I and type II TGF-beta receptors", which is why
proposal 1 can keep its ligand and pathway as `has_part` and `part_of`. Under any option the rule is
a ligand-named receptor term for proteins that transduce the signal, GO:0015026
*coreceptor activity* plus a ligand-binding term for proteins that present the ligand to
a receptor, and a ligand-binding term alone for decoys. That is what proposal 1 does
for the type III term, and what this repository's reviews already did for FGFRL1 (to GO:0017134 *fibroblast growth factor
binding*) and for the ligands EFEMP1 and EFNA4 (to GO:0005154 and GO:0046875 receptor
binding terms).

**Precondition: the kinases must keep their kinase annotation through the release.**
Reparenting removes the inherited kinase from every protein whose only kinase claim is
the ligand-named term. In PAN-GO, which is built from IBA alone, that is 26 of the 35
human receptor kinases on these terms. Option A should therefore be adopted together
with a PAINT check, not before it:

- The nine kinases that receive GO:0004714 by IBA all receive it from one node,
  PTN001230349, with an IBD of GO:0004714. FGFR1 also sits below that node: it receives
  *plasma membrane* and *signaling receptor complex* by IBA from PTN001230349, but not
  GO:0004714, and its only molecular-function IBA is GO:0005007 from the deeper node
  PTN000699279. The likeliest reading is that the IBA release leaves out a term already
  entailed by a more specific IBA term on the same protein. If so, the GO:0004714 IBA
  would reach FGFR1 and the other receptors once the ligand-named terms stop entailing
  it, with no new PAINT curation.
- That reading needs confirming with PAINT before the reparenting lands. Wherever it
  does not hold, a GO:0004714 IBD is needed at the node that now carries the
  ligand-named IBD. For the human proteins these are PTN000699977 (Eph receptors),
  PTN000699279 (FGFRs), PTN000699611 (insulin receptor family), PTN002814441,
  PTN002814453 and PTN008404994 (VEGF receptors), PTN002814370 and PTN002814407 (PDGF
  receptors), PTN002814394 (CSF1R), PTN002814558 (MET), PTN002400507 (DDRs) and
  PTN002814914 (NTRK2).
- The serine/threonine branch (TGF-beta, activin and BMP receptors and GO:0004675) needs
  the same check; it has not been counted here.

Outside PAINT nothing is lost: every one of the 35 human kinases has a direct GO:0004714
row by IEA at least, and 26 have a generic kinase term (GO:0004714, GO:0004713,
GO:0004672, GO:0016301 or GO:0019199) by curated or experimental evidence. Reviews that
folded generic kinase rows into a ligand-named term, or marked them TOO_GENERAL because
the ligand-named term entails them (FLT4), need revisiting under option A; the
[affected annotations page](AFFECTED_ANNOTATIONS.md) lists them.

### Option B: put catalysis into every definition

```diff
  [Term]
  id: GO:0005007
- def: "Combining with a fibroblast growth factor receptor ligand and transmitting the signal across the plasma membrane to initiate a change in cell activity." [GOC:mah]
+ def: "Combining with a fibroblast growth factor receptor ligand and transmitting the signal across the plasma membrane to initiate a change in cell activity by catalysis of the reaction: ATP + a protein-L-tyrosine = ADP + a protein-L-tyrosine phosphate." [GOC:mah]
  is_a: GO:0004714 ! transmembrane receptor protein tyrosine kinase activity
```

This makes the existing closure visible to a curator reading the definition. The
pseudokinase rows then have to move off these terms as well, leaving them only a
ligand-binding term and a generic receptor term. The co-receptor and decoy rows belong
on GO:0015026 plus a ligand-binding term, or a ligand-binding term alone, under either
option.

### Option C: obsolete the ligand-named terms

Annotate the kinase class with the ligand as `has_input`, the direction go-ontology 23056
pointed to. The nearest precedent is GO:0030369 *ICAM-3 receptor activity*, obsoleted
under go-ontology 30560 with `replaced_by: GO:0004888` because no gene product was known
to have the activity; that was a single unused term rather than a migration. Option C
needs the largest migration of the three and removes the ligand from simple GAF queries.

## Proposal 4: the InterPro2GO mapping of IPR014648 Neuropilin to GO:0005021

While GO:0005021 is under GO:0004714, the mapping asserts receptor tyrosine kinase
activity on every neuropilin, which has a short cytoplasmic tail with no kinase domain.
Option A would remove that kinase claim, the most serious error, but not the rest:
GO:0005021 would still be defined as "combining with a VEGF receptor ligand and
transmitting the signal across the plasma membrane", so every neuropilin would still be
annotated as a transducer of the VEGF signal. Neuropilins bind VEGF and present it to
the VEGF receptor kinases; that they also transduce a VEGF signal through their own
cytoplasmic tail is not established by the evidence we could cite, and a family-wide
mapping should not assert it. The mapping should be removed or repointed under every
outcome of proposal 3, to GO:0015026 *coreceptor activity* and/or GO:0038085 *vascular
endothelial growth factor binding*. Removal is the minimum request; repointing is the
preferred form. Not yet filed with InterPro.
