# egsA (P72010) — *Methanothermobacter thermautotrophicus* Delta H — curation notes

Reviewer journal for the archaeal comparator of
[LIPID_DIVIDE](../../../projects/LIPID_DIVIDE.md) Part C. The already-merged
bacterial counterpart is `genes/BACSU/egsA/` (AraM, P94527); where this review
diverges from it, the reason is recorded below rather than left implicit.

## What the protein is

MTH_610, 347 aa, Swiss-Prot `PE 1: Evidence at protein level`, purified from the
native organism and N-terminally sequenced. It is *the* archaeal
*sn*-glycerol-1-phosphate dehydrogenase: the enzyme that makes the G1P
enantiomer used as the glycerophosphate backbone of archaeal ether lipids, and
the enzyme on which the "lipid divide" argument was originally built
[source: PMID:9419225 "The enzyme responsible to the formation of Archaea-specific glycerophosphate was found to be NAD(P)-linked sn-glycerol-1-phosphate (G-1-P) dehydrogenase"].

Quaternary structure differs from the bacterial enzyme: a homooctamer here
[source: PMID:9348086 "molecular mass of 302 kDa on gel-filtration chromatography, indicating it is present as a homooctamer"], against a homodimer for *B.
subtilis* AraM. Thermophilic optimum, 75 °C, near-neutral pH, potassium-stimulated
[PMID:9348086].

## Rows and how each was decided

GOA has eight rows, all IEA — no experimental GO annotation exists for this
protein despite its being one of the best-characterised archaeal lipid enzymes.
There are no IBA rows (checked the REFERENCE column of `egsA-goa.tsv`: four
`GO_REF:0000120`, two `GO_REF:0000116`, two `GO_REF:0000002`/`0000117`), so
`just phylo` was not run.

### `GO:0005737` cytoplasm — ACCEPT

METTH is a prokaryote, so CLAUDE.md's cytoplasm policy puts this under the
"Prokaryotes" clause: cytoplasm is the main localisation contrast and is
informative. Never `TOO_GENERAL` here. The protein was purified from a cell-free
extract as a soluble, highly oligomeric species [source: PMID:9348086 "was purified 7,600-fold from a cell free extract by ammonium sulfate fractionation"], its
cofactors are soluble nicotinamides and its substrate is a glycolytic
intermediate. UniProt's own line is a curator inference (`ECO:0000305`), which is
as precise as the evidence allows; no sub-cellular fractionation of the native
cell exists. Same action as the BACSU review.

### `GO:0006650` glycerophospholipid metabolic process — MODIFY → `GO:0046474`

This is the one row where I diverge from BACSU, deliberately. BACSU left its
`GO:0006650` row `UNDECIDED`, on the grounds that free G1P is not itself a
glycerophospholipid (`GO:0006650`'s definition requires an O-acyl, O-alkyl or
O-alkenyl group on the glycerol residue) and that no experiment showed AraM
feeding native *B. subtilis* lipid synthesis. Both halves of that reasoning
change in an archaeon:

1. **The pathway connection is established, not assumed.** In Archaea the G1P
   made by this enzyme *is* the glycerophosphate backbone of the membrane
   phospholipids; the whole point of the enantiomer is that there is no other
   backbone. UniProt states it as curated function on this entry
   [source: file:METTH/egsA/egsA-uniprot.txt "The G1P thus generated is used as the glycerophosphate backbone of phospholipids in the cellular membranes of Archaea"], and the primary literature states it of this protein
   [source: PMID:12913312 "sn-Glycerol-1-phosphate dehydrogenase is responsible for the formation of the sn-glycerol-1-phosphate backbone of archaeal lipids"].
   Unlike *B. subtilis*, where G1P lipids are a minor component and an
   alternative G1P route is suspected, no alternative route to G1P is known in
   Archaea.
