# RAD57 (YDR004W, P25301) — curation notes

Budding-yeast *RAD57*, one of the two Rad51 paralogues of *Saccharomyces cerevisiae*. It is the
XRCC3-like subunit of the Rad55-Rad57 heterodimer (Complex Portal CPX-3139); *RAD55* is being
reviewed in parallel, and the two genes share almost all of their literature because the proteins
only exist, and only work, as a pair.

## Why this gene, and what the review has to decide

The whole review turns on one distinction: Rad55-Rad57 keeps the RecA/Rad51 ATPase fold but is not
a recombinase. GOA records both readings at once — a block of IBA rows propagated from the Rad51
and Dmc1 recombinases (strand exchange activity, strand invasion, single- and double-stranded DNA
binding, ATP-dependent activity acting on DNA) sitting beside experimental rows for what the
complex actually does (recombinase assembly, heterodimer membership, error-free lesion bypass).
The IBA rows are the ones to argue with.

[source: PMID:22020281 "the budding yeast Saccharomyces cerevisiae contains two clearly identifiable paralogs, Rad55 and Rad57"]

[source: PMID:33421364 "Although Rad55 and Rad57 contain the RecA/Rad51 ATPase core domain, they do not form filaments on ssDNA or carry out strand exchange"]

The two genes behave as one unit genetically, which is why evidence obtained on *rad55* is taken
here to apply to *rad57* and vice versa, and why the activity terms carry `contributes_to`:

[source: PMID:22020281 "Defects in the budding yeast RAD55 and RAD57 genes lead to identical and epistatic phenotypes in DNA repair and recombination, consistent with the formation of a stable Rad55-Rad57 heterodimer"]

## The heterodimer

Sung's reconstitution established both the complex and its activity. The dissociation constant is
as tight as subunit associations get, and the stimulation of strand exchange is seen only when RPA
is present during Rad51 nucleation — that is, under the condition that obtains in vivo.

[source: PMID:9159392 "RAD55- and RAD57-encoded products are shown here to exist as a stable heterodimer, with a dissociation constant of <2 x 10(-10) M"]

[source: PMID:9159392 "Inclusion of the Rad55-Rad57 heterodimer with Rad51 and RPA results in a marked stimulation of strand exchange, providing evidence for a role of the Rad55-Rad57 heterodimer in overcoming the inhibitory effect of RPA"]

The genetics came first and pointed the same way: the x-ray sensitivity of *rad57* is suppressed by
over-producing the recombinase it serves, and two-hybrid placed Rad57 in a complex with Rad55.

[source: PMID:7624345 "the x-ray sensitivity of rad55 and rad57 mutant strains is suppressible by overexpression of RAD51 or RAD52"]

[source: PMID:7624345 "Direct in vivo interactions between the Rad51 and Rad55 proteins, and between Rad55 and Rad57, have also been identified by using the two-hybrid system"]

UniProt's own summary is a cautious version of the same thing, and SGD's curated description is the
sharpest one-line statement of the mechanism:

[source: file:yeast/RAD57/RAD57-uniprot.txt "Participates in the repair of X-ray-induced damage to DNA and in meiosis. It may act in part by stabilizing a repair complex of other RAD genes."]

[source: file:yeast/RAD57/RAD57-deep-research-sgd.md "stimulates strand exchange by stabilizing the binding of Rad51p to single-stranded DNA"]

## What it does to a Rad51 filament: chaperone, not co-filament

The 2011 Nature paper reported that the heterodimer joins the Rad51-ssDNA filament and makes it
resistant to the Srs2 antirecombinase by blocking Srs2's progress along the DNA.

[source: PMID:22020281 "The Rad51-Rad55-Rad57 co-filament resists disruption by the Srs2 antirecombinase by blocking Srs2 translocation, involving a direct protein interaction between Rad55-Rad57 and Srs2"]

Single-molecule imaging of the same proteins a decade later replaced that mechanism. Rad55-Rad57
is not a component of the mature filament at all: it arrives in a short burst at the nucleation
stage and leaves, and when Srs2 does meet a residual complex it displaces it rather than stopping.

[source: PMID:33421364 "Rad55-Rad57 is not a stable co-component of the Rad51-ssDNA presynaptic complex but instead associates with Rad51-ssDNA complexes during a transient burst that coincides only with the earliest stages of Rad51 filament assembly"]

[source: PMID:33421364 "86% of ssDNA filaments had no detectable Rad55-Rad57 at these later time points"]

[source: PMID:33421364 "in all cases where Srs2 encountered Rad55-Rad57, it quickly removed or displaced the latter from the Rad51-ssDNA filaments, and in no instance was Srs2 translocation blocked by Rad55-Rad57"]

