# ebgA (P06864) — curator notes

Escherichia coli K-12, b3076. Catalytic (alpha) subunit of Ebg, the second
beta-galactosidase. Reviewed de novo December 2026. No provider deep-research file exists
for this gene: `just deep-research-falcon ECOLI ebgA --fallback perplexity-lite` was
attempted and failed in this environment (no Falcon or Perplexity provider configured), so
these notes were written from PubMed, UniProt P06864, QuickGO and the PANTHER 19.0 tree
extract. Nothing here was named `-deep-research-*.md`.

## What is solid

- **The wild-type enzyme is a real beta-galactosidase.** A beta-galactoside active-site
  directed reagent, 4-nitrophenyl-beta-D-galactopyranosylmethyltriazene, labels the
  wild-type ebg0 enzyme in a tryptic peptide homologous to the LacZ active-site region
  [source: PMID:6411710 "In the case of ebgo and ebga, 75 and 85% of the label, respectively, was incorporated into a tryptic peptide which is homologous (38% identity) to residues 483-503 of the lacZ beta-galactosidase sequence."]. Extracts hydrolyse ONPG, the standard
  beta-galactosidase substrate [source: PMID:4124306 "Cell extracts of these derived strains hydrolyze o-nitrophenyl-beta-D-galactoside, the standard substrate for assay of beta-galactosidase."].

