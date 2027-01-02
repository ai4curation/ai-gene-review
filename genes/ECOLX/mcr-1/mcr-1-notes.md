# Notes: mcr-1

UniProt accession: A0A0R6L508 (reviewed, Swiss-Prot). Source organism: *Escherichia coli*.
CARD/ARO: `ARO:3003689` MCR-1.1 (and `ARO:3007280` MCR-1.26); mechanism `ARO:0001001`
**antibiotic target alteration** — note this is target modification, not antibiotic inactivation.

## Identity and function

MCR-1, the first plasmid-borne transferable colistin-resistance determinant. UniProt curates the
FUNCTION comment with `ECO:0000269` evidence from two papers
[source: file:genes/ECOLX/mcr-1/mcr-1-uniprot.txt "CC   -!- FUNCTION: Probably catalyzes the addition of a phosphoethanolamine"]
and the reaction as RHEA:46900 / EC 2.7.8.43.

Mechanism and chemistry:
[source: PMID:27655155 "Specifically, resistance occurs due to modification of the 1’ and 4’ phosphate groups of lipid A to neutralize the negative charge and reduce binding of the positively charged colistin [3, 4]."];
[source: PMID:29079699 "The inner-membrane protein MCR-1 can catalyze the transfer of phosphoethanolamine (PEA) to lipid A, resulting in colistin resistance."];
mono-zinc catalytic domain with two substrate pockets
[source: PMID:29079699 "We present crystal structures revealing the MCR-1 catalytic domain (cMCR-1) as a monozinc metalloprotein with ethanolamine (ETA) and d-glucose, respectively"].

## Rows added

- `GO:0008270` **zinc ion binding** (IDA) — the specific term, not the keyword-derived `GO:0046872`
  metal ion binding parent that sits unused on the UniProt record: the metal is identified, UniProt
  records Zn(2+) features with `ECO:0000269` from three structural papers, and the zinc is catalytic.
- `GO:0046677` response to antibiotic (IMP) — see the comparator section below.

## The `GO:0043838` correction (2026-12-24)

This review is one of the five the project's
[lipid A term draft](../../../projects/ANTIMICROBIAL_RESISTANCE/go_term_requests/lipid-a-phosphoethanolamine-transferase.md)
lists for follow-up. The earlier draft asserted `GO:0043838` **phosphatidylethanolamine:Kdo2-lipid A
phosphoethanolamine transferase activity** as a `NEW` row, as `core_functions.molecular_function`, and
as the `proposed_replacement_terms` target of two `MODIFY` rows. That term is **not this activity**:

- `GO:0043838` is defined from **EptB**, which modifies the **outer Kdo residue of the LPS core**
  (PMID:15795227) — EC 2.7.8.42, RHEA:24698.
- MCR and EptA modify the **lipid A 1- and 4'-phosphates** — EC 2.7.8.43,
  RHEA:46896 / RHEA:46900 / RHEA:46904.

Re-checked against QuickGO on 2026-12-24: `GO:0043838`'s definition is "Kdo2-lipid A +
phosphatidylethanolamine = phosphoethanolamine-Kdo2-lipid A + diacylglycerol" and it carries **no EC or
Rhea cross-reference at all**, so nothing mechanical would have caught the substitution.

All `GO:0043838` assertions were removed. In their place:

- The two over-general MF rows now MODIFY to **`GO:0016780`** phosphotransferase activity, for other
  substituted phosphate groups, which carries **EC:2.7.8.-** — the exact subclass of the enzyme's
  EC 2.7.8.43 — and is confirmed to be an `is_a` descendant of `GO:0016772`.
- `core_functions.molecular_function` is `GO:0016780`, with a top-level `proposed_new_terms` entry for
  **phosphatidylethanolamine:lipid A phosphoethanolamine transferase activity**, parent `GO:0016780`.

### `GO:0016776` is not simply "too general"

`GO:0016776` phosphotransferase activity, phosphate group as acceptor is arguably **true** by its text
definition — the acceptor really is a lipid A phosphate and the product a diphosphate — but its EC
cross-reference is **EC:2.7.4.-**, a different EC subclass from EC 2.7.8.43. A term in another EC
subclass names a different reaction, not a broader one, so this row is handled as a **lateral**
correction to the EC-correct sibling `GO:0016780`, and the review says so. `GO:0016780` is **not** a
descendant of `GO:0016776`; both are children of `GO:0016772`.

## `GO:0009244` → `GO:0009245`: wrong half of the LPS molecule

The GOA row `GO:0009244` lipopolysaccharide core region biosynthetic process arrives by TreeGrafter
from a PANTHER node that spans **both** the EptA-type lipid A enzymes **and** EptB, which modifies the
core Kdo. The core-region term belongs to the EptB half. MCR modifies lipid A.

Changed from the drafts' `MARK_AS_OVER_ANNOTATED` to a **lateral `MODIFY` to `GO:0009245`** lipid A
biosynthetic process. Checked on QuickGO 2026-12-24: the two terms sit in different branches —
`GO:0009244` under `GO:0009103` and the oligosaccharide terms, `GO:0009245` under `GO:0046493` lipid A
metabolic process — so this is a correction, not a refinement.