[source: PMID:33421364 "Rad55-Rad57 does not directly inhibit Srs2 translocase activity but, rather, counters Srs2 action by promoting rapid Rad51 filament re-assembly"]

What survives from 2011 is the outcome (a more stable filament, and genetic antagonism with Srs2)
rather than the roadblock mechanism. The *srs2* suppression is the cleanest genetic statement of
the antagonism, and it was measured on *rad57* as well as *rad55*:

[source: PMID:22020281 "a complete suppression of the ionizing radiation sensitivity of rad55 or rad57 mutants by concomitant deletion of SRS2"]

The quantitative effect on assembly:

[source: PMID:33421364 "Rad55-Rad57 strongly stimulates the rate of Rad51 filament assembly at physiological ratios of Rad51 to Rad55-Rad57 and also leads to more extensive coverage of ssDNA by Rad51"]

And the negative result that matters for the DNA-binding rows — the physiological substrate is not
naked or RPA-coated DNA but the Rad51 nucleation intermediate:

[source: PMID:33421364 "Rad55-Rad57 did not bind the RPA-ssDNA complexes"]

[source: PMID:22020281 "Rad55-Rad57 alone binds to DNA under these conditions"]

## The one thing that is specific to Rad57 rather than to the pair

Almost everything above is a property of the heterodimer. The published asymmetry between the two
subunits is in the nucleotide site: the Walker A lysine of Rad55 (K49) is required in vivo, and the
equivalent Rad57 lysine (K131, inside the P-loop UniProt places at residues 125-132) is not.

[source: PMID:33421364 "cells expressing the ATP hydrolysis-deficient mutants Rad55-K49R or -K49A are sensitized to IR, whereas cells that express the equivalent ATP hydrolysis-deficient rad57 mutants are not"]

[source: PMID:33421364 "expression of Rad57-K131R conferred IR resistance similar to the corresponding wild-type complex"]

[source: PMID:33421364 "There was no defect in the turnover of the Rad57-K131R complex"]

So Rad57 contributes the fold and the dimer interface; the nucleotide turnover that releases the
complex from the filament is Rad55's job. The review keeps GO:0005524 ATP binding on this gene,
but as non-core rather than as an accepted core property, and that is the one place where it
differs deliberately from the parallel RAD55 review.

## Meiosis

In meiosis the requirement is absolute, where in mitotic cells Rad52 can partly substitute. This
is the basis of the GO:0000707 IMP row.

[source: PMID:9679065 "DSBs are not sufficient for the appearance of Rad51 foci; Rad52, Rad55, and Rad57 are also required"]

[source: PMID:11459983 "In meiosis, both Rad52 and Rad55/57 are required, whereas either Rad52 or Rad55/57 is sufficient to promote assembly of Rad51 in irradiated mitotic cells"]

Rad57 also turned up in the Zip3 two-hybrid network, which is the source of the one protein-binding
row whose partner is not Rad55:

[source: PMID:10943844 "Zip3 interacts with a number of gene products involved in meiotic recombination, including proteins that act at both early (Mre11, Rad51, and Rad57) and late (Msh4 and Msh5) steps in the exchange process."]

## The second arm: error-free bypass of replication-blocking lesions

This is a genuinely separate biological role, not a spillover from break repair. Epistasis places
Rad55-Rad57 in the error-free damage-tolerance pathway with the Shu complex, downstream of PCNA
polyubiquitination, and losing it sends lesions down the mutagenic translesion route.

[source: PMID:24339919 "Hence, the Rad55–Rad57 complex acts in an error-free lesion bypass pathway whose inactivation channels lesions to the error-prone TLS pathway"]

[source: PMID:24339919 "neither rad55 (lane 5), rad57 (lane 6) nor csm2 (lane 7) or psy3 (lane 8) affects PCNA ubiquitination"]

[source: PMID:24339919 "the Rad55-Rad57 complex is also involved in double-strand break repair"]

[source: PMID:36749784 "the Rad55-Rad57 complex is essential to promote Rad51 filament stability on single-strand DNA gaps"]

## Telomeres

*rad57* is required for the type I route by which a telomerase-null cell survives, which is
Rad51-dependent recombination in the subtelomeric repeats. Real, but a context in which the same
mediator activity is used rather than a distinct function.

[source: PMID:11238918 "Mutations in RAD51, RAD54, and RAD57 had the converse affect: they eliminated the ability of cells to generate type I survivors in a tlc1 strain"]

## Reading the PANTHER tree

