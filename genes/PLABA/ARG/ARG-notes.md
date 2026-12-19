# ARG Notes

## Deep Research

`just deep-research-falcon PLABA ARG --fallback perplexity-lite` could not run
in this checkout. Falcon failed before research because the
`templates/gene_research_go_focused.md` template was unavailable, and the
fallback Perplexity client was not installed in the active environment. I
therefore reviewed the fetched Swiss-Prot record, the PTHR43782 family review
and the cached ARG primary papers directly.

## PMID:19218089

Olszewski et al. observed rapid extracellular arginine depletion and ornithine
accumulation in P. falciparum infected-erythrocyte cultures, then disrupted the
orthologous arginase gene in P. berghei ANKA. Wild-type P. berghei infected RBC
cultures generated high ornithine, whereas `argKO` cultures were
indistinguishable from uninfected RBCs, directly supporting the ARG arginase
activity row.

The knockout blood-stage phenotype was mild: `argKO` infections had comparable
parasitemia and morbidity timing to wild type in BALB/c mice. The paper
therefore supports ARG as the parasite enzyme for arginine catabolism while
leaving its in vivo blood-stage role less direct than its ex vivo metabolic
effect.

## PMIDs:20527960 and 28642498

PMID:20527960 is cached as abstract-only, so the review quotes only its
abstract. The abstract reports the first crystal structure of a parasitic
arginase, from P. falciparum, in complex with the boronic-acid inhibitor ABH,
and also states that arginase-minus P. berghei sporozoites had significantly
decreased liver infectivity.

Meireles et al. revisited the hepatic arginine requirement and support an
arginase-AdoMetDC/ODC branch that supplies polyamines during liver-stage
Plasmodium development. That biology is useful for interpreting ARG, but it does
not add a current GOA row; this review keeps the core function at the direct
arginase reaction and records the magnitude of the parasite-versus-host
arginase contribution as a knowledge gap.

## PANTHER and PAINT

ARG is classified in PANTHER `PTHR43782` / `PTHR43782:SF3`, the broad
arginase subfamily containing fungal, bacterial and protist arginases.
TreeGrafter supplies the GO rows that cite `PANTHER:PTN000888232`, including
arginase activity, manganese binding and soluble cellular-component predictions.

`just paint-losses PLABA ARG` reports:

> PTHR43782: A0A509AF89 is not a leaf of this tree; losses not checked.

The PLABA terminal-IBA export issue is still relevant to P. berghei as a clade,
but ARG has an additional family-specific blocker: the reviewed P. berghei
Swiss-Prot entry is classified by PANTHER but is not a leaf in the PAINT tree.
A candidate PAINT request is to add A0A509AF89 as a P. berghei SF3 leaf and
propagate the sound ancestral arginase activity, manganese ion binding and
cytosol terms.

The nucleus term is a separate PAINT issue. PTN000144387 propagates both
cytosol and nucleus to SF3, and the ARG2 clade prunes both inherited terms, but
PTHR43782 only has a family term assessment for cytosol. No cached P. berghei
or P. falciparum ARG primary paper reviewed here reports a nuclear localization
assay or asserts a nuclear localization for Plasmodium ARG.

The current `PTHR43782-paint.tsv` table has no positive `GO:0005634`
IBD row; its only `GO:0005634` line is the `PTN002886720` IRD seeded by
`PANTHER:PTN000144387`.
