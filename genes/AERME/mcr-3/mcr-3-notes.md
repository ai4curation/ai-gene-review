# Notes: mcr-3

UniProt accession: A0A223HCL9 (**unreviewed**, TrEMBL; PE 4, predicted; no FUNCTION comment).
Source organism: *Aeromonas media*. CARD/ARO: `ARO:3004510` MCR-3.7; mechanism `ARO:0001001`
**antibiotic target alteration**.

## Identity

This entry is the **Aeromonas MCR-3.7 variant**, from EMBL MF598077 — a sequence submission
("Aeromonas spp. mcr-3 variants") with **no PubMed id on the record at all**. The discovery and
functional paper, PMID:28655818, is about the *E. coli* MCR-3 and was resolved against PubMed for this
review rather than taken from the entry.

That distinction governs the evidence codes. The functional result
[source: PMID:28655818 "an 8-fold increase in the MIC of colistin (from 0.5"] was measured on *E. coli* MCR-3
cloned into pUC19, not on this protein, so `GO:0046677` is recorded as **ISS**, not IMP. Identity rests
on two curated NCBIfam models
[source: file:genes/AERME/mcr-3/mcr-3-uniprot.txt "DR   NCBIfam; NF033408; polymyxin_MCR3; 1."]
and CARD's MCR-3.7 call. The *Aeromonas* origin of enterobacterial mcr-3 is itself a finding of the
same paper
[source: PMID:28655818 "These results suggested that the mcr-3 gene in Enterobacteriaceae might have originated from Aeromonas species"].

## ARBA evidence deliberately not cited

The entry's **only** CC comment is its subcellular location, whose sole evidence is
`ECO:0000256|ARBA:ARBA00004429` — an ARBA association rule, which `CLAUDE.md` classes as an unvetted
prediction. It is **not** quoted as support anywhere in this review. The membrane claim is supported
instead by the Phobius transmembrane features (`ECO:0000256|SAM:Phobius`, a valid sequence-analysis
signal) and by the discovery paper's domain analysis
[source: PMID:28655818 "Domain 1 was predicted to be a transmembrane domain, while domain 2 was predicted to be phosphoethanolamine transferase."].

A `knowledge_gaps` entry (BIOLOGY) records what is genuinely unknown: whether this *Aeromonas* variant
is itself an active transferase and confers resistance in its native host. That bears on the reservoir
model for mobile mcr-3, and only an experiment closes it.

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

`GO:0016780` is genuinely true of this protein, so by that test it belongs in `molecular_function`,
and it is now set there (see the dated note at the end of this file). The specific term stays in
`proposed_new_terms`.

## `molecular_function` set to the fitting general term (2026-12-27)

`core_functions.molecular_function` is now `GO:0016780` "phosphotransferase activity, for other
substituted phosphate groups" (EC 2.7.8.-, verified live and non-obsolete against QuickGO on
2026-12-27), replacing `proposed_molecular_function`, with the specific term request unchanged in
`proposed_new_terms`. `GO:0016780` is genuinely true of this protein, which is what the project's
per-gene FIT test asks. The reasoning is set out in full in `genes/ECOLX/mcr-1/mcr-1-notes.md`.

## Addendum: deep research

A working provider exists for this repo — `just deep-research-claude-code <organism> <GENE>` — which
was not used when this review was finalised. Not retrofitting it was a coordinating decision about
work already pushed, not a constraint from CLAUDE.md: CLAUDE.md says to "Generate missing research
only", and this gene's research *is* missing, so the rule points toward generating it rather than
against. That is why the backfill is a live follow-up and not a closed question. Recorded here so the
gap is visible rather than silent.
