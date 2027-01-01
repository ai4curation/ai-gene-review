# xoxF1 Review Notes

## Gene Overview

**Gene**: xoxF1
**UniProt ID**: C5B120
**Organism**: Methylorubrum extorquens (strain ATCC 14718 / DSM 1338 / JCM 2805 / NCIMB 9133 / AM1)
**Full Name**: Lanthanide-dependent methanol dehydrogenase
**EC**: 1.1.2.10

## Core Function Summary

XoxF1 is a **lanthanide-dependent methanol dehydrogenase** that catalyzes the oxidation of methanol to formaldehyde in the bacterial periplasm. This enzyme is fundamentally different from the calcium-dependent MxaFI methanol dehydrogenase because it:

1. **Requires lanthanides (La³⁺, Nd³⁺, Ce³⁺, Pr³⁺)** as essential cofactors - NOT calcium
2. Uses **pyrroloquinoline quinone (PQQ)** as its prosthetic group
3. Forms a **homodimer** structure
4. Localized to the **periplasm** (not membrane-bound)
5. Transfers electrons to **XoxG (cytochrome cL)** as the immediate electron acceptor
6. Part of the **xoxFGJ operon**

## Key Evidence from Literature

### PMID:23209751 - Nakagawa et al. 2012
- First demonstration of La³⁺-dependent methanol dehydrogenase activity
- Showed XoxF1 has catalytic role in methanol oxidation
- Purified enzyme showed ~15-fold higher activity than MxaFI under lanthanide conditions
- N-terminal sequencing confirmed signal peptide processing

### PMID:30862918 - Good et al. 2019
- Contrasting in vitro and in vivo methanol oxidation activities
- Kinetic characterization: Km = 44 μM for methanol (with La³⁺)
- XoxF1 can oxidize formaldehyde in vitro but this is not the primary in vivo function
- Highly upregulated in presence of lanthanides

### PMID:32366463 - Good et al. 2020
- Crystal structure with La³⁺ and PQQ
- Identified essential Asp-320 for metal coordination
- Mutation D320A eliminates activity and La³⁺ binding
- Shows enzyme is inactive with Ca²⁺ alone

## Critical Point: Calcium vs Lanthanide Binding

**VERY IMPORTANT**: The GO annotation "calcium ion binding" is INCORRECT for XoxF1.

From UniProt CC section:
> "Is inactive when binding Ca(2+) ions in the absence of La(3+)" [PMID:32366463]

XoxF1 specifically requires lanthanides. The diagnostic aspartate residue (Asp172 before the metal-coordinating Glu173) is unique to XoxF1-type enzymes and essential for lanthanide coordination, not calcium.

## Annotation Review Strategy

For each existing annotation, I will:
1. Evaluate correctness based on literature
2. Determine if it represents core function
3. Assign appropriate action (ACCEPT, REMOVE, MODIFY, etc.)
4. Provide supporting evidence with citations

## GO Annotation Review

### 1. GO:0003824 (catalytic activity)
- **Status**: CORRECT
- **Action**: ACCEPT
- **Rationale**: XoxF1 is an enzyme with well-characterized catalytic activity
- **Evidence**: IDA from kinetic studies [PMID:23209751, PMID:30862918, PMID:32366463]

### 2. GO:0005509 (calcium ion binding)
- **Status**: INCORRECT
- **Action**: REMOVE
- **Rationale**: XoxF1 binds LANTHANIDES, not calcium. In fact, it is INACTIVE with Ca²⁺ alone
- **Evidence**: "Is inactive when binding Ca(2+) ions in the absence of La(3+)" [PMID:32366463]
- **This is a clear misannotation** - likely from automated annotation not recognizing lanthanide specificity

### 3. GO:0015945 (methanol metabolic process)
- **Status**: CORRECT - CORE FUNCTION
- **Action**: ACCEPT
- **Rationale**: Primary biological role is methanol oxidation to formaldehyde
- **Evidence**: IDA, IGI [PMID:23209751, PMID:30862918]

