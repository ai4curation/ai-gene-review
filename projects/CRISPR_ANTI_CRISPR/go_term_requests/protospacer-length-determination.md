---
title: "GO term request: protospacer length determination activity"
autolink_gene_symbols: false
---

# GO new term request (draft): protospacer length determination activity

Draft for the geneontology/go-ontology new-term-request template. **Not filed.** From one draft
(`genes/ECOLI/ygbF`, Cas2). This is the weakest-grounded request in the set and the one most likely to need
reframing before filing; the open questions are listed below rather than papered over.

- **Label:** protospacer length determination activity
- **Aspect:** molecular_function
- **Definition:** A molecular function by which a protein or protein assembly selects a double-stranded
  nucleic acid fragment of a defined length by presenting a binding surface of fixed dimensions, such that
  only fragments matching that span are productively engaged, thereby setting the length of the product
  incorporated downstream.
- **Definition references:** PMID:26503043
- **Parent(s) (is_a):** *not settled.* `GO:0003690` double-stranded DNA binding is the closest existing
  grouping and is proposed here as a candidate; the drafted entry gives no parent at all. See *Open questions*.
- **Synonyms:** molecular ruler activity (BROAD)
- **Cross-references:** none
- **Example gene products:** the Cas1–Cas2 assembly of *Escherichia coli* K-12 — UniProtKB:P45956 (Cas2 /
  YgbF) and UniProtKB:Q46896 (Cas1 / YgbT), each carrying it as `contributes_to`

## Why the term is proposed

The behaviour that distinguishes Cas2 from a generic subunit, and the Cas1–Cas2 complex from Cas1 alone, is
dimensional: the bridged surface accepts a 23 bp duplex with short 3' single-stranded extensions and thereby
fixes the 33 bp spacer length that defines this CRISPR system's architecture. Spacer length is the parameter
that makes crRNAs interchangeable across the whole pathway, and the entity that sets it currently cannot be
annotated for doing so.

Cas2's bridging role *is* expressible, as `GO:0030674` protein-macromolecule adaptor activity, and the Cas2
review asserts it. The gap is only the measurement, about which `GO:0030674` says nothing.

The concept is not CRISPR-specific: length-measuring assemblies recur in nucleic-acid processing, and a term
pitched at the assembly would serve them too.

## Open questions for GO

1. **Is this a molecular function at all, or a property of a binding site?** "Selects fragments of a defined
   length" is a specificity statement about a binding activity rather than a distinct activity, and GO
   generally records substrate specificity in the term label of the binding or catalytic function rather than
   as a separate function. A plausible alternative outcome is no new term, with the measurement recorded in
   the definition of a `contributes_to` annotation or as an annotation comment.
2. **If it is a function, what is its parent?** `GO:0003690` double-stranded DNA binding fits the
   *Escherichia coli* case but would wrongly narrow a term intended to cover RNA-measuring assemblies;
   `GO:0003676` nucleic acid binding is safe but says even less. The drafted entry declined to choose, which
   is the honest position and the reason this request is marked *needs reframing* on the index page.

## Separate curation issue recorded with the gap

The Cas2 module knowledge gap also records a UniProt problem, which is not an ontology request and should go
to UniProt rather than to GO: Cas2's UniProt name records an endoribonuclease activity that rests on archaeal
homologues with no assay on the *E. coli* protein, and which UniProt itself concedes is not required for
acquisition. GOA carries no nuclease row for P45956, so nothing propagates today, but the name should be
qualified before it does.

## References

- PMID:26503043 — [source: PMID:26503043 "Our results uncover the structural basis for foreign DNA capture and the mechanism by which Cas1-Cas2 functions as a molecular ruler to dictate the sequence architecture of CRISPR loci."]; [source: PMID:26503043 "Importantly, however, optimal substrates include a central 23 base pair helical region flanked by five single-stranded nucleotides on each 3′ end."]; [source: PMID:26503043 "Reverse charge mutations of Cas1 R41 and Cas2 R16 and R78 drastically reduce spacer acquisition in vivo, whereas the Cas2 R77E mutant functions similar to wild-type (WT) Cas2"]

## Drafted in

`genes/ECOLI/ygbF`, as `protospacer length determination activity` with no proposed parent. Recorded as an
`ONTOLOGY`+`CURATION` knowledge gap with status `OPEN` in `modules/crispr_cas_adaptive_immunity.yaml`.
