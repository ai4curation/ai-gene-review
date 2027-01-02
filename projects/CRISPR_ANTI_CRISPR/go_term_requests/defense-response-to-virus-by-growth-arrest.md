---
title: "GO term request: defense response to virus by growth arrest"
autolink_gene_symbols: false
---

# GO new term request (draft): defense response to virus by growth arrest

Draft for the geneontology/go-ontology new-term-request template. **Not filed.** Consolidated from two
identical drafts (`genes/LEPBD/cas13a`, `genes/LEPSD/cas13a`). This is the only biological-process request in
the set, and the only one whose scope is clearly larger than CRISPR.

- **Label:** defense response to virus by growth arrest
- **Aspect:** biological_process
- **Definition:** A defense response to virus in which the infected cell halts its own growth and enters a
  reversible non-growing state, so that the viral replication cycle cannot be completed. The invader is not
  cleared from the infected cell and the cell does not necessarily lyse; the protective output is realised at
  the level of the population, because an arrested cell continues to adsorb virions while producing no progeny.
- **Definition references:** PMID:31142834, PMID:27669025
- **Parent(s) (is_a):** GO:0051607 defense response to virus
- **Synonyms:** abortive infection (BROAD); defense response to virus by induction of host dormancy (EXACT);
  defense response to virus by dormancy (EXACT)
- **Cross-references:** none
- **Example gene products:** UniProtKB:C7NBY4 (Cas13a, *Leptotrichia buccalis*); UniProtKB:P0DOC6 (Cas13a,
  *Leptotrichia shahii*)

## Why the label is "growth arrest" and not "induction of host dormancy"

The two drafts proposed "defense response to virus by induction of host dormancy", which has been demoted to
an EXACT synonym. The term is annotated to the defending cell's *own* gene product — Cas13a, in the bacterium
— and in GO "host" is read relative to the organism of the annotated gene, as `GO:0098672`
symbiont-mediated suppression of host CRISPR-cas system uses it. "Induction of host dormancy" on a bacterial
gene therefore reads as that bacterium arresting the growth of something it infects, which is the phage's
point of view inverted into a host-side defense term. "Growth arrest" carries the same mechanism with no
perspective claim attached, so it is the better primary label; the dormancy wording is kept as a synonym
because it is the wording the abortive-infection literature uses.

The definition keeps "the infected cell halts its own growth", which says whose growth without needing the
host/symbiont frame at all.

## Why the term is needed

Type VI-A immunity does not work by destroying the invader. Target recognition licenses indiscriminate
cleavage of cellular transcripts, and it is that degradation, not clearance of the phage, that halts the
infection; trans-cleavage alone is sufficient to abort the infectious cycle. GO cannot express this, and
searching for "abortive infection" in GO returns nothing (OLS, 2026-12-22).

The nearest existing terms fail in three different ways:

- `GO:0051607` defense response to virus is correct but silent about the mechanism and about the fate of the
  infected cell. It is the right parent, not a substitute.
- `GO:0022611` dormancy process and its children descend from `GO:0032502` developmental process and describe
  a developmental programme, so applying them to phage-induced bacterial growth arrest would be a branch
  error rather than a stretch.
- `GO:0012501` programmed cell death is wrong because the arrest is reversible and the cell is not killed.

## Which entity performs the step

The participation test favours the term here, which is why it is proposed rather than only recorded as a gap:
Cas13a itself degrades the host transcripts, and the arrest follows directly from that degradation rather
than being executed by something else downstream.

## Scope beyond CRISPR

Abortive-infection defence by growth arrest is shared with toxin–antitoxin systems and other prokaryotic
defence systems, so the term should be written for the strategy rather than for type VI CRISPR. That is an
argument for filing it even though only two gene products are offered as examples here, and an argument
against naming CRISPR in the definition. Worth coordinating with
`projects/PROKARYOTIC_IMMUNITY_TERM_PREDICTION.md`, which touches the same territory from the defence-system
side; this draft makes no claim about which other systems qualify, since none has been checked here.

## References

- PMID:31142834 — [source: PMID:31142834 "Here we show that trans-cleavage of transcripts halts the growth of the host cell and is sufficient to abort the infectious cycle."]; [source: PMID:31142834 "we believe that the fundamental feature of type VI-A immunity is the dormancy of the host cell produced by the destruction of host transcripts. This is similar to other phage defense strategies known as abortive infection"]
- PMID:27669025 — [source: PMID:27669025 "the activation of C2c2 to cleave thousands of trans-RNAs for every target RNA detected enables potent signal amplification"]

## Drafted in

`genes/LEPBD/cas13a`, `genes/LEPSD/cas13a` — two identical `proposed_new_terms` entries.
