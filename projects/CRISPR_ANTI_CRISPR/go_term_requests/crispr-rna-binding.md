---
title: "GO term request: CRISPR RNA binding (from the AcrF8 'CRISPR RNA binding anti-CRISPR activity' draft)"
autolink_gene_symbols: false
---

# GO new term request (draft): CRISPR RNA binding

Draft for the geneontology/go-ontology new-term-request template. **Not filed.** This request **restructures**
the single draft in `genes/BPZF4/AcrF8`, whose proposed label was "CRISPR RNA binding anti-CRISPR activity".

- **Label:** CRISPR RNA binding
- **Aspect:** molecular_function
- **Definition:** Binding to a CRISPR RNA (crRNA), the mature guide RNA processed from a CRISPR array
  transcript that directs a CRISPR-Cas effector or surveillance complex to a complementary nucleic acid
  target.
- **Definition references:** PMID:32170016
- **Parent(s) (is_a):** GO:0003723 RNA binding
- **Synonyms:** crRNA binding (EXACT)
- **Cross-references:** CHEBI:134528 (CRISPR RNA)
- **Example gene products:** UniProtKB:H9C181 (AcrF8, *Pectobacterium* phage ZF40 — binds the crRNA within
  the type I-F Csy complex); the Cas5/Cas7/Cas6 subunits of class 1 surveillance complexes, which bind the
  crRNA backbone directly (UniProtKB:Q46897, UniProtKB:Q46898, UniProtKB:Q46899, UniProtKB:Q02MM1,
  UniProtKB:Q02MM2)

## Why this is proposed as a ligand term rather than as drafted

The AcrF8 draft asks for "CRISPR RNA binding anti-CRISPR activity", a label that bundles a ligand with an
activity. GO does not name terms that way, and the bundle is also not needed: the two halves of the claim
have separate homes.

- **The inhibition** is [CRISPR-Cas surveillance complex inhibitor activity](crispr-cas-surveillance-complex-inhibitor.md),
  which AcrF8 satisfies — it blocks target engagement by the Csy complex.
- **The distinguishing mechanism** is that AcrF8 contacts the crRNA itself rather than only Cas subunits,
  and that is a ligand statement. With a `CRISPR RNA binding` term, AcrF8's mechanism is expressible as the
  conjunction of the two annotations, which is exactly the distinction the draft wanted to record.

Splitting it this way also makes the term useful beyond counter-defence: the Cas5, Cas7 and Cas6 subunits of
every class 1 surveillance complex bind the crRNA directly, and GO has nothing for them to say it with.
Checked against the five subunits' own GOA files in this repository:

| Subunit | Accession | RNA-binding rows in GOA |
|---|---|---|
| CasE / Cas6e | Q46897 | `GO:0003723` RNA binding (IDA) |
| CasD / Cas5 | Q46898 | `GO:0003723` (IDA, IEA); `GO:0071667` DNA/RNA hybrid binding (IDA) |
| CasC / Cas7 | Q46899 | `GO:0003723` (IDA); `GO:0071667` (IDA) |
| Csy3 / Cas7f | Q02MM1 | **none** — the only function row is `GO:0005515` protein binding |
| Cas6f | Q02MM2 | **none** — `GO:0004519` endonuclease activity (IEA) and `GO:0005515` |

So the real state is a stronger argument than "only `GO:0003723` or `GO:0003727`": two of the five carry no
RNA-binding term at all despite being structural crRNA-binding subunits, `GO:0003727` single-stranded RNA
binding is on none of them, and where something is recorded it is either the top-level ligand term or
`GO:0071667`, which names the R-loop product of target engagement rather than the guide the subunit holds.
Nothing in GOA currently distinguishes "binds the guide" from "binds RNA".

## What is *not* requested

A separate "anti-CRISPR activity" grouping term. The process `GO:0098672` symbiont-mediated suppression of
host CRISPR-cas system already groups these proteins, and the molecular-function side is better served by
naming the mechanism (complex inhibition, nucleic acid mimicry, nuclease sequestration, ring nuclease) than
by a grouping term whose only content is "against CRISPR".

## References

- PMID:32170016 — [source: PMID:32170016 "The distance between the residues T29, I31, A32, N33 of AcrF8 and the nucleobases of three nucleotides (U[+21], U[+22], G[+23]) of crRNA is less than 4 Å, which is close enough to form multiple hydrogen bonds and nonbonded interactions"]

## Drafted in

`genes/BPZF4/AcrF8`, as `CRISPR RNA binding anti-CRISPR activity` with no proposed parent. If GO accepts the
split, that review's `proposed_new_terms` entry should be replaced by the two annotations; that is a curation
follow-up listed on the index page.
