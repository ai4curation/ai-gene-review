# RAD54 (YGL163C, P32863) — curation notes

Budding-yeast *RAD54*, reviewed for the yeast DNA-repair/chromatin queue
(issue #3963, homologous-recombination arm, after RAD51/RAD52/XRS2).

## What the protein is

898-residue Snf2/Swi2-family dsDNA motor ATPase, the `RAD52` epistasis-group
accessory factor that works with the Rad51 recombinase. UniProt gives the
Walker A P-loop at 335–342 inside a helicase ATP-binding domain (322–504) plus a
helicase C-terminal domain (659–812), two predicted NLS motifs at 21–25 and
41–45, and family assignment to SNF2/RAD54
[source: file:yeast/RAD54/RAD54-uniprot.txt "Belongs to the SNF2/RAD54 helicase family"].
PANTHER puts it in PTHR45629 (SNF2/RAD54 FAMILY MEMBER), subfamily
PTHR45629:SF7, as a one-to-one ortholog of *S. pombe* rhp54, human RAD54L,
*Drosophila* okra and *C. elegans* rad-54
[file:yeast/RAD54/RAD54-phylo.yaml].

SGD's curated description summarises the consensus:
[source: file:yeast/RAD54/RAD54-deep-research-sgd.md "DNA-dependent ATPase that stimulates strand exchange; modifies the topology of double-stranded DNA; drives ATP-hydrolysis-dependent sequence alignment during homologous recombination"].

## Core activities, with provenance

**dsDNA-dependent ATPase / dsDNA translocase.** Rad54 was purified and shown to
have a dsDNA-stimulated ATPase and to bind Rad51
[source: PMID:9590697 "We find that Rad54 protein possesses a double-stranded DNA-dependent ATPase activity, and that it interacts with the Rad51 protein"].
UniProt records the Rhea reaction (RHEA:13065) with experimental evidence from
the 2020 single-molecule work.

**ATP-hydrolysis-driven change in duplex conformation.** Petukhova *et al.*
showed a linking-number change in a topoisomerase I-linked reaction that depends
on hydrolysis, not just binding
[source: PMID:10506208 "Rad54 dimer/oligomer alters the conformation of the DNA double helix in an ATP-dependent manner, as revealed by a change in the DNA linking number in a topoisomerase I-linked reaction"], and that the same ATPase is
needed in vivo
[source: PMID:10506208 "the Rad54 ATPase activity is shown to be required for biological function in vivo and for promoting Rad51-mediated homologous DNA pairing in vitro"]. The same paper is the source of the heteroduplex-formation
and DNA-geometric-change annotations.

**Motor-driven homology search.** Single-molecule imaging showed the
Rad51 presynaptic complex translocating along donor dsDNA, abolished in the
ATP-hydrolysis-dead K341R mutant
[source: PMID:32502392 "No evidence of translocation was observed for the ATP hydrolysis-deficient Rad54-K341R mutant"], switching the search mechanism
[source: PMID:32502392 "switches the search from the diffusion-based pathways characteristic of the basal HR machinery to an active process in which DNA sequences are aligned via an ATP-dependent molecular motor-driven mechanism"].
Tavares *et al.* reached the same place for synaptic-complex formation
"In vitro role of Rad54 in Rad51-ssDNA filament-dependent homology search and synaptic complexes formation" (PMID:31492866) (title).
UniProt K341 mutagenesis: "K->R: Complete loss of ability to support homology
search" [file:yeast/RAD54/RAD54-uniprot.txt].

**Rad51 removal from dsDNA.** Rad54 strips Rad51 from duplex DNA after strand
exchange, which is how the product is turned over
[source: PMID:12453424 "Here we show that Rad54 protein dissociates Rad51 from nucleoprotein filaments formed on dsDNA"].
This is a *GO gap*: yeast Srs2, the agent of the equivalent reaction on ssDNA,
carries `GO:1990986` DNA recombinase disassembly by IDA (PMID:12748644,
PMID:12748645), and human FIGNL1/FIRRM carry it by IDA; RAD54 carries nothing in
that branch. Comparator check run against the term id (21 experimental
annotations returned, so the query does return positives). Proposed as a NEW row.

**Nucleosome sliding.** Rad54 moves nucleosomes, stimulated by the Rad51
filament
[source: PMID:12577053 "Rad54 catalyzes bidirectional nucleosome redistribution by sliding nucleosomes along DNA"], which the authors read as protein clearing
ahead of the homology search
[source: PMID:12577053 "Rad54 facilitates chromatin remodeling and, perhaps more generally, protein clearing at the homology search step of genetic recombination"].
I considered proposing the matching MF term `GO:0140658` ATP-dependent
chromatin remodeler activity, and decided against it: among the SNF2-family
comparators queried, only SNF2 itself carries it, and human RAD54L — an
established nucleosome remodeler — does not. The absence looks like a
convention (the term is used for the dedicated remodeling complexes) rather than
a gap, so only the BP row `GO:0006338` is kept.

## Meiosis: where the IBA over-reaches

`GO:0007131` reciprocal meiotic recombination arrives as an IBA from PANTHER
node PTN001650063, seeded by *Drosophila* okra and *S. pombe* rhp54 — by the
tree, both one-to-one orthologs, and RAD54 sits inside the clade they span
[file:yeast/RAD54/RAD54-phylo.yaml]. The *S. cerevisiae*-specific literature
nevertheless separates the two jobs between the RAD54/RDH54 paralog pair:

- *RDH54/TID1* is the interhomolog and meiotic one
  [source: PMID:9409819 "The RDH54 gene is required for recombination, but only in a diploid"] [source: PMID:9409819 "The RDH54 gene is also required for meiosis as homozygous mutant diploids show very poor sporulation and reduced spore viability"].
- *RAD54* is the sister-chromatid one
  [source: PMID:10228176 "the recombinational repair gene RAD54 is required primarily for sister chromatid-based repair"], and its deletion leaves meiosis largely
  alone
  [source: PMID:10228176 "Deletion of RAD54 in S.cerevisiae results in a phenotype similar to that found in mammalian cells, namely impaired DNA repair and reduced recombination during mitotic growth, with no apparent effect on meiosis"].

Rad54 is not meiotically inert — the two are described as partially redundant
accessory factors
[source: PMID:12702674 "Two partially redundant proteins, Rad54 and Tid1/Rdh54, act as recombinase accessory factors"], and extra *RAD54* copies partially suppress
*dmc1* [source: PMID:12702674 "these defects can be partially suppressed by increasing the copy number of RAD54"]. So the term is not false, but `involved_in
reciprocal meiotic recombination` overstates it for this species:
`MARK_AS_OVER_ANNOTATED`, not `REMOVE`.

## Other rows

- **Nucleus** (IBA is_active_in, IEA SubCell, HDA, IMP). Correct and core; two
  predicted NLS motifs, and HR substrates are nuclear. The IMP row
  (PMID:12399378) is an atypical evidence code for a localisation claim — that
  paper is a *top3* suppressor screen — but the claim itself is not in doubt, so
  per the "do not overrule curators" rule it is accepted and the oddity is noted
  in `reference_review` rather than asserted as a defect.
- **Cytoplasm** (HDA, PMID:22842922). From a genome-wide GFP localisation screen
  that scores whole-cell images; the cached full text does not discuss Rad54
  individually, and no cytoplasmic function is known. Cytoplasm is never a core
  location in a eukaryote (`projects/CYTOPLASM.md`), and nucleus does not entail
  it, so it is kept as non-core rather than relabelled.
- **Zinc ion binding** (RCA, PMID:30358795). From a bioinformatic zinc-proteome
  prediction ("The yeast zinc proteome of 582 known or potential zinc-binding
  proteins was identified using a bioinformatics analysis that combined global
  domain searches with local motif searches"). UniProt carries the Zinc and
  Metal-binding keywords but lists **no** zinc `BINDING` feature, and no paper
  assays zinc in Rad54. Over-annotation.
- **GO:0016817** hydrolase acting on acid anhydrides (IEA, IPR013967). True but
  entailed by `GO:0016887`, which this review accepts on EXP evidence.
- **Protein binding with Rad51** (IPI ×2). Removed under the project's
  protein-binding policy; the interaction itself is real and is carried by the
  translocase/heteroduplex rows and by UniProt's SUBUNIT text.

## Open questions

- Rad54 is a homohexamer "By similarity" only (ECO:0000250 from *Xenopus*
  Q7ZV09); the oligomeric state of the yeast protein on DNA is reported as
  "monomeric in solution, but forms a dimer/oligomer on DNA" [PMID:10506208].
  No `in_complex` term is asserted here.
- Whether the nucleosome-sliding activity is used in vivo, as opposed to being a
  property of the motor, is not settled by the cited work.
