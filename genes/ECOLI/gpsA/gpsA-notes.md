# gpsA (ECOLI, P0A6S7) — curation notes

Glycerol-3-phosphate dehydrogenase [NAD(P)+], EC 1.1.1.94. Reviewed as item 1 of the
handoff in `projects/LIPID_DIVIDE.md`: the G3P-side comparator against which the archaeal
and Bacillus G1P dehydrogenases (EgsA/AraM) are read.

26 GOA rows reviewed, one `NEW` row added. Reviewed 2026-12-27.

## Source material, and what was usable

- `gpsA-uniprot.txt` is a well-curated Swiss-Prot entry (PE 1). FUNCTION, CATALYTIC
  ACTIVITY (both cofactor reactions, with `PhysiologicalDirection=right-to-left`),
  ACTIVITY REGULATION, the full kinetic table and SUBUNIT all carry `ECO:0000269` tags
  keyed to PMID:28326, PMID:355254 and PMID:4597451. This is the backbone of the review.
- `gpsA-phylo.yaml` (PANTHER 19.0, PTHR11728, 344 leaves) was read for all four IBA rows.
- Six cached publications. **Only PMID:18304323 has full text.** PMID:28326 is abstract-only
  but the abstract is unusually detailed. PMID:355254 has **no abstract at all** — the cache
  holds only the title, so every claim keyed to it is supported here through the curated
  UniProt statements that cite it, never through any description of its experiments.
- `just fetch-fitness ECOLI gpsA` had failed before this review began; no fitness artifact
  exists, and none is cited.
- **`gpsA-deep-research-asta.md` is an off-target retrieval failure.** All twenty papers
  returned are bioinformatics-methods and database-description articles (LIPID MAPS proteome
  database, an avian immunome database, PubChem text mining, network pharmacology of *Ginkgo
  biloba*); not one concerns glycerol-3-phosphate dehydrogenase, gpsA, or *E. coli* lipid
  precursor synthesis, and the snippets are about UniProt identifier mapping. Nothing in it
  was used. Preserved verbatim as provider content, per the standing rule, and recorded as
  `relevance: NONE / correctness: LOW_QUALITY` in `references` so the failure is visible.

## The biology, as I read it

GpsA reduces DHAP to sn-glycerol 3-phosphate, using NADPH or NADH
[source: file:ECOLI/gpsA/gpsA-uniprot.txt "Catalyzes the reduction of the glycolytic intermediate"] [source: file:ECOLI/gpsA/gpsA-uniprot.txt "Is able to use both NADPH and NADH with similar"]. It is the committed branch at which
carbon leaves central carbon metabolism for membrane lipid synthesis, and the reaction sets
the *sn*-3 stereocentre every bacterial glycerophospholipid backbone carries.

**Direction is settled, several ways over.** UniProt gives the physiological direction of
both cofactor reactions as right-to-left (DHAP reduction)
[source: file:ECOLI/gpsA/gpsA-uniprot.txt "PhysiologicalDirection=right-to-left"]; Vmax is 78 for
NADPH-dependent DHAP reduction against 0.47 µmol/min/mg for NADP(+)-dependent G3P oxidation,
~165-fold [source: file:ECOLI/gpsA/gpsA-uniprot.txt "Vmax=78 umol/min/mg enzyme for the NADPH-dependent dihydroxyacetone"] [source: file:ECOLI/gpsA/gpsA-uniprot.txt "Vmax=0.47 umol/min/mg enzyme for the NADP(+)-dependent sn-glycerol"]; the enzyme is
allosterically inhibited by G3P, its *product* in the reductive direction [source: file:ECOLI/gpsA/gpsA-uniprot.txt "Is allosterically inhibited by G3P, the product of"]; and the genetics is decisive — the G3P
auxotrophs were selected in a strain *already unable* to catabolise G3P aerobically
[source: PMID:4591941 "from a strain which cannot aerobically catabolize G3P. The auxotrophy resulted"]. Losing gpsA causes a requirement for G3P, not a failure to use it. Catabolism of
G3P in *E. coli* runs through the flavin-linked GlpD (aerobic) and GlpABC (anaerobic)
systems, which are different proteins in a different family.

