# ZP1 (human, UniProtKB:P60852) review notes

## What the gene product is

ZP1 is one of the four glycoproteins (ZP1-ZP4) of the human zona pellucida, the
extracellular coat of the oocyte and preimplantation embryo. It is made by the
growing oocyte as a type I membrane precursor (signal peptide, N-terminal ZP-N1
domain, trefoil/P-type domain, ZP module, consensus furin site, transmembrane
segment) and the ectodomain is released by cleavage
[source: file:human/ZP1/ZP1-uniprot.txt "Proteolytically cleaved before the transmembrane segment to yield"].
PANTHER places it in PTHR23343 (subfamily SF41) with ZP2 and ZP4; ZP4 is its
closest paralog (duplication after Tetrapoda, about 38% identity). Mouse has
Zp1, Zp2, Zp3 and a Zp4 pseudogene.

Naming trap: in papers before about 2004 "human ZP1" and "ZPB" usually mean the
protein now called ZP4. The acrosin-binding study behind one of the IBA seeds
used "ZPA, ZPB, and ZPC", that is ZP2, ZP4 and ZP3; today's ZP1 was not tested.

## Core function: cross-linker of zona pellucida filaments

- Mouse: ZP1 is the minor subunit that covalently links ZP2/ZP3 filaments
  [source: PMID:31300655 "less abundant mZP1 was shown to covalently cross-link ZP filaments by forming homodimers held together by intermolecular disulphide bridge(s)"].
- Mouse knockout: a zona still forms but is loose; fertilisation still happens
  [source: PMID:10433913 "Although a zona pellucida composed of ZP2 and ZP3 was formed around growing Zp1(tm/tm) oocytes, the matrix was more loosely organized than zonae around normal oocytes"],
  [source: PMID:10433913 "although mouse ZP1 is not essential for sperm binding or fertilization, it is required for the structural integrity of the zona pellucida to minimize precocious hatching and reduced fecundity"].
- Human: recombinant human ZP1 is secreted partly as a disulphide-bonded dimer
  [source: PMID:31300655 "whereas hZP1 is secreted into the medium as a mixture of monomer and disulphide-bonded dimer, secretion of hZP1Mut is completely abolished"],
  and the cross-linking function maps to the N-terminal ZP-N1 domain
  [source: PMID:31300655 "We map the function of ZP1 to its ZP-N1 domain and determine crystal structures of ZP-N1 homodimers from a chicken homolog of ZP1"].
- The authors' conclusion for human:
  [source: PMID:31300655 "filament cross-linking by ZP1 is crucial to form a stable ZP"].
- In the 2024 filament model ZP1 is a type II subunit alongside ZP2 and ZP4
  [source: PMID:38490181 "two protofilaments consisting of type I (ZP3) and type II (ZP1/ZP2/ZP4) components interlock into a left-handed double helix from which the NTRs of type II subunits protrude"].

Location: ZP1-specific monoclonal antibodies stain the zona matrix
[source: PMID:20504872 "The MAbs generated against ZP1 recognized specifically the zona matrix of secondary and antral follicles, ovulated oocytes, atretic follicles and degenerating intravascular oocytes"],
and human ZP1 is incorporated into the zona of transgenic mouse eggs
[source: PMID:22734000 "Human zona proteins are incorporated into the zona pellucida of transgenic mouse eggs."].

## Human disease (OZEMA1 / empty follicle syndrome) and a mechanistic disagreement

- First report: homozygous frameshift, eggs without a zona
  [source: PMID:24670168 "characterized by abnormal eggs that lack a zona pellucida"].
  The proposed mechanism was intracellular trapping of ZP3 by truncated ZP1
  [source: PMID:24670168 "suggesting that the aberrant ZP1 results in the sequestration of ZP3 in the cytoplasm, thereby preventing the formation of the zona pellucida around the oocyte"].
- A later biochemical study did NOT reproduce the trapping and attributes the
  defect to loss of cross-linking
  [source: PMID:31300655 "This data suggest that the ZP1 I390fs404X mutation does not compromise ZP matrix assembly by interfering with the secretion of the other human ZP subunits39, but rather by affecting the filament cross-linking function of hZP1"].
