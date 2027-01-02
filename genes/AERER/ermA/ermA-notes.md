# Notes: ermA (erm(R))

UniProt accession: P09891 (reviewed, Swiss-Prot; **PE 3, inferred from homology**).
Source organism: *Aeromicrobium erythreum* (NRRL B-3381).
CARD/ARO: `ARO:3000594` **ErmR**; mechanism `ARO:0001001` antibiotic target alteration.

## Name and identity

The folder symbol is `ermA`, but CARD names this determinant **Erm(R)**. Both are correct:
`erm(R)` is the unified-nomenclature name for the *Aeromicrobium erythreum* gene originally published
as `ermA`, and it is **a different gene from the staphylococcal erm(A)**. The symbol is left as the
UniProt gene name. Worth flagging because the folder name invites confusion with the clinical
erm(A).

This gene is also unusual in the batch: *A. erythreum* is an **erythromycin producer**, so here the
determinant is the producer's own self-protection rather than acquired clinical resistance, even
though the protein family is the same.

Taxon note: the source strain appears in the 1985 paper as *Arthrobacter* sp. NRRLB3381, which is the
organism now named *Aeromicrobium erythreum*; `NCBITaxon:31956` is the strain-level id the UniProt
entry carries.

## What the one reference establishes — and what it does not

[source: PMID:4043733 "A gene (ermA) coding for a presumed erythromycin-resistance (ErR) determinant from an Er-producing Arthrobacter sp. strain (NRRLB3381) was isolated from a gene bank in phage vector lambda 2001 by probing with a Streptomyces ErR gene."]

The identity anchor is solid: 340 aa, Mr 37454
[source: PMID:4043733 "The ermA gene is 76 mol% G + C in content and specifies a protein of 340 aa with an Mr of 37454."], matching this entry's length exactly. The enzymology is not: the gene is called a
**"presumed"** determinant, assigned on homology
[source: PMID:4043733 "Substantial homology is observed between the predicted aa sequences of the ermA-coded protein and the products of three other ErR determinants, from organisms that do not produce Er."],
with no methyltransferase assay and no methylation site. The `GO:0046677` row is therefore **ISS**,
not IMP.

The paper also reports that most in vivo transcripts were only 245 nt, suggesting post-transcriptional
regulation — recorded in the description, not annotated.

## Rows

`GO:0005829` cytosol (IEA, TreeGrafter) is `ACCEPT`ed: prokaryote, so the eukaryotic cytoplasm policy
does not apply, and the substrate — 23S rRNA in the large subunit — fixes the compartment. Of the
three erm entries only this one carries the row.

## The `GO:0000179` correction: a different reaction, not a broader one

This is the substantive finding for the *erm* set. Every one of these three entries carries
`GO:0000179` **rRNA (adenine-N6,N6-)-dimethyltransferase activity** from InterPro:IPR020596 /
IPR020598 and PANTHER:PTHR11727 ("DIMETHYLADENOSINE TRANSFERASE"). Its definition, read on QuickGO
on 2026-12-24, is:

> Catalysis of the dimethylation of **two adjacent adenine residues** in a rRNA, using
> S-adenosyl-L-methionine as a methyl donor.

Two *adjacent* adenines is the **KsgA/Dim1** reaction — A1518/A1519 of 16S rRNA — which is what
PTHR11727 is built around. An Erm enzyme dimethylates a **single** adenine, A2058 of 23S rRNA. So
this is KsgA's reaction arriving on an Erm protein by family propagation.

**GO's own structure confirms it is not a parent.** Ancestor lists pulled on the same day:

- `GO:0000179` ancestors: GO:0016433, GO:0008649, GO:0008173, GO:0008170, GO:0008168, … — and
  **not** `GO:0008988`.
- `GO:0008988` ancestors: GO:0016433, … — and **not** `GO:0000179`. So the two are **siblings**
  under `GO:0016433` rRNA (adenine) methyltransferase activity.
- `GO:0052910`, the Erm-specific term, has `GO:0008988` among its ancestors and **not**
  `GO:0000179`.

GO therefore does not treat the Erm reaction as a kind of `GO:0000179` at all. The row is handled as
a **lateral `MODIFY`** to `GO:0008988` rRNA (adenine-N6-)-methyltransferase activity — the
family-safe term this project already adopted for the aro2go mapping, and correct whether the enzyme
adds one methyl group or two.

