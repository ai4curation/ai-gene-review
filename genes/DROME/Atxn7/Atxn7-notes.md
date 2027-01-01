# Atxn7 (Drosophila melanogaster, Q9VQB6, CG9866) — curation notes

## Why this gene was reviewed

This review was prompted by the GO obsoletion request for `GO:0036285` SAGA complex
assembly (go-ontology 31629), which was closed as *not planned* — the term was kept —
while asking FlyBase and MGI to reconsider the term's only two experimental
annotations. Fly `Atxn7` carries one of them; mouse `Taf10` carries the other
(reviewed in `genes/mouse/Taf10/`). Both genes were reviewed de novo rather than
only the disputed row.

## What the gene is

Atxn7 is the fly ataxin-7/Sgf73 orthologue and a stable subunit of SAGA
[source: PMID:24493646 "Biochemical analysis, including affinity purification, multidimensional protein identification technology (MudPIT) proteomic analysis, and gel filtration chromatography, establish that Ataxin-7 is a stable component of the SAGA chromatin remodeling complex."]. Within SAGA it is the interface that holds the
deubiquitinase module on the complex
[source: PMID:31348003 "Within SAGA, the Atxn7 amino terminus anchors Non-stop, a deubiquitinase, to the complex."]. UniProt curates the same role from the fly papers
[source: file:DROME/Atxn7/Atxn7-uniprot.txt "Acts as a tether connecting the not/nonstop-containing deubiquitinase"].

It is nuclear and chromatin-bound, colocalizing with Pol II on polytene chromosomes
[source: PMID:24493646 "Analysis of polytene chromosomes showed colocalization between Ataxin-7 and Pol II (wild type [WT])."].

Unlike budding yeast, where loss of Sgf73 inactivates the deubiquitinase, in flies the
released module stays active
[source: PMID:33004486 "In contrast to yeast, in humans and Drosophila the anchoring subunit Ataxin-7 is completely dispensable for DUB module enzymatic activity"], and the freed
Non-stop also acts on non-histone substrates such as the WAVE subunit SCAR
[source: PMID:31348003 "This suggests Atxn7 retains a pool of Non-stop that can be freed to interact with SCAR."].

## The disputed row: GO:0036285 SAGA complex assembly (IMP, PMID:24493646)

What the paper actually shows is a change in the composition of SAGA in a mutant:
[source: PMID:24493646 "The elution profile of SAGA was tracked by immunoblotting for Ada2B and revealed a reduced size, suggesting that SAGA complex members were lost in the absence of Ataxin-7"] and
[source: PMID:24493646 "We found that Non-stop association with Gcn5 was robust in wild-type extracts but nearly absent when Ataxin-7 was reduced"].

That is tethering of a resident subunit, not participation in building the complex.

What GO curators have actually said about this pattern, in the threads themselves:

- go-annotation 2213 (pgaudet, Dec 2018): "many times when a part of a complex is
  knocked-out, the complex doesn't form. It doesn't mean that that subunit assembles
  it." Opened as a placeholder to find suspicious annotations; ValWood noted in March
  2024 that it is still not done.
