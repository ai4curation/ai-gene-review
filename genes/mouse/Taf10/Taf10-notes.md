# Taf10 (Mus musculus, Q8K0H5) — curation notes

## Why this gene was reviewed

Prompted by the GO obsoletion request for `GO:0036285` SAGA complex assembly
(go-ontology 31629), closed as *not planned*. Mouse `Taf10` carries one of the term's
two experimental annotations; fly `Atxn7` carries the other (reviewed in
`genes/DROME/Atxn7/`). The request asked MGI to reconsider the row and noted that
removing it would also retire the Ensembl IEA and RGD ISO annotations projected from
it. Reviewed de novo: 88 GOA rows plus one proposed row.

How much is projected from this row: of the 82 GOA annotations to `GO:0036285`
corpus-wide (QuickGO, 2026-12-27), 74 trace to this mouse IMP via Ensembl Compara or
RGD and 6 to the fly IMP. Only the two IMPs are experimental.

## What the gene is

TAF10 is a small histone-fold protein shared between TFIID and SAGA
[source: PMID:28893950 "Among the metazoan TAFs, TAF9, TAF10 and TAF12 are also shared by Spt-Ada-Gcn5-acetyl transferase (SAGA) complex"]. It has no catalytic activity; it is
an interface
[source: PMID:28893950 "TAF10 does not exhibit any enzymatic activity but serves as an interface allowing interaction with other TAFs"], dimerising through its histone fold
[source: PMID:28893950 "TAF10 heterodimerizes with TAF3 or TAF8 within TFIID and with SUPT7L/ST65G within SAGA"]. The same pairings carry it into the nucleus, since it has
no NLS of its own
[source: PMID:28893950 "Nuclear import of TAF10 is absolutely dependent on heterodimerization with its partners since TAF10 does not have a nuclear localization signal (NLS)"].

The TAF8 pairing happens co-translationally, with TAF10 as the active partner
[source: PMID:30988355 "these results suggest that mature TAF10 binds to the polysome-bound nascent TAF8 protein, and that the respective N- (in TAF8) and C-terminal (in TAF10) HFDs are driving co-translational dimerization"], and TAF10 is needed for its partners
to survive at all
[source: PMID:39352809 "TAF10 depletion resulted in the loss of SUPT7L expression (Figure 2A), indicating that TAF10 is required for the stability of its two HFD partners, TAF8 and SUPT7L"].

## The disputed row: GO:0036285 SAGA complex assembly (IMP, PMID:28893950)

The row's own evidence is strong but of the shape the 2018 cleanup threads warned
about (go-annotation 2213: "It doesn't mean that that subunit assembles it") — the
complex is absent in the mutant
[source: PMID:28893950 "In both mutant TRRAP (Fig. 3B) and SUPT3 (Fig. 3C) IP, we observed a dramatic reduction in the amount of SAGA subunits co-immunoprecipitated, clearly showing a defect in the assembly of SAGA."].

The row is nevertheless kept (`ACCEPT`), for two reasons.

**The closest curator precedent is about this gene family.** In go-annotation 3002,
TAF annotations to `GO:0051123` were examined for three years and kept: pgaudet
reported in Aug 2023, after discussion with colinlog, "we believe these annotations
are OK", with the definitions of the term and its parents and siblings revised to
match the papers (go-ontology 25954). That revision is checkable: `GO:0051123`'s
definition was replaced on 2023-09-06 and now describes a complex that
"self-assembles on gene promoter through the sequential recruitment of the general
initiation factors that compose the preinitiation complex" — i.e. it names the
factors being recruited, not only a mediator acting on them. Note the earlier views in
the same thread pointed the other way (pgaudet, 2020: such subunits are "probably the
target of the assembly, not the mediators (enablers)"; vanaukenk's chaperone-versus-
subunit distinction), and the final comment does not say which test was applied.

**TAF10 also satisfies the stricter reading**, on evidence outside this row: it
engages the nascent TAF8 chain (a defined step in an ordered pathway) and its
depletion abolishes SUPT7L, its histone-fold partner in the SAGA core octamer. The SAGA assembly defect has since been
reproduced in mouse ESCs
[source: PMID:39352809 "Immunoprecipitation coupled with mass spectrometry (IP-MS) using antibodies against SUPT20H, a core SAGA subunit, confirmed that SAGA is not assembled in the absence of TAF10 and/or SUPT7L"].

Weak links, recorded in the row and in `suggested_experiments`: the co-translational
demonstration is for TAF8 (so for TFIID), while for SUPT7L the evidence is loss of the
partner rather than a measured recruitment step; and `GO:0036285` was *not* among the
terms whose definitions were revised in 2023 — its definition dates from 2012 and
still requires a SAGA complex containing Spt8 or a homolog, which animals lack. A
histone-fold interface mutant that is still imported would settle the first; the
second is raised as an ontology question.

