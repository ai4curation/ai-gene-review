# FBXL13 re-review notes (2026-12)

Second look at `FBXL13-ai-review.yaml`, which had no `history/` record.

## Data refresh

`just fetch-gene human FBXL13 --force` added two PAINT rows, `GO:0019005` and
`GO:0031146` (IBA, `GO_REF:0000033`, node `PTN002547163`). UniProt Q8NEE6 is live (entry
version 179) and has gained a `DR GO` line for `GO:0005931` axonemal nexin link, which the
review already carried.

## Phylogeny (`FBXL13-phylo.yaml`)

Both IBA rows propagate from the family-root node `PTN002547163`. FBXL13
(`PTHR13318:SF240`) is 20 steps below it, inside the clade the 14 seeds span, with no
PAINT loss on the path; 5 of the 8 `GO:0031146` seeds share its own branch below the node.
The nearest seed is human FBXL15 at only 26% identity over 189 columns, so the node is
deep - but FBXL13 retains an intact F-box (UniProt `FT DOMAIN 152..198`) and the
delta-F-box mutant loses CEP192 ubiquitination, which is direct evidence that it does
assemble into an SCF. Both rows ACCEPT.

## Substantive changes

- **The ciliary rows tested against the mouse knockout.** The earlier review quoted the
  Falcon report's paraphrase of "Morohoshi et al. 2020" for the knockout result. That paper
  is PMID:31961863 (PLoS Genet, full text cached here now), and it is a direct test of the
  two ComplexPortal NAS rows that come from the cryo-EM structure:
  [source: PMID:31961863 "Taken together, these results indicate that Fbxl13 is not essential for male fertility, sperm formation, or sperm motility."] and
  [source: PMID:31961863 "These data indicate that motile cilia can form in the Fbxl13-/- trachea."]. VAP, VSL and VCL were all normal. The same study's Drc7 knockout *is*
  infertile, so the assay can detect an N-DRC phenotype.
  - `GO:0030317` flagellated sperm motility: KEEP_AS_NON_CORE -> MARK_AS_OVER_ANNOTATED.
    Complex membership is real; the step from membership to participation in sperm motility
    is what exceeds the evidence, and the one experiment that tests it is negative. Not
    REMOVE, because redundancy among N-DRC subunits is not excluded and the human protein
    was not tested.
  - `GO:0003341` cilium movement: stays KEEP_AS_NON_CORE. The knockout data address
    ciliogenesis, not beat waveform, so they do not refute the claim at the complex level.
- **No molecular function anywhere in the GOA.** FBXL13 had no MF row at all, while the
  review asserted `GO:1990756` as a core function. Added as a `NEW` IDA row on
  PMID:29348145, which is how the reviewed relatives (FBXL7, FBXL15, FBXL20, FBXL4) all
  represent the same role. This answers the batch question about consistency: the four
  genes now represent substrate-adaptor function the same way.
- **The N-DRC structural role is no longer listed as a core function.** Its three
  annotations (axoneme, axonemal nexin link, cilium movement) are all non-core, and the
  only functional test of the role was negative, so keeping a second core function with
  `GO:0005198` structural molecule activity - a term nothing in the GOA carries - asserted
  more than the evidence. The role stays in `description` and is now an explicit open
  question.

## Unchanged and why

Centrosome (IEA), regulation of centrosome duplication (NAS) and SCF-dependent catabolism
(NAS) all trace to PMID:29348145, whose abstract states the CEP192 degradation and
centrosomal enrichment explicitly; left as they were. The ten Reactome cytosol TAS rows
stay KEEP_AS_NON_CORE.

## Open

Whether the SCF and N-DRC roles are partitioned by tissue or isoform (four isoforms, two
of which delete large LRR stretches); whether FBXL13 has substrates beyond CEP192.