The reverse oxidation is real in vitro [source: file:ECOLI/gpsA/gpsA-uniprot.txt "Can also catalyze the reverse reaction in vitro"] but under this project's standing standard — in vivo biology, not in vitro
promiscuity — it is not a function.

**Dual cofactor use** is genuine and roughly equal: KM 3.4 µM for NADPH, 165 µM for NADP(+),
and "essentially identical kinetic constants" for NADH and NAD(+). Which pool actually feeds
the reaction in the cell is unmeasured; that is recorded as the one `knowledge_gaps` entry
(BIOLOGY, RESIDUAL_SUBGAP) with a paired `suggested_experiments` entry.

## Actions and why

MF (10 rows). `GO:0047952` ×5 (IBA, IDA×2, IEA, IMP) all **ACCEPT** — core. `GO:0141152` ×2
and `GO:0141153` ×3 all **ACCEPT**: both cofactor-specific children are experimentally
supported, and keeping the parent *plus* both children is exactly what states a dual-cofactor
enzyme. `GO:0016616` **TOO_GENERAL** (enzyme-class ancestor of GO:0047952, verified in OLS).
`GO:0051287` NAD binding **KEEP_AS_NON_CORE** — supported (N-terminal Rossmann signature, the
UniProt NADPH contact residues, the NADH kinetics) but ancillary to catalysis; it is not an
ancestor of the catalytic terms, so it is not redundant with them.

`GO:0042803` protein homodimerization **KEEP_AS_NON_CORE**. Checked the protein-binding policy
module: it is scoped to `GO:0005515` **exactly** (`PROTEIN_BINDING = "GO:0005515"` in
`src/ai_gene_review/validation/protein_binding_policy.py`), and the exact-match carve-out in
`action_consistency.yaml` likewise names only that id. Homodimerization is a specific,
informative quaternary-structure claim, supported by direct characterisation of purified
protein [source: file:ECOLI/gpsA/gpsA-uniprot.txt "SUBUNIT: Homodimer."], so it is kept, non-core.

**`NEW`: `GO:0050661` NADP binding, IDA, PMID:28326.** GOA carries NAD binding but not NADP
binding, while NADP(H) is the *better* characterised cofactor here (KM 3.4 µM NADPH; every
modelled cofactor contact residue on the entry is annotated against NADPH). An MF claim about
the protein itself, so the participation test for process terms does not arise; and it is
neither ancestor nor descendant of anything else in the review (NADP binding and NAD binding
are siblings under nucleotide binding, and neither sits under the catalytic terms).

BP (9 rows). `GO:0046167` G3P biosynthetic **ACCEPT** — this is the process GpsA itself
performs, and the core process term, even though the row is IEA. `GO:0006072` ×2 **ACCEPT** —
direction-neutral, placed at the family root where the family genuinely contains both
directions; true and substantive. `GO:0046168` G3P catabolic **REMOVE** — wrong direction, see
above; InterPro2GO mapping from IPR011128, with a `WRONG_TERM` / `REPOINT` / `PROBABLE` source
defect to InterPro. `GO:0005975` carbohydrate metabolic **MARK_AS_OVER_ANNOTATED** with a
`CHECK` / `SUSPECTED` defect: OLS shows GO:0005975 is **not** an ancestor of GO:0006072 or
GO:0046167 — those run through GO:0019637 organophosphate → GO:0052646 alditol phosphate →
GO:1901135 carbohydrate *derivative* metabolic process, while GO:0005975 is a separate child
of primary metabolic process. So this is a different branch, not a broader version of the same
claim. Not REMOVEd because the family does contain members acting in carbohydrate/glycerol
catabolism and DHAP is a sugar-derived metabolite.

