# Notes: hph

UniProt accession: P00557 (reviewed, Swiss-Prot). Source organism: *Escherichia coli*.
CARD/ARO: `ARO:3002655` APH(4)-Ia; mechanism `ARO:0001004` antibiotic inactivation
[source: file:genes/ECOLX/hph/hph-uniprot.txt "DR   CARD; ARO:3002655; APH(4)-Ia; ARO:0001004; antibiotic inactivation."].

## Identity and function

Hph is **hygromycin-B 4-O-kinase**, EC 2.7.1.163. UniProt curates the reaction
`hygromycin B + ATP = 4-O-phosphohygromycin B + ADP + H(+)` (RHEA:26064) with experimental evidence
`ECO:0000269|PubMed:6318654`, so this is a curated experimental statement and not an ARBA or
keyword-derived prediction.

The primary characterisation establishes both the chemistry and the regiochemistry
[source: PMID:6318654 "Resistance to hygromycin B is determined by an aminocyclitol phosphotransferase that modifies hygromycin B and structurally related antibiotics. The specific modification of hygromycin B is a phosphorylation of the hydroxyl on the 4 position of the cyclitol ring (hyosamine)."], and ties
the enzyme to the phenotype through reduced drug uptake
[source: PMID:6318654 "The presence of the phosphotransferase in E. coli correlates with reduced accumulation of [14C]hygromycin B."]. Substrate scope is narrow
[source: file:genes/ECOLX/hph/hph-uniprot.txt "of their antibiotic substrates by phosphorylation. Only phosphorylates"].

## Curation decisions (2026-12-24)

The QuickGO GOA export for P00557 is **empty**, although the UniProt record carries keyword-derived
`DR GO` lines for ATP binding, kinase activity and response to antibiotic that never reached GOA.
This is the project's canonical case: a well-characterised enzyme with no GO at all. All three rows
are therefore `NEW`.

- `GO:0034071` aminoglycoside phosphotransferase activity — `NEW` (IDA). Interim broad term.
- `GO:0046677` response to antibiotic — `NEW` (IMP).
- `GO:0005524` ATP binding — `NEW`, entailed by the curated reaction.

### GO term gap

GO has no hygromycin-B 4-O-kinase term. Checked against QuickGO on 2026-12-24: a name search for
"hygromycin" returns only `GO:0008904` hygromycin-B 7''-O-phosphotransferase activity (EC 2.7.1.119),
which is the *Streptomyces* producer enzyme phosphorylating a **different hydroxyl**, so it must not
be substituted. The review therefore carries a `proposed_new_terms` entry alongside the fitting
general term in `core_functions.molecular_function` (see below), matching the project draft at
`projects/ANTIMICROBIAL_RESISTANCE/go_term_requests/hygromycin-b-4-o-kinase.md`.

### Evidence that was dropped

The earlier draft cited `projects/ANTIMICROBIAL_RESISTANCE/data/candidate_new_annotations.tsv` as
`supporting_text`. A candidate-annotation table states what a mapping proposes, not why it is true,
which is the same anti-pattern as citing a GOA file, and the quote did not verify against the file.
Those citations were replaced by the primary literature and the curated UniProt statements. The
`DR CARD` quote is kept only as identity provenance, never as evidence for an activity.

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
fits at all. `GO:0034071` "aminoglycoside phosphotransferase activity" is true of this protein, so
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
