# TWIST2 notes

Manual review notes for the TWIST1/TWIST2 PTHR23349 family pass.

## Research generation

`just deep-research-falcon human TWIST2 --fallback perplexity-lite` failed because the Falcon/agentapi provider stack was unavailable in this runtime. I therefore reviewed the seeded GOA rows directly from the cached PubMed, UniProt, Reactome and PAINT records and recorded manual literature decisions in this notes file.

## HPA lookup

The Human Protein Atlas subcellular-localization entry for TWIST2 (https://www.proteinatlas.org/ENSG00000233608-TWIST2/subcellular) reports reliability 'Supported' with the HPA062870 antibody and lists the protein as mainly localized to the nucleoplasm and additionally localized to nucleoli in BJ and HEK293 cells.

## Functional synthesis

UniProt's curated TWIST2 FUNCTION text records the conserved E-box bHLH transcription-factor activity and PMID:11062344 reports in its abstract that human Dermo-1/TWIST2 over- and underexpression in osteoblastic cells produced Twist-like changes and prevented premature or ectopic osteoblast differentiation.

The PTHR23349 PAINT root IBD for GO:0032502 developmental process is kept as sound after review because the term is broad enough that the single Cryptococcus outgroup leaf does not justify a PAINT MOVE_IBD request on its own. The root IBDs for GO:0000977, GO:0000981, GO:0005634 and GO:0006357 are likewise kept as plausible generic bHLH transcription-factor annotations.