`GO:0006650` ×1 and `GO:0046474` ×4 all **KEEP_AS_NON_CORE** — see the next section.

CC (3 rows). `GO:0005737` cytoplasm **ACCEPT** — *E. coli* is a prokaryote, so the
"Prokaryotes" clause of `projects/CYTOPLASM.md` applies: cytoplasm is the main localisation
contrast and is never TOO_GENERAL here. `GO:0005829` cytosol ×2 (IBA, IDA) **ACCEPT**.

### Same-term consistency

Every term appearing on more than one row carries one action throughout: `GO:0047952` ×5
ACCEPT, `GO:0141153` ×3 ACCEPT, `GO:0141152` ×2 ACCEPT, `GO:0046474` ×4 KEEP_AS_NON_CORE,
`GO:0006072` ×2 ACCEPT, `GO:0005829` ×2 ACCEPT. No row was REMOVEd as a duplicate of another,
and no true-but-broad term was REMOVEd. The one REMOVE (`GO:0046168`) is a sibling of
`GO:0046167`, not an ancestor of anything kept; its accepted parent `GO:0006072` stays true
through the biosynthetic child.

## The IBA rows, read off the tree

`gpsA-phylo.yaml` was already generated; `just phylo` was not re-run. No IBA row was
overruled, so no tree-evidence citation was required, but the quotes are given anyway because
the tree is in fact what the ACCEPT/KEEP decisions rest on. There are **no PAINT losses on any
path** (`paint_losses_on_path: []` on all four rows) and **no duplications** on any path.

| Term | Node | Taxon | Steps | Seeds | gpsA a seed? |
|---|---|---|---|---|---|
| GO:0047952 | PTN000198134 | Eubacteria | 4 | 2 (gpsA, BACSU P46919) | yes |
| GO:0005829 | PTN000198006 | LUCA (root) | 5 | 6 | yes |
| GO:0006072 | PTN000198006 | LUCA (root) | 5 | 4 | no |
| GO:0046474 | PTN000198151 | Gammaproteobacteria | 2 | **1 (gpsA only)** | yes |

Three observations worth recording.

1. **`GO:0047952` is the cleanest IBA in the set.** Two seeds only, but the other seed
   (*B. subtilis* P46919) is a **one-to-one orthologue by the tree**, 41% identity over 317
   aligned columns spanning 94% of gpsA, and gpsA is itself a seed. A short donor list is not
   weak support; the node answers *where the activity arose*, and this one says the bacterial
   activity is inherited rather than lineage-specific.
2. **`GO:0006072` is the only row where the tree argues for care**, and I quoted that against
   myself: the four seeds all sit in the sister eukaryotic branch (MRCA PTN000919759, a
   duplication after LUCA before Eukaryota) and gpsA is *outside* that clade. I accepted it
   anyway, because what descends is pathway membership shared by every member of a family that
   contains both reaction directions — which is also why the curator stopped at the
   direction-neutral parent rather than at GO:0046167 — and because gpsA's own experimental
   evidence establishes the same chemistry directly.
3. **`GO:0046474`'s node has exactly one seed: gpsA itself.** This matters for the convention
   question below. The node is not an independent phylogenetic opinion about whether a
   backbone-forming dehydrogenase participates in lipid synthesis; it is PAINT generalising
   *this gene's own EcoCyc/EcoliWiki rows* out to nine gammaproteobacterial orthologues. Its
   `involved_in` qualifier is still a curator's choice, and a real one — but it is a choice
   made over the same three papers, not a second reading of new evidence.

## The "GpsA convention" question (`projects/LIPID_DIVIDE.md`, Plan step 2)

I was asked to test, at source, the claim that the BACSU egsA review's treatment of
`GO:0006650` rests partly on "the GO convention shown by *E. coli* GpsA". The coordinator
separately supplied a verified QuickGO result for `UniProtKB:P0A6S7` + `GO:0046474`; it
matches this gene's own GOA file exactly, and I reproduce the split from `gpsA-goa.tsv`:

