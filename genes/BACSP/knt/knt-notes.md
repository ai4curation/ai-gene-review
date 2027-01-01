# Notes: knt

UniProt accession: P05058 (reviewed, Swiss-Prot). Source organism: *Bacillus* sp. (thermophilic
bacilli plasmid). CARD/ARO: `ARO:3002623` ANT(4')-Ia; mechanism `ARO:0001004` antibiotic inactivation.

## Identity and function

Kanamycin nucleotidyltransferase (KNTase), **ANT(4')**. The curated FUNCTION comment states both the
mechanism and the regiochemistry
[source: file:genes/BACSP/knt/knt-uniprot.txt "CC   -!- FUNCTION: Inactivates aminoglycoside antibiotics such as kanamycin by"],
carrying `ECO:0000269|PubMed:6090428`, as does the kanamycin A reaction
[source: file:genes/BACSP/knt/knt-uniprot.txt "Reaction=kanamycin A + ATP = 4'-adenylylkanamycin A + diphosphate;"].

UniProt curates **twenty** Rhea reactions on this entry (RHEA:83667–RHEA:83743): six aminoglycoside
acceptors (kanamycin A, amikacin, tobramycin, neomycin B, paromomycin, ribostamycin) × eleven
nucleotide donors (ATP, GTP, CTP, UTP, ITP, dTTP and the 2'-deoxy series). Only the kanamycin A + ATP
reaction carries `ECO:0000269`; the other nineteen carry `ECO:0000250|UniProtKB:P05057`, i.e.
inference from the pUB110 ANT(4') paralog. The review treats those as curated similarity, not as
direct evidence on this protein, and raises the point in `suggested_questions`.

## Curation decisions (2026-12-24)

- `GO:0016779` nucleotidyltransferase activity (IEA, InterPro:IPR012481 — the ANT(4') signature) →
  `MODIFY` → `GO:0034068` aminoglycoside nucleotidyltransferase activity, an `is_a` descendant. The
  row's own evidence names the aminoglycoside substrate class, which is what licenses the refinement.
- `GO:0046677` response to antibiotic (IEA) → `ACCEPT`, core. The drug is modified, not degraded, so
  this is preferable to `antibiotic catabolic process`.

### GO term gap

GO has **no ANT(4') term**. Checked against QuickGO on 2026-12-24: the nucleotidyltransferase branch
offers only the family-level `GO:0034068` plus `GO:0009012` (3''-adenylyl, streptomycin) and
`GO:0008871` (2''-nucleotidyl) — both different positions. A name search for "kanamycin" returns only
`GO:0008910` kanamycin **kinase** activity, a phosphotransferase and a different reaction entirely.
So the fitting family-level term sits in `core_functions.molecular_function` (see below) alongside a
`proposed_new_terms` entry for **aminoglycoside 4'-nucleotidyltransferase activity**, matching
`projects/ANTIMICROBIAL_RESISTANCE/go_term_requests/aminoglycoside-4-nucleotidyltransferase.md`.
One position-specific term covers all twenty curated reactions, because what is conserved across them
is the regiochemistry, not the donor or the acceptor.

### Evidence that was dropped

The earlier draft's duplicate `NEW GO:0034068` row was removed — the MODIFY above already carries
that term, and a MODIFY plus a NEW row for the same term is redundant. Its citation of
`candidate_new_annotations.tsv` was also dropped (a candidate table is not evidence, and the quote
did not verify).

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
