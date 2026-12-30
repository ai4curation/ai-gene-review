# METJA carS (Q58995, MJ1600) — curation notes

Reviewer journal for the GO annotation review of *Methanocaldococcus jannaschii*
CDP-archaeol synthase. Item 1 of the handoff in
[LIPID_DIVIDE](../../../projects/LIPID_DIVIDE.md); also listed under
[ARCHAEA](../../../projects/ARCHAEA.md) theme A6.

## 2026-12-27 — scope and starting state

GOA carries five rows, all IEA, with no PMIDs at all:

| Term | Aspect | Evidence | Reference | Source |
|---|---|---|---|---|
| GO:0005886 plasma membrane | C | IEA | GO_REF:0000120 | UniProtKB-SubCell:SL-0039, UniRule:UR000067700 |
| GO:0016779 nucleotidyltransferase activity | F | IEA | GO_REF:0000104 | UniRule:UR000067700 |
| GO:0043338 CDP-2,3-bis-(O-geranylgeranyl)-sn-glycerol synthase activity | F | IEA | GO_REF:0000120 | RHEA:25690, EC:2.7.7.67 |
| GO:0046474 glycerophospholipid biosynthetic process | P | IEA | GO_REF:0000104 | UniRule:UR000067700 |
| GO:0006650 glycerophospholipid metabolic process | P | IEA | GO_REF:0000041 | UniPathway:UPA00940 |

No IBA rows (checked the REFERENCE column: every row is a GO_REF electronic
method, none is `GO_REF:0000033`), so `just phylo` was not run and there is no
tree to argue with.

UniProt Q58995 is Swiss-Prot but `PE 3: Inferred from homology`, with the genome
paper [PMID:8688087] as its only reference. Everything on the entry comes from
HAMAP-Rule MF_01117. Five helical transmembrane segments are annotated at 6–26,
54–74, 90–110, 124–144 and 148–168 of a 177-residue protein, so essentially the
whole chain is membrane-embedded. Family signatures: Pfam PF01864 (CarS-like),
InterPro IPR002726/IPR032690, NCBIfam NF003114, PANTHER PTHR39650, arCOG04106.

## The deep-research file is a retrieval failure

`carS-deep-research-asta.md` returned twenty papers, **none** of which is about
CarS, CDP-archaeol, archaeal ether lipids or *M. jannaschii*. The hits are
generic methods papers matched on boilerplate about UniProt and GO annotation
("The UniProt database can perform ID mapping…", LIPID MAPS proteome database,
an *M. tuberculosis* reannotation, an avian immunome database, a bovine sperm
surface proteome) plus frankly unrelated subjects (Plasmodium druggable genome,
coliphage holins). Nothing in it was used. The file is left verbatim and
unedited, as provider content must be, and recorded in `references` with
`relevance: NONE`, `correctness: LOW_QUALITY`.

This is worth flagging because it is *not* a case of absent literature: a plain
PubMed search for `CDP-archaeol synthase` returns five papers, four of them
directly on point, in one query. The retrieval appears to have keyed on the
template's framing text rather than on the gene. The validator's
"No annotations reference available deep research files" warning on this review
is therefore expected and is not being silenced by inventing a citation to it.

## Literature actually found and read

Searched PubMed (`CDP-archaeol synthase`, 5 hits, all inspected). Four are
relevant; all four were cached with `just fetch-gene-pmids`, and **all four are
abstract-only** — PMC serves no full text for PMC5674157 or PMC2781475 (403),
and the two Elsevier/JBC papers have no PMC record.

- **[PMID:25219966]** Jain, Caforio, Fodran, Lolkema, Minnaard, Driessen (2014)
  *Chem Biol*, "Identification of CDP-archaeol synthase, a missing link of ether
  lipid biosynthesis in Archaea." **Read in full** on the publisher site
  (cell.com), so the detailed passages are quoted as
  `supporting_text_fulltext`. The paper that defines the family.
- **[PMID:28961231]** Ren et al. (2017) *Cell Res*, ApCarS crystal structure.
  Abstract only.
