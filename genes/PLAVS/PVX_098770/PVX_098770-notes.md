# Sal-1 arginase (PVX_098770, A5K6D6)

The Sal-1 record is a WGS-derived sequence in PTHR43782:SF3. The cited genome paper describes its scope (PMID:18843361, “We sequenced the genome of P. vivax to shed light on its distinctive biological features, and as a means to drive development of new drugs and vaccines.”). Its UniProt classification is `DR   PANTHER; PTHR43782:SF3; ARGINASE; 1.` The six imported annotations are electronic. An exact Europe PMC search for PVX_098770 or A5K6D6 returned zero hits on 2026-12-27. Studies using other names may be missed. The configured Perplexity research provider was unavailable. The evidence below was checked against the tracked papers.

## Substrate and cofactor

The closest reference leaf is falciparum ARG. The recombinant substrate assay was performed on that species (PMID:15843155, “The human malaria parasite Plasmodium falciparum possesses a single gene with high similarity to the metalloproteins arginase and agmatinase. The recombinant protein reveals strict specificity for arginine, and it has been proposed that its function in ornithine production is as a precursor for polyamine biosynthesis.”). The same study reports manganese-dependent recovery of the trimer (PMID:15843155, “Dialysis of the arginase against EDTA results in monomers of approximately 48 kDa; however, the quaternary structure can be restored by addition of Mn 2+ .”). The independent berghei result also supports ornithine production (PMID:19218089, “To identify the biochemical basis for this effect, we disrupted the plasmodium arginase gene in the rodent malaria model P. berghei. These parasites were viable but did not convert arginine to ornithine.”). The enzyme reaction alone does not establish a complete urea cycle.

## Cellular location

The soluble fraction evidence is from budding yeast (PMID:205532, “Subcellular localization of enzymes of arginine metabolism in Saccharomyces cerevisiae was studied by partial fractionation and stepwise homogenization of spheroplast lysates.” PMID:205532, “By contrast, enzymatic activities going from ornithine to arginine, i.e., arginine pathway-specific carbamoylphosphate synthetase, ornithine carbamoyltransferase, argininosuccinate synthetase, and argininosuccinate lyase, and the two first catabolic enzymes, arginase and ornithine aminotransferase, were in the "soluble" fraction of the cell.”). For the falciparum homolog the evidence is sequence-based (PMID:19218089, “The P. falciparum arginase I homologue (Muller et al., 2005) contains no recognizable targeting or export signal motifs, and is most highly expressed during ring and schizont stages (Bozdech et al., 2003).”). The source search did not identify a direct Sal-1 localization measurement.

## PAINT coverage

The tree has no reference leaf for A5K6D6. TreeGrafter placed it at PTN000888232 in SF3. If PAINT adds Sal-1 to its reference set, evaluate inheritance of the arginase activity, manganese-binding and cytosolic gains along this path. The family table has a nuclear loss off this path and no positive nuclear gain. Nuclear localization needs a separate source check.

Reproduce the path and gain/loss table from the repository root with `uv run python genes/PLAVS/PVX_098770/PVX_098770-bioinformatics/trace.py PANTHER19.0.sqlite`. The script uses the release 19.0 index and the versioned PTHR43782 PAINT table in this checkout.