2. **The direction is measured, in this protein, and the authors drew the in
   vivo conclusion themselves.** [source: PMID:9348086 "The Km for dihydroxyacetone phosphate was 7.5 times smaller than that for sn-glycerol-1-phosphate, suggesting that the formation of sn-glycerol-1-phosphate is the natural direction in the cell"]. The curated kinetics agree and go further: Vmax for
   DHAP reduction is 610 (NADH) / 303 (NADPH) µmol/min/mg against 39.8 / 23.9
   for G1P oxidation, a ~13–15-fold bias, with K<sub>M</sub> for DHAP (2.17 /
   0.58 mM) well below that for G1P (16.3 / 4.8 mM). A direction-neutral
   "metabolic process" term understates what has been shown.

**Participation test.** The enzyme catalyses a step — it is not the substrate of
the process. The glycerol residue that carries the ether-linked chains in the
product is the one this enzyme forms and whose stereochemistry it sets, so even
on the strict reading it contributes structure that the subsequent steps depend
on, in the scaffold sense CLAUDE.md works through for thyroglobulin. This is
unlike PcrB's rejected `GO:0042158` row, where PcrB contributes no atom to the
modified lipoprotein.

**Comparator check.** The same-role comparator is the G3P-enantiomer
dehydrogenase, *E. coli* GpsA (P0A6S7). QuickGO (checked 2026-12-27) returns a
positive: GpsA carries `GO:0046474` by IBA `involved_in` (`GO_REF:0000033`) and
by IMP `acts_upstream_of_or_within` from three papers
(PMID:4591941, PMID:4597451, PMID:4914567), plus `GO:0046167` glycerol-3-phosphate
biosynthetic process. So GO does put the backbone-forming dehydrogenase inside
glycerophospholipid biosynthesis. The query returns positives for other terms
too, so it is not the silent-false-negative shape CLAUDE.md warns about.

The absence of `GO:0046474` on G1PDHs is not a counter-convention. All three
G1PDH entries checked — P72010, Q9YER2 (AERPE), P94527 (BACSU) — carry only the
generic `GO:0006650`, and all three get it from the *same* UniRule
(`UR000103182` / HAMAP `MF_00497`) with `UniPathway:UPA00940`. That is one rule
applied family-wide, i.e. one data point, not three independent curatorial
decisions. Meanwhile the downstream archaeal ether-lipid enzymes do carry
`GO:0046474` in Archaea — of 200 archaeal `GO:0046474` rows sampled, carS (51)
and pcrB (5) are the commonest symbols — so the biosynthetic term is in normal
archaeal use and egsA is simply sitting one level up because of its rule.

Note that `GO:0046474` is still not a perfect fit for making free G1P; the right
term would be an *sn*-glycerol 1-phosphate biosynthetic process, which GO lacks
(`GO:0046167` exists for the G3P enantiomer only). That is recorded as a
`proposed_new_terms` entry here as it was on BACSU, and as a `suggested_questions`
item. `GO:0046474` is the best existing term and is what the GpsA precedent uses.

### `GO:0016614` and `GO:0016616` — TOO_GENERAL

Verified by OLS that `GO:0050492` is a descendant of `GO:0016616`, which is a
direct child of `GO:0016614` under `GO:0016491` oxidoreductase activity. With
`GO:0050492`, `GO:0106357` and `GO:0106358` all kept in this review, both of
these EC-class-level terms are entailed and say nothing on their own — neither
names the alcohol acted on. `TOO_GENERAL`, not `REMOVE` (the claim is true) and
not `MODIFY`: the `GO:0016614` row rests on `InterPro:IPR016205` (Glycerol_DH, a
broad metal-dependent dehydrogenase family signature) and the `GO:0016616` row
on `ARBA:ARBA00028442`, an association rule. Neither row's own evidence reaches
the specific reaction, so under CLAUDE.md's maintainer ruling the bar for
`MODIFY` is not met on these rows — which is fine, because the specific terms are
asserted on their own rows anyway. BACSU has no counterpart rows (its GOA lacks
both terms), so there is nothing to be consistent with.

### `GO:0046872` metal ion binding — MODIFY → `GO:0008270` zinc ion binding

