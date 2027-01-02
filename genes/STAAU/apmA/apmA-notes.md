# Notes: apmA

UniProt accession: A0A1D0AST6 (unreviewed, TrEMBL; PE 1, protein level; six PDB entries).
Source organism: *Staphylococcus aureus* (MRSA ST398).
CARD/ARO: `ARO:3003918` apmA; mechanism `ARO:0001004` antibiotic inactivation.

## Identity and function

ApmA is an **aminoglycoside N-acetyltransferase**, discovered as a novel apramycin-resistance gene on
the ~40 kb plasmid pAFS11 of bovine MRSA ST398
[source: PMID:20876371 "The apmA gene coded for a protein of 274 amino acids that was related only distantly to acetyltransferases involved in chloramphenicol or streptogramin A resistance."], with the
phenotype tied to the gene by deletion
[source: PMID:20876371 "NsiI deletion of apmA resulted in a 16- to 32-fold decrease in the apramycin MICs."].

The mechanism is unusual for an AAC
[source: PMID:37973888 "ApmA is the first reported AAC belonging to the left-handed β-helix superfamily."],
and the enzyme is deliberately promiscuous
[source: PMID:37973888 "We find that the active site histidine plays different functions depending on the acetyl-accepting aminoglycoside substrate."]. Structures with acetyl-CoA, CoA and apramycin bound
are recorded as UniProt BINDING features with `ECO:0007829` PDB evidence.

## Curation decisions (2026-12-24)

GOA is **empty** for this accession; the UniProt record's only GO lines are the keyword-derived
`GO:0016740` transferase activity and `GO:0046872` metal ion binding, neither of which reached GOA.
Both rows are `NEW`.

- `GO:0034069` aminoglycoside N-acetyltransferase activity — `NEW` (IDA).
- `GO:0046677` response to antibiotic — `NEW` (IMP).

**Why the family-level MF and not a position-specific child.** GO offers `GO:0047921` (2'-N),
`GO:0047663` (6'-N) and `GO:0046353` (3-N). None is used. The central result of Bordeleau et al. is
that ApmA's catalytic histidine takes *different roles for different acceptors*, i.e. the enzyme is
not committed to one regiochemistry. Picking one child would assert more than the evidence supports
and less than the enzyme does. The residual unknown — which position is acetylated on each drug — is
recorded as a `knowledge_gaps` entry (BIOLOGY; a wet-lab experiment closes it), not as a curation gap.

**Not asserted.** The record carries a single `Mg(2+)` BINDING feature from one crystal form
(PDB:7UUJ) and a keyword-derived metal-ion-binding GO line, but the LβH acetyltransferase mechanism
needs no metal. No metal-binding row was added; the question is raised in `suggested_questions`
instead.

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

## Addendum: deep research

A working provider exists for this repo — `just deep-research-claude-code <organism> <GENE>` — which
was not used when this review was finalised. Not retrofitting it was a coordinating decision about
work already pushed, not a constraint from CLAUDE.md: CLAUDE.md says to "Generate missing research
only", and this gene's research *is* missing, so the rule points toward generating it rather than
against. That is why the backfill is a live follow-up and not a closed question. Recorded here so the
gap is visible rather than silent.