- **[PMID:10960477]** Morii, Nishihara, Koga (2000) *JBC*, the original
  biochemical demonstration of the activity in *Methanothermobacter
  thermoautotrophicus* membranes. Abstract only, but the abstract is unusually
  dense and carries the in-vivo evidence.
- **[PMID:19740749]** Morii et al. (2009) *JBC*, archaetidylinositol from
  CDP-archaeol. Abstract only; downstream of CarS.

Nothing was left `UNDECIDED`: the question each row raises is answerable from
these four plus the orthologue's own GOA record.

### What the characterised enzyme is — and is not

The decisive point for this review is **which protein was assayed**. Jain et al.
worked on *Archaeoglobus fulgidus* CarS, not on MJ1600: "The amino acid sequence
of CarS from *Archaeoglobus fulgidus* was codon optimized for the overexpression
in *E. coli*" (full text). They chose it explicitly over methanogen orthologues:
"The archaeal membrane proteins DGGGP synthase and CarS encoded from *A.
fulgidus*, a hyperthermophile, were selected for this study because they display
higher expression levels and stability than the methanogenic counterparts."
Ren et al. worked on *Aeropyrum pernix*. So **no CarS of any methanogen has been
assayed as a purified protein**, and M. jannaschii CarS specifically has no
direct evidence of any kind.

What the A. fulgidus work does establish, in vitro with purified protein:

- the reaction: "In an in vitro reaction using purified CarS, the formation of
  the product CDP-archaeol from the substrate DGGGP was observed in the presence
  of CTP and Mg2+ by LC-MS", with no product in an EDTA control;
- nucleotide specificity: "The nucleotide specificity of CarS for CTP was
  analyzed and no product formation was observed when ATP, guanosine-5′-
  triphosphate (GTP), or thymidine triphosphate (TTP) was used instead of CTP" —
  dCTP is accepted, giving dCDP-archaeol, exactly as for *E. coli* CdsA;
- lipid specificity, i.e. the divide: CarS gave no signal above EDTA background
  on PA 18:1 or PA 16:0, and "These data demonstrate that CarS and CdsA have
  distinct substrate specificities"; *A. fulgidus carS* also failed to complement
  the pH-sensitive *E. coli cdsA⁻* strain that *E. coli cdsA* rescues;
- family scope: "These proteins belong to a family of unknown function (DUF46),
  contain several predicted transmembrane segments, and are found in all archaea
  except the phylum Nanoarchaeota and in three families of the phylum
  Thaumarchaeota", single copy per genome;
- topology: "The alignment of the archaeal family profile showed a common pattern
  with five predicted transmembrane domains (TMDs) and an extracellular
  amino-terminus", with a `(G/S)Dxxx(S/A)xxKR` motif in cytoplasmic loop C2
  shared with CdsA.

### The orthologue's own GOA record settles the transfer

QuickGO on `UniProtKB:O28534` (A. fulgidus CarS, `CDPAS_ARCFU`) returns exactly
the same five rows as Q58995 — GO:0016779 IEA, GO:0043338 IEA, GO:0006650 IEA,
GO:0046474 IEA, GO:0005886 IEA — **plus two EXP rows from PMID:25219966**:
`GO:0043338 enables EXP` and `GO:0005886 located_in EXP`. So the two terms this
review treats as core are experimentally grounded on the exact orthologue, by the
exact paper, and the IEA rows on Q58995 are orthology transfer within a
single-copy family rather than unvetted prediction. This is what moved the
activity and location rows from "defensible" to ACCEPT.

It also shows the GO:0046474 / GO:0006650 pair is not a curator judgement about
this gene: the same redundant pair sits on the experimentally characterised
entry too, because two UniProt pipelines fire independently (UniRule supplies the
biosynthetic child, the UniPathway mapping of UPA00940 supplies the metabolic
parent).

Across all of GOA, `GO:0043338` has 576 annotations and **exactly one** is
experimental — that A. fulgidus row. Every other member of the family, including
this one, is electronic. That is a curation gap (recorded here and as a
suggested experiment), not a knowledge gap, so it does not go in
`knowledge_gaps`.

### In vivo, not in vitro: the methanogen evidence

The project's standing standard is to annotate in vivo biology. For CarS the in
vivo evidence is Morii 2000, in a methanogen, and it is good:

- the activity sits in the membrane fraction of *M. thermautotrophicus* cells
  [source: PMID:10960477 "CDP-2,3-di-O-geranylgeranyl-sn-glycerol synthase (CDP-archaeol synthase) activity was discovered in the membrane fraction of the methanoarchaeon Methanothermobacter thermoautotrophicus cells."];
- CDP-archaeol is a real intracellular intermediate, not an in vitro artefact
  [source: PMID:10960477 "By in vivo pulse labeling of phospholipids with (32)P(i), CDP-archaeol was found to be an intracellular intermediate."];
- and the product goes on to a head group [source: PMID:10960477 "It was concluded from these results that both CDP-archaeol and CDP-archaeol synthase were involved in cellular phospholipid biosynthesis."], with archaetidylinositol a second branch
  [PMID:19740749].

Mg²⁺ requirement and an alkaline optimum are consistent across the methanogen
membrane preparation [source: PMID:10960477 "The enzyme showed maximal activity at pH 8.5 and 55 degrees C in the presence of Mg(2+) and K(+) ions."], the purified A.
fulgidus enzyme (EDTA-sensitive) and the A. pernix structure (Mg²⁺ bound).

### A lipid-divide observation worth recording but not annotating

Morii 2000's substrate-analogue panel is the most interesting thing in the
literature for this project, and it cuts against the divide:

> These results suggest that the enzyme dose not recognize ether or ester bonds
> between glycerophosphate and hydrocarbon chains nor the stereostructure of the
> glycerophosphate backbone but mainly targets substrates with geranylgeranyl
> chains. [source: PMID:10960477 "dose"] (the typo) (is in the original)

So the methanogen CarS activity is neutral as to **both** G1P/G3P stereochemistry
**and** ether/ester linkage — two of the four parts of the divide — and
discriminates on the isoprenoid chains instead. Taken with the Rieche et al. 2026
result that PlsY/PlsC accept both glycerol-phosphate enantiomers, the pattern
emerging across this project is that stereochemical fidelity is enforced
upstream, at the backbone-generating dehydrogenase and the first
prenyltransferase, not at the acylation or activation steps.

This is **not** annotated. It is an unfractionated membrane preparation rather
than purified protein, reported as "similar levels of activity" with no kinetic
constants, and it bears on substrate tolerance rather than on what the enzyme
does in the cell. It is recorded as a `suggested_question` and a
`suggested_experiment` (repeat the panel on purified enzyme with kcat/Km) instead.
Note also the slight tension with Jain's result: A. fulgidus CarS does *not*
accept phosphatidic acid, which is an ester-linked, G3P, straight-chain
substrate — consistent with Morii, since PA differs from the active analogues in
the chains, which is the feature Morii says the enzyme reads.

## Row-by-row reasoning

**GO:0043338 → ACCEPT (core).** Exact reaction; EXP on the orthologue; no deeper
term; single-copy family with M. jannaschii inside the characterised clade; no
evidence of divergence or loss. EC 2.7.7.67 on the term matches the EC on the
UniProt record, so no EC-class conflict.

**GO:0016779 → MODIFY → GO:0043338.** Generic parent. Per CLAUDE.md, MODIFY needs
both a deeper replacement *and* this row's own evidence for it. Both hold: the
replacement is an is_a descendant already asserted and accepted on another row,
and this row's own source — UniRule UR000067700 — is the same rule that assigns
the RecName, EC 2.7.7.67 and the Rhea reaction to the entry, so the rule behind
the generic row already commits to the specific reaction. This is not the
InterPro2GO-style case where the signature only supports the genus. Note that
`nucleotidyltransferase activity` is genuinely uninformative (which nucleotide?
which acceptor?), unlike the "respectably specific" terms the ruling says to
keep, so MODIFY and not ACCEPT.

**GO:0005886 → ACCEPT (core location).** Five TM helices over 6–168 of 177
residues; the orthologue carries the term by EXP; the A. pernix structure is a
five-helix TM domain whose cytoplasmic loops form the charged CTP cavity
[PMID:28961231]; the methanogen activity is in the membrane fraction. The
chemistry requires it — DGGGP is membrane-embedded while CTP is cytoplasmic, so
the enzyme has to sit at the interface. **Not a root-organelle case**: in an
archaeon the cell membrane is the only membrane and the term is the informative
one, so the ORGANELLES policy does not apply and there is no sub-compartment to
add. Nor is this a `GO:0016020 membrane` row needing MODIFY — GOA already has the
specific term.