### 4. GO:0016020 (membrane)
- **Status**: MISLEADING
- **Action**: REMOVE
- **Rationale**: XoxF1 is periplasmic, not membrane-bound. May loosely associate but primary localization is periplasm
- **Evidence**: Signal peptide directs to periplasm; immunoelectron microscopy shows periplasmic localization [PMID:23209751]

### 5. GO:0016491 (oxidoreductase activity)
- **Status**: CORRECT - CORE FUNCTION
- **Action**: ACCEPT
- **Rationale**: XoxF1 catalyzes oxidation-reduction reactions (methanol → formaldehyde)
- **Evidence**: IDA [PMID:23209751, PMID:30862918, PMID:32366463]

### 6. GO:0016614 (oxidoreductase activity, acting on CH-OH group of donors)
- **Status**: CORRECT - CORE FUNCTION
- **Action**: ACCEPT
- **Rationale**: Specifically oxidizes the CH-OH group of methanol
- **Evidence**: IDA [PMID:23209751, PMID:30862918]

### 7. GO:0030288 (outer membrane-bounded periplasmic space)
- **Status**: CORRECT
- **Action**: ACCEPT
- **Rationale**: Accurate description of periplasmic localization in Gram-negative bacteria
- **Evidence**: IDA from signal peptide analysis and immunolocalization [PMID:23209751]

### 8. GO:0042597 (periplasmic space)
- **Status**: CORRECT - PRIMARY LOCALIZATION
- **Action**: ACCEPT
- **Rationale**: Primary and most specific cellular component annotation
- **Evidence**: IDA [PMID:23209751, immunoelectron microscopy from deep research]

### 9. GO:0046872 (metal ion binding)
- **Status**: CORRECT but IMPRECISE
- **Action**: ACCEPT (but note need for more specific lanthanide term)
- **Rationale**: XoxF1 does bind metal ions - specifically lanthanides. This is technically correct but not specific enough. GO currently lacks specific lanthanide binding terms.
- **Evidence**: IDA from ICP-MS showing ~1 lanthanide per dimer [PMID:23209751, PMID:32366463]

### 10. GO:0070968 (pyrroloquinoline quinone binding)
- **Status**: CORRECT - ESSENTIAL COFACTOR
- **Action**: ACCEPT
- **Rationale**: PQQ is the prosthetic group essential for catalytic activity
- **Evidence**: IDA from crystal structure [PMID:32366463]

## Summary of Actions

- **ACCEPT**: 8 annotations (1, 3, 5, 6, 7, 8, 9, 10)
- **REMOVE**: 2 annotations (2, 4)

## Additional Terms to Consider Adding

Based on the literature, these terms might be appropriate:
- **GO:1990190** methanol dehydrogenase (cytochrome c) activity (if such a term exists - need to check)
- A specific **lanthanide ion binding** term (currently not in GO - would need to propose new term)
- **GO:0006118** electron transport (as secondary function through XoxG/cytochrome c)

## Proposed New GO Terms

The deep research document suggests these terms should be proposed:
1. **lanthanide-dependent methanol oxidation** (as BP term)
2. **lanthanide-dependent alcohol dehydrogenase activity** (as MF term)
3. **lanthanide ion binding** (as MF term)

These would more accurately capture the unique biology of XoxF1 and related enzymes.

---

## Re-review, 2026-12-25

Second pass as part of the PTHR32303 family re-review. The lanthanide biology was right;
three things needed fixing.

### 1. A claim about the evidence that the paper does not contain

