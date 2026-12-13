# LIG1 manual review notes

Deep research note: `just deep-research human LIG1 --provider perplexity` was attempted on
2026-12-03 but the local provider list only exposed `claude_code`, so this review was built
from the cached UniProt record, GOA rows, PANTHER 19 phylogenetic receipt, Reactome event
summaries, and the primary papers already cached or fetched with `just fetch-pmid`.

## Family scope

LIG1 is the DNA ligase I member of PANTHER family PTHR45674. The other reviewed human
Swiss-Prot member of the family is LIG3, which already has a review on `main`, so the
current family PR only needs the missing human LIG1 review.

## Curation synthesis

LIG1's core activity is ATP-dependent nick ligation on duplex DNA. PMID:19589734 directly
assays purified recombinant human LIG1 on nicked DNA substrates and compares it with LIG3
and LIG4, so the existing generic `GO:0003909` DNA ligase activity rows were refined to
`GO:0003910` DNA ligase (ATP) activity, which also matches UniProt EC 6.5.1.1.
PMID:15565146 provides structural support for the DNA-binding rows by placing the LIG1
DNA-binding domain around a nicked DNA substrate.

The nuclear replication/repair Reactome events all reduce to the same chemistry:
after flap removal or repair synthesis, LIG1 seals the remaining nick. Those rows support
Okazaki-fragment joining in lagging-strand replication, long-patch base-excision repair,
mismatch repair, nucleotide-excision repair, and single-strand annealing repair contexts.
The PANTHER IBA rows for DNA ligase (ATP) activity, nucleus, lagging-strand elongation,
and mitotic Okazaki-fragment processing agree with that reading and are kept.

PMID:9809069 is abstract-only in the local cache, but its abstract is enough for the
negated V(D)J recombination row: DNA ligase IV is essential for that pathway and LIG1
expression could not complement the LIG4-null defect. PMID:8696349 is also abstract-only;
it reports the mouse Lig1 fetal-liver erythropoiesis phenotype and recaps replication and
repair roles, but it does not make mouse Lig1 a direct anatomical-structure morphogenesis
factor. PMID:19336415 shows LIG1 co-pulldown with POLB in the base-excision repair complex;
that interaction is true, but the bare `GO:0005515` protein binding row was removed under
the protein-binding policy.

Reactome R-HSA-9858729 is a MITF-M-dependent transcriptional event in which LIG1 is the
target gene rather than a LIG1 protein DNA-repair reaction, but its protein output is in
the nucleoplasm and is therefore consistent with the `GO:0005654` row. The nucleoplasm
claim is also directly supported by the Human Protein Atlas LIG1 subcellular page and by
Reactome repair events in which LIG1 itself seals DNA nicks.

## Remaining expert questions

The most ambiguous existing rows are the repair-process umbrellas. LIG1 clearly executes
the ligation step in long-patch BER, MMR and NER, and the telomere C-strand event is just
lagging-strand synthesis at chromosome ends. Single-strand annealing is kept as a non-core
recombination context because the available Reactome text says that a DNA ligase, most
likely LIG1, ligates the remaining breaks after RAD52-mediated annealing.
An expert review could decide whether human cells require LIG1 for a specific SSA step or
whether LIG3 can fully substitute in that context.
