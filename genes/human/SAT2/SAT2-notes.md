# SAT2 (SSAT2 / thialysine N-epsilon-acetyltransferase) review notes

UniProt Q96F10, 170 aa, GNAT-fold acetyltransferase. 17 GOA rows. Reviewed as
part of the RGD pathway-ontology campaign, with the other unreviewed members of
the `hif_oxygen_sensing` module. No provider deep research (perplexity
unconfigured; asta returned off-topic papers for HIF1AN in the same session and
was not repeated). Both decisive papers are cached, abstract-only.

## The central question: is this a polyamine acetyltransferase?

The gene was named as one. It was found by homology to SAT1/SSAT1 and reported
as "a second spermidine/spermine N1-acetyltransferase"
[source: PMID:12803540 "Herein we apply homology-search methods to identify novel sequences belonging to a second SSAT, SSAT-2, with a chromosomal location at 17p13.1, which is distinct from SSAT-1 at Xp22."].
GOA accordingly carries `GO:0004145` diamine N-acetyltransferase activity (IDA)
and `GO:0046204` nor-spermidine metabolic process (IDA) from that paper, plus an
ARBA `GO:0006595` polyamine metabolic process row.

The answer is no, and the later paper says so in its title
"Spermidine/spermine-N1-acetyltransferase-2 (SSAT2) acetylates thialysine and is not involved in polyamine metabolism." (PMID:15283699).

Three lines, all quantitative:

1. **Kinetics.** Polyamines are poor substrates
   [source: PMID:15283699 "Despite similarity in sequence to SSAT1, polyamines were found to be poor substrates of purified SSAT2, having K(m) values in the low millimolar range and kcat values of <0.01 s(-1). The kcat/K(m) values for spermine and spermidine for SSAT2 were <0.0003% those of SSAT1."].
   UniProt's recorded constants make the contrast concrete: Km 0.29 mM for
   thialysine against 8.2 mM putrescine, 13.4 mM spermidine, 4.8 mM spermine and
   6 mM norspermidine, with kcat 0.0023 per second on putrescine.
2. **No cellular phenotype**, in both papers
   [source: PMID:15283699 "Expression of SSAT2 in NIH-3T3 cells was not detrimental to growth, and did not reduce polyamine content or increase acetylpolyamines."]
   [source: PMID:12803540 "By contrast, transfected SSAT-2 had no effect on intracellular polyamine or acetylated polyamine pools."].
   The second is from the paper that named the gene, so its own cell data already
   pointed this way; the authors attributed it to compartmentalisation or
   inefficiency.
3. **A dedicated enzyme owns the reaction.** SAT1 is the inducible, short-lived
   polyamine catabolic acetyltransferase
   [source: PMID:15283699 "Spermidine/spermine-N1-acetyltransferase (SSAT1) is a short-lived polyamine catabolic enzyme inducible by polyamines and polyamine analogues. Induction of SSAT1 plays an important role in polyamine homoeostasis, since the N1-acetylated polyamines can be excreted or oxidized by acetylpolyamine oxidase."],
   and polyamine acetylation is the committing step of back-conversion
   [source: PMID:12803540 "In the polyamine back-conversion pathway, spermine and spermidine are first acetylated by spermidine/spermine N(1) -acetyl-transferase (SSAT-1) and then oxidized by polyamine oxidase to produce spermidine and putrescine respectively."].
   SAT2, by contrast, does not turn over rapidly and is not induced by polyamine
   analogues.

This is the third tier of `projects/ENZYME_SPECIFICITY.md` on every criterion —
a dedicated non-redundant enzyme for the same reaction in the same organism, an
activity more than 10^5-fold below it (the guide is 10^3), no in vivo phenotype,
and a better substrate available — so the polyamine rows are `REMOVE`, including
the IDA ones. Removal does not doubt the assays; it says the measured activity
is not a function the protein evolved to perform. UniProt reaches the same
conclusion independently and encodes it in its evidence codes: the thialysine
reaction carries `ECO:0000269` experimental evidence, while the EC 2.3.1.57
diamine reaction is only `ECO:0000305` inference.

GOA already contains the contradiction: `GO:0004145` appears twice, once as a
positive IDA from PMID:12803540 and once as `NOT|enables` IDA from
PMID:15283699. The two cannot both stand. The NOT row is accepted and the
positive one removed.

## A detail on the negation's branch

`GO:0006596` is annotated `NOT|involved_in` polyamine **biosynthetic** process.
What the paper rules out is a role in polyamine **catabolism**: N1-acetylation is
the first step of back-conversion. The negation is not false, so the row is
accepted rather than modified — recasting a NOT annotation is a curator's call —
but the mismatch is raised upstream as a `SUSPECTED` / `CHECK` source defect, in
case the catabolic branch was intended.

## The real activity, and an ontology gap

What the enzyme does do is acetylate the epsilon-amino group of thialysine
"Spermidine/spermine-N1-acetyltransferase-2 (SSAT2) acetylates thialysine and is not involved in polyamine metabolism." (PMID:15283699),
a lysine analogue in which the 4-methylene group is replaced by sulfur. GO has
no term for this reaction — an OLS search for thialysine N-acetyltransferase
activity returns nothing — so the gene's one supported catalytic function has to
sit on the general `GO:0008080` N-acetyltransferase activity, which is therefore
accepted at full strength rather than treated as vague. A specific term is
proposed in the review; the reaction already has a Rhea identifier
(RHEA:64804), so a GO term would have a ready mapping.

## Open questions

- **What is the endogenous acceptor?** Thialysine is not an abundant mammalian
  metabolite, which leaves the physiological substrate genuinely unknown. It may
  be a related amine, or a protein lysine for which thialysine is a convenient
  surrogate — the latter would be invisible to every assay used so far. Recorded
  as a `BIOLOGY` knowledge gap with a matching suggested experiment.
- **What is the SAT1 association for?** All four bare protein-binding rows name
  SAT1 (P21673), and UniProt counts six experiments for the interaction. The
  enzyme that does not acetylate polyamines binds the one that does,
  reproducibly, and no function has been assigned to the pairing. The bare rows
  are removed under the protein-binding policy because they state none of this,
  but the observation is worth keeping in view.

## Other calls

- `GO:0042802` identical protein binding (three datasets) is **accepted**, not
  removed: it is not the bare `GO:0005515` term and is not covered by the
  protein-binding policy, UniProt records the homodimer with experimental
  evidence, and in GNAT-fold acetyltransferases of this class the dimer is the
  functional unit.
- `GO:0016747` (generic acyltransferase, InterPro2GO) is `TOO_GENERAL` against
  the asserted N-acetyltransferase term.
- `GO:0005737` cytoplasm is kept as non-core under the CYTOPLASM policy: no
  sub-cytoplasmic location is asserted anywhere here, so it is not too general,
  and as a keyword propagation it is not a candidate for refinement.
- `GO:0070062` extracellular exosome (HDA) is kept as non-core. Soluble
  cytoplasmic enzymes appear routinely in exosome preparations and nothing shows
  this one acts outside the cell.