The previous `GO:0042597` summary asserted that "Signal peptide analysis, N-terminal
sequencing of mature protein (beginning at residue 22), and **immunoelectron microscopy**
all confirm periplasmic localization", and the earlier draft of these notes repeated it.
PMID:23209751 reports **no immunoelectron microscopy** — the word does not appear in the
full text. What the paper actually shows is that SignalP 4.0 predicts cleavage at
Ala21–Asn22 and that this "coincides completely with the N-terminal amino acid sequence
of the purified MDH". UniProt's own location statement is `Periplasm
{ECO:0000305|PubMed:23209751}`, i.e. a curator inference, not an experimental
observation. The review now says exactly that, and the reference_review for
PMID:23209751 records the correction.

### 2. Calcium ion binding: MARK_AS_OVER_ANNOTATED, not REMOVE

REMOVE claimed more than the data show. XoxF1 does bind calcium — it is just not
productive:

- [source: PMID:23209751 "The purified enzyme contained 0.91 atoms of La3+ and 0.39 atoms of Ca2+ per dimer"], falling to 0.10 Ca2+ after EDTA while La3+ stays at 1.24.
- [source: PMID:32366463 "XoxF1 and XoxF1 D320A, when produced in the absence of La3+, coordinated Ca2+ but exhibited little or no catalytic activity"].
- UniProt: "Is inactive when binding Ca(2+) ions in the absence of La(3+)".

So the evidence establishes a **functional metal distinction, not an inability to bind**.
That is precisely the wording the maintained sibling review of the lanthanide-dependent
paralogue PedH (`genes/PSEPK/pedH`) uses for the same electronic calcium assignment, and
this review now aligns with it. If anything the case for "binds, but non-productively" is
*stronger* here than for PedH, because there are direct ICP measurements and crystal
structures.

The upstream problem is recorded as a `source_defects` entry instead: the calcium
consequent comes from `ARBA:ARBA00043315` together with InterPro **IPR017512**, a
signature that spans both the calcium members (MxaF, ExaA) and the lanthanide members
(XoxF, ExaF, PedH) of the family. Filed as `WRONG_TERM` / `SCOPE_OVER_REACH` against
UniProt with `REPOINT` to `GO:0046872`, which the same entry already receives from
KW-0479 — the family mapping would be accurate at that level, and the metal identity
should be left to member-level evidence.

### 3. Term choices tidied

| Term | Was | Now | Why |
|---|---|---|---|
| GO:0003824 catalytic activity | MARK_AS_OVER_ANNOTATED | **TOO_GENERAL** | The reason was purely about generality, which is what TOO_GENERAL is for; MARK_AS_OVER_ANNOTATED implies the claim is somewhat wrong. |
| GO:0016491 oxidoreductase activity | MARK_AS_OVER_ANNOTATED | **MODIFY → GO:0052933** | The row maps KW-0560 from a record stating EC 1.1.2.10 / RHEA:51008, so its own evidence reaches the specific term. |
| GO:0016614 CH-OH donor | ACCEPT (reason argued a better term existed) | **ACCEPT** (reason rewritten) | IPR017512 supports CH-OH oxidation and no more; keep it, don't argue it away while keeping it. |
| GO:0042597 periplasmic space | ACCEPT | **MODIFY → GO:0030288** | AM1 is diderm; GO:0030288 is already annotated and accepted. Matches pedE/pedH. |
| GO:0016020 membrane | REMOVE | **REMOVE** (kept) | Unlike MxaF, whose peripheral inner-membrane attachment UniProt curates explicitly, nothing attaches XoxF1 to a membrane, and the InterPro row contradicts the entry's own curated location. (Corrected 2026-12-26: an earlier version of this row also argued that GO makes the periplasmic space spatially disjoint from membrane. It does not, and the axiom will not generalise that way - see note 7 below. The REMOVE never rested on it.) |

`GO:0046872` stays ACCEPT: GO has no lanthanide or rare-earth binding term (checked
against the GO snapshot — no term label contains "lanthanide" or "rare earth"), so the
general class is as deep as the ontology allows, and the only descendant the family
mapping offers is the wrong metal. The `lanthanide ion binding` proposed term stands.

### 4. One GO term covers both metals

An earlier draft of this note said flatly that `GO:0052933` "carries both `RHEA:51004`
and `RHEA:51008`". That overstates a real relation, and the coordinating session was right
to ask for it to be restated. Precisely, in the GO snapshot this repository validates
against (`/root/.data/oaklib/go.db`, fetched 2026-12-25):

- `RHEA:51004` is the term's **`skos:exactMatch`**, and `EC:1.1.2.7` is its only EC
  cross-reference.
- `RHEA:51008` — the methanol-specific reaction UniProt assigns to XoxF1 — is a
  **`skos:narrowMatch`** on the same term (it is also present as a `hasDbXref`, which is
  what the earlier draft read), and `methanol dehydrogenase activity` is one of the term's
  **narrow synonyms**.
- Checked against the Rhea API: `RHEA:51008` carries `EC:1.1.2.7` **as well as**
  `EC:1.1.2.10`.
- `EC:1.1.2.10` has **no** GO term cross-reference of its own in that release.

The coordinating session read a 2026-07-26 GO release in which the `RHEA:51008` dbxref is
absent altogether. The EC-mediated route holds in both releases, so that is the
formulation now used in the review text: GO *subsumes* the lanthanide enzyme's reaction
under `GO:0052933` rather than giving it a term of its own. The conclusion is unchanged
and better grounded — one term covers both the calcium and the lanthanide
cytochrome-cL methanol dehydrogenase, the NEW `GO:0052933` row is correct *and* the most
specific term available, and the cofactor distinction can only ride on the metal-binding
rows.

### 5. Km correction

`core_functions` claimed "reported Km ~1.4-44 μM depending on the lanthanide bound". The
1.4 μM figure comes from the perplexity deep-research file and is not traceable to a
measurement on this protein; UniProt's curated values from PubMed:30862918 are **44 μM
(La³⁺)** and **29 μM (Nd³⁺)**. Corrected, with the discrepancy noted in place.

### 6. Formaldehyde activity is not a function

UniProt records that XoxF1 "is also able to oxidize formaldehyde to formate in vitro, but
this activity does not occur in vivo". No formaldehyde-oxidation term is proposed — a
textbook case of measured activity that is not function. Noted in the description and in
the reference_review for PMID:30862918.

### 7. Correction (2026-12-26): GO does not make the periplasm disjoint from *membrane*

Raised in review of PR #9820 and found to be my own error, carried from first-round
working notes and repeated rather than re-run. What the GO SQLite snapshot
(`/root/.data/oaklib/go.db`, fetched 2026-12-25) actually asserts is:

```
GO:0030288 subClassOf RO:0002220 some GO:0005886   (adjacent to → plasma membrane)
GO:0030288 subClassOf RO:0002220 some GO:0009279   (adjacent to → cell outer membrane)
RO:0002220 "adjacent to" rdfs:subPropertyOf RO:0002163 "spatially disjoint from"
RO:0002163 as a predicate anywhere in the snapshot: 0 occurrences
GO:0042597 (plain periplasmic space): no adjacency or disjointness axiom at all
```

Two things were wrong in the earlier phrasing. The asserted relation is **adjacent to**,
so the disjointness is *entailed* via `subPropertyOf`, not declared; and it holds against
**the plasma membrane and the cell outer membrane specifically**, not against `GO:0016020`
membrane.

**The axiom will not generalise in the direction the argument needed.** Disjointness
entails downward, never upward: disjoint from `GO:0016020` would entail disjoint from
every membrane subclass, whereas disjoint from two subclasses entails nothing about their
parent. Concretely, the periplasm is *bounded by* two membranes, so it cannot be disjoint
from membrane-in-general. The clause could therefore not be repaired into an argument for
striking the `GO:0016020` row; it had to go.

**The REMOVE is unaffected**, resting on the cleaved Sec signal peptide (1–21, mature
N-terminus sequenced at Asn22), the absence of any TM segment, UniProt's curated
periplasmic location, and `IPR017512` spanning both the membrane-anchored and the soluble
periplasmic quinoproteins.

The surviving "spatially disjoint from the plasma membrane" statements in
`genes/METEA/mxaF` and `genes/PSEPK/gcd` name that **specific** pair and are correct as
entailments; `mxaF-notes.md` additionally had `RO:0002163` written as the asserted
predicate and now states the `adjacent to` route instead. The other half of the xoxF1
sentence is verified and retained: `GO:0042597 part_of GO:0005576` extracellular region —
`part_of`, not `is_a`.

### No IBA rows

All ten GOA rows are IEA. `just phylo` has nothing to extract; the phylogenetic layer is
the three PAINT nodes assessed in `interpro/panther/PTHR32303/PTHR32303-review.yaml`.
