---
title: "GO term request: CRISPR-Cas surveillance complex inhibitor activity"
autolink_gene_symbols: false
---

# GO new term request (draft): CRISPR-Cas surveillance complex inhibitor activity

Draft for the geneontology/go-ontology new-term-request template. **Not filed.** Consolidated from two
drafts (`genes/9CAUD/DMS3-30`, `genes/9CAUD/JBD30_035`) whose definitions **conflicted**; the conflict and
its resolution are recorded below.

- **Label:** CRISPR-Cas surveillance complex inhibitor activity
- **Aspect:** molecular_function
- **Definition:** Binds a CRISPR RNA-guided surveillance complex, or a subunit of such a complex, and
  prevents the complex from recognising or engaging its nucleic acid target, thereby inhibiting
  CRISPR-Cas-mediated immunity. Includes anti-CRISPR proteins that occlude the target-nucleic-acid path on
  the complex sterically and those that prevent target engagement by other means. Excludes inhibitors acting
  on a separate nuclease or helicase that the complex recruits.
- **Definition references:** PMID:26416740, PMID:28340349, PMID:39541974
- **Parent(s) (is_a):** GO:0140678 molecular function inhibitor activity
- **Synonyms:** anti-CRISPR activity (BROAD); Cascade inhibitor activity (NARROW); Csy complex inhibitor activity (NARROW)
- **Children requested alongside:** [CRISPR RNA binding](crispr-rna-binding.md) is the companion ligand
  term for the AcrF8 subclass, which inhibits by contacting the crRNA rather than only the Cas subunits
- **Cross-references:** none
- **Example gene products:** UniProtKB:A0SMP0 (DMS3-30 / AcrIE3, *Pseudomonas* phage DMS3; binds Cas8e);
  UniProtKB:L7P7M1 (JBD30_035 / AcrIF1, *Pseudomonas* phage JBD30; binds the Cas7f backbone);
  UniProtKB:H9C181 (AcrF8, *Pectobacterium* phage ZF40)

## Why the term is needed

GO has a biological-process term for anti-CRISPR action (`GO:0098672` symbiont-mediated suppression of host
CRISPR-cas system) but no molecular-function term for the activity that carries it out, so the molecular
layer of a whole well-characterised protein class is unrepresentable and the existing process rows cannot be
grounded in a mechanism. A QuickGO ontology search for "CRISPR" returns only biological-process terms
(re-checked 2026-12-22).

`GO:0140721` nuclease inhibitor activity is a poor fit for this class. In a type I system the nuclease is
Cas3, whereas these proteins bind a *surveillance complex* subunit and block target recognition upstream of
Cas3 recruitment; and in GOA `GO:0140721` and its children are in practice occupied by ribonuclease
inhibitors of the RraA/RraB type. Keeping the two mechanistic classes of anti-CRISPR distinguishable is part
of the point of the request: inhibitors that do block catalysis, such as AcrIIA5 on Cas9, are already served
by `GO:0140721`.

## The conflict between the two drafts, and how it is resolved here

| | `genes/9CAUD/DMS3-30` (AcrIE3) | `genes/9CAUD/JBD30_035` (AcrIF1) |
|---|---|---|
| Recruited-nuclease inhibitors | **included** ("or no longer recruits the effector nuclease") | **excluded** explicitly |
| Proposed parent | `GO:0140678` | *none given* |

The two cannot both stand. This draft **adopts the narrower JBD30_035 scope** — inhibition of the complex's
own recognition and engagement, excluding inhibitors of a recruited nuclease — for three reasons:

1. GO already serves the recruited-nuclease case. AcrIF3-family proteins sequester Cas3, and
   `GO:0140311` protein sequestering activity (with `GO:0140721` where catalysis is blocked) expresses that
   without a new term.
2. The exemplar that motivated the broader wording does not need it. AcrIE3 "selectively binds to the Cas8e
   subunit of the Cascade complex" and "interacts with the protospacer adjacent motif (PAM) recognition site
   in Cas8e", which is target recognition on the complex itself — inside the narrow definition.
3. A definition that spans both the complex and the enzymes it recruits would be a definition of
   "anti-CRISPR" in general, which is the process term `GO:0098672`, not a molecular function.

The missing parent on the JBD30_035 draft is supplied from the DMS3-30 draft: `GO:0140678`.

## References

- PMID:26416740 — [source: PMID:26416740 "Two block the DNA-binding activity of the CRISPR-Cas complex, yet do this by interacting with different protein subunits, and using steric or non-steric modes of inhibition."]
- PMID:28340349 — [source: PMID:28340349 "AcrF1 binds to the Cas7f backbone and prevents target binding"]
- PMID:39541974 — [source: PMID:39541974 "Our results reveal that AcrIE3 selectively binds to the Cas8e subunit of the Cascade complex."]; [source: PMID:39541974 "Through extensive mutational analyses, we show that AcrIE3 interacts with the protospacer adjacent motif (PAM) recognition site in Cas8e through its negatively charged surface residues."]

## Drafted in

`genes/9CAUD/DMS3-30`, `genes/9CAUD/JBD30_035`. **Both reviews now carry the reconciled definition
verbatim, and the JBD30_035 draft has the parent** (2026-12-30). Each review's `justification` records which
side of the conflict it was on and why the other side needs no term, so the reconciliation is auditable from
the gene reviews and not only from this page.