```
GO:0046474  IMP  acts_upstream_of_or_within  PMID:4591941   EcoCyc
GO:0046474  IMP  acts_upstream_of_or_within  PMID:4597451   EcoliWiki
GO:0046474  IMP  acts_upstream_of_or_within  PMID:4914567   EcoCyc
GO:0046474  IBA  involved_in                 GO_REF:0000033 GO_Central
```

Alongside it, the rest of GpsA's lipid- and backbone-related annotation:

- `GO:0006650` glycerophospholipid metabolic process — **IEA only**, from
  `UniRule:UR000085065` (HAMAP MF_00394) plus `UniPathway:UPA00940`. No curator decided this.
- `GO:0046167` glycerol-3-phosphate biosynthetic process — **IEA only**, from the same
  UniRule. No curator decided this either, although it is the term the evidence best fits.

**What GpsA's annotation actually shows.** Three findings, in order of how load-bearing they
are.

1. **No curator who read any of the three papers chose a participation qualifier.** All three
   experimental rows, from two independent resources (EcoCyc ×2, EcoliWiki ×1), carry
   `acts_upstream_of_or_within` — the qualifier GO uses for necessity without participation.
   That is not an accident of one curator's habit.
2. **The single `involved_in` assertion is not independent of those rows.** Its PAINT node has
   gpsA as its only seed (point 3 above), so the IBA's descendant evidence *is* the three
   upstream-qualified IMPs. The annotation set therefore contains one participation claim,
   derived from three necessity claims, rather than four independent lines agreeing.
3. **The papers themselves describe requirement and supply, not participation.** Asked
   directly, and reading the cached abstracts:
   - **PMID:4591941** — auxotrophs selected for loss of the dehydrogenase in a
     catabolism-negative background; on glycerol withdrawal "net phospholipid synthesis
     stopped immediately". Requirement. (Note also that the detailed starvation experiments in
     this paper are on the *acyltransferase* KM mutant, not the dehydrogenase mutant.)
   - **PMID:4597451** — chromosomal mapping and the thermolability argument that gpsA is the
     structural gene. It makes **no statement at all** about the enzyme participating in
     phospholipid synthesis; only the series title puts it in that setting.
   - **PMID:4914567** — the most explicit of the three, and explicitly a supply statement: the
     enzyme "functions as a dihydroxyacetone phosphate reductase **to provide**
     l-glycerol-3-phosphate **for** lipid synthesis", with phospholipid synthesis inhibited on
     glycerol removal. Supply plus requirement.

   None of the three reports GpsA carrying out a step of glycerophospholipid formation — which
   is correct, since the acyl transfers are PlsB or PlsX/PlsY and PlsC. The participation test
   in CLAUDE.md is exactly what the qualifier split encodes.

**Verdict on the BACSU notes' comparator statement: sound as a statement of fact,
sound-but-incompletely-stated as evidence, and misleading in the specific use made of it.**

- The *factual* claim in `genes/BACSU/egsA/egsA-notes.md` — "GpsA ... carries `GO:0046474` by
  IMP from PMID:4591941, PMID:4597451 and PMID:4914567 and by IBA, alongside its own precursor
  term `GO:0046167`" — is **true and checks out** against the GOA file, row for row.
- The *inference* drawn from it — "treating a glycerophosphate dehydrogenase as **involved_in**
  glycerophospholipid biosynthesis is GO's own convention, not an inference we are inventing" —
  does **not** follow. The convention GpsA actually shows is the narrower one: annotate the
  backbone dehydrogenase to the lipid process with the **upstream** qualifier, and to the
  glycerophosphate biosynthetic process (`GO:0046167`) for what it performs. Reading GpsA as
  a precedent for `involved_in` reads a convention out of the one row that is a propagation of
  the rows that chose otherwise.