### Why not `GO:0052910`, the exact Erm term

`GO:0052910` **23S rRNA (adenine(2085)-N(6))-dimethyltransferase activity** exists and would be the
ideal term for a confirmed dimethylase. It is deliberately **not** used for these three: none of
their literature reports mono- versus dimethylation or locates the methylated nucleotide, and some
members of this family mono-methylate, so asserting the dimethyltransferase term would go beyond the
evidence. The question and the experiment that would settle it are recorded instead.

Note also that `GO:0052910` is labelled on **A2085** while the entire Erm literature numbers the
nucleotide **A2058** in *E. coli* coordinates — raised as a `suggested_questions` entry, since a
curator searching for the Erm term by the number they know will not find it.

### Upstream: the InterPro2GO mapping, not just these genes

The cleanest fix is upstream: `IPR020596`/`IPR020598` should not map to `GO:0000179` for the Erm
members. That is recorded as a `suggested_questions` entry rather than as a `source_defects` entry,
because the defect is in the mapping's scope across a family rather than in any one record here, and
the same reasoning would have to be checked against every member before the mapping is changed.

## What the UniProt records do and do not contain

All three are **reviewed** (Swiss-Prot) entries, but thin ones: `PE 3` (inferred from homology),
`EC 2.1.1.-` with no fourth digit, and a FUNCTION comment of a single sentence — "Involved in
erythromycin resistance." — carrying **no evidence tag at all**. Their usable content is the family
assignment: the PROSITE-ProRule SIMILARITY statement and the NCBIfam models, both of which CLAUDE.md
accepts as support for membership, plus the CARD mechanism cross-reference. The protein names,
including the "Macrolide-lincosamide-streptogramin B resistance protein" alternative name, are `DE`
lines and are **not** quoted as support anywhere.

## Comparator check for `GO:0046677` response to antibiotic (2026-12-24)

Run **by GO term id** against the QuickGO annotation search, with the positive control verified
first: `goId=GO:0046677` alone returns 128,458 annotations and the first hit is `ampC`
(a β-lactamase) `involved_in`, so the query shape returns positives.

The result that matters for this batch: **target modification is not excluded by convention.**

| accession | enzyme | what it modifies | `GO:0046677` |
|---|---|---|---|
| B0F9V0 | RmtD | 16S rRNA G1405 — the drug *target* | 2 (IEA, **TAS**) |
| I1YZZ5 | RmtF | 16S rRNA G1405 — the drug *target* | 2 (IEA, **TAS**) |
| A0A0M5JP06 | RmtE | 16S rRNA G1405 — the drug *target* | 1 (IEA) |
| P09891 | ErmA / Erm(R) | 23S rRNA A2058 — the drug *target* | **0** |
| P10337 | ErmF | 23S rRNA A2058 — the drug *target* | **0** |
| Q04720 | ErmJ / Erm(D) | 23S rRNA A2058 — the drug *target* | **0** |
| P13956 | ErmC' | 23S rRNA A2058 — the drug *target* | **0** |

None of these enzymes ever touches the antibiotic. The Rmt rows — including **TAS**, an author
statement, not just electronic inference — show that GO does annotate this role. So the absence on
the *erm* entries is a gap rather than a convention, and the `NEW` rows on them are proposed on that
basis. (The reverse case is the lipid A modifiers — EptA, EptB, ArnT, all four MCR entries — where
the term is absent across the whole cohort; see the mcr notes files for why that one is read
differently.)

## Addendum (2026-12-27): the InterPro2GO scope question is now a source defect as well

The `suggested_questions` entry about splitting the `IPR020596`/`IPR020598` InterPro2GO mapping is kept
— it serves a reader of the review — but it is **joined** by a `source_defects` entry, because
`just export-source-defects` is what actually routes a finding to the resource that can fix it, and a
`suggested_questions` entry reaches nobody at InterPro.

`WRONG_TERM` / `resource: INTERPRO` / `requested_change: **CHECK**` / `confidence: **SUSPECTED**`,
asserted `GO:0000179` → corrected `GO:0008988`, cause `SCOPE_OVER_REACH`.

