# phoA (E. coli K-12) — review notes

UniProt: P00634 (PPB_ECOLI) · bacterial alkaline phosphatase (BAP) · PANTHER
PTHR11596:SF5 · catalytic Ser124 (precursor numbering; the classic Ser102 of the mature
protein).

Reviewed as the family's deep anchor: the seed for both the unrestricted molecular-function
PAINT node and the Enterobacteriaceae periplasm node in PTHR11596.

## What makes this record unusual

phoA is used as a *tool* more than it is studied as an enzyme — as a Sec-export model
substrate, as a periplasmic marker, as a reporter, and as a bench dephosphorylation
reagent. That shows up directly in its GO record, and three of the four citation problems
below are of that kind. It is a useful worked example of how reagent use contaminates
annotation.

## Citation problems

1. **PMID:8634266 — the worst one.** Cited as the IDA source for *two* molecular function
   terms (`GO:0004035` alkaline phosphatase activity, `GO:0004721` phosphoprotein
   phosphatase activity). The paper is "Specific recognition of coiled coils by infrared
   spectroscopy: analysis of the three structural domains of type III intermediate
   filament proteins" — an FTIR study of desmin and neurofilaments. The string "alkaline
   phosphatase" does not occur anywhere in the cached record. Its only contact with
   phosphatases is that neurofilament tails were examined in phosphorylated and
   dephosphorylated forms, which in 1996 would routinely have used AP as a reagent.
   - `GO:0004035` → ACCEPT (term unimpeachable, independently supported by PMID:13826559),
     citation flagged.
   - `GO:0004721` → **UNDECIDED**. This is the only support for a real functional claim —
     that BAP is a protein phosphatase. Not removed (full text unavailable, and the
     project's rule forbids overruling an experimental annotation on abstract-only
     grounds), but it should not stand unexamined. Highest-value follow-up on this gene is
     a records check, which is why it is listed as a suggested experiment.
2. **PMID:23937259** — an IPI source for protein binding, but the paper is a human
   LRRK2 / protein phosphatase 1 study with no mention of alkaline phosphatase. Likely an
   automated interaction import off a reagent use. → UNDECIDED, reference marked
   `relevance: NONE, correctness: UNVERIFIED`.
3. Three further `GO:0005515` rows (PMID:18022369, 19766568, 19924216) are **genuine**
   SecA/translocase interactions — proPhoA is the canonical SecB-independent Sec substrate
   [source: PMID:19924216 "Like proOmpA5, proPhoA requires SecA as an essential receptor."] — but
   they concern export of the *precursor*, and the signal peptide is cleaved from the
   mature enzyme. KEEP_AS_NON_CORE, not over-annotation.

Note I initially wrote PMID:8634266's title from memory and the reference validator caught
it (I had invented "the amide I mode of type III and IV..."). Titles came from the cached
front matter afterwards. Worth remembering: the title check is real and it works.

## The hydrogenase annotation — real chemistry, loose term

`GO:0033748 hydrogenase (acceptor) activity` and `GO:0030613 oxidoreductase activity,
acting on phosphorus or arsenic in donors`, both IDA from PMID:15148399.

The biology is genuine and remarkable: BAP is the phn-independent phosphite oxidase, and
the reaction evolves H2 [source: PMID:15148399 "Surprisingly, BAP catalyzes the oxidation of Pt to phosphate and molecular H2."]. Purified enzyme, N-terminally sequenced.

This row was reassessed three times, which is worth recording honestly. First draft: MODIFY,
"directionally wrong" (definition written H2-consuming). Self-review: KEEP_AS_NON_CORE, on
the grounds that GO catalytic definitions are undirected — briefly and wrongly justified via
a synonym rather than the definition. PR review then made the decisive point: the observed
reaction is phosphite + H2O → phosphate + H2, with **water as a co-substrate**, so it is not
a clean reverse of `H2 + A = AH2` in either direction — AH2 would have to be two molecules.
Compared against the definitions, GO:0030613 fits literally (a P-containing group donates
hydride and reduces protons) while GO:0033748 is a loose fit → **MARK_AS_OVER_ANNOTATED**.
Lesson taken: settle term applicability by reading the definition against the reaction as
written in the paper; not by synonyms, and not by a convention argument when the
stoichiometry does not actually match.