`RAD57-phylo.yaml` makes the IBA problem concrete. All seven IBA rows hang off one PAINT node,
PTN001415033, a duplication node placed after Archaea-Eukaryota and before Eukaryota — that is,
*ancestral to the split between the recombinases and the paralogues*. RAD57 sits 11 steps below it
in PTHR22942:SF66, a 22-leaf clade that corresponds to the XRCC3-like paralogues (UniProt's own
domain calls for this entry are `cd19491 XRCC3` and `IPR047348 XRCC3-like_C`), on a branch
(PTN008376479) that none of the recombinase seeds shares.

The rows split cleanly by what seeds the node:

- **Seeded only by Rad51/Dmc1 orthologs** (human RAD51 Q06609, mouse Rad51, human DMC1 Q14565,
  yeast RAD51, yeast DMC1, *S. pombe* rhp51/dmc1, ...), every one of them a paralogue of RAD57 by
  the tree and none on RAD57's branch: GO:0000150 strand exchange activity, GO:0042148 strand
  invasion, GO:0003690 double-stranded DNA binding, GO:0003697 single-stranded DNA binding,
  GO:0008094 ATP-dependent activity acting on DNA. These assert recombinase properties at a node
  that predates the paralogues, and the biochemistry above contradicts the two catalytic ones
  outright.
- **Seeded by RAD57 itself and/or a one-to-one ortholog**: GO:0000730 DNA recombinase assembly
  (self-seed, plus *S. pombe* SPAC20H4.07 = rlp1, a one-to-one ortholog that shares RAD57's own
  branch below the node) and GO:0006312 mitotic recombination (self-seed). These are sound, and
  RAD57 appearing in its own WITH/FROM is the expected marker that experimental grounding exists on
  the target, not circularity.

Note that PANTHER files RAD55 and RAD57 in different families (RAD55 in PTHR46239, RAD57 in
PTHR22942), so the two reviews quote different trees even though the biology is one complex.

## Decisions taken in the review

| Row | Action | One-line reason |
| --- | --- | --- |
| GO:0000150 strand exchange activity (IBA) | REMOVE | The complex forms no filament and exchanges no strands; the node's seeds are the recombinases themselves |
| GO:0042148 strand invasion (IBA) | MARK_AS_OVER_ANNOTATED | It has left the filament before invasion; no other yeast mediator, including RAD55, carries this term |
| GO:0003690 double-stranded DNA binding (IBA) | MARK_AS_OVER_ANNOTATED | Duplex binding has never been tested on the yeast complex; propagated from the recombinases |
| GO:0003697 single-stranded DNA binding (IBA) | KEEP_AS_NON_CORE | The complex does shift ssDNA on its own, but its working substrate is the Rad51 nucleation intermediate |
| GO:0008094 ATP-dependent activity on DNA (IBA, ISS) | REMOVE | No ATP-driven activity that modifies DNA; ATPase is weak and DNA-independent |
| GO:0140664 ATP-dependent DNA damage sensor (IEA) | REMOVE | Not recruited by lesions and initiates no signalling |
| GO:0000730 / GO:0000707 recombinase assembly | ACCEPT | The core function, with mutant and single-molecule evidence |
| GO:0033065 Rad51C-XRCC3 complex | ACCEPT | Rad57 is the XRCC3-like subunit; the term's synonyms include Rad55-Rad57 complex |
| GO:0042275 error-free postreplication repair | ACCEPT | Second arm, established by epistasis and the Csm2-Rad55 contact |
| GO:1903112 positive regulation of SSB repair via HR | MODIFY → GO:1905168 | Everything measured in the cited paper is double-strand breaks |
| GO:0000722 telomere maintenance via recombination | KEEP_AS_NON_CORE | Real, but the same mediator activity in a telomeric context |
| GO:0140619 DNA strand exchange activator activity | NEW (`contributes_to`) | GOA gives this gene no molecular function that says what it does; taken over the sibling GO:0120230 because strand exchange is what the assays measure |

The comparator check behind the GO:0042148 call (QuickGO, *S. cerevisiae*, term plus descendants):
RAD51, DMC1 and SNF2 carry it; RAD52, RAD54, RDH54, the Shu subunits and RAD55 — every mediator —
do not. Hop2-Mnd1 carries a meiotic descendant, but that complex captures the donor duplex itself.
The same query for GO:0030491 heteroduplex formation returns RAD51, RAD54, RDH54, RAD55, RAD57 and
all three RPA subunits, so GO clearly does annotate the reconstituted reaction's necessary
components to that term, which is why the heteroduplex row is kept (non-core) while the strand
invasion row is not.
