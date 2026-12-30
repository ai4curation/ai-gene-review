# flgG (P23446, BSU16290) — CACAO batch 4 review notes

## Why this gene was reviewed first

It carries two of the 27 CACAO rows that one paper (PMID:25313396) contributed
across 15 unreviewed *B. subtilis* flagellar gene products, all as the same pair
of terms. Operon-wide co-citation of a single paper is the shape that
misattributed every row of phage T4 gp5.4 in CACAO batch 1, so this gene was
reviewed first to decide whether the pattern holds here. It does hold, and the
rows are sound.

## The identity question, and a false negative on the way to it

Searching the full text for `flgG` returns **zero** mentions, while the operon
siblings appear 13–17 times each. That looked like a wrong-reference finding. It
was an artifact of gene naming:

- UniProt P23446 is `GN Name=flgG; Synonyms=flgE; OrderedLocusNames=BSU16290`.
- The paper tests a mutant it calls **flgE**, strain DS4681.
- P23446 is the only reviewed *B. subtilis* entry carrying the gene name `flgE`
  (UniProt REST, `organism_id:224308 AND gene:flgE`).
- The gene the paper lists immediately after it, `ylzI`, is `BSU16299`
  (UniProt C0H412, `swrD ylzI BSU16299`) — adjacent to BSU16290, matching the
  paper's operon order exactly.

So the paper did assay this gene. The absence was in my query, not in the data —
the third time in this work that an unusually clean negative turned out to be a
mis-posed question rather than a finding.

## What the protein actually is

The hook, not a rod component:

- [source: PMID:22730131 "fluorescently labeled hook to demonstrate that FlgE is the hook structural"]
  — direct fluorescent labelling of a cysteine-substituted derivative.
- The same paper: *B. subtilis* "encodes three proteins homologous to the
  flagellar hook protein from" *S. enterica*, and the other two, FlhO and FlhP
  ("proteins of unknown function, FlhO and FlhP, and the putative hook cap, FlgD,"),
  are the ones required for hook assembly — they build the rod.

That three-way homology is why sequence databases name this one after the
Gram-negative rod, and the UniProt record shows the transfer plainly: its
`SUBUNIT` comment describes a basal body of "four rings (L,P, S, and M) mounted
on a central rod", carrying `ECO:0000250` (by similarity). A Gram-positive
organism has no outer membrane and therefore no L or P ring.

## Phenotypes behind the CACAO rows

From the full text of PMID:25313396 (publisher restricts retrieval; PMC4288692
returns 403 to the repository fetcher, so quotes are recorded as
`supporting_text_fulltext` and are not machine-checkable):

- "To determine which genes in the fla-che operon were required for flagellar
  assembly and/or function, swarm expansion motility assays were conducted in
  strains mutated for each of the fla-che operon genes" — a systematic screen,
  not an incidental mention.
- "All strains are in the 3610 background unless otherwise noted." This matters:
  the annotated accession is strain 168, which is domesticated and does not
  swarm. The experiments are in undomesticated 3610, which does. Annotating the
  168 reference entry from 3610 work is standard, since 168 is the sequenced
  reference and the gene is the same gene — so the swarming term is supportable
  here, and the strain mismatch is not a defect.
- Swarm expansion was measured as radial migration over 0.7% agar after 5 h.
- 24 of 32 *fla-che* mutants had severe swarming defects; 20 of those, including
  this gene, were also defective for σD-dependent gene expression and failed to
  secrete FlgM, which the authors read as failure of hook-basal body completion.

## Reading the IBA rows

Two PAINT nodes, with different seed sets, and both read correctly:

- `PTN000764859` → seed `UniProtKB:P75937`, *E. coli* FlgE, the **hook** protein.
  Gave `GO:0009424` hook and `GO:0005829` cytosol. PAINT placed this protein
  under the hook node, agreeing with the labelling experiment.
- `PTN000764839` → seeds P0ABW9 (flgB), P0ABX2 (flgC), P0ABX5 (flgG), P75938
  (flgF) and P75937 (flgE) — a mixed rod-and-hook node, which gave only the
  general `GO:0009288` flagellum.
- The swarming IBA has a third seed set: this protein itself plus *B. subtilis*
  flgB, flgC and flhO. The gene appearing in its own `WITH/FROM` is expected, not
  circular: it marks experimental grounding on the target. Here that grounding is
  the CACAO rows themselves.

## Upstream defects recorded

1. **UniProt** (`CHECK`, `LEGACY_ALIAS`) — name, `SUBUNIT` text and
   `SUBCELLULAR LOCATION` all describe a Gram-negative rod protein by similarity;
   contradicted by PMID:22730131. Left as a request to re-examine rather than a
   specific rename, which is UniProt's judgement.
2. **InterPro** (`CHECK`, `SCOPE_OVER_REACH`) — IPR012836 "Flagellar basal-body
   rod FlgF" matches this hook protein and carries `GO:0030694` basal body rod
   with it. The mapping is right for true FlgF proteins, so the request is about
   the signature's scope, not the mapping's content. Its other mapping,
   `GO:0071973` motility, is correct here and was accepted.

## Open

- Whether `GO:0009425` basal body should be removed rather than marked
  over-annotated turns on whether the hook counts as part of the basal body
  assembly; left as over-annotated, with the precise component asserted on the
  hook row.

## Additions and corrections made while reviewing flgB and flhO (same batch)

Two things found after this review was first written, both recorded in the YAML.

**1. The identification is fifteen years older than I had it, and UniProt has the
paper.** Kubori *et al.* purified the *B. subtilis* hook-basal body complex in 1997
and sequenced the N-terminus of every major component. The 29 kDa hook protein's
N-terminus matched this protein, and the abstract says so explicitly
[source: PMID:9159525 "its N-terminal sequence was identical to that of B. subtilis FIgG, which was previously reported as a rod protein"] [source: PMID:9159525 "FIgG"] (the cached abstract renders FlgG as), adding that its sequence is closer to *Salmonella* FlgE than to *Salmonella*
FlgG. UniProt cites this very paper with `ECO:0000269` on the sibling entry P24500
(`flgB`) and does not cite it here, where the by-similarity rod description still
stands. The `UNIPROT` source defect's confidence is raised from `PROBABLE` to
`CONFIRMED` on that basis: two independent experimental identifications, twenty-five
years apart, and the resource already holds the earlier one.

**2. I overstated who builds the rod.** This review originally said "the rod in
this organism is built by FlhO and FlhP". That is not what PMID:22730131 shows. The
paper demonstrates that FlhO and FlhP are required for hook assembly and then sets out
*two models* for why — distal rod (Fig. 6A) or extended cap with FlgD (Fig. 6B) —
preferring the distal rod explicitly on grounds of parsimony and consistency with the
*S. enterica* paradigm rather than on data. Separately, Calvo & Kearns assign "the rod
(FlgB and FlgC), the hook (FlgD and FlgE)" (PMID:25313396, Discussion). Corrected in
the description and in the source-defect explanation to say that FlgB and FlgC are the
assigned rod and that the FlhO/FlhP distal-rod role is proposed, not established. The
correction does not touch the verdicts: this protein is still the hook, and
`GO:0030694` is still wrong for it.