**GO:0046474 → ACCEPT (core process).** See below.

**GO:0006650 → TOO_GENERAL.** Strict ancestor of GO:0046474 (confirmed from the
OLS ancestor list: GO:0046474 → GO:0006650 via `is_a`), which is accepted on
another row, so it adds nothing; and "metabolic" merges synthesis with
degradation while CarS only synthesises, which is exactly the "imprecise on its
own" sense the policy reserves the action for. `TOO_GENERAL ANCESTOR_OF ACCEPT`
is marked OK in `action_consistency.yaml`. The action judges the term, not the
row: the claim is true and the UniPathway assignment is right.

No `NEW` rows were added. Everything CarS does in vivo is covered by the four
kept/modified claims, and nothing in the literature supports a further process.

## The GO:0046474 / GO:0006650 pair, and the ontology gap

The brief asked not to accept both uncritically. Resolution: accept the
biosynthetic child, mark the metabolic parent TOO_GENERAL. The alternative,
MODIFY-ing GO:0006650 up to GO:0046474, would duplicate a term already present
and is the wrong shape when the specific term is already asserted on its own row.

The sharper question is whether GO:0046474 is itself as specific as it should be.
It is the best **existing** fit, but it is three steps broader than the bacterial
counterpart:

- *E. coli* CdsA, reviewed in this repository, is `involved_in` **GO:0016024
  CDP-diacylglycerol biosynthetic process** and that row is ACCEPTed. GO:0016024
  is a **direct child of GO:0046474** (checked in OLS, via GO:0046341
  CDP-diacylglycerol metabolic process as well).
- The archaeal counterpart — a CDP-archaeol biosynthetic process — **does not
  exist**. An OLS search of GO for `archaeol` returns zero classes, and
  `archaeal lipid biosynthetic process` likewise; the same query shape returns
  GO:0008611 for `ether lipid biosynthetic process`, so the empty results are
  real and not a malformed query.

So the two sides of the *same step of the same pathway* are annotated at
different granularities purely because the archaeal product has no term. That is
the gap that bites here, it is an **ontology** gap and therefore goes in
`proposed_new_terms`, not `knowledge_gaps` — a curator could not close it, and no
wet-lab experiment is needed. Proposed: **CDP-archaeol biosynthetic process**,
parent GO:0046474, mirroring GO:0016024.

I deliberately kept the request narrow — one product of one well-defined reaction
— rather than asking for a general "archaeal-type (isoprenoid ether, G1P)
membrane lipid biosynthetic process". That broader gap is already Plan step 5 /
open ontology question 2 of LIPID_DIVIDE, drafted but not filed, and it is better
raised once as a coherent family of terms covering the whole pathway than
piecemeal from a single gene review. It is restated here as a
`suggested_question` so the gene review points at it without pre-empting it.

### Why not GO:0008611 ether lipid biosynthetic process

Considered and rejected as a `NEW` row, for two independent reasons.

1. **Definition.** GO:0008611 is "lipids that contain (normally) one lipid
   alcohol in ether linkage to one of the carbon atoms (normally C-1) of
   glycerol". Archaeol is a **diether**, at C-2 and C-3. The pcrB review in this
   project argued successfully that the two "normally" hedges stretch to cover
   *heptaprenylglyceryl phosphate* — but HepGP is a **mono**ether, which is why
   that argument worked. It does not carry over to a diether, and pcrB's row is
   noted there as the term's first prokaryotic use.
2. **GO does not use it this way.** QuickGO over GO:0008611 and its descendants:
   **5,432 annotations in total, 0 in Archaea** (`taxonId=2157`,
   `taxonUsage=descendants`). The same query shape, same parameters, returns
   **570** archaeal annotations for GO:0043338, and 5,432 globally for
   GO:0008611, so the query demonstrably can return a positive and the archaeal
   zero is a real convention rather than the clean-false-absence failure mode
   CLAUDE.md warns about. Adding the term to one archaeal protein would be
   inventing a usage, and CarS does not even form the ether bond — both of them
   are made upstream.