**Comparator check (positive).** Run on same-role enzymes, not on counts:

| accession | enzyme | what it does to lipid A | `GO:0009245` | `GO:0009244` |
|---|---|---|---|---|
| P76473 | ArnT | adds 4-aminoarabinose to the phosphates; polymyxin resistance | yes (IEA) | no |
| P37661 | EptB | adds phosphoethanolamine to the core Kdo | **yes (IDA, PMID:15795227)** | no |

So GO already treats phosphoethanolamine addition in this system as belonging under the lipid A branch.
`GO:0046493` lipid A metabolic process is the more cautious alternative if GO prefers to reserve
"biosynthetic" for de novo synthesis; raised as a `suggested_questions` entry rather than decided here.

**Noted for upstream, not acted on here:** GO annotates EptA — which modifies *lipid A* — with
`GO:0009244` (*core region*), and EptB — which modifies the *core Kdo* — with `GO:0009245` (*lipid A*).
That looks inverted. Those genes are not in this slice, but the same PANTHER node is what propagates
`GO:0009244` onto the MCR enzymes.

## Comparator check for `GO:0046677` response to antibiotic (2026-12-24)

Run **by GO term id** with the positive control verified first: `goId=GO:0046677` alone returns 128,458
annotations and the first hit is `ampC` (a β-lactamase) `involved_in`, so the query shape returns
positives and a negative from it can be read.

**The adverse result, stated:** the term is absent from the *entire* lipid A-modifier cohort —

| accession | enzyme | `GO:0046677` |
|---|---|---|
| P30845 | EptA | 0 |
| P37661 | EptB | 0 |
| P76473 | ArnT | 0 |
| A0A0R6L508 | MCR-1 | 0 |
| A0A1C3NEV1 | MCR-2 | 0 |
| A0A223HCL9 | MCR-3.7 | 0 |
| A0A222YQC1 | MCR-4 | 0 |

A clean negative across a cohort is exactly what a broken query looks like. This one is not broken: the
same query shape returned positives for nine other accessions (P00552, P00551, P0A0D2, P17585, P05058,
A8Z522, Q81EF2, P05789, Q06DK7).

**Why it is still judged a gap.** The absence is not a convention about *target modification* as such:

| accession | enzyme | role | `GO:0046677` |
|---|---|---|---|
| B0F9V0 | RmtD | 16S rRNA methyltransferase — modifies the drug target | 2 (IEA, **TAS**) |
| I1YZZ5 | RmtF | 16S rRNA methyltransferase — modifies the drug target | 2 (IEA, **TAS**) |
| A0A0M5JP06 | RmtE | 16S rRNA methyltransferase — modifies the drug target | 1 (IEA) |

These never touch the drug either, and they carry the term. What EptA, EptB and ArnT have in common is
being **chromosomal, constitutive LPS-modification enzymes** whose GO framing is biosynthesis; the MCR
proteins are **acquired, mobile determinants** named for a resistance phenotype that UniProt curates on
the entry. On that reading the absence on the MCR entries is a gap, and the row is proposed — with the
adverse evidence and this answer written into `review.reason`, not just into these notes.

This also refines the open "Question for GO" in `GO_TERM_REQUESTS.md`, whose negative was obtained on
the EptA/EptB/EptC/ArnT set.

## `proposed_molecular_function` vs `molecular_function` (coordinator ruling, applied here)

The project's rule is a **per-gene test**, not a house style: ask whether *any* existing GO term fits
the activity.

- A term fits, even a general one → put it in `core_functions.molecular_function` and raise the
  specific term in `proposed_new_terms`. This is the `ereB`/`tetX`/`fosB` pattern and the corpus
  majority (~4,821 reviews).
- Nothing fits at all (CLAUDE.md's in-situ holdase case, after `GO:0051082` was obsoleted with no
  replacement) → set `proposed_molecular_function` and leave `molecular_function` unset.

`GO:0016780` is genuinely true of this protein, so by that test it belongs in `molecular_function`.
**Applied.** `core_functions.molecular_function` is now `GO:0016780` "phosphotransferase activity, for
other substituted phosphate groups" (EC 2.7.8.-, verified live and non-obsolete against QuickGO on
2026-12-27), with the specific term kept in `proposed_new_terms`. The same flip was applied to `mcr2`,
`mcr-3`, `mcr-4` (all `GO:0016780`), `hph` (`GO:0034071`), and `knt` and `ant` (both `GO:0034068`), so
every review in this slice now answers the question the same way. The deciding argument was internal
consistency rather than the merits of either convention: `rmt` and `erm` already follow the FIT test in
this same PR, and a slice applying two conventions to one question is worse than either alone.

## Addendum: deep research

A working provider exists for this repo — `just deep-research-claude-code <organism> <GENE>` — which
was not used when this review was finalised. Not retrofitting it was a coordinating decision about
work already pushed, not a constraint from CLAUDE.md: CLAUDE.md says to "Generate missing research
only", and this gene's research *is* missing, so the rule points toward generating it rather than
against. That is why the backfill is a live follow-up and not a closed question. Recorded here so the
gap is visible rather than silent.