Both rows are non-core because the paper's own numbers put the side activity 2–3 orders of magnitude below the phosphatase reaction:
[source: PMID:15148399 "Highly purified BAP catalyzed Pt oxidation with specific activities of 62-242 milliunits/mg and phosphate ester hydrolysis with specific activities of 41-61 units/mg."] I considered adding GO:1902422 hydrogen biosynthetic process and decided
against it — a BP term would overstate the physiological weight of a reaction that slow.

## Two NEW

`GO:0042803 protein homodimerization activity` (IDA, PMID:3910843), for consistency with the
family review, which records the dimer as functionally load-bearing family-wide. I first
wrote this as ISS for want of a cached paper; the self-review found the refined crystal
structure states it outright [source: PMID:3910843 "Alkaline phosphatase-phosphomonoester hydrolase (EC 3.1.3.1) is a metalloenzyme that forms an isologous dimer with two reactive centers 32 A apart."], so it was upgraded to IDA. The same abstract also gave verbatim support for the
zinc and magnesium IDA rows, which had none.

The second NEW is the phosphate-starvation term, described below.

## The second NEW — added after deep research returned

`GO:0016036 cellular response to phosphate starvation` (IEP, PMID:2241934). I had initially
held this back because no cached publication supported it and the deep research had not
returned. It returned on a later attempt, and the gap is now closed properly rather than by
citing the synthesis alone: I traced its claim to Torriani's Pi regulon review and cached
it, which states the induction directly [source: PMID:2241934 "The repression of phoA (the gene encoding alkaline phosphatase) by high Pi concentrations in the medium requires the presence of an intact Pst operon (pstS, pstC, pstA, pstB and phoU) and phoR."]. The modern PhoBR
review (PMID:31520469) is cached and cited as a secondary reference.

This matters because it was the only substantive biological process missing from the gene.
GOA gave phoA nothing but `GO:0016311 dephosphorylation`, which restates the chemistry and
explains nothing about why the cell makes the enzyme.

One thing the deep research is useful for is keeping the claim narrow: phoA is a regulon
*effector*, not a phosphate *sensor* — sensing is PhoR's job
[source: file:ECOLI/phoA/phoA-deep-research-falcon.md "PhoA is an **effector enzyme of the Pho phosphate-starvation regulon**."]. The annotation says phoA participates in the cell's
response, not that it detects phosphate. IEP is the right code: the evidence is the
expression response, not a direct assay of the protein. Precedent in the same organism is
good — phoR carries GO:0016036 with IEP, appA with IDA.


## 2026-12-22 — Periplasmic phosphate-scavenging audit

Reviewed all 22 rows. Corrected phosphite physiology, core dephosphorylation, periplasm refinement, shared-regulon and citation-provenance assertions. Preserved unresolved actions with FIND_SUPPORT requests; replaced answered phosphite questions with a relative ecological contribution question. Original annotation payloads and core functions were preserved.


## 2026-12-23 UTC — PR #9268 review follow-up

Addressed source-specific localization evidence: restored PMID:14269305 on its IDA row with title-only access caveat; used the actual UniProt location statement for IEA; retained the existing family review's SOUND Enterobacteriaceae placement of PTN001698225 for IBA. The target-row refinement uses the E. coli outer membrane anatomy and the live QuickGO definitions of GO:0042597/GO:0030288; it does not retype every PAINT descendant. Restored distinct LRRK2/PP1 and neurofilament-FTIR triage leads as CHECK questions, without claiming either citation is wrong. PMC full-text access for PMID:23937259 returned a browser challenge. Removed turnover/duplication arguments from the hydrogenase row. Core synthesis now includes dephosphorylation and quotes the explicit Zn/Zn/Mg structural result in PMID:3910843 instead of a title. Original annotation payloads and verdicts are preserved in this follow-up.

## 2026-12-27: aligned with the re-reviewed PTHR11596 family

The family review was rewritten in #9277, so three statements here no longer matched it. It now
finds the nucleophilic serine substituted in two of 185 tree leaves (Drosophila Alp13, for which it
requests an IKR, and an Anopheles model); neither is on the bacterial branch, so the phoA
molecular-function row is unaffected. The quote for the periplasm node PTN001698225 was replaced
with the current text; the node is still assessed SOUND. The rewritten review does not discuss
dimerisation, so the homodimer row no longer attributes that point to it. No action changed.
