# AERPE egsA (Q9YER2) — curation notes

sn-Glycerol-1-phosphate dehydrogenase (G1PDH, Gro1PDH), EC 1.1.1.261, from
*Aeropyrum pernix* K1. Reviewed 2026-12-27 as item 1 of the
[LIPID_DIVIDE](../../../projects/LIPID_DIVIDE.md) handoff — the archaeal
comparator for the already-merged bacterial review `genes/BACSU/egsA/`.

## Journal

### What was available

GOA has eight rows, **all IEA**, and cites **no PMIDs** — only `GO_REF:0000002`
(InterPro2GO), `GO_REF:0000116` (Rhea), `GO_REF:0000117` (ARBA) and
`GO_REF:0000120` (combined IEA). Confirmed from the REFERENCE column of
`egsA-goa.tsv`: there are **no IBA rows**, so `just phylo` was not run and
there is no PAINT node to argue with. That absence is itself worth noting —
this is a well-characterised enzyme with a dedicated HAMAP rule
(`MF_00497_A`) and an archaeal-specific InterPro signature, yet PAINT has
placed no node over it.

The provider deep-research file `egsA-deep-research-asta.md` is **useless for
this gene**. Its twenty retrieved references are database and tooling papers —
PhosphoSitePlus, WormBase 2024, the Genomics 2 Proteins portal, KlinkPPI, a
diet–gut-microbiome study — and not one concerns glycerol-1-phosphate
dehydrogenase, archaeal lipids or *Aeropyrum*. The file was left **verbatim and
unedited** as provider content, recorded in `references` with
`relevance: NONE`, `correctness: LOW_QUALITY`, and not cited anywhere. All the
literature used here was found instead by following the UniProt `RN` block into
PubMed.

By contrast `egsA-uniprot.txt` is unusually rich: curated `FUNCTION`, two
`CATALYTIC ACTIVITY` Rhea reactions, `COFACTOR`, `ACTIVITY REGULATION`, a full
`BIOPHYSICOCHEMICAL PROPERTIES` kinetics block, `SUBUNIT`, three catalytic
Zn(2+) `BINDING` features and five `MUTAGEN` features — most of it carrying
`ECO:0000269` from the two primary papers. `PE 1: Evidence at protein level`.
Most of this review's `supported_by` quotes come from there.

### The literature on this exact protein

Two primary papers, both on *A. pernix* K1 itself, both found via PubMed and
both cached (abstract-only; neither PMC nor the publisher served full text,
and the Wiley PDF route returned only the abstract):

