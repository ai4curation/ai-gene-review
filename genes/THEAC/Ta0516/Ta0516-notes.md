# Ta0516 (Q9HKS9) — Digeranylgeranylglycerophospholipid reductase (archaeal geranylgeranyl reductase, GGR)

*Thermoplasma acidophilum* (THEAC), strain DSM 1728. UniProt **GGR_THEAC / Q9HKS9**, EC 1.3.1.101.
This review was created to **back the staged RHEA→GO "NoTermFound" reactions RHEA:84207 and RHEA:84215**
with term requests (see `proposed_new_terms`).

## Function

Ta0516 is the FAD-dependent reductase that saturates the isoprenoid (geranylgeranyl) chains of archaeal
membrane lipids. Archaeal membranes are built from isoprenoid diethers/tetraethers; the geranylgeranyl
groups are first attached to glycerophosphate and then **all eight C=C double bonds of the two
geranylgeranyl chains are hydrogenated** to give the saturated phytanyl chains of mature archaeols.

- The enzyme reduces 2,3-di-*O*-geranylgeranylglyceryl phosphate (DGGGP) to archaetidic acid
  (2,3-di-*O*-phytanyl-sn-glyceryl phosphate): UniProt FUNCTION, and
  [source: PMID:16788058 "catalyzed the formation of archaetidic acid from 2,3-di-O-geranylgeranylglyceryl phosphate"].
- It is **membrane associated** and requires **FAD and NADH**:
  [source: PMID:16788058 "reduction activity was found in the membrane fraction, and FAD and NADH were required for the activity"].
- A **single enzyme** performs all eight reductions:
  [source: PMID:16788058 "the hydrogenation of each double bond of 2,3-digeranylgeranylglycerophospholipids is catalyzed by a single enzyme"].
- It is the **key enzyme of archaeal membrane lipid biosynthesis**:
  [source: PMID:16788058 "the key enzyme in membrane lipid biosynthesis"].
- UniProt records that it can use **both NADH and NADPH** as electron donors
  [source: file:THEAC/Ta0516/Ta0516-uniprot.txt "Can use both NADH and NADPH as electron donors"], and that it
  **also probably reduces CDP-digeranylgeranylglycerol and archaetidylserine**, i.e. it acts at several
  stages of the pathway on the diphosphate-free, glycerophospholipid-esterified geranylgeranyl groups
  [source: file:THEAC/Ta0516/Ta0516-uniprot.txt "Is also probably able to reduce double bonds of geranyl groups in CDP-2,3-bis-O-(geranylgeranyl)-"].
- Cofactor: one FAD per subunit
  [source: file:THEAC/Ta0516/Ta0516-uniprot.txt "Binds 1 FAD per subunit."]; the crystal structure (PDB 3OZ2,
  PubMed:20869368) resolves the FAD-binding residues and the lipid substrate pocket; reaction
  stereochemistry (syn addition) established in PubMed:17275067.

Not active on 2,3-di-*O*-geranylgeranylglycerol (the free glycerol, no phosphate), i.e. the phosphate
headgroup matters [source: file:THEAC/Ta0516/Ta0516-uniprot.txt "Is not active toward 2,3-di-O-geranylgeranylglycerol (PubMed:16788058)"] (FUNCTION).

## The native GO:0102067 annotation is the wrong reaction