**Why the two genes are judged differently.** Fly Atxn7's row is marked over-annotated
and this one is accepted. The difference is not the strength of the evidence but its
shape: in the fly, SAGA forms and one module detaches (tethering); in the mouse, the
subunit acts on the synthesis and stability of other subunits (assembly). The fly case
resembles exo84 in go-annotation 2149, whose row the curators removed; the mouse case
resembles the TAFs in go-annotation 3002, whose rows they kept.

## Other GO positions applied

The proposed Consortium Decision Records (PC-7, PC-11, PC-12) are draft, LLM-derived
syntheses on a demonstration site: useful pointers to the primary threads, not
authoritative, and not language any curator wrote. Where they are cited in this review
the underlying consortium decision is cited with them.

- **Assembly** — the threads above.
- **Oligomeric state** (GO's 2019 scope decision, go-annotation 2521; per-evidence-code
  handling worked out in go-annotation 2682; restated as PC-12): an earlier draft of
  this review proposed `GO:0046982` protein heterodimerization activity as a `NEW`
  row. Withdrawn, because capturing stoichiometry of protein interactions is outside
  GO's scope by that decision, even though `GO:0046982` is still live. `GO:0030674` protein-macromolecule adaptor activity is proposed
  instead, which records the bridging without asserting a stoichiometric state. The
  existing `GO:0042802` identical protein binding rows are `UNDECIDED`, with an open
  full-text request on PMID:7923369 — see *Identical protein binding: corrected after
  review* below, which records why the go-annotation 2682 per-evidence-code reading
  was withdrawn for these rows.
- **Subunit MFs** (2020 Complex Working Group: adaptors and structural subunits get
  their own MF terms rather than `contributes_to` the complex's activity; restated as
  PC-7): the `GO:0004402` histone acetyltransferase rows are
  over-annotated — nothing puts TAF10 in the acetyl-transfer chemistry. The
  `GO:0016251` general-initiation-factor rows are kept, because TAF10's own part *is*
  in the mechanism that term names: SETD7 methylation raises its Pol II affinity
  [source: PMID:15099517 "Methylated TAF10 has an increased affinity for RNA polymerase II, pointing to a direct role of this modification in preinitiation complex formation."], and its depletion costs Pol II pausing
  [source: PMID:39352809 "These partial complexes support TBP recruitment at promoters and nascent Pol II transcription at most genes early after depletion, but importantly, TAF10 is necessary for efficient Pol II pausing."].

## Phenotype rows: three downgrades

The conditional-knockout rows from PMID:28893950 are mostly kept as non-core
(pleiotropic loss of a general factor), but three do not survive their own source:

- **`GO:0001756` somitogenesis** — the paper's title says the complexes are
  *dispensable* for early somitogenesis, and the quantitative result is
  [source: PMID:28893950 "Although no significant statistical differences could be detected, mutant embryos tend to have half a somite less than the other genotypes."], with
  segmentation markers unaffected. Marked over-annotated.
- **`GO:0001892` embryonic placenta development** and **`GO:1905069` allantois
  development** — the only statement in the source is
  [source: PMID:28893950 "and a degeneration of the allantois and placenta (data not shown)"].
  No figure, markers or counts. Marked over-annotated, with an experiment suggested to
  settle it either way.
- `GO:0006915` apoptotic process is also over-annotated: death of cells deprived of an
  essential general factor is a consequence, not participation.

## Identical protein binding: corrected after review

The two `GO:0042802` rows were briefly `KEEP_AS_NON_CORE`, on the reading that the
go-annotation 2682 per-evidence-code handling (restated as PC-12) puts an IPI
self-association row there. That was wrong, and this PR's automated review caught it:
the handling says what to do with a row *that shows* self-association, not that this
row is one. Neither supporting quote showed a homodimer — one was the oestrogen-receptor
interaction, the other says TAF10 heterodimerises with TAF3, TAF8 or SUPT7L.

Both rows are now `UNDECIDED` with a `full_text_request` against PMID:7923369. What
*is* true, and is recorded in the reason, is that the human source row carries TAF10's
own accession in WITH/FROM, which is how GOA records a self-interaction — so the row is
formally a self-association row whose underlying assay cannot be seen from here. If the
full text assays none, the right outcome is a `WRONG_REFERENCE` query to MGI and
UniProt, not a silent removal.

This is a case where leaning on a synthesised rule produced a worse answer than the
primary evidence did, which is the hazard the drafts' own status warns about.

## The GO:0036285 definition, recorded for filing

The term's definition dates from 2012-07-18 and still reads, verbatim from QuickGO on
2026-12-27:

> The aggregation, arrangement and bonding together of a set of components to form a
> SAGA complex, a SAGA-type histone acetyltransferase complex that contains Spt8 (in
> budding yeast) or a homolog thereof.