- go-annotation 2149 (Nov 2018 – Mar 2019): an exocyst assembly IBA on the subunit
  exo84 was removed on exactly that reasoning ("assembly is probably overannotated -
  and we should be very careful propagating it") and reannotated to protein
  localization.
- go-annotation 3002 (May 2020 – Aug 2023) went the other way for TAFs: vanaukenk
  distinguished assembly chaperones, which "could perhaps reasonably be annotated to a
  complex assembly BP", from gene products "actually being assembled into a complex",
  which could not; but the thread closed with pgaudet reporting "we believe these
  annotations are OK", with the term definitions revised.

So GO has not settled this. The fly row is closer to exo84 than to the TAFs — a mutant
composition change, revealing that Atxn7 is part of the structure rather than acting
on other subunits' incorporation — so the review marks it `MARK_AS_OVER_ANNOTATED`
rather than `REMOVE`; the term is not false of flies. The same shape has been handled
this way in this repository before (human IL1RAP, *P. putida* sdhD).

Proposed decision record PC-11 reconciles those threads into a single test (assembly
only for a subunit shown to recruit, nucleate or position other parts). It is a draft,
LLM-derived synthesis on a demonstration site, not authoritative and not language any
curator wrote; it is a useful statement of the reading followed here, nothing more.

## The yeast orthologue: the strongest argument against the call above

Raised by this PR's automated review, and it is a fair hit. SGD annotates
*S. cerevisiae* `SGF73` — fly Atxn7's orthologue — to `GO:0065003`
protein-containing complex assembly by IMP, from
[source: PMID:19226466 "We demonstrate that Sgf73 is required to recruit the histone deubiquitination module into both SAGA and the related SliK(SALSA) complex, and to maintain levels of histone ubiquitination, which is necessary for regulation of transcription at a number of genes."]. That is the same job this review calls
tethering, in the orthologue, carrying the term.

Two things separate the rows, and the first is the one that does the work:

1. **The yeast paper did the experiment the fly paper did not.** Sgf73 supplied in
   trans incorporates into the complex and pulls the module back in
   [source: PMID:19226466 "Highlighted rows indicate the proteins that are recruited back into the complex after the addition of Sgf73."]. That is a recruitment result, not
   a composition change in a deletion, and recruitment is exactly what the permissive
   reading asks for.
2. **In the fly the module is released intact and active**, with Non-stop and Gcn5 at
   normal levels, so the mutant shows loss of a maintained association rather than
   failure of incorporation.

The second of those — maintaining an association versus incorporating a module — is
this review's own added premise. It is not drawn by the test quoted above, and a
curator could reasonably reject it. **If an add-back in flies showed the module
recruited on restoring Atxn7, this verdict should change**; that experiment is now in
`suggested_experiments`, and the question is put to FlyBase in `suggested_questions`.

## What replaces it

The molecular function behind the tether had no GO row at all: the gene carried an
`ND` for molecular_function. Under EV-13 and the ND policy, literature on this gene
product does identify a function in that aspect, so the ND is `STALE` and is removed,
and `GO:0030674` protein-macromolecule adaptor activity is proposed as a `NEW` row.
PC-7's table sends a bridging subunit to exactly that term. The parallel is MDM10 in
yeast (EV-13's own example): an MF `ND` beside a published tethering function.

Comparator check for the adaptor call: GO uses adaptor terms for other
complex-tethering subunits — *S. pombe* tra1 has `GO:0140463` chromatin-protein
adaptor activity and tti2 has `GO:0030674`, both from PMID:31748520 (PomBase), and
budding yeast Sgf73 carries structural molecule activity and enzyme activator
activity. A bare-function `ND` for the fly orthologue is out of step with the family.

## Other rows of note

- `GO:0070461` SAGA-type complex (IDA) is the parent of `GO:0000124`, which is
  asserted on two IDA rows, so it is `TOO_GENERAL` — a term-level judgement only.
- `GO:0045893` positive regulation of DNA-templated transcription (NAS) is
  `MODIFY`ed to the Pol II term, matching the human ATXN7 and ENY2 reviews here.
- No IBA rows: `just phylo DROME Atxn7` reports none, and `just paint-losses` reports
  no IRD/IKR on the lineage.
- `core_functions.locations` names `GO:0005634` nucleus, not `GO:0005700` polytene
  chromosome. Polytene chromosomes are the amplified larval structure the protein was
  imaged on, not the compartment the adaptor activity is restricted to; the specific
  term stays on its own annotation row. (Changed in response to the PR review.)
- The `GO:0036285` definition problem is recorded as a structured
  `proposed_ontology_changes` entry in the sibling `genes/mouse/Taf10` review, which
  lists this file under `affected_annotations`, rather than being duplicated here.

## Deep research

`just deep-research-openscientist` failed (HTTP 403 from the provider, both attempts).
No provider file was written and none was fabricated. `just deep-research-claude-code`
was then run successfully and wrote `Atxn7-deep-research-claude-code.md` (11 web
searches, 42 turns; its run metadata records that Bash and the PubMed MCP tools were
denied to it, so it is not an exhaustive search).

It was generated *after* the rows above were written, and is used as a recall check,
not as evidence — every row still cites primary papers. It reaches the same
conclusions independently: a non-catalytic structural subunit, "the tether that holds
the" DUB module on SAGA, best described as an adaptor, with no enzymatic or
transporter activity, and it recommends against treating H3K9 acetylation as a direct
function.

Two things it added:

- **A conflict this review had not noted.** Larval `Atxn7` mutants lose H3K9ac
  [PMID:24493646], but embryos from germline-clone mothers show no change in H3K9ac,
  H3K14ac or Ada2b binding sites [PMID:28887412]. So the acetylation effect may be
  stage-specific or indirect. No acetylation row is asserted here either way; recorded
  in that reference's `reference_review`.
- **Two untested predictions of its own**, flagged as such in the file: a candidate
  zinc finger at residues 118–138, and a reading of the C-terminal SCA7-like region.
  Neither is used in this review, and neither should be propagated without testing.

The FlyBase curated gene description was also fetched
(`Atxn7-deep-research-flybase.md`) and both of its substantive claims were traced to
primary papers; see that reference's `reference_review`.

`just validate` emits one warning for this gene that is deliberate: "No annotations
reference available deep research files". The deep research is a synthesis, not
literature, so where the primary papers are available they are cited instead. The file
is recorded in `references` with a `reference_review` rather than in any row's
`supported_by`.

## Open questions

Recorded in the review's `suggested_questions`: whether PC-11 will be adopted and
existing subunit assembly rows swept; which gene products should carry `GO:0036285`
if it is kept (the chaperone and co-translational assembly factors named in the
obsoletion request have no annotation to it); and whether the fly tether regulates
DUB-module substrate choice directly or only by sequestering Non-stop.