GOA carries `GO:0102067 geranylgeranyl diphosphate reductase activity` (IEA, InterPro:IPR023590).
`GO:0102067` is the **plant NADPH-dependent reductase of *free* geranylgeranyl diphosphate to phytyl
diphosphate** (snapshot def: "phytyl diphosphate + 3 NADP+ = geranylgeranyl diphosphate + 3 NADPH + 3
H+ ... geranylgeranyl-chlorophyll a into phytyl-chlorophyll a"; RHEA:26229, EC 1.3.1.83). That is a
different substrate (free diphosphate, 3 double bonds, chlorophyll pathway) from the archaeal enzyme,
which reduces geranylgeranyl groups **esterified to a glycerophospholipid** (8 double bonds, EC
1.3.1.101) and is inactive on free diphosphates.

Mechanism of the error (verified in `rules/arba/_interpro2go.txt`):
`InterPro:IPR023590 → GO:0045550 geranylgeranyl reductase activity` (line 21314). `GO:0045550` was
obsoleted with `replaced_by GO:0102067`, so GOA now shows the plant diphosphate-reductase term for the
archaeal family. Recorded as a `source_defects` entry (resource INTERPRO, WRONG_TERM, CHECK,
cause PRACTICE_CHANGE) on the `GO:0102067` annotation, which is MODIFY'd to both proposed archaeal terms.

## Proposed new terms (backing RHEA:84207 and RHEA:84215)

Both staged reactions use a **generic acceptor "A"/"AH2"**, so both proposed terms sit under
**GO:0016627 oxidoreductase activity, acting on the CH-CH group of donors** (generic acceptor), the
SSSOM-designated broader term — not under the NAD/NADP-acceptor subclass GO:0016628 (that subclass is
kept for the experimentally NAD(P)H-dependent instances RHEA:36035/36039). Definitions are written in
the **reduction (physiological) direction**.

1. **digeranylgeranylglycerophospholipid reductase activity** — exactMatch **RHEA:84207**
   (CDP-2,3-bis-O-(geranylgeranyl)-sn-glycerol + 8 AH2 = CDP-2,3-bis-O-(phytanyl)-sn-glycerol + 8 A),
   parent GO:0016627. This is the UniProt protein name and the staged proposal for RHEA:84207.
2. **2,3-bis-O-geranylgeranyl-sn-glycerol 1-phospholipid reductase activity** — exactMatch **RHEA:64376**
   (the substrate-general class reaction), narrowMatch **RHEA:84215** (archaetidylserine), parent
   GO:0016627. This follows the SSSOM comment for RHEA:84215 verbatim ("Propose '2,3-bis-O-geranylgeranyl-sn-glycerol
   1-phospholipid reductase activity' (parent RHEA:64376); this reaction would be narrowMatch").

**Term 1 is not a child of term 2.** In ChEBI, CDP-2,3-bis-O-(geranylgeranyl)-sn-glycerol (CHEBI:58838)
has no ancestor CHEBI:138140 (2,3-bis-O-(geranylgeranyl)-sn-glycerol 1-phospholipid) or CHEBI:62643
(anionic phospholipid): its sn-1 substituent is CDP, not a phospholipid head group. Archaetidylserine
(CHEBI:71517) is under CHEBI:138140. Checked via the OLS ChEBI hierarchicalAncestors API and the Rhea
equations of RHEA:84207 and RHEA:64376. Both terms are therefore siblings under GO:0016627.

Rhea writes RHEA:64376 in the oxidation direction (UniProt PhysiologicalDirection=right-to-left);
RHEA:84207 and RHEA:84215 are written in the reduction direction (left-to-right).

Two core functions: term 1 (CDP-DGGG, probable per UniProt) and term 2 (archaetidic acid and phospholipid
analogues, experimental, PMID:16788058); `molecular_function` is left unset because no GO term exists yet.

Naming note: Rhea/ChEBI write the shared reductant as a generic "A"/"AH2"; UniProt and the literature
name the activity for its enzyme and lipid substrate (GGR / DGGGPL reductase). The proposed names follow
the literature/UniProt usage and the staged SSSOM proposals.

## Gap check

- **Snapshot**: `/tmp/.../scratchpad/go-edit.obo`, GO edit file, origin/master **1fa35227b** (2026-12-08),
  read-only. Queried with `grep`/stanza search.

| Query | Hits | Interpretation |
|---|---|---|
| `RHEA:84207` | 0 | no term for the CDP-digeranylgeranylglycerol reductase reaction |
| `RHEA:84215` | 0 | no term for the archaetidylserine reductase reaction |
| `RHEA:64376` | 0 | no term for the generic glycerophospholipid GGR reaction |
| `RHEA:36035`, `RHEA:36039` | 0 | no term for the NAD(P)-specific archaetidic-acid reactions |
| `EC:1.3.1.101` / `1.3.1.101` | 0 | archaeal GGR EC number maps to no GO term |
| `1.3.7.11` | 3 (false positive) | all three are the substring "1,3,7,11" in GO:... 4,8,12-trimethyltrideca-1,3,7,11-tetraene synthase; the ferredoxin-GGR EC itself has **no** term |
| name "geranylgeranyl reductase" | 1 | only the obsolete GO:0045550 |
| name "geranylgeranylglycer..." | 8 lines | obsolete DGGGP synthases + GO:0047295 geranylgeranyltransferase (a transferase, not a reductase) |
| "archaeol" | 0 | — |
| **Positive control** `RHEA:26229` | 3 | resolves → **GO:0102067** (the plant free-diphosphate reductase), confirming the query method finds real mappings |
| **Positive control** GO:0016627 / GO:0016628 | exist | GO:0016628 `is_a` GO:0016627 (proposed parent chain verified) |
| **Positive control** GO:0046474 / GO:0045550 | exist | GO:0046474 present; GO:0045550 present but obsolete, `replaced_by` GO:0102067 |

Conclusion: the archaeal geranylgeranyl-reductase activity (RHEA:84207, RHEA:84215, RHEA:64376,
RHEA:36035/36039; EC 1.3.1.101) has **no fitting GO MF term**; the only near-matches are the obsolete
GO:0045550 and the plant-specific GO:0102067, neither of which describes this reaction. The positive
controls (RHEA:26229 → GO:0102067; the GO:0016627/GO:0016628 chain) confirm the search would have found
a term had one existed.

## Review decisions (10 GOA rows)

- `GO:0005886 plasma membrane` (EXP PMID:16788058; IEA SubCell) — **ACCEPT** (both rows). Membrane
  fraction experimentally (PMID:16788058); UniProt Cell membrane ECO:0000269. Core-function location.
- `GO:0006650 glycerophospholipid metabolic process` (IEA UniPathway) — **TOO_GENERAL**; entailed by the
  accepted GO:0046474 (biosynthetic on the same chemical class).
- `GO:0008610 lipid biosynthetic process` (IEA InterPro) — **TOO_GENERAL**; entailed by GO:0046474
  (glycerophospholipid CHEBI:37739 is_a lipid CHEBI:18059).
- `GO:0016628 oxidoreductase ... NAD or NADP as acceptor` (IEA InterPro+UniRule) — **ACCEPT**. Correct,
  informative class; enzyme experimentally uses NAD(P)H (EC 1.3.1.101). Complementary to the proposed
  generic-acceptor NTR (which sits under the parent GO:0016627).
- `GO:0046474 glycerophospholipid biosynthetic process` (IEA UniRule) — **ACCEPT**. Core BP
  (`directly_involved_in`); the enzyme performs the chain-saturation biosynthetic step.
- `GO:0050660 flavin adenine dinucleotide binding` (IEA UniRule) — **ACCEPT**. Flavoprotein, 1 FAD per
  subunit, ECO:0000269 cofactor + crystal structure; FAD required for activity.
- `GO:0050661 NADP binding` (IEA UniRule) — **ACCEPT**. Uses NADPH experimentally (RHEA:36035).
- `GO:0051287 NAD binding` (IEA UniRule) — **ACCEPT**. Required NADH for activity (PMID:16788058;
  RHEA:36039).
- `GO:0102067 geranylgeranyl diphosphate reductase activity` (IEA InterPro) — **MODIFY** → both sibling
  NTRs (2,3-bis-O-geranylgeranyl-sn-glycerol 1-phospholipid reductase activity, RHEA:64376; and
  digeranylgeranylglycerophospholipid reductase activity, RHEA:84207), since the IPR023590 mapping is
  family-wide and the enzyme does both reactions, with an INTERPRO `source_defects` entry (see
  above). Wrong reaction (plant free-diphosphate enzyme).

## Backer choice (why Q9HKS9)

Queried UniProt `(rhea:84207 OR rhea:84215) AND reviewed:true` (37 entries). Only Q9HKS9 (THEAC),
O29786 (ARCFU), D4GSC3 (HALVD) and Q8TQQ6 (METAC) carry non-HAMAP evidence. **Q9HKS9** was chosen:
purified protein, N-terminal protein sequencing, EC 1.3.1.101 with ECO:0000269|PubMed:16788058, crystal
structure (PubMed:20869368) and stereochemistry (PubMed:17275067). The brief directed avoidance of
A0B573. In Q9HKS9, RHEA:84207 and RHEA:84215 themselves carry ECO:0000305 ("probably able to reduce"),
while RHEA:36035/36039 are ECO:0000269 — hence the `suggested_experiments` entry to upgrade the
inferred CDP-glycerol/archaetidylserine reactions to direct evidence.

## Provenance caveat on deep-research files

`just deep-research THEAC Q9HKS9 --provider perplexity` failed ("All providers failed"). The asta
provider produced `Ta0516-deep-research-asta.md`, but its content is **unrelated** (off-target papers,
not about archaeal geranylgeranyl reductase); none of it is cited here. All provenance in this review
comes from the UniProt record and the cached PMID:16788058 abstract (abstract-only cache;
`full_text_available: false`). The validator's "No annotations reference available deep research files"
warning follows from the asta file being irrelevant, not from a lack of research.
