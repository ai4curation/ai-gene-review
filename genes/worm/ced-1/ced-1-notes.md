# ced-1 notes

Provider deep research was not run: Falcon returned 402 and the OpenAI key was invalid in this environment (see `genes/human/MEGF10/MEGF10-notes.md`). This synthesis was made by hand from cached publications.

## Core
- Receptor: [source: PMID:11163239 "CED-1 is a cell surface phagocytic receptor that recognizes cell corpses"]. It acts in engulfing cells: [source: PMID:11163239 "ced-1 is expressed in and functions in engulfing cells"].
- Ligand bridge: [source: PMID:20526330 "binds to both PtdSer and the extracellular domain of CED-1 in vitro"]. The binding site is the EMI domain: [source: PMID:22713871 "CED-1 binds TTR-52 through its N-terminal EMI domain"].
- Adaptor: [source: PMID:11729193 "we present evidence for a physical interaction between GULP/CED-6 and one of the two motifs (NPXY motif) in the cytoplasmic tail of CED-1"].
- Phagosome maturation: [source: PMID:18351800 "One of the pathways, composed of CED-1, the adaptor protein CED-6, and DYN-1, controls the rate of enrichment of PI(3)P and RAB-7 on phagosomal surfaces and the formation of phagolysosomes"].
- Recycling: [source: PMID:35929733 "CED-1 is recycled from phagosome membranes to plasma membranes via the retromer complex"].

## Killing role (worm-specific, regulatory)
- [source: PMID:11449278 "the expression in engulfing cells of ced-1, which encodes a receptor that recognizes cell corpses, rescues the cell-killing defects of ced-1 mutants"]
- [source: PMID:11449279 "genes that mediate corpse removal can also function to actively kill cells"]
- CED-1 therefore promotes death, which fits *positive regulation* of apoptotic process. It does not take part in the dying cell's own program.

## Background-genotype annotations (see projects/APOPTOSIS/ASSAY_READOUT_OVERANNOTATION.md)
- PMID:24225442 (CED-8) and PMID:23505386 (CSP-1) use ced-1(e1735) only as a background that makes corpses persist so they can be counted: [source: PMID:24225442 "ced-1(e1735) blocks cell corpse engulfment and sensitizes"]. Also [source: PMID:23505386 "the extra cell corpses in ced-1 mutant larvae likely reflected an engulfment defect"]. The ced-1 apoptosis annotations taken from these papers attribute the background genotype's role to the gene being studied.

## Wnt paper (PMID:20126385)
- DTC migration: [source: PMID:20126385 "we found that the CED-1/6/7 pathway appears to play at most a minor role, if any, in this process"].
- Spindle: [source: PMID:20126385 "we did observe spindle defects in a small fraction of ced-1; ced-5 double mutants"].

Round 6 of projects/INVOLVED_IN_PRECOMPOSITION.md (2026-11-10): the two GO:1902742 MODIFY replacements and the four GOA GO:1904747 rows (previously KEEP_AS_NON_CORE, now MODIFY) now use GO:0043065 positive regulation of apoptotic process instead of the precomposed GO:1904747 positive regulation of apoptotic process involved in development, with `decomposed_into.context_dropped`. The sign correction (the gene promotes death from the engulfing cell rather than taking part in the dying cell's program) is unchanged; only the developmental context is dropped. Earlier mentions of GO:1904747 above are superseded.

Round 7 of projects/INVOLVED_IN_PRECOMPOSITION.md (2026-11-18) supersedes the round-6 paragraph above: a MODIFY's replacement must be a claim the review would accept, and this gene's pro-death role is non-core. The four GOA GO:1904747 rows are KEEP_AS_NON_CORE again, and the two GO:1902742 rows are MARK_AS_OVER_ANNOTATED, with no replacement. The sign correction (regulation from the engulfing cell, not participation) is unchanged.

## Re-check of the rejected annotations (2027-01-01)

Second pass over the MARK_AS_OVER_ANNOTATED rows, under the participation-test
ruling that postdates the first pass. Three rows changed; the spindle,
left/right and distal-tip-cell rows were re-read and stand, because the source
paper's own conclusion is that the CED-1/6/7 branch plays at most a minor role
in those processes.

**GO:0016192 vesicle-mediated transport (index 17): the original verdict rested
on a false ontology claim.** It read "correct but uninformative parent of
receptor-mediated engulfment. Engulfment of apoptotic cell is already
annotated." Engulfment of apoptotic cell (GO:0043652) is *not* a descendant of
vesicle-mediated transport: it is_a phagocytosis, engulfment (GO:0006911),
which is part_of phagocytosis and is_a plasma membrane invagination
(GO:0099024). The only path to GO:0016192 is an `overlaps` relation, checked in
the GO snapshot with the entailed-edge closure. So the term is not entailed by
anything this review asserts, which also rules out TOO_GENERAL. It is a
separate claim, and it holds: CED-1 organises vesicle delivery to the
phagocytic cup
[source: PMID:16740477 "block the recruitment of intracellular vesicles to pseudopods and phagosomes"].
Now KEEP_AS_NON_CORE.

**GO:0034620 cellular response to unfolded protein (index 23): regulation, not
response.** The full text is cached and is explicit that CED-1 acts on the
*expression* of the pqn/abu genes
[source: PMID:18606143 "The results shown in Figure 2 confirm that CED-1 is required for the proper expression of pqn/abu genes"].
CED-1 does none of the work of responding to unfolded protein, so under the
participation test this is a regulation row. GO has no "positive regulation of
cellular response to unfolded protein"; the row now points at GO:1905898
positive regulation of response to endoplasmic reticulum stress as the nearest
fit, with the gap raised as a question. Two caveats kept in view: the response
is noncanonical
[source: PMID:18606143 "the abu genes are believed to encode UPR proteins, either functioning in a pathway parallel to the canonical UPR"],
and the immune role is separable from engulfment
[source: PMID:18606143 "suggesting that the engulfment function of CED-1 is independent of the immune function"],
so the row does not restate the engulfment annotations.

**GO:0045184 establishment of protein localization (index 33): verdict stands,
reason rebuilt.** It had argued two incompatible things at once - that the role
is not participation, and that the term is too generic. The second is not
available (nothing this review asserts entails the term). The first is
unresolved: DYN-1 accumulation depends on ced-1
[source: PMID:16740477 "accumulates to the surface of pseudopods in a manner dependent on ced-1, ced-6,"],
but the same dependence extends to ced-7, which acts in the dying cell, and the
paper's model puts DYN-1 downstream as the mediator of CED-1 signalling.
Whether CED-1 docks DYN-1 directly is a full-text question and is now filed as
one. GO has no "protein localization to phagocytic cup"; GO:1905161 names the
phagocytic vesicle, which the pseudopod has not yet become.