- **It is a very poor lactase, and that is the point of the system.** [source: PMID:10234816 "Wild-type ebg beta-galactosidase, encoded by ebgA, is a catalytically feeble enzyme that does not hydrolyze lactose or other beta-galactosidase efficiently enough to permit growth on those substrates."] (the misspelling of "beta-galactosides" is the original's).
  Lactose growth needs two active-site substitutions *and* an ebgR mutation [source: PMID:6816666 "It is demonstrated that the evolution of lactose utilization by lacZ deletion strains requires a series of structural and regulatory gene mutations."] [source: PMID:6816666 "A regulatory mutation increases the sensitivity of the ebg repressor of lactose, and permits sufficient ebg enzyme activity for growth."]. UniProt P06864 states it plainly: "The wild-type enzyme is
  an ineffective lactase."

- **Quaternary structure.** alpha4beta4 heterooctamer with EbgC at 1:1 subunit ratio
  [source: PMID:1540130 "107, 71-84], analytical gel-permeation chromatography and electron microscopy, strongly suggests an alpha 4 beta 4 quaternary structure for the enzyme."].
  EbgC (P0AC73) is "Required for full activity of the EbgA enzyme. Exact function not known."
  (UniProt).

- **Deep paralogy with LacZ, not a recent duplicate.** EbgA and LacZ "diverged from a common
  ancestor at least 2.2 billion years ago" and belong to different subclasses differing at
  12 of 15 active-site residues [PMID:10234816]. The two lactose-enabling mutations "bring
  Ebg into conformity with the other members of its clade" [PMID:9718732].

- **Tree placement.** `ebgA-phylo.yaml` (PANTHER 19.0) puts all three IBA rows at
  PTN001600393, the PTHR46323 family root at LUCA, seeded only by LacZ (P00722) at 33%
  identity, an ortholog across horizontal-transfer nodes, six steps below the node on the
  other side of the root from ebgA. Beta-galactosidase activity is sound at that depth;
  lactose catabolism is not. PAINT losses could not be checked: `just paint-losses` reports
  that the PANTHER API serves release 20 while this repo is pinned to 19.0, so the tree was
  not used.

## The gap

The natural substrate of wild-type Ebg has never been identified, and no growth condition is
known in which ebgA contributes to metabolism. The field says so itself: Ebg is "a protein of
unknown function" [PMID:16356846]. The active site is intact and the operon is retained and
regulated, so a substrate under selection is the natural reading.

## The galactosyl-hydroxylysine hypothesis (external, not a finding)

A conjecture page published by Anthropic at https://conjectures.claude.com/genome-gazing/32
(read 2026-12-18) proposes that the natural substrate is galactosyl-hydroxylysine (Gal-Hyl)
released from collagen. The proposed route: YgjK removes the glucose from the
Glc-alpha1,2-Gal disaccharide that animals attach to collagen hydroxylysine, the YgjI
permease imports the resulting Gal-Hyl, and Ebg cleaves it to galactose and hydroxylysine in
the cytoplasm. This is recorded here as a hypothesis worth testing, with its provenance, and
**nothing in the review's annotations rests on it**.

What supports it, from the peer-reviewed record:

- YgjK's likely natural substrate really does look like the collagen disaccharide. A
  glycosynthase mutant accumulated most product with galactose as acceptor, and the bound
  disaccharide was 2-O-alpha-D-glucopyranosyl-alpha-D-galactopyranose [source: PMID:23826932 "These results suggest that sugars containing the Glc12Gal structure are the most likely candidates for natural substrates of YgjK."]. YgjK hydrolyses that disaccharide
  [PMID:27688023].
- Gal-Hyl is a beta-galactoside, so Ebg's known chemistry (EC 3.2.1.23) covers it without any
  new GO term.
- The genes are neighbours: ebgA b3076, ygjI b3078, ygjK b3080.

What does not support it, and should temper any use of it:

- **The key experiment is unpublished and unreplicated.** The page reports one TLC run of
  purified EbgAC on 10 mM Gal-Hyl with no time-zero sample and products identified only by
  co-migration and staining, citing a 2026 technical paper given without venue or DOI. A
  PubMed search for galactosyl-hydroxylysine cleavage by any bacterial beta-galactosidase
  returns nothing.
- **High-concentration cleavage is not evidence of a natural substrate.** 10 mM is far above
  any physiological concentration, and Ebg is already known to be promiscuous; the page says
  as much itself.
- **The page's own genomic test ran against it**: a known hydroxylysine degradation route was
  found in 0.9% of Ebg-clade genomes versus 5.9% of controls.
- **A naming error.** The page calls ygjI "EbgB"; UniProt P42590 lists the gene as
  `ygjI b3078 JW5512`, with no ebg synonym.
- **An unverifiable attribution.** The page credits Hall & Malik 1998 [PMID:9718732] for
  predicting YgjI as a transporter; the cached abstract does not mention it, and the full
  text was not read here. UniProt independently annotates P42590 as an inner-membrane
  transporter, so the claim may be right, but not from that citation.
- **A patent application related to the conjecture has been filed**, per the page's own
  disclosure.

If the hypothesis is pursued, the downstream step has an ontology problem: GO has no live term
for hydroxylysine catabolism (GO:0046946, GO:0046947 and GO:0046948 are all obsolete), so
terms would need to be created before that biology could be annotated. The mammalian enzyme
that performs the YgjK-like step on the protein-bound disaccharide has a term,
GO:0047402 protein-glucosylgalactosylhydroxylysine glucosidase activity (EC 3.2.1.107), but
it is defined on the *protein-bound* substrate, which is not what YgjK was shown to cleave,
so it must not be applied to YgjK on present evidence.

## Annotation decisions

- `GO:0004565` beta-galactosidase activity: ACCEPT (core), on the gene's own active-site
  labelling rather than on the LacZ propagation.
- `GO:0005990` lactose catabolic process: MARK_AS_OVER_ANNOTATED. The chemistry is not in
  doubt; the pathway role is contradicted for the wild-type gene.
- `GO:0005975` carbohydrate metabolic process: ACCEPT, unusually for a broad IEA row — with
  the lactose row downgraded it is the most specific process term the evidence allows.
- `GO:0004553`: TOO_GENERAL beside the accepted beta-galactosidase rows.
- `GO:0005515` x3 (all EbgA-IntA, P32053): REMOVE under the protein-binding policy. The
  interaction is well attested across three surveys; the term states no function.
- `GO:0009341` beta-galactosidase complex: ACCEPT on the measured alpha4beta4 stoichiometry.
- `GO:0030246` carbohydrate binding: KEEP_AS_NON_CORE; the domains are present but no
  discrete binding role has been assayed.