The brief suggested Ni/Zn. The record says **Zn**: `CC COFACTOR` Name=Zn(2+),
"Binds 1 zinc ion per subunit", with `ECO:0000269` citing PMID:12601138 and
PMID:12913312, plus three `FT BINDING` Zn(2+) sites annotated catalytic (168,
248, 264) and the `Zinc` / `Metal-binding` keywords. Nickel appears only as an
*inhibitor*: `CC ACTIVITY REGULATION` "Partially inhibited by divalent metal
cations such as Co(2+), Cu(2+) and Ni(2+)" [PMID:9348086].

The Zn identity on this entry traces to a homology model [source: PMID:12601138 "(1) the enzyme requires a Zn(2+) ion for its activity"], which is weak on its own — and
is made weaker by the fact that the family's metal is not uniform: the *B.
subtilis* ortholog was shown experimentally to use Ni(2+) [source: PMID:18558723 "on the presence of Ni (2+) instead of Zn (2+)"] (as quoted in the BACSU review). So
I went looking for structural evidence before refining, and found it: Carbone et
al. 2015 solved the first archaeal G1PDH structures, from *Methanocaldococcus
jannaschii*, **with the Zn(2+) in them** [source: PMID:26175150 "with bound substrate dihydroxyacetone phosphate, product G1P, NADPH, and Zn(2+) cofactor"] [source: PMID:26175150 "the coordination of the Zn(2+) cofactor during catalysis"]. An archaeal G1PDH crystal
structure containing Zn, plus cation-specificity measurements, converts the
METTH model prediction into a well-supported family-level assignment on the
archaeal side specifically. That is what justifies refining here while BACSU's
row (had it existed) would not refine to zinc.

Deliberately *not* claimed: that zinc is confirmed in P72010 itself by direct
measurement. The `reason` says so.

### `GO:0050492` [NAD(P)+] — ACCEPT (**not** MODIFY, unlike BACSU)

The coordinator's brief originally described this term as "glycerol-1-phosphatase
… a different reaction"; it is not. I checked OLS before acting: GO:0050492 is
"glycerol-1-phosphate dehydrogenase [NAD(P)+] activity", definition "Catalysis of
the reaction: NAD(P)+ + sn-glycerol-1-phosphate = NAD(P)H + H+ +
dihydroxy-acetone-phosphate", not obsolete. It is this gene's own core activity
and the parent of `GO:0106357`/`GO:0106358`. There is therefore no EC-class
conflict either: `EC:1.1.1.261` on the row is exactly the EC on the UniProt
entry, so the `ec_class_conflict` check has nothing to fire on. (The coordinator
sent a correction mid-task confirming the same; nothing had been written on the
wrong premise.)

BACSU `MODIFY`s this row to the two cofactor-specific children. I keep it,
because the premise that makes the split right for BACSU is absent here:

- *B. subtilis* AraM "prefers NADH over NADPH", with NADPH catalytic efficiency
  ~128-fold lower (108 vs 13,800 M⁻¹ s⁻¹ in the BACSU review). For that enzyme
  "[NAD(P)+]" overstates the NADP(H) half, so splitting and demoting NADP(H) to
  non-core is the honest description.
- The METTH enzyme is genuinely dual-cofactor, and if anything NADP(H)-leaning:
  K<sub>M</sub> 0.025 mM for NADPH vs 0.129 mM for NADH, and 0.58 mM for DHAP
  with NADPH vs 2.17 mM with NADH. Dividing the curated Vmax by K<sub>M</sub>
  gives ~12,100 (NADPH) against ~4,700 (NADH) in µmol·min⁻¹·mg⁻¹·mM⁻¹ — the
  NADP(H) reaction is at least as good. The organism's own enzyme was named
  "sn-glycerol-1-phosphate: NAD(P)+ oxidoreductase" for this reason
  [PMID:9348086].

