# Notes: strB

UniProt accession: O84956 (unreviewed, TrEMBL; **PE 4, predicted**; no FUNCTION comment).
Source organism: *Pseudomonas aeruginosa*.
CARD/ARO: `ARO:3002660` APH(6)-Id; mechanism `ARO:0001004` antibiotic inactivation.

## Identity

The accession's only literature reference is the OXA-20 β-lactamase paper [PMID:9687410], in which
*strB* appears merely as a co-resident gene of the sequenced integron — it is not characterised
there. Identity therefore rests on two independent curated assignments: the NCBIfam model
[source: file:genes/PSEAI/strB/strB-uniprot.txt "DR   NCBIfam; NF012171; APH_6; 1."] and CARD
[source: file:genes/PSEAI/strB/strB-uniprot.txt "DR   CARD; ARO:3002660; APH(6)-Id; ARO:0001004; antibiotic inactivation."],
plus the submitted protein name "Streptomycin resistance protein B". APH(6) enzymes phosphorylate
streptomycin at the 6-OH of the streptidine ring; in the classical *strA-strB* cassette the partner
*strA* is APH(3'')-Ib, which phosphorylates a different hydroxyl of the same drug.

## Curation decisions (2026-12-24)

**`GO:0016773` → `GO:0050300`.** The existing GOA molecular function is the generic
"phosphotransferase activity, alcohol group as acceptor" from InterPro:IPR006748. GO already has the
exact term: `GO:0050300` **aminoglycoside 6-kinase activity**, EC 2.7.1.72, RHEA:22268, defined as
"ATP + streptomycin = ADP + 2 H+ + streptomycin 6-phosphate", and an `is_a` descendant of the
existing term. This is a real specificity gain that needs **no new GO term** — and it is more
specific than the `GO:0034071` the ARO→GO mapping projects, which the earlier draft had proposed.
The refinement is a *membership* argument (curated NCBIfam APH_6 + CARD), not enzymology on this
protein, which has none; the review says so in `reason` rather than dressing it up.

**`GO:0019748` secondary metabolic process → `REMOVE` + `source_defects`.** IPR006748
(aminoglycoside/hydroxyurea antibiotic resistance kinase) contains *both* the streptomycin 6-kinases
that streptomycin-**producing** actinomycetes use for self-protection, for which a
secondary-metabolism term is reasonable, *and* the acquired APH(6) resistance kinases on plasmids and
integrons in non-producing Gram-negative pathogens, for which it is not. *P. aeruginosa* synthesises
no streptomycin, and phosphorylating an incoming drug to detoxify it is not secondary metabolism.
Recorded as a `WRONG_TERM` / `SCOPE_OVER_REACH` defect against INTERPRO with confidence `PROBABLE`
(not `CONFIRMED`): the judgement rests on the family's composition and the host's biology rather than
on a statement in the InterPro entry itself. The MF half of the same mapping is sound and merely
too general.

**`GO:0046677` added as `NEW` (ISS).** Absent from GOA for O84956 — confirmed by the comparator check
below. Evidence code is ISS, not IMP/IDA: nothing has been assayed on this protein, and the claim is
transferred from characterised APH(6) members on the strength of the curated family assignment.

**Removed:** the earlier draft's duplicate `NEW GO:0034071` row (the MODIFY above now carries the MF)
and its `MODIFY GO:0019748 → GO:0046677`, which treated a cross-aspect correction as a refinement
between terms that stand in no ancestor relationship.

## Comparator check for `GO:0046677` response to antibiotic (2026-12-24)

Run against the QuickGO annotation search **by GO term id**, as `CLAUDE.md` requires, with the
positive control checked first: `goId=GO:0046677` alone returns 128,458 annotations and the first
hit is `ampC` (a beta-lactamase) `involved_in`, so the query shape does return positives and a
negative from it can be trusted.

Same-role comparators, drug-inactivating or target-modifying resistance enzymes, queried as
`goId=GO:0046677&geneProductId=UniProtKB:<acc>`:

| accession | enzyme | GO:0046677 |
|---|---|---|
| P00552 | APH(3')-IIa | 1 (IEA) |
| P00551 | APH(3')-Ia | 1 (IEA) |
| P0A0D2 | ANT(4')-Ia / AAD(9) | 2 (IEA, IMP) |
| P17585 | AadK | 3 (IDA, IMP) |
| P05058 | Knt / ANT(4') | 1 (IEA) |
| A8Z522 | FosB | 1 (IEA) |
| Q81EF2 | FosB | 1 (IEA) |
| P05789 | EreB | 1 (IEA) |
| Q06DK7 | Tet(X) | 1 (IEA) |
| P09891 | ErmA | 0 |
| P10337 | ErmF | 0 |
| Q04720 | ErmJ | 0 |
| P06107 | LnuA | 0 |
| A2AXI2 | Cfr | 0 |
| O84956 | StrB | 0 |
| O67972 | Arr | 0 |
| P00557 | Hph | 0 |

The positives include IDA and IMP rows, not only electronic ones, so the term is an established
convention for this role rather than something curators systematically decline to assert. An
absence on a comparable determinant is therefore a gap. This answers, for the drug-inactivating
enzymes, the open question recorded in
`projects/ANTIMICROBIAL_RESISTANCE/GO_TERM_REQUESTS.md` under "Question for GO"; the negative
result reported there was for the lipid A modification enzymes (ArnT, EptB, EptC), which are
chromosomal LPS-modifying enzymes rather than acquired determinants, so the two findings do not
conflict.

## GO:0019748 recast as a lateral MODIFY, and the real receipt (2026-12-29)

The row was a `REMOVE` paired with a separate `NEW GO:0046677`, justified on the grounds that "the two
terms are in no ancestor relationship and the change is a correction, not a refinement". That reasoning
is backwards. CLAUDE.md names exactly this case as a legitimate MODIFY: "Lateral or sign corrections ...
are a separate, long-standing use of `MODIFY` whose replacement is not a descendant." It also made this
slice answer one question two ways, since `aadK` and the four `mcr` reviews all record their
non-descendant corrections as lateral MODIFYs. Now one lateral MODIFY carrying the comparator check.

**The `source_defects` receipt was wrong in kind.** It quoted a `DR CARD` line from the UniProt record,
which says nothing whatever about the InterPro2GO mapping the defect is about. It now quotes
`rules/arba/_interpro2go.txt` directly.

Reading that file turned up something the earlier explanation got wrong. IPR006748 carries **three**
mappings, not two:

```
InterPro:IPR006748 Aminoglycoside/hydroxyurea antibiotic resistance kinase > GO:phosphotransferase activity, alcohol group as acceptor ; GO:0016773
InterPro:IPR006748 Aminoglycoside/hydroxyurea antibiotic resistance kinase > GO:protein phosphorylation ; GO:0006468
InterPro:IPR006748 Aminoglycoside/hydroxyurea antibiotic resistance kinase > GO:secondary metabolic process ; GO:0019748
```

The explanation had said the molecular-function half "is sound and is only too general", having seen
only `GO:0016773`. **`GO:0006468` protein phosphorylation** is the third, and for enzymes whose
characterised substrate is a small-molecule drug it is questionable. It does **not** appear on this
entry's GOA (which carries only `GO:0016773` and `GO:0019748`), so it is raised as an observation for
the same curator rather than as a second defect claim.

`requested_change` also moved from `DELETE_VALUE` to `CHECK`. The explanation already argued that a
curator should confirm the family's membership split before the mapping is changed, which is a CHECK;
and deleting the value outright would strip the term from the producer members for which it is correct.

## Addendum: deep research

A working provider exists for this repo — `just deep-research-claude-code <organism> <GENE>` — which
was not used when this review was finalised. Not retrofitting it was a coordinating decision about
work already pushed, not a constraint from CLAUDE.md: CLAUDE.md says to "Generate missing research
only", and this gene's research *is* missing, so the rule points toward generating it rather than
against. That is why the backfill is a live follow-up and not a closed question. Recorded here so the
gap is visible rather than silent.
