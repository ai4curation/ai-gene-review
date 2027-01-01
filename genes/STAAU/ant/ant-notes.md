# Notes: ant (spc)

UniProt accession: P0A0D2 (reviewed, Swiss-Prot; PE 1). Source organism: *Staphylococcus aureus*,
transposon Tn554. CARD/ARO: `ARO:3002630` ANT(9)-Ia; mechanism `ARO:0001004` antibiotic inactivation.

## Identity and function

AAD(9)/**ANT(9)-Ia**, a spectinomycin 9-adenylyltransferase. The determinant paper gives the
specificity, the protein length and the relationship to AadA
[source: PMID:2993813 "This gene encodes a spectinomycin adenyltransferase, AAD(9), that mediates resistance to spectinomycin but not to streptomycin. The sequence predicts a 260 amino acid protein of molecular weight 28,943."], and a point mutant ties the phenotype to the coding sequence
[source: PMID:2993813 "A spectinomycin-sensitive mutant (spc-1) contains a G----A transition resulting in substitution of threonine (ACA) for alanine (GCA) at residue 165."].

UniProt curates `spectinomycin + ATP = 9-O-adenylylspectinomycin + diphosphate` (RHEA:63228), but with
`ECO:0000305|PubMed:2993813` — a curator *inference* from the 1985 paper, not a reported assay. The
regiochemistry and the Mg2+ dependence are therefore also cited from the AadA structural study
[source: PMID:29871922 "catalyzes the magnesium-dependent O-adenylation of streptomycin and spectinomycin at positions 3″ and 9, respectively"], whose own protein is Salmonella AadA rather than this one.

## Curation decisions (2026-12-24)

GOA has five rows, including a **NOT** annotation, which is the most interesting row on the entry.

- `GO:0016779` nucleotidyltransferase activity (IEA) → `MODIFY` → `GO:0034068` (an `is_a` descendant).
- `GO:0070566` adenylyltransferase activity (IEA) → `MODIFY` → `NTR` **spectinomycin
  9-O-adenylyltransferase activity**. This term is *not* redundant with `GO:0034068`: checked on
  QuickGO 2026-12-24, `GO:0034068`'s `is_a` ancestors are GO:0016779, GO:0016772, GO:0016740,
  GO:0003824, GO:0003674 — `GO:0070566` is **not** among them, so the two are siblings, one
  donor-generic and one acceptor-generic, and neither entails the other. The row's own evidence
  (InterPro:IPR024172, the AadA/Aad9 family) plus the curated reaction resolves both axes at once,
  which is what makes it a MODIFY rather than something to leave alone.
- `NOT|enables GO:0009012` aminoglycoside 3''-adenylyltransferase activity (IDA, PMID:29871922) →
  `ACCEPT`. `GO:0009012` is defined on **streptomycin**, and `GO:0009012 is_a GO:0034068`, so keeping
  the negation is what stops the parent term asserted above from being read as covering the
  streptomycin reaction. A NOT row that forecloses a plausible misannotation is worth keeping.
- `GO:0046677` response to antibiotic, IMP (PMID:2993813) and IEA — both `ACCEPT`. Rows sharing a term
  reinforce each other and must be treated consistently; REMOVE is never the way to deduplicate them.

### GO term gap

No spectinomycin-specific nucleotidyltransferase term exists — checked on QuickGO 2026-12-24, a name
search for "spectinomycin" returns exactly one term, the family-level `GO:0034068`. RHEA:63228 sits on
sixteen CARD-cross-referenced entries and no GO term carries it. `proposed_new_terms` carries
**spectinomycin 9-O-adenylyltransferase activity**, matching
`projects/ANTIMICROBIAL_RESISTANCE/go_term_requests/spectinomycin-9-adenylyltransferase.md`. Adding it
would let GO express the ANT(9) / ANT(3'')(9) split positively — a dual-specificity AadA carries both
terms, an ANT(9) enzyme only the spectinomycin one — instead of by a NOT row on one of them.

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

## `molecular_function` set to the fitting general term (2026-12-27)

The project's rule here is a **per-gene FIT test**: if any existing GO term is genuinely true of the
protein, even a general one, it goes in `core_functions.molecular_function` and the specific term is
raised in `proposed_new_terms`; `proposed_molecular_function` is reserved for the case where nothing
fits at all. `GO:0034068` "aminoglycoside nucleotidyltransferase activity" is true of this protein, so
`core_functions.molecular_function` is now set to it and the term request is unchanged. Verified live
and non-obsolete against QuickGO on 2026-12-27. This is the `ereB`/`tetX`/`fosB` pattern and the
corpus majority; the same flip was applied across the seven reviews in this slice that had used
`proposed_molecular_function`, so the slice no longer answers one question two ways.

## Addendum: deep research

A working provider exists for this repo — `just deep-research-claude-code <organism> <GENE>` — which
was not used when this review was finalised. Not retrofitting it was a coordinating decision about
work already pushed, not a constraint from CLAUDE.md: CLAUDE.md says to "Generate missing research
only", and this gene's research *is* missing, so the rule points toward generating it rather than
against. That is why the backfill is a live follow-up and not a closed question. Recorded here so the
gap is visible rather than silent.