Animals have no Spt8 orthologue, so read literally the term cannot apply to either of
its two experimental annotations, nor to the 80 rows projected from them. The clause
was inherited from when `GO:0000124` was itself defined by Spt8 content; that parent now
mentions Spt8 only as what separates budding-yeast SAGA from SLIK. The child should
follow the parent.

This now has a durable home as a `proposed_ontology_changes` entry
(`NODE_TEXT_DEFINITION_CHANGE`, `SELF_PROPOSED`, `request_status: NOT_FILED`,
`confidence: PROBABLE`) with both gene reviews under `affected_annotations`, so
`just export-ontology-changes` can emit the request. **A curator should confirm the
definition text before filing** — it is quoted here from one QuickGO lookup.

## Rows that could not be fully checked

PMID:18722179 (Tatarakis 2008, the liver conditional knockout) is abstract-only in the
cache and the publisher refused retrieval, so the `GO:0003677` DNA binding IDA could
not be traced to its assay. It is `MODIFY`ed to `GO:1990841` promoter-specific
chromatin binding — the term the gene already carries by IDA and IBA, and the one a
promoter-occupancy assay supports — rather than removed, because the curator read a
full text this review has not seen.

`GO:0030331` is obsolete (QuickGO; `consider` `GO:0016922`). The two projected rows are
removed rather than repointed: the underlying human finding is a single 1994
co-purification with the oestrogen receptor AF-2 region, and repointing across species
from it is MGI's call, raised as a question.

## Phylogeny

`just phylo mouse Taf10` was run before judging the five IBA rows
(`Taf10-phylo.yaml`): the PAINT node is the family root at Eukaryota (115 leaves, 90
species), mouse Taf10 lies inside the clade the seeds span, and for the Pol II
initiation row Taf10 is itself a seed. No IBA row is overruled.
`just paint-losses mouse Taf10` reports no IRD or IKR on the lineage.

## Deep research

`just deep-research-openscientist` failed (HTTP 403). `just deep-research-claude-code`
was then run successfully and wrote `Taf10-deep-research-claude-code.md` (11 web
searches, 42 turns; Bash and the PubMed MCP tools were denied to the run, which it
states, so it is not an exhaustive search). MGI has no hand-written gene description
to fetch (`just mod-description-deep-research` skips mouse by design).

It was generated *after* the rows above were written, and is used as a recall check
rather than as evidence. It agrees with this review independently on every contested
call: no enzymatic activity; caution on histone acetyltransferase activity and on DNA
binding; somitogenesis dispensable per its own source; cytoplasm as assembly and
import; an adaptor or structural MF as the right core.

**It surfaced four papers the earlier searches missed**, all now cited:

- [PMID:12773572] the *Taf10* germline knockout — embryos implant and reach blastocyst
  but die around E5.5; trophoblast cells survive while inner cell mass cells do not;
  cells contain "only partially formed TFIID, are endocycle arrested, and have
  undetectable levels of transcription". Added to the embryonic-development and G1/S
  rows: it ties both to loss of complex integrity, and shows the requirement is
  cell-type-dependent.
- [PMID:25586196] the endogenous cytoplasmic TAF2–TAF8–TAF10 heterotrimer, with the
  TAF8–TAF10 histone-fold pair solved by crystallography — "evidence for a stepwise
  assembly pathway of nuclear holo-TFIID, regulated by nuclear import of preformed
  cytoplasmic submodules".
- [PMID:31969703] the SAGA cryo-EM structure — "The octamer-like fold comprises the
  heterodimers Taf6-Taf9, Taf10-Spt7 and Taf12-Ada1, and two histone-fold domains in
  Spt3."
- [PMID:37386215] hierarchical, TAF1-scaffolded co-translational TFIID assembly.

The middle two matter for the disputed row: they put the "acts on other parts" reading
on a physical footing. The pair TAF10 forms is a structural element of the SAGA core,
and TFIID is demonstrably built from preformed submodules, one of which is the
TAF2–TAF8–TAF10 trimer. Both are added to the `GO:0036285` row's `supported_by`. The
structure is yeast SAGA, applied to mouse as a conservation inference, which is stated
where it is used.

It also surfaced [PMID:25870109] (TAF10 interacts with GATA1 and controls mouse
erythropoiesis) and [PMID:16039642] (foetal skin barrier function). Both are mouse
conditional phenotypes, and MGI has no annotation from either — a curation gap, not a
knowledge gap, so it is recorded here and raised as a question for MGI rather than
annotated by this review.

`just validate` emits one warning for this gene that is deliberate: "No annotations
reference available deep research files". The deep research is a synthesis, not
literature, so the primary papers it points to are cited instead; the file itself is
recorded in `references` with a `reference_review`.