For a genuinely dual-cofactor enzyme the cofactor-inclusive parent is the most
faithful single statement, not a vague one — it names the exact substrate,
product and chemistry. So it is not `TOO_GENERAL` either (that action is for
terms "imprecise on their own", like `membrane`). Both children are also kept as
`ACCEPT`; parent + children all accepted is explicitly fine (duplicate and
nested true claims reinforce each other, and the action-consistency table flags
only contradictions). *E. coli* GpsA's own GOA does the same thing on the G3P
side: the `[NAD(P)+]` parent `GO:0047952` and both cofactor children
`GO:0141152`/`GO:0141153` are all annotated.

### `GO:0106357` (NAD+) and `GO:0106358` (NADP+) — both ACCEPT, both core

Each is a separately curated `CC CATALYTIC ACTIVITY` reaction with
`ECO:0000269|PubMed:9348086` and its own Rhea id, and each has its own measured
K<sub>M</sub> and Vmax on this protein. BACSU demoted the NADP(H) row to
`KEEP_AS_NON_CORE` on a 128-fold efficiency gap; there is no such gap here, so
both stay core. Context: cofactor preference varies within archaeal G1PDH — the
*Pyrobaculum calidifontis* enzyme is an outlier the other way, "In contrast to
conventional G1PDHs, the expressed enzyme showed strong preference for NADH"
[PMID:27616573], which both confirms that preference is a real per-enzyme
property and implies the "conventional" (METTH-like) enzymes are the dual ones.

## In vivo versus in vitro

The project's standing standard is in vivo biology, not in vitro promiscuity.
Nothing here is promiscuity. The one substrate-scope result is a *negative* one
that tightens specificity rather than loosening it: the enzyme is "not active
toward glycerol, dihydroxyacetone, glyceraldehyde-3-phosphate, glyceraldehyde
and glycerol-2-phosphate" and does not oxidise G3P
[file:METTH/egsA/egsA-uniprot.txt]. Dual *cofactor* use is not substrate
promiscuity, and it is not an in-vitro-only artefact: both cofactors are
physiological. The pro-R hydride transfer is stereochemically demonstrated with
tritium labelling [PMID:12913312].

## Left undecided

Nothing. Every row has a positive verdict. The two things I could not establish
are recorded as `reason` caveats rather than as `UNDECIDED`, because neither
affects whether the row's claim is true:

- Zinc is not directly measured in P72010; it is a model prediction corroborated
  by an archaeal family structure.
- Nothing localises the protein in the native cell; cytoplasm rests on
  solubility plus curator inference, which is all that exists.

## Deep research file

`egsA-deep-research-asta.md` is a retrieval failure, not a research report. The
20 retrieved papers are about proteomics databases, IgAN subtyping, mitotic
spindle proteomics, the Hymenoptera Genome Database and crude-oil
phytoremediation; the top-scoring "evidence snippets" are boilerplate about
converting UniProt IDs to gene symbols. Not one retrieved item concerns G1PDH,
archaeal lipids or *Methanothermobacter*. The file is provider content and is
left untouched and unedited; it is listed in `references` with
`reference_review.relevance: NONE` so the verdict is recorded rather than silent.
The review is built on the UniProt record and the primary literature instead
(PMID:9348086, PMID:12913312, PMID:12601138, PMID:9419225, PMID:26175150,
PMID:27616573), four of which I pulled into `publications/` because GOA cites no
PMIDs for this gene and nothing was cached.

## For the project

- Part C item 1 (METTH P72010) is now done. AERPE Q9YER2 is the obvious next
  one, and its GOA is row-for-row identical to this one (same eight terms, same
  GO_REFs, same UniRule) — so this review is a direct template for it, and any
  divergence there should be about the *Aeropyrum* evidence, not about the rows.
- The G1PDH-vs-GpsA process-term asymmetry documented above is a concrete,
  filable instance of the project's open question 5: the G3P dehydrogenase is
  inside glycerophospholipid biosynthesis and the G1P dehydrogenase is not, and
  the difference is attributable to one UniRule rather than to a judgement about
  the biology.
- Open question "How do PAINT nodes for G1PDH handle the bacterial members?" is
  untouched by this review and remains open: there are no IBA rows on this gene
  at all, which is itself a small datum — the archaeal G1PDH family carries no
  PAINT-propagated annotation here.
