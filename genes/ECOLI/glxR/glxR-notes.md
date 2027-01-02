# glxR (P77161) tartronate semialdehyde reductase, E. coli K-12: curation notes

## Deep research

- No deep-research provider was available in this environment (perplexity attempt for the
  sibling gene gcl on 2026-10-23 failed: "Provider 'perplexity' not available. Available:
  falcon, openscientist"). Review based on cached primary literature and UniProt.

## Function

- Purified GlxR: NADH-dependent reduction of tartronate semialdehyde and NAD+-dependent oxidation of D-glycerate.
  [source: PMID:10978349 "The purified recombinant protein very specifically catalyzed the NAD(+)-dependent oxidation of d-glycerate and the NADH-dependent reduction of tartronate semialdehyde"]
- Operon context: downstream of hyi and gcl.
  [source: PMID:10978349 "producing an operon clearly designed for d-glycerate biosynthesis from tartronate semialdehyde"]
- Genetics: Tn5 mutant JA171 lacks TSR activity and was isolated as unable to use glyoxylate.
  [source: PMID:10601204 "strain JA171, lacking tartronic semialdehyde reductase activity"]
- Pathway: [source: PMID:10601204 "tartronic semialdehyde reductase, which converts the semialdehyde into glycerate"]
- Family: HIBADH-related beta-hydroxyacid dehydrogenase (UniProt; TIGR01505). Paralog GarR
  (P0ABQ2) in the galactarate pathway co-seeds the PAINT node.
- UniProt lists both NAD- and NADP-linked Rhea reactions for EC 1.1.1.60; direct E. coli data
  are NAD-linked only.

## Annotation decisions

- Core: GO:0008679 2-hydroxy-3-oxopropionate reductase activity; GO:0009436 glyoxylate catabolic process.
- MODIFY general terms (oxidoreductase activity, GO:0016616, glyoxylate metabolic process) to the specific ones.
- NAD binding and NADP binding kept non-core.
- Glycolate catabolic process kept non-core.
- REMOVE IEP DNA damage response (genome-wide microarray, ~30% of genes changed; not participation).

## 2026-12-25: re-review of REMOVE actions

- `GO:0006974 DNA damage response` (IEP, PMID:11967071) is now MARK_AS_OVER_ANNOTATED, not REMOVE. The removal did not dispute the observation, a change in expression after DNA damage, and argued that responding in a microarray is not participation. GO defines the term as "Any process that results in a change in state or activity of a cell (in terms of movement, secretion, enzyme production, gene expression, etc.) as a result of a stimulus indicating damage to its DNA from environmental insults or errors during metabolism." (GO:0006974, local GO database, read on 2026-12-24), so the row over-reads a real observation and does not state something false. The study found changes across the genome [source: PMID:11967071 "Unexpectedly, a large number of genes (nearly 30% of all genes) displayed significant changes in their expression level."]. Only the abstract is cached, so the glxR entry in the tables of the paper was not checked.
- How the same row is handled elsewhere. The E. coli reviews hold 24 rows from PMID:11967071. Before this change 16 were MARK_AS_OVER_ANNOTATED (glcD, glgA, glgX, glpK, mglA, nadE, paaJ, pflA, pstA, pstS, purB, purD, purN, ssuE, thiH, ydeM), 5 KEEP_AS_NON_CORE (argB, asd, betT, dnaN, mutS), one MODIFY (recA, to GO:0009432 SOS response), one UNDECIDED (mmuM) and one REMOVE, which was this row.
- This supersedes the line "REMOVE IEP DNA damage response" in the list above.

## 2026-12-26: summary aligned with the reason

The review of the pull request for the REMOVE re-review noted that the summary of the DNA damage response row still said only that the transcript change does not show a step of the response, beside a reason that grants that the term's definition covers a change in gene expression. The summary now says both. Action and reason are unchanged.
