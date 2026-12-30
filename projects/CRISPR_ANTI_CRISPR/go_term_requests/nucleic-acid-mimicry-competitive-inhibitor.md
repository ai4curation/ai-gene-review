---
title: "GO term request: nucleic acid mimicry-based competitive inhibitor activity"
autolink_gene_symbols: false
---

# GO new term request (draft): nucleic acid mimicry-based competitive inhibitor activity

Draft for the geneontology/go-ontology new-term-request template. **Not filed.** Consolidated from three
identical drafts (`genes/9CAUD/acrIIA2`, `genes/LISMN/acrIIA4`, `genes/BPD31/orf30`).

- **Label:** nucleic acid mimicry-based competitive inhibitor activity
- **Aspect:** molecular_function
- **Definition:** A molecular function inhibitor activity in which a protein presents a surface whose shape
  and charge distribution imitate a nucleic acid and occupies its binding site on a target protein or
  protein-containing complex, thereby preventing engagement of the genuine nucleic acid ligand.
- **Definition references:** PMID:28448066, PMID:29497118, PMID:28340349, PMID:30606466
- **Parent(s) (is_a):** GO:0140678 molecular function inhibitor activity
- **Synonyms:** DNA mimic inhibitor activity (NARROW); nucleic acid mimicry (BROAD)
- **Cross-references:** none
- **Example gene products:** UniProtKB:A0A247D711 (AcrIIA4, *Listeria monocytogenes* prophage; mimics the
  PAM to occupy the PAM-interacting site of SpyCas9); UniProtKB:A0A059T5F6 (AcrIIA2, *Listeria* phage LP-101;
  occupies the target-DNA binding region of SpyCas9 through acidic surface residues); UniProtKB:Q6TM72
  (AcrF2/orf30, *Pseudomonas* phage D3112; double-stranded DNA mimic blocking Csy-complex target recognition)

## Why the term is needed

The term names the mechanism shared by three structurally unrelated proteins — AcrIF2, AcrIIA2 and AcrIIA4 —
that is not derivable from any existing term. Existing nuclease-inhibitor and generic
molecular-function-inhibitor terms describe the *outcome*, and ribonucleoprotein-complex binding describes
the *interaction*; neither records that the inhibitor works by looking like the substrate. That is the
property structural biologists report, the property that predicts which site is occupied, and the property
that makes these proteins convergent rather than homologous.

It is deliberately **not** CRISPR-scoped. Molecular mimicry of nucleic acid is a general inhibitory strategy,
and a term under `GO:0140678` can serve any protein shown to use it. Pairing it with
[CRISPR-Cas surveillance complex inhibitor activity](crispr-cas-surveillance-complex-inhibitor.md) is what
makes the anti-CRISPR cases fully expressible: the one says what is inhibited, the other how.

## What the definition deliberately does not imply

Carried verbatim from the drafts' justification: the term does not imply rapid reversibility, displacement
of pre-bound substrate, or a universal requirement for inhibitor molar excess. Occupancy depends on affinity,
assembly state and order of addition, and those vary between the exemplars.

## References

- PMID:28448066 — [source: PMID:28448066 "AcrIIA4 inhibits SpyCas9 activity by structurally mimicking the PAM to occupy the PAM-interacting site in the PAM-interacting domain, thereby blocking recognition of double-stranded DNA substrates by SpyCas9."]
- PMID:29497118 — [source: PMID:29497118 "It has been suggested that the negatively charged patches mimic the phosphate groups of nucleic acids that associate with the PAM interaction site of SpyCas9"]; [source: PMID:29497118 "which was also found in AcrF2 proteins inhibiting the subtype I-F effector complex"]
- PMID:28340349 — [source: PMID:28340349 "these results suggest that AcrF2 is a double-stranded DNA mimic that blocks target recognition by competing for a critical DNA binding site"]; [source: PMID:28340349 "we did noticed a pseudo-helical display of acidic residues on the surface of AcrF2 mimics the negative charge distribution on the helical backbone of a DNA duplex"]
- PMID:30606466 — [source: PMID:30606466 "phage-encoded AcrIIA2 appears to act as a DNA mimic that blocks subsequent dsDNA binding by virtue of its highly acidic residues, disabling bacterial Cas9 by competing with target dsDNA binding with a binding motif distinct from AcrIIA4"]

## Drafted in

`genes/9CAUD/acrIIA2`, `genes/LISMN/acrIIA4`, `genes/BPD31/orf30` — three `proposed_new_terms` entries
identical in label, definition, parent and justification.