## A source defect in the HAMAP rule text

UniProt's `CC FUNCTION` on Q58995 ends:

> This reaction is the third ether-bond-formation step in the biosynthesis of
> archaeal membrane lipids.

The CarS reaction forms a **phosphoanhydride** bond between CMP and the lipid
phosphate. It forms no ether bond, and both ether bonds of archaeol are already
present in the substrate. The record contradicts itself: its own
`CC CATALYTIC ACTIVITY` gives the reaction as DGGGP + CTP + H⁺ = CDP-archaeol +
diphosphate. Jain et al. are explicit that there are exactly two ether-forming
steps and that both are upstream: "The two ethers that link the isoprenoid chains
to carbon 3 and 2 of the *sn* G-1-P backbone are formed by two enzymes of the
prenyl transferase family."

Recorded as a `WRONG_STATEMENT` source defect against UNIPROT on the GO:0043338
row, `requested_change: REPOINT`, suggesting "the third **step**… after the two
ether-bond-forming steps catalysed by GGGP synthase and DGGGP synthase".
Confidence is **PROBABLE**, not CONFIRMED: a loose reading of
"ether-bond-formation step" as "step in ether-lipid formation" is possible, and
the intended meaning is almost certainly "third step of the pathway". But as
written the phrase misdescribes the chemistry, and because it comes from
HAMAP-Rule MF_01117 it is repeated on every archaeal CarS entry, so it is worth
one correction request rather than ignoring.

## Comparison with ECOLI cdsA

The bacterial counterpart review was the most useful single comparator. Where the
two diverge and why:

| | ECOLI cdsA (P0ABG1) | METJA carS (Q58995) |
|---|---|---|
| MF | GO:0004605, ACCEPT, EXP/IDA/IBA/IEA | GO:0043338, ACCEPT, IEA only |
| Generic MF parent | GO:0016772 → MODIFY to GO:0004605 | GO:0016779 → MODIFY to GO:0043338 |
| Product-level process | GO:0016024, ACCEPT (IDA/IMP/IBA/IEA) | **no such term exists**; GO:0046474 ACCEPT |
| Location | GO:0005886 ACCEPT; GO:0016020 MODIFY to it | GO:0005886 ACCEPT (no generic membrane row) |
| Extra branch | GO:0009247 NEW (MPIase glycolipid) | none |

The generic-parent MODIFY and the plasma-membrane ACCEPT are handled identically,
which is the consistency the brief asked for. The one real divergence —
product-level process term — is forced by the ontology, not by a judgement
difference, and is exactly what the proposed term would remove. Note also that
cdsA's review is backed by direct experimental work on the *E. coli* protein
itself while this one rests on orthology, which is the asymmetry item 1 of the
LIPID_DIVIDE handoff was about: the bacterial side has been audited against
evidence, the archaeal side largely against UniRule.

Neither review adds a process term for the branch the other has: CdsA's MPIase
row (GO:0009247) has no archaeal analogue here, and I did not look for one — no
archaeal glycolipid carrier of that kind is described in this literature.

## Left open

- **No methanogen CarS has been purified and assayed.** Noted as suggested
  experiment 1. Until then every annotation on this protein is an orthology
  inference, however well grounded.
- **The CDP-archaeol process term is proposed, not filed.** Belongs with the
  other LIPID_DIVIDE ontology requests.
- **The broader archaeal-type / G1P / isoprenoid-ether process term family** is
  untouched here by design; see LIPID_DIVIDE Plan step 5.
- **PAINT/PTHR39650.** No IBA row exists for this gene, so PANTHER has made no
  ancestral assertion to examine. Whether PAINT has an IBD anywhere on
  PTHR39650, and whether the six short bacterial CarS-like sequences Jain et al.
  report (suggested horizontal transfer) sit inside that family, is the natural
  follow-up for the taxon-shaped-mis-annotation question of LIPID_DIVIDE item 6
  — and a more interesting test case than the G1PDH families, because here the
  bacterial members would be recent transfers rather than deep branches.