- **[PMID:11846799](https://doi.org/10.1046/j.0014-2956.2001.02731.x)** Han,
  Kosugi, Ishida & Ishikawa (2002) *Eur J Biochem* — the two-substrate kinetic
  study. This is the paper behind the EC number and both Rhea reactions.
  [source: PMID:11846799 "The enzyme showed substrate specificity for NAD(P)H-dependent dihydroxyacetone phosphate reduction and NAD(+)-dependent glycerol-1-phosphate (Gro1P) oxidation."] and, decisively for the cofactor question,
  [source: PMID:11846799 "For the production of Gro1P in A. pernix cells, NADPH is the preferred coenzyme rather than NADH."] with the counterpoint
  [source: PMID:11846799 "NADP(+)-dependent Gro1P oxidation was not observed with this enzyme."] Also: dimer by gel filtration, optimum 94–96 °C, ordered bi-bi.
- **[PMID:15876564](https://doi.org/10.1155/2005/257264)** Han & Ishikawa (2005)
  *Archaea* — the active-site paper.
  [source: PMID:15876564 "The enzyme was found to be a zinc-dependent metalloenzyme, containing one zinc ion for every monomer protein that was essential for activity."] and
  [source: PMID:15876564 "it was clarified that residues D191, H271 and H287 participate in the catalytic activity of the enzyme by binding the zinc ion"], with the
  double mutant losing both activity and zinc.

**The project page's "Carbone et al. 2015 lineage" attribution is wrong for this
accession, and it was worth checking.** `PMID:26175150` (Carbone *et al.* 2015,
*J Biol Chem*) is real and highly relevant to the divide, but its structures are
of ***Methanocaldococcus jannaschii*** G1PDH:
[source: PMID:26175150 "the first structures of archaeal G1PDH from the hyperthermophilic methanogen Methanocaldococcus jannaschii"]. **No structure of the *A. pernix*
enzyme has ever been published.** What *A. pernix* has is the mechanistic and
kinetic lineage (Han & Ishikawa), which is why its active-site assignment rests on
mutagenesis guided by the glycerol dehydrogenase fold rather than on its own
coordinates. This is recorded in the `reference_review` for PMID:26175150 and as
the second knowledge gap. A third archaeal structure exists for *Pyrobaculum
calidifontis* with a reportedly divergent coenzyme-binding mode (Hayashi *et al.*,
*Proteins*, doi:10.1002/prot.25161), found from the Wiley "Recommended" list; not
cited, since it is a different organism and was not read.

### Residue numbering: an 18-residue offset, fully resolved

The 2005 paper names its mutants **D144, D191, H271, H287**; UniProt places the
equivalent features at **126, 173, 253, 269** — a uniform offset of exactly 18.
This is not an error by either party. The 2002 companion paper states the gene is
[source: PMID:11846799 "1113 nucleotides"], i.e. 370 codons plus stop; UniProt sequence
**version 2 (26-JUN-2007)** is 352 residues, 370 − 18, after the N-terminal
protein sequencing in that same paper corrected the start site. Each of Asp-126,
Asp-173, His-253 and His-269 was checked against the deposited 352-residue
sequence in `egsA-uniprot.txt` and is the stated residue type. Recorded in the
`reference_review` for PMID:15876564 rather than as a `source_defects` entry or a
`residue_mappings` block: nothing is defective, and the paper's numbering refers
to a translation that is no longer a UniProtKB sequence version, so pinning a
`ResiduePosition` to it would assert more precision than exists. **No residue
number should be carried between that paper and the entry without the offset.**

### GO:0050492 — the row the brief flagged, checked first

The brief described `GO:0050492` as "glycerol-1-phosphatase, a different EC
class" and asked for an EC-class ruling. **Checked against OLS before acting, per
CLAUDE.md's rule about not overruling the deterministic pipeline from memory:**
GO:0050492 is *"glycerol-1-phosphate dehydrogenase [NAD(P)+] activity"*, defined
as `NAD(P)+ + sn-glycerol-1-phosphate = NAD(P)H + H+ + dihydroxy-acetone-phosphate`
— this gene's own core activity, EC 1.1.1.261, and the parent of GO:0106357 and
GO:0106358. (GO's actual phosphatase term is `GO:0000121` *sn*-glycerol
1-phosphatase activity, which is not on this gene.) No mis-mapping, no EC-class
conflict: EC 1.1.1.261 is the EC number on the UniProt record itself. The
coordinator confirmed the correction mid-task. Nothing was built on the wrong
premise.

### Cofactor: letting the evidence choose, and diverging from BACSU

The brief's warning against "accepting both reflexively" is the right instinct
but the evidence here supports both, and supports **NADP as the primary one** —
the opposite of BACSU. Side by side:

| | BACSU AraM | AERPE EgsA |
|---|---|---|
| Catalytic metal | **nickel** | **zinc** (1 per subunit, EDTA-labile) |
| NAD vs NADP | NAD(H) favoured **~128-fold** by kcat/KM | KM 0.032 mM NADH vs 0.044 mM NADPH — **near parity** |
| Authors' in vivo call | not made | **NADPH preferred** for Gro1P production |
| G1P lipids in organism | minor species, flux undemonstrated | **the entire membrane** |

So the merged BACSU review's `MODIFY` of GO:0050492 into its two children, with
NADP as `KEEP_AS_NON_CORE`, is right *for Bacillus*: there a `[NAD(P)+]` term
puts on an equal footing two cofactors that differ 128-fold, and splitting it
records the asymmetry. Here the parent is simply an accurate description, so
GO:0050492 is **ACCEPT** and both children are **ACCEPT** and core. This is a
deliberate divergence, argued on AERPE's evidence, not a reflexive copy of either
the BACSU action or its inverse.

One honest wrinkle kept in the GO:0106358 `reason` rather than buried: the
NADP(+)-dependent *oxidation* of G1P was **not detected**. GO catalytic-activity
terms name a reaction without committing to a direction, and the half that was
measured (NADPH-dependent reduction of DHAP) is the physiologically meaningful
one, so the row stands. And the preference claim itself is an inference from a
two-fold KM difference plus an unmeasured assumption about intracellular NADPH
and NADH pools in a hyperthermophile — the first knowledge gap, `MF_DARK`.

### GO:0006650 → GO:0046474: where the archaeon earns what Bacillus could not

MODIFY, on two separate judgements that both go the same way in an archaeon.

**Participation.** EgsA builds the glycerol residue that GO:0006650's definition
is written around, and fixes the stereochemistry every later ether-forming and
headgroup step inherits. This is the *scaffold*-shaped case of CLAUDE.md's three
(thyroglobulin, fibrin, C3), not the substrate-shaped one: the product is not
consumed and discarded, it **becomes the backbone of the lipid**. The product's
stereochemistry *is* the archaeal membrane
[source: PMID:15876564 "is key to the formation of the enantiomeric configuration of the glycerophosphate backbone (sn-glycerol-1-phosphate) of archaeal ether lipids"].

**Comparator check, run positively.** E. coli **gpsA** (P0A6S7) is the enzyme in
the *same role* for the mirror-image enantiomer, and it carries `GO:0046474` by
**IBA plus three independent IMP rows**, as well as `GO:0006072` and `GO:0046167`.
The query returns positives, so the comparator result is readable in the
direction that matters: GO's convention annotates the backbone dehydrogenase to
the lipid biosynthetic process. (Checked from gpsA's GOA; its own review is still
seeded at PENDING, so no conclusion was drawn from it.)

**Direction.** KM 0.29–0.46 mM for DHAP against 8.92 mM for G1P — twenty- to
thirty-fold toward synthesis — plus the authors' explicit in vivo call. So the
biosynthetic child, not the bare metabolic parent.

**Caveat recorded, not hidden.** This remains a pathway-logic inference: there is
no *egsA* knockout or isotopic tracing in *A. pernix*, which is a
non-genetically-tractable hyperthermophile. What makes it safe where BACSU's
equivalent was left `UNDECIDED` is that the archaeal lipid stereochemistry is
itself an observation, and this enzyme is the only known route to it — whereas in
*B. subtilis* G1P lipids are a minor species, the flux was never shown, and
engineered *E. coli* makes archaeal lipids without AraM at all.

### The remaining rows

- **GO:0005737 cytoplasm — ACCEPT.** *A. pernix* is an archaeon, i.e. a
  **prokaryote**, so CLAUDE.md's "Prokaryotes" clause applies: cytoplasm is the
  main localisation contrast, informative, and **never `TOO_GENERAL`** here. Also
  correct on the merits — soluble 72.4 kDa dimer on gel filtration, no signal
  peptide or TM segment in the feature table, soluble cytosolic co-substrates.
  Noted that the UniProt statement is `ECO:0000305` (curator inference), not a
  fractionation, and that the membrane association of the *downstream* GGGP
  synthase step is a property of that enzyme, not evidence about this one.
- **GO:0016614 and GO:0016616 — TOO_GENERAL.** Both are substrate-free ancestors
  of terms this review keeps (GO:0050492 / GO:0106357 / GO:0106358), so they add
  nothing once those stand. Not `MODIFY`, because under the 2026-11-14 maintainer
  ruling the bar for MODIFY is *this row's own evidence*: GO:0016614 rests on
  IPR016205 (Glycerol_DH), a PIRSF shared with glycerol dehydrogenase proper, and
  GO:0016616 rests on an ARBA rule, which is an unvetted prediction that cannot be
  cited as support at all. The specificity in this review comes from the
  archaeal-specific IPR023002 signature and the kinetics, cited on other rows.
  Neither action says the chemistry is wrong.
- **GO:0046872 metal ion binding — MODIFY → `GO:0008270` zinc ion binding.** The
  one row where the deeper term is established *directly and experimentally on
  this protein*: metal identified, one ion per monomer, essential, three
  coordinating residues by mutagenesis, EDTA-labile, `ECO:0000269` throughout. An
  `is_a` refinement, so an ordinary one. `TOO_GENERAL` was rejected because its
  definition requires a more specific term asserted *elsewhere in the review*, and
  no other metal-binding row exists. **Do not propagate the zinc assignment to or
  from BACSU AraM, which is nickel-dependent** — this is the one place the two
  enzymes differ in chemistry rather than in degree.

### Ontology gap, confirmed by query

QuickGO returns **no biological-process term of any kind for glycerol
1-phosphate**, while the 3-phosphate enantiomer has both `GO:0006072` and
`GO:0046167`. That forces every G1PDH review to choose between saying nothing
about the reaction's product and reaching straight to a lipid-level term.
Recorded as a `proposed_new_terms` entry for *sn*-glycerol 1-phosphate
biosynthetic process under `GO:0090407`. The BACSU review already carries the
same proposal; keeping it on both is deliberate — together they show the term is
wanted on both sides of the divide, and AERPE is the clean case where the
product's fate is not in doubt.

### Left undecided

**Nothing.** Every row was resolved on evidence. The two residual uncertainties —
which nicotinamide cofactor operates in vivo, and the absence of a crenarchaeal
structure — are genuine biological unknowns that only wet-lab work can close, so
they are `knowledge_gaps` with `BIOLOGY`/`MF_DARK` and paired
`suggested_experiments`, not `UNDECIDED` actions and not `CURATION` gaps.

### Validation

`just validate AERPE egsA` → **Valid**. `just validate-quotes` → **51 quotes
verified, 0 failures, 0 unchecked**. `just backfill-record-sections` added
`record_section` to all 26 UniProt quotes with 0 mismatches. The sole substantive
warning is that no annotation cites the deep-research file — correct and
intended, for the reason given at the top of these notes.