`CHECK` at `SUSPECTED` is the register this deserves and the explanation says so explicitly: the
signatures contain **both** the KsgA-type and the Erm-type enzymes, the question spans `IPR020596` and
`IPR020598` together rather than this entry alone, and **member-by-member checking has not been done**.
So it is a lead for a curator to audit, not an assertion that any individual annotation is wrong.

## Addendum: the A2085 point, reframed

The earlier wording risked reading as "GO's label is wrong". It is very likely **not** an error — 23S
coordinates differ between organisms, and the term presumably follows whichever reference sequence its
EC/Rhea source used. The request is therefore about **findability**, not correctness: the whole Erm
literature uses **A2058** in *E. coli* coordinates, so GO should add A2058 as a synonym, or a comment
naming the numbering basis, so that a curator searching by the number they know can find the term. That
is actionable; "your number is wrong" would be refuted in one lookup.

## Addendum: deep research

A working provider exists for this repo — `just deep-research-claude-code <organism> <GENE>` — which
was not used when this review was finalised. Not retrofitting it was a coordinating decision about
work already pushed, not a constraint from CLAUDE.md: CLAUDE.md says to "Generate missing research
only", and this gene's research *is* missing, so the rule points toward generating it rather than
against. That is why the backfill is a live follow-up and not a closed question. Recorded here so the
gap is visible rather than silent.

## A false "no term" claim, found by auditing the construction (2026-12-31)

The `GO:0031167` row said the term was "as precise as GO allows on the process side: there is no term
for methylation of the peptidyl transferase centre or of a particular 23S nucleotide." The second half
is true. The first half was **false**, and it was holding an `ACCEPT` on a general term.

**`GO:0070475` rRNA base methylation** is current, is an `is_a` descendant of `GO:0031167` (verified
against QuickGO on 2026-12-31), and is defined as "The addition of a methyl group to an atom in the
nucleoside base portion of a nucleotide residue in an rRNA molecule." Erm dimethylates the **N6 of
adenine 2058** — an atom of a base — so the term is true of this enzyme and one level deeper than the
row claimed was available.

Both process rows now `MODIFY` to it: `GO:0000154` rRNA modification, which previously pointed at
`GO:0031167`, and `GO:0031167` itself. `core_functions.directly_involved_in` follows.

I checked for something deeper before repointing, rather than stopping at the first improvement.
`GO:0070475` has exactly **one** child, `GO:0070476` rRNA (guanine-N7)-methylation, which is the wrong
base for Erm. Every adenine-methylation term in GO — `GO:0008988`, `GO:0000179`, `GO:0106142`,
`GO:0070040` — is **molecular_function**, not process, and `GO:0120049` adenine-N6 methylation is for
snRNA. So `GO:0070475` is genuinely the deepest process term that fits, and the surviving half of the
original claim stands: no process term names a particular 23S nucleotide.

The row's own evidence supports the refinement, which is what CLAUDE.md requires of a `MODIFY`: its
UniProt quote is the SIMILARITY line naming the "rRNA adenine **N(6)**-methyltransferase family", and
N6 is a base atom.

### How it was found, and why that matters

Not by re-reading the review. A sibling session's landed NOD2 review had asserted three times that GO
had no term for a relation, each assertion false, and each one justifying a `REMOVE` of a real row.
That prompted a scan of all 30 reviews in this slice for the same construction — "no term", "GO lacks",
"does not exist" — with the query's positive control verified first.

**No `REMOVE` or `MARK_AS_OVER_ANNOTATED` in this slice rests on such a claim**, so the dangerous
version of the failure is absent here. What the scan found instead was this: a false "no term" claim
propping up an `ACCEPT` on a term that had a usable descendant. Less harmful than a deletion, and still
a wrong annotation decision in three reviews.

## Cross-reference: the process aspect is stated here but not for the 16S enzymes

This review now carries the rRNA-methylation process aspect at `GO:0070475` rRNA base methylation. The
16S m7G1405 methyltransferases in the same slice — `ECOLX/rmtE`, `KLEPN/rmtD`, `KLEPN/rmtF` — carry **no**
rRNA-methylation process row at all, and `GO:0070476` rRNA (guanine-N7)-methylation is recorded in their
notes as a follow-up rather than added. So the slice is deliberately asymmetric on this aspect: stated
for the 23S enzymes, deferred for the 16S ones. A later reader comparing them should not read the
absence as a judgement that the term does not apply there.
