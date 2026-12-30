# Folate granularity analysis: molecule or class?

Prepared for go-ontology issue 33117 (Val Wood: "should GO have folic acid
terms?"). Parent page: [FOLATE](../FOLATE.md). Annotation counts are QuickGO
exact-term counts retrieved on 2026-12-14; they are recorded with their
breakdown in [annotation_counts.yaml](annotation_counts.yaml).

## The question

ChEBI distinguishes a **molecule** from a **class**:

| ChEBI | Name | What it is |
|---|---|---|
| CHEBI:27470 | folic acid | one molecule: fully oxidised pteroyl-mono-L-glutamic acid |
| CHEBI:62501 | folate(2-) | the dianion of that one molecule (protonation state only) |
| CHEBI:37445 | folic acids | the class: pteroic acid conjugated to one or more L-glutamates, any oxidation state, any one-carbon substituent |
| CHEBI:67011 | folates | the conjugate-base class: any deprotonated folic acid |

The protonation pair (27470/62501, 37445/67011) is not the issue. The issue is
that a set of GO terms is defined, in text and in logic, on the **molecule**
while it is used for the **class**.

The terms, their text and logical definitions, and their size:

| GO term | Text definition names | Logical definition (`has (primary) input/participant`) | Direct annotations |
|---|---|---|---|
| GO:0046655 folic acid metabolic process | folic acid, pteroylglutamic acid | CHEBI:62501 | 22,415 |
| GO:0046656 folic acid biosynthetic process | folic acid, pteroylglutamic acid | CHEBI:62501 | 6,095 |
| GO:0046657 folic acid catabolic process | folic acid, pteroylglutamic acid | CHEBI:62501 | 9,748 |
| GO:0005542 folic acid binding | folic acid, pteroylglutamic acid | CHEBI:62501 | 5,868 |
| GO:0008517 folic acid transmembrane transporter activity | folic acid (pteroylglutamic acid) | CHEBI:62501 | 714 |
| GO:0015884 folic acid transport | folic acid (pteroylglutamic acid) | CHEBI:62501 | 521 |
| GO:0098838 folate transmembrane transport | folic acid **or one of its derivatives (DHF, THF, methylene-THF, methyl-THF)** | CHEBI:62501 | 1,413 |
| GO:0061714 folic acid receptor activity | extracellular folic acid | none | 158 |
| GO:0051593 response to folic acid | a folic acid stimulus | (not retrieved) | 139 |
| GO:0043326 chemotaxis to folate | folate | (not retrieved) | 35 |
| GO:0006760 folic acid-containing compound metabolic process | the class (pteroic acid + glutamates) | CHEBI:37445 | 23,391 |
| GO:0009396 folic acid-containing compound biosynthetic process | "folic acid and its derivatives" | CHEBI:37445 | 115,229 |
| GO:0009397 folic acid-containing compound catabolic process | "folic acid and its derivatives" | CHEBI:37445 | 0 |
| GO:0046653 tetrahydrofolate metabolic process | THF | (not retrieved) | 83,876 |
| GO:0046654 tetrahydrofolate biosynthetic process | THF | (not retrieved) | 103,875 |
| GO:0035999 folate cycle (label in current GO; the pinned ontology in `cache/go/terms.csv` still has "tetrahydrofolate interconversion") | one-carbon THF interconversions | (not retrieved) | 121,437 |

Two observations before any biology:

1. **GO:0098838 is already internally inconsistent.** Its text definition is
   the class ("folic acid, or one of its derivatives"), its logical definition
   is the molecule anion CHEBI:62501. Its label uses "folate", the common name
   for the class. So the ontology already acknowledges that "folate" in a
   transport term means the class.
2. **The class-level process terms exist and are used**, and the molecule-level
   terms are near-duplicates of them in practice. GO:0046655 and GO:0006760 have
   nearly the same number of annotations; GO:0046656 is a sibling of the much
   larger GO:0009396 and GO:0046654; GO:0009397, the class-level catabolic term,
   has **no** annotations at all while GO:0046657 has 9,748.

## Where the molecule-level annotations come from

Almost none are experimental. Experimental rows (IDA/IMP/IGI/EXP/IEP/IPI and
EcoCyc ECO:0000269) are 13 for GO:0046655, 19 for GO:0046656, 6 for GO:0046657
and 29 for GO:0005542. The rest is propagation:

| Term | Dominant source | Rows | What drives it |
|---|---|---|---|
| GO:0046655 | TreeGrafter (GO_REF:0000118) | 18,787 | PANTHER PTHR48069 (dihydrofolate reductase) PAINT IBD at PTN000167322, inherited by DHFR across 16,665 taxa |
| GO:0046655 | ARBA (GO_REF:0000117) | 3,128 | ARBA00091997, a FunFam-conditioned rule |
| GO:0046656 | InterPro2GO (GO_REF:0000002) | 5,681 | IPR017824 aminodeoxychorismate lyase class IV (3,952) and IPR003564 dihydroneopterin triphosphate diphosphatase (1,729) |
| GO:0046657 | TreeGrafter | 9,602 | PANTHER PTHR30575 (AbgB / peptidase M20 / PM20D2), PAINT IBD at the root PTN000778600 (seeds *E. coli* AbgA/AbgB), blocked in opisthokonts by an IKR at PTN000778601 |
| GO:0005542 | InterPro2GO | 4,098 | six formiminotransferase (FTCD) domain and superfamily entries (IPR004227, IPR012886, IPR013802, IPR022384, IPR037064, IPR037070) |
| GO:0005542 | UniProt keyword (GO_REF:0000120) | 899 | KW-0290 Folate-binding |
| GO:0005542 | TreeGrafter | 600 | PANTHER PTHR10686 (SLC19 family) nodes, SLC19A1 subfamily |

In every one of these the protein acts on a reduced and/or one-carbon
substituted folate, or on a folate fragment, not on folic acid: DHFR reduces
dihydrofolate; ADC lyase makes p-aminobenzoate; dihydroneopterin triphosphate
pyrophosphatase acts on a pterin; FTCD binds tetrahydrofolate polyglutamate;
AbgAB hydrolyses p-aminobenzoyl-glutamate; the reduced folate carrier has very
low affinity for folic acid (below).

## What forms are actually used in vivo, and do proteins discriminate?

The test the task asked for: does a protein, in its native setting, use folic
acid specifically, or a defined subset of the class, or the class as a whole?

### Background: folic acid is not a natural metabolite

Folic acid is the oxidised, monoglutamate parent of the class. It is the form
in supplements and fortified food because it is stable. It is not an
intermediate of folate biosynthesis (the de novo pathway makes dihydropteroate
and then dihydrofolate) and it is not a cellular folate.

- [source: PMID:19173758 "The parent structure is folic acid, a pharmacologic agent not found in nature."]
- [source: PMID:19706381 "Folic acid is a synthetic oxidized form not significantly found in fresh natural foods; to be used it must be converted to tetrahydrofolate by dihydrofolate reductase (DHFR)."]
- [source: PMID:19173758 "The predominant natural folate in the diet and blood of humans and rodents is 5-methylTHF"]; dietary folates are mainly 5-methyl-THF
  polyglutamates, hydrolysed to monoglutamates before absorption
  [PMID:19173758].

So a GO term defined on folic acid, used for in vivo biology, describes
something that happens only where a synthetic vitamer has been supplied.

### 1. Folate receptors (FOLR1/FRα, FOLR2/FRβ, FOLR3/FRγ)

- **In vivo ligand**: plasma 5-methyl-THF (monoglutamate); folic acid only
  after supplementation.
- **Discrimination**: real, but inside the class and not in favour of folic
  acid specifically. FRs bind folic acid very tightly ([source: PMID:19173758 "FRs have high affinity for folic acid (Kd 1–10 nM)"]), and the folic acid complex is
  what was crystallised [PMID:23851396]. FRα and FRβ differ in stereospecificity
  and affinity for reduced folates: FRβ binds (6S)-5-methyl-THF about 50-fold
  less well than FRα, attributable to three residues
  [PMID:9166787, PMID:10196192, PMID:19173758].
- **Granularity verdict**: the activity is folate (class) receptor activity.
  GO:0061714 "folic acid receptor activity" should be class-level (rename to
  "folate receptor activity", which is already its exact synonym). The
  FRα/FRβ difference is a ligand-preference difference within the class that
  GO captures through `has_input` extensions (e.g. CHEBI:15641
  5-methyltetrahydrofolic acid), not through separate terms.

### 2. Reduced folate carrier (SLC19A1/RFC)

- **In vivo substrate**: 5-methyl-THF and other reduced folate
  monoglutamates, exchanged for organic phosphates; also 2'3'-cGAMP and other
  cyclic dinucleotides [PMID:31511694, PMID:31126740].
- **Discrimination**: strong, **against** folic acid. [source: PMID:19173758 "The Km for 5-methylTHF, 5-formylTHF, and MTX influx mediated by RFC is in the 3–7 µM range"] while [source: PMID:19173758 "RFC has a very low affinity for folic acid (Ki ∼ 150–200 µM)"].
- **Granularity verdict**: annotating RFC to "folic acid binding" or "folic
  acid transmembrane transporter activity" reverses its specificity. The right
  terms are the class-level ones (GO:0098838 folate transmembrane transport,
  GO:0008518 folate:monoatomic anion antiporter activity), optionally with a
  reduced-folate `has_input`. This is the clearest case that the molecule-level
  label is actively misleading, not merely imprecise. The 600 TreeGrafter
  GO:0005542 rows on PTHR10686 SLC19A1 nodes are this error at scale.

### 3. Proton-coupled folate transporter (SLC46A1/PCFT)

- **In vivo substrate**: dietary folate monoglutamates (mostly 5-methyl-THF)
  in the acidic proximal intestine, and folates leaving acidified endosomes
  [PMID:17129779, PMID:19173758].
- **Discrimination**: little between folic acid and reduced folates; PCFT is
  [source: PMID:19173758 "a high-affinity folate transporter with a low pH optimum"], with [source: PMID:19173758 "a Km for folic acid at or below 1µM"], and folic acid and 5-methyl-THF have
  [source: PMID:19173758 "comparable affinities"].
- **Granularity verdict**: class-level transporter. Because it happens to
  carry folic acid well, a folic acid annotation here is not wrong, but it is
  not more specific either; GO:0140211 "folic acid:proton symporter activity"
  should be "folate:proton symporter activity".

### 4. Mitochondrial carrier SLC25A32 (MFT) and the yeast/pombe orthologues

- SLC25A32 was cloned by complementing a CHO mutant that cannot accumulate
  folates in mitochondria [PMID:10978331]. Later work showed it is primarily
  an FAD carrier and that its folate phenotype is at least partly indirect,
  through FAD-dependent one-carbon enzymes [PMID:35727412]. The existing repo
  review of SLC25A32 already reflects this.
- **Granularity verdict**: where a folate transport activity is real, the
  substrate is THF (a reduced class member), so any folate transport
  annotation should be class-level. Whether SLC25A32 and yeast FLX1 transport
  folate at all is a separate, open question, handled in the gene reviews.

### 5. Plant and bacterial folate transporters

- The Arabidopsis plastid envelope BT1-family protein At2g32040 and its
  Synechocystis homologue let *E. coli* folate mutants grow [source: PMID:16162503 "on 5-formyltetrahydrofolate or folic acid but not on 5-formyltetrahydrofolate triglutamate"]. So they discriminate **monoglutamate vs
  polyglutamate**, not oxidised vs reduced; knocking out At2g32040 changed the
  plastid 5-methyl-THF proportion [PMID:16162503].
- Bacterial ECF-FolT binds folate in a high-affinity S-component site
  [PMID:23584589, PMID:27026363]; structures are with folic acid, but the
  natural substrates are the folates the cell scavenges.
- *E. coli* AbgT does not transport folate at all: it takes up the folate
  catabolite p-aminobenzoyl-glutamate [PMID:17307853].
- **Granularity verdict**: class-level, with the mono- vs polyglutamate
  distinction as the one biologically real discrimination in transport. That
  distinction is captured better by a `has_input` (monoglutamate form) than by
  a parallel term tree.

### 6. Polyglutamylation and its reversal: FPGS/FolC and gamma-glutamyl hydrolase

- FPGS strongly discriminates oxidation and substitution state:
  [source: PMID:8662720 "Tetrahydrofolate and dihydrofolate were the most effective substrates, while 5-substituted folates were poor substrates"]; folic acid
  itself is a weaker substrate than its dideaza analogues
  [PMID:2904278]. Because 5-methyl-THF is a very poor substrate, the
  circulating folate must be demethylated by methionine synthase before it can
  be retained [PMID:3335280].
- GGH (lysosomal) and intestinal glutamate carboxypeptidase II remove the
  polyglutamate tail [PMID:19173758].
- **Granularity verdict**: the discrimination that matters is "reduced,
  unsubstituted folate" (THF/DHF) as the FPGS acceptor, which GO already
  expresses with GO:0004326 tetrahydrofolylpolyglutamate synthase activity and
  GO:0046901 tetrahydrofolylpolyglutamate biosynthetic process. Folic acid
  terms add nothing.

### 7. DHFR, including the folic acid reduction

- DHFR's physiological reaction is DHF → THF. It *also* reduces folic acid to
  DHF (GO:0033560 folate reductase activity, which is correctly a
  molecule-level MF). In human liver this is "extremely slow", under 2% of the
  rat rate [PMID:19706381]. Bacterial DHFR is much worse: avian DHFR [source: PMID:8634297 "is 400 times more specific for folate than the Escherichia coli reductase"].
- **Granularity verdict**: folate reductase activity is the one place where
  the specific molecule is the right term, because the reaction really is on
  folic acid. It is a vertebrate secondary activity relevant to supplementation
  (KEEP_AS_NON_CORE), not a property of the DHFR family. The family-wide PAINT
  IBD of GO:0046655 at PTN000167322 (the source of 18,787 TreeGrafter rows,
  including on every bacterial FolA) should be retired: PAINT already asserts
  GO:0046654 tetrahydrofolate biosynthetic process at the same node.

### 8. Tetrahydrofolate one-carbon enzymes (SHMT, MTHFD1/FolD, MTHFR, ALDH1L1, MTHFS, TYMS, MTR, ADE3/MIS1)

- All act on THF or a one-carbon THF, mostly as polyglutamates
  ([source: PMID:19173758 "The folate polyglutamate derivatives are, with few exceptions, the preferred substrates for one-carbon transfer reactions"]).
  Each enzyme is highly specific for **its** one-carbon form, and that
  specificity is already in the MF term (e.g. GO:0004489
  methylenetetrahydrofolate reductase activity).
- **Granularity verdict**: the BP is GO:0035999 folate cycle (or a specific
  child) or GO:0046653. GO:0046655 on these genes (13 KEEP_AS_NON_CORE, 8
  ACCEPT, 15 MODIFY in this repo, see below) is a mis-scoped synonym of
  GO:0006760.

### 9. De novo biosynthesis (folB, folK, folP, folC, folA; pabA/pabB/pabC; FOL1/FOL2/FOL3, ABZ1/ABZ2)

- The pathway product is THF (via 7,8-dihydropteroate and 7,8-dihydrofolate),
  never folic acid; see `modules/tetrahydrofolate_biosynthesis.yaml`.
- **Granularity verdict**: GO:0046656 "folic acid biosynthetic process" is a
  misnomer for all of these. Its synonyms ("folate biosynthesis") and its
  UniProt keyword mapping (KW-0289 Folate biosynthesis) show it was always meant
  as the class. GO:0046654 tetrahydrofolate biosynthetic process (103,875 rows)
  and GO:0009396 already cover it. Yeast reviews in this repo already MODIFY
  GO:0046656 → GO:0046654.

### 10. Catabolism and salvage (AbgAB, AbgT, PM20D2, ferritin)

- Folate catabolism in vivo is oxidative C9–N10 scission of labile reduced
  folates into a pterin and p-aminobenzoyl-glutamate; ferritin heavy chain can
  catalyse it [PMID:11375437]. [source: PMID:17698154 "Folates break down in vivo to give pterin and p-aminobenzoylglutamate (pABAGlu) fragments"], and plants hydrolyse pABAGlu
  back to the biosynthetic precursor p-aminobenzoate [PMID:17698154]. Nothing
  degrades "folic acid" specifically.
- *E. coli* AbgAB hydrolyses p-aminobenzoyl-glutamate to p-aminobenzoate and
  glutamate, and AbgT takes it up, enabling pABA auxotrophs to grow on it
  [PMID:17307853]. The authors note that the true physiological substrate may be
  a related molecule.
- The purified AbgAB enzyme barely touches folic acid: [source: PMID:20190044 "Folic acid and a variety of dipeptides served as poor substrates of PGH"]. The
  *E. coli* selection that first found abgT was a selection for growth [source: PMID:9829935 "on folic acid"], and [source: PMID:9829935 "Supplementation was shown to be due to p-aminobenzoyl-glutamate present as a breakdown product in commercial folic acid preparations"], a cautionary case for folic-acid-based assays.
- The PTHR30575 root node (PTN000778600) carries GO:0046657 and GO:0071713
  seeded by AbgA/AbgB, and also a dipeptidase IBD seeded only by mammalian
  PM20D2, a β-alanyl-lysine dipeptidase [PMID:24891507]. PAINT blocks the folate
  terms in opisthokonts with an IKR at PTN000778601, so animal PM20D2 carries
  NOT rows; the dipeptidase term, in turn, descends to AbgAB, which is not a
  dipeptidase. The root is the wrong place for either function.
- **Granularity verdict**: AbgAB is a para-aminobenzoyl-glutamate hydrolase
  (GO:0071713, which is correct and molecule-specific because the substrate
  really is one molecule) acting in folate **salvage**; GO:0046657 is wrong for
  it. The class-level GO:0009397 is the defensible parent for genuine folate
  degradation, and a new process term for p-aminobenzoyl-glutamate catabolism
  or folate salvage is needed (see proposals).

### 11. Responses and signalling

- GO:0051593 response to folic acid (139 rows) is mostly IEP/IEA from
  supplementation experiments, which is the "compound used in the experiment"
  antipattern. GO:0071231 cellular response to folic acid (133) likewise.
- GO:0043326 chemotaxis to folate (35) and GO:0106063 G protein-coupled folate
  receptor activity (Dictyostelium fAR1) are the one area where the oxidised
  molecule may be close to the natural cue: *Dictyostelium* chases bacteria by
  sensing folate they release, and fAR1 was identified with folic acid as
  ligand [PMID:26906738]. Even here the term is already labelled "folate", and
  the bacterial cue is a mixture of folates and pterins, so class level is
  still right.

## Conclusion: where the terms should sit

1. **The class (CHEBI:37445 / its conjugate base CHEBI:67011) is the right
   level for every process, binding and transport term.** No protein family we
   examined has evolved to act on folic acid specifically; the in vivo folates
   are reduced, mostly one-carbon substituted, often polyglutamylated, and
   folic acid appears only through supplementation.
2. **Real discrimination exists, but it is along other axes**, and GO already
   has, or should express with extensions, the right handles:
   - oxidation/one-carbon state: enzyme MFs are already reaction-specific
     (DHFR, MTHFR, SHMT, FPGS acceptor);
   - monoglutamate vs polyglutamate: the transport/retention axis (BT1, RFC,
     PCFT vs FPGS/GGH); use `has_input` CHEBI monoglutamate forms, or the
     existing GO:0046900/0046901 polyglutamate terms;
   - stereochemistry and affinity (FRα vs FRβ): ligand preference, not a new
     term.
   None of these axes is "folic acid vs other folates", so rolling the
   molecule-level terms up to the class loses no real specificity.
3. **Keep molecule-level terms only where the reaction is on the molecule**:
   GO:0033560 folate reductase activity (folic acid → DHF), GO:0051871
   dihydrofolic acid binding, GO:0071713 para-aminobenzoyl-glutamate hydrolase
   activity.

## Concrete proposals for GO

| # | Term | Proposal | Rationale |
|---|---|---|---|
| 1 | GO:0046655 folic acid metabolic process | Merge into GO:0006760 (relabel the target "folate metabolic process"; keep "folic acid metabolic process" as a broad/related synonym) | Annotated genes are folate-class genes; text, label and use disagree |
| 2 | GO:0046656 folic acid biosynthetic process | Merge into GO:0009396 (relabel "folate biosynthetic process") | No pathway makes folic acid; KW-0289 mapping already means the class |
| 3 | GO:0046657 folic acid catabolic process | Obsolete, consider GO:0009397 and the new term in 10 | Zero genes degrade folic acid as such; current use is AbgAB (pABA-Glu hydrolase, folic acid a poor substrate) propagated from one root PAINT node |
| 4 | GO:0006760 / GO:0009396 / GO:0009397 | Relabel "folate metabolic / biosynthetic / catabolic process"; change logical definitions from CHEBI:37445 to CHEBI:67011 (conjugate-base convention, matching other GO anion terms) | Make the class terms the obvious target |
| 5 | GO:0005542 folic acid binding | Rename "folate binding" (existing exact synonym), redefine on the class, logical definition on CHEBI:67011 | Most annotations are FTCD/THF-binding and RFC (which barely binds folic acid) |
| 6 | GO:0008517 / GO:0015884 | Rename "folate transmembrane transporter activity" / "folate transport", redefine on the class | Transporters carry reduced folates; RFC discriminates against folic acid |
| 7 | GO:0098838 folate transmembrane transport | Change logical definition from CHEBI:62501 to CHEBI:67011 to match its text | Text/logic mismatch |
| 8 | GO:0140211 folic acid:proton symporter activity; GO:1904447, GO:1904947 folate import terms | Rename/redefine on the class (GO:1904447 and GO:1904947 text definitions say "folic acid") | PCFT and mitochondrial import carry reduced folates |
| 9 | GO:0061714 folic acid receptor activity | Rename "folate receptor activity", define on the class | In vivo ligand is 5-methyl-THF |
| 10 | NTR | "para-aminobenzoyl-glutamate catabolic process" (not is_a GO:0009397: pABA-Glu has no pterin, so it is a folate breakdown product, not a member of CHEBI:37445; parent under N-acyl-amino-acid/amide catabolism, optionally part_of a new "folate salvage" process; has_primary_input CHEBI:60903 N-(4-aminobenzoyl)-L-glutamate, checked in OLS) | Correct BP for AbgAB/AbgT and the (still unidentified) plant pABA-Glu hydrolase [PMID:17698154] |
| 11 | GO:0051593 / GO:0071231 response to folic acid | Keep but add a usage comment: do not annotate supplementation experiments; prefer "response to folate" for in vivo status | Experimental-compound antipattern |
| 12 | GO:0033560 folate reductase activity, GO:0051871 dihydrofolic acid binding | Keep as molecule-level | The reaction or ligand really is the molecule |

## Where the PAINT evidence lives

The PAINT claims above can be checked from repository files:
`interpro/panther/PTHR48069/PTHR48069-paint.tsv` (both the GO:0046655 and the
GO:0046654 IBD at PTN000167322), `interpro/panther/PTHR10686/PTHR10686-paint.tsv`
(GO:0005542 at PTN002581208, single seed) and, once the biosynthesis content PR
merges, `interpro/panther/PTHR30575/PTHR30575-paint.tsv` and
`PTHR30575-tree-nodes.yaml` (root IBDs at PTN000778600 seeded by AbgA/AbgB and
by mammalian PM20D2; opisthokont IKR at PTN000778601). The InterPro2GO
mappings (IPR017824, IPR003564 to GO:0046656) are in the cached InterPro2GO
data. The family review `PTHR48069-review.yaml` on `main` currently assesses
the GO:0046655 IBD as SOUND; the biosynthesis content PR revises it to
TERM_SUPERSEDED with a REMOVE_IBD request, which is itself an instance of the
repo-internal disagreement documented below.

## Annotation impact

| Change | Rows that move | Main pipelines to update |
|---|---|---|
| Merge GO:0046655 → GO:0006760 | 22,415 | PAINT PTHR48069 PTN000167322 (retire the GO:0046655 IBD; GO:0046654 already at the node) → 18,787 TreeGrafter + 104 IBA; ARBA00091997 (3,128); Ensembl projections (202); Reactome R-HSA-196757 (10) |
| Merge GO:0046656 → GO:0009396 | 6,095 | InterPro2GO IPR017824 and IPR003564 (5,681) should map to GO:0046654 (or GO:0009396); UniProt KW-0289 mapping |
| Obsolete GO:0046657 | 9,748 | PAINT PTHR30575 PTN000778600/601 → TreeGrafter (9,602) + IBA (68); replace with GO:0071713 (already co-propagated, 9,675 rows) plus the NTR, and the opisthokont IKR already keeps it off PM20D2 |
| Rename GO:0005542 | 5,868 (no reannotation needed if renamed) | InterPro2GO FTCD entries (4,098) become correct as "folate binding"; TreeGrafter PTHR10686 SLC19A1 nodes (600) become correct |
| Rename transport/receptor terms | ~1,400 | none, label/definition change only |

Merges and renames at the class level need no curator re-annotation: every
existing row stays true. Only the GO:0046657 obsoletion requires moving rows,
and those are almost all one PAINT node.

## How this repo's reviews currently treat the terms

A scan of all gene reviews (2026-12-14) shows the corpus disagrees with itself,
which is itself evidence that the terms are ambiguous to curators:

| Term | ACCEPT | KEEP_AS_NON_CORE | MODIFY | Other |
|---|---|---|---|---|
| GO:0046655 | 8 | 13 | 15 (→ GO:0035999, GO:0006761, GO:0046901) | 1 MARK_AS_OVER_ANNOTATED |
| GO:0046656 | 4 | 0 | 12 (→ GO:0046654, GO:0006761, GO:0035999) | |
| GO:0005542 | 12 | 1 | 0 | 1 MARK_AS_OVER_ANNOTATED |
| GO:0008517 | 7 | 2 | 0 | 1 REMOVE |

Human reviews tend to ACCEPT (reading "folic acid" as the class); yeast
reviews MODIFY to GO:0046654/GO:0035999 (reading it as the molecule). The
gene reviews in this project follow the second reading for process terms and
explain it in each `reason`, but keep binding/transport rows (which have no
class-level sibling yet) and note the rename proposal.

## Implications for modules

Modules in this repo describe mechanisms, so they should name the class and
put real discrimination in the parts: the uptake module distinguishes
monoglutamate transport (PCFT, RFC, BT1, FolT) from polyglutamate retention
(FPGS) and receptor-mediated endocytosis (FR); the folate-cycle module
distinguishes one-carbon states through each part's MF; the biosynthesis
module ends at THF/THF-polyglutamate, never folic acid. None needs a folic
acid term.
