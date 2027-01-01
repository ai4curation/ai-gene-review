# tetX notes

## 2026-06-13 AMR GO-gap review

Selected as a high-value unmapped ARO function because TetX is not merely a generic monooxygenase: it is a tetracycline destructase. UniProt Q06DK7 names the enzyme as TetX monooxygenase, gives EC 1.14.13.231, and records the reaction [source: file:genes/SPHSM/tetX/tetX-uniprot.txt "tetracycline + NADPH + O2 + H(+) = 11a-hydroxytetracycline"]. The primary PM2-P1-29 paper reports that tet(X) [source: PMID:19187139 "encodes for a NADP-dependent monooxygenase that requires oxygen to degrade tetracycline"], and that the strain transformed tetracycline relative to killed controls. A later heterologous-host paper states that [source: PMID:26038239 "TetX is a flavin-dependent monooxygenase"], and reports metabolites formed after TetX transformation of tetracycline.

GOA has only the broad `GO:0004497` monooxygenase activity plus cofactor/location/high-level antibiotic-response terms. The AMR mapping file records `ARO:3000036` as `sssom:NoTermFound` because GO has no TetX/tetracycline-destructase molecular-function term [file:projects/ANTIMICROBIAL_RESISTANCE/aro2go.sssom.yaml]. The review therefore accepts the broad monooxygenase term but proposes a specific `tetracycline 11a-monooxygenase activity` term.

## Deep research (2026-12-27)

`just deep-research-claude-code SPHSM tetX` was run for this gene and its report is committed verbatim as
`tetX-deep-research-claude-code.md`. It is cited as a `references` entry with quoted findings and a
`reference_review`, and from `core_functions.supported_by`. It is recorded as **corroboration**, not as
a primary source: its account of the reaction agrees with the curated `CC CATALYTIC ACTIVITY` statement on the entry and
with the primary papers already cited.

Two things in its favour. It performed **the identity check this gene actually needs** — ruling out the
"TeTx" tetanus-toxin fragment and the "TET" DNA demethylases that share letter strings with *tet(X)*.
And it states, unprompted, that the mechanism and structures come from close orthologs (*Bacteroides*
TetX2, and the clinical Tet(X3)/Tet(X4) variants) rather than from Q06DK7 itself — the same
evidence-transfer caveat this review records. It adds the mechanistic framing that the enzyme is a
*monomeric class A flavoprotein monooxygenase* which *regioselectively* hydroxylates at C11a.
