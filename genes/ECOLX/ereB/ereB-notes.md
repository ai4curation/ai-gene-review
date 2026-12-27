# ereB notes

## 2026-06-13 AMR GO-gap review

Selected because EreB has a simple, high-value enzyme mechanism but GOA only contained high-level antibiotic response. UniProt P05789 names EreB as "Erythromycin esterase type II" and states that it confers resistance by hydrolyzing the lactone ring of erythromycin [file:genes/ECOLX/ereB/ereB-uniprot.txt]. The original sequence paper reports that ereB confers high-level erythromycin resistance by inactivation in E. coli and that the data indicated ereB encodes an erythromycin esterase [PMID:3523438].

The broad parent `GO:0052689` carboxylic ester hydrolase activity is present in the UniProt flat file but not in the fetched GOA TSV. It is acceptable as an interim MF, but the AMR mechanism is macrolide lactone hydrolysis. The AMR mapping file records `ARO:3000320` macrolide esterase as `sssom:NoTermFound` [file:projects/ANTIMICROBIAL_RESISTANCE/aro2go.sssom.yaml]. The review proposes `erythromycin esterase activity`; scope may need expert choice between erythromycin-specific and broader macrolide lactone esterase.

## Deep research (2026-12-27)

`just deep-research-claude-code ECOLX ereB` was run for this gene and its report is committed verbatim as
`ereB-deep-research-claude-code.md`. It is cited as a `references` entry with quoted findings and a
`reference_review`, and from `core_functions.supported_by`. It is recorded as **corroboration**, not as
a primary source: its account agrees with the primary literature — and, more usefully, it surfaced a paper the earlier
draft had missed.

**The paper it found: PMID:33741980** (Zieliński et al., *Nat Commun* 2021), now cited directly and with
its full text cached. This is the structural paper for the Ere family and it changes several things:

- The family is classified as **metal-independent hydrolases**, from the first three-dimensional
  structures of an erythromycin esterase.
- **The structures are of EreC, not EreB**, so the mechanism is a family-level proposal rather than a
  structure of this protein. That distinction is recorded in the `reference_review`.
- But **the substrate panel was run on purified EreB**, so this *is* direct measurement on this enzyme:
  *"It was determined that EreB and EreD are unable to use any of the tested 16-membered species as
  substrates"*. EreB degrades 14-membered macrolides and the 15-membered azithromycin, but not the
  16-membered ones, not telithromycin, and not tulathromycin.
- **EreB sits in the distant half of the family** — EreA and EreC are >90 % identical to each other,
  while EreB and EreD share no more than 25.4 % identity with them.

**Consequent change to the proposed term.** The draft proposed *erythromycin esterase activity*. It is
now **macrolide esterase activity**, matching the project's own term-request draft
(`go_term_requests/erythromycin-esterase.md`, label "macrolide esterase activity"), with the per-enzyme
spectrum recorded in prose instead: a term narrower than the family would not fit EreA/EreC, and a term
named for erythromycin alone understates what EreB does to azithromycin.

The report is also candid that the steady-state constants from Morar et al. 2012 are paywalled and that
a 2022 applied study's kcat is for an **immobilised** preparation and should not be read as the native
constant. This review asserts neither.