- The further detail that `GO:0046167` is **IEA (UniRule) only** weakens the "GpsA holds *both*
  terms" framing too. GpsA does hold both, but neither the lipid parent nor the precursor term
  was chosen by a curator over this gene's evidence; both come from the same HAMAP rule.

**Does the split matter for the egsA verdicts? Partly, and less than it might look.** I
checked the three sibling files rather than assuming:

- `genes/BACSU/egsA/egsA-ai-review.yaml` currently has `GO:0006650` at **UNDECIDED**, not
  MODIFY. The project page's Plan step 2 description of that row is therefore already stale
  relative to the file; the comparator sentence lives on in `egsA-notes.md`.
- `genes/METTH/egsA` and `genes/AERPE/egsA` both `MODIFY GO:0006650 → GO:0046474` and both cite
  GpsA. **Neither verdict depends on the comparator.** Each builds its own participation
  argument (the scaffold reading: the enzyme constructs the glycerol residue the lipid class is
  defined around and fixes its stereochemistry) plus a direction argument from measured
  asymmetric kinetics, and cites GpsA as corroboration. METTH is the more careful of the two —
  it does say "by IBA involved_in and by IMP from three papers", not attributing `involved_in`
  to the IMPs — while AERPE's "by IBA and by three independent IMP rows" is the phrasing that
  most overstates the case, on both counts (the qualifier, and "independent", given the
  one-seed node).
- So: the correction I would make is to the **wording** of the comparator in all three places,
  not to the METTH/AERPE actions. What GpsA licenses is "a glycerophosphate dehydrogenase may
  carry `GO:0046474`" — which is all the *refinement* `GO:0006650 → GO:0046474` needs, since
  both terms are lipid-process terms and the refinement is about direction. What GpsA does
  **not** license is "GO treats such an enzyme as participating", and therefore it does not
  license treating the resulting row as **core**. In this review the four `GO:0046474` rows and
  the `GO:0006650` row are consequently `KEEP_AS_NON_CORE`, with `GO:0046167` as the core
  process.

I do not think this is a finding of no consequence, but neither is it a finding that overturns
anything. It is a case of a true sentence being asked to carry an inference one step stronger
than it supports, in a place where a fourth review (this one) is the first to look at the rows
themselves.

The repository has a close precedent for the resolution, and the project page already states
it: UppS, where the experimental `GO:0009252` row carries `acts_upstream_of_or_within`, the only
`involved_in` row is an IEA, and our review keeps both as `KEEP_AS_NON_CORE` because the
process UppS performs is carrier synthesis (`GO:0016094`). GpsA is the same shape, with
`GO:0046167` playing the part of `GO:0016094`. I have cited that parallel in the
`GO:0006650` row's reason rather than inventing a new rationale.

Raised as a `suggested_questions` entry for GO biological-process curators and EcoCyc, since
whether the upstream reading is deliberate practice is theirs to state, not ours to infer — and
it is the same question the project's "carrier-backbone" thread (handoff item 3) is circling.

## Not done / left open

- Whether `GO:0046474`'s three IMP rows should be `involved_in` is **not** recorded as a
  `WRONG_QUALIFIER` source defect. On my reading the curators' qualifier is the *correct* one,
  so there is nothing to report upstream; the open question is a convention question, not a
  defect.
- The presence of gpsA in the PMID:18304323 cytosolic dataset was not independently verified —
  the per-protein tables are supplementary files that are not cached. The IDA is accepted on
  the EcoCyc curator's reading, per the "do not overrule curators" rule.
- No structure of *E. coli* GpsA exists in the entry's cross-references (AlphaFoldDB and SMR
  only); the UniProt binding sites are `ECO:0000250` by similarity to A0A0F6AK91. The
  allosteric G3P site inferred from kinetics is therefore unmapped — one of the two
  `suggested_experiments`.
- No bioinformatics analysis was run; nothing in the review needed one.