- Ovarian histology of women with other biallelic ZP1 variants shows a thin zona
  without ZP1 in preantral follicles, i.e. a coat does start to form without ZP1
  [source: PMID:31734689 "all preantral follicles had normal architecture, but with a thin ZP, lacking ZP1, surrounding the growing oocytes"].
- A rat carrying the homologous truncation lacks a zona and the authors again
  favour sequestration
  [source: PMID:33624742 "the oocytes completely lacked a ZP, but ZP1 was detectable inside the cytoplasm"].

So two mechanisms are on record for the same human allele (dominant intracellular
sequestration of other ZP proteins versus loss of filament cross-linking), and the
species differ in how much ZP1 loss matters: mouse keeps a loose zona and reduced
fertility, human and rat lose the zona or the oocyte. The physiological statement
that survives all of them is that ZP1 is a structural, cross-linking component
needed for a stable coat.

## Sperm binding: contested, species-dependent

For: recombinant human ZP1 binds capacitated human sperm and triggers acrosomal
exocytosis in vitro
[source: PMID:20504872 "recombinant ZP1 bound to the anterior head of capacitated spermatozoa, however, only baculovirus-expressed ZP1 induced acrosomal exocytosis in capacitated sperm"],
and so does its isolated ZP domain
[source: PMID:20831819 "FITC- labelled 'ZP domain' of ZP1 binds primarily to the acrosomal cap of the capacitated human spermatozoa"].

Against: in the context of an assembled zona, only human ZP2 supports human
sperm binding
[source: PMID:22734000 "Human sperm bound only to zonae pellucidae containing human ZP2, either alone or coexpressed with other human zona proteins"],
a zona without ZP2 binds no sperm even with human ZP4 present
[source: PMID:24934154 "Neither mouse nor human sperm bound to these ovulated eggs, and these female mice were sterile after in vivo insemination or natural mating"],
and mouse ZP1 is dispensable for sperm binding (PMID:10433913, quoted above).
The field itself calls the question open
[source: PMID:24934154 "but which protein binds sperm remains controversial"].

Conclusion for the review: the IBA row "binding of sperm to zona pellucida"
(seeded by mouse Zp2 and bovine ZP4, both paralogs) is left UNDECIDED. The in
vitro result with soluble recombinant protein and the in vivo gain-of-function
result disagree, and neither can be dismissed.

## Block to polyspermy is a ZP2 mechanism

[source: PMID:22472438 "of which ZP2 is proteolytically cleaved after gamete fusion to prevent polyspermy"];
[source: PMID:38490181 "oligomerization of cleaved ZP2 NTRs extensively cross-links ZP filaments, rigidifying the egg coat and making it physically impenetrable to sperm"].
The IBA row on ZP1 has a single seed, mouse Zp2, a paralog separated from ZP1 by
the duplication at the PAINT node itself. No study shows ZP1 processing or any
ZP1 action in the block. Marked as over-annotated.

## Other annotation notes

- Acrosin binding IBA: seeds are human ZP2 and ZP4 (the "ZPA" and "ZPB" of
  PMID:15950651); ZP3 binds too, so the property looks general to zona
  glycoproteins, but ZP1 itself has not been tested. Kept as non-core.
- Protein binding IPI with ZP3 (PMID:28886344): abstract-only cache; UniProt
  records "Interacts with ZP3". Uninformative as bare protein binding.
- Plasma membrane rows: the precursor is membrane-anchored before cleavage; the
  working pool is extracellular.
- MatrisomeDB "non-collagenous component of interstitial matrix": ZP1 is a
  matrisome protein, but its matrix is the egg coat, not interstitial matrix.
- `just paint-losses human ZP1`: no IRD or IKR on the lineage.

## Provider deep research

This review was made without provider deep research. The coordinator's queued
`just deep-research-openscientist human ZP1` run had not started when the review
was finished (no `dr_ZP1.log` and no `ZP1-deep-research-openscientist.md` as of
2026-12-05 05:02 UTC, after waiting beyond the agreed interval). The review rests
on the cached publications cited above, the UniProt record, the PANTHER tree
extract and QuickGO lookups. If a provider report arrives later it should be
reconciled against these notes; nothing here was taken from one.
