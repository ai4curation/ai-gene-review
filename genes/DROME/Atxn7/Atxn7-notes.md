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
[PMID:24493646 "Biochemical analysis, including affinity purification,
multidimensional protein identification technology (MudPIT) proteomic analysis, and
gel filtration chromatography, establish that Ataxin-7 is a stable component of the
SAGA chromatin remodeling complex."]. Within SAGA it is the interface that holds the
deubiquitinase module on the complex
[PMID:31348003 "Within SAGA, the Atxn7 amino terminus anchors Non-stop, a
deubiquitinase, to the complex."]. UniProt curates the same role from the fly papers
[file:DROME/Atxn7/Atxn7-uniprot.txt "Acts as a tether connecting the not/nonstop-containing
deubiquitinase"].

It is nuclear and chromatin-bound, colocalizing with Pol II on polytene chromosomes
[PMID:24493646 "Analysis of polytene chromosomes showed colocalization between
Ataxin-7 and Pol II (wild type [WT])."].

Unlike budding yeast, where loss of Sgf73 inactivates the deubiquitinase, in flies the
released module stays active
[PMID:33004486 "In contrast to yeast, in humans and Drosophila the anchoring subunit
Ataxin-7 is completely dispensable for DUB module enzymatic activity"], and the freed
Non-stop also acts on non-histone substrates such as the WAVE subunit SCAR
[PMID:31348003 "This suggests Atxn7 retains a pool of Non-stop that can be freed to
interact with SCAR."].

## The disputed row: GO:0036285 SAGA complex assembly (IMP, PMID:24493646)

What the paper actually shows is a change in the composition of SAGA in a mutant:
[PMID:24493646 "The elution profile of SAGA was tracked by immunoblotting for Ada2B
and revealed a reduced size, suggesting that SAGA complex members were lost in the
absence of Ataxin-7"] and
[PMID:24493646 "We found that Non-stop association with Gcn5 was robust in wild-type
extracts but nearly absent when Ataxin-7 was reduced"].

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

## Deep research

`just deep-research-openscientist` failed for both genes in this session (HTTP 403
from the provider, both attempts). No provider file was written, and none was
fabricated. The FlyBase curated gene description was fetched
(`Atxn7-deep-research-flybase.md`) and both of its substantive claims were traced to
primary papers; see that reference's `reference_review`.

## Open questions

Recorded in the review's `suggested_questions`: whether PC-11 will be adopted and
existing subunit assembly rows swept; which gene products should carry `GO:0036285`
if it is kept (the chaperone and co-translational assembly factors named in the
obsoletion request have no annotation to it); and whether the fly tether regulates
DUB-module substrate choice directly or only by sequestering Non-stop.
