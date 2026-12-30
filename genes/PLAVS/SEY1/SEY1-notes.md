# Sal-1 SEY1 (PVX_085645, A5K168)

The Swiss-Prot record assigns A5K168 to PTHR45923:SF2 and predicts two membrane spans at residues 802–822 and 826–846. The five imported GO annotations are electronic. PMID:18843361 is the Sal-1 genome reference. UniProt gives the record provenance as “STRAIN=Salvador I”. The Perplexity provider was unavailable. The following primary sources were checked directly.

- **P. vivax biochemistry.** Carolino et al. distinguish the assayed construct from the full-length protein. DOI:10.1038/s41598-026-76796-z, abstract, “We show that P. vivax SEY1 can be recombinantly expressed as a soluble truncated isoform. This protein maintains its catalytic activity and ability to dimerize.” The abstract reports GTP binding and leaves the strain unspecified.
- **Cellular location.** The tagged protein was from the falciparum species. DOI:10.1038/s41598-026-76796-z, abstract, “Through conditional knockdown and epitope tagging studies in P. falciparum, we demonstrate that SEY1 is essential, localizes within the endoplasmic reticulum, and its disruption leads to defects in endoplasmic reticulum morphology.” This supports the predicted ER address for the Sal-1 homolog.
- **Ortholog complementation.** The P. berghei protein supported normal ER morphology in a mammalian cell line. PMID:27484902, Results, “When codon-optimized PbSEY1 was expressed in ATL-deleted COS-7 cells, a majority of the mutant cells exhibited normal tubular ER network (Fig. 2H).”
- **Direct membrane fusion.** The yeast study tested both ER fusion in vivo and purified Sey1p. PMID:22508509, abstract, “The absence of Sey1p resulted in the ER undergoing delayed fusion in vivo and proteoliposomes containing purified Sey1p fused in a GTP-dependent manner in vitro.” This supports an ISS proposal for GTPase-dependent fusogenic activity on Sal-1 sourced to yeast Sey1p (Q99287).

## PANTHER and PAINT

A5K168 has no indexed leaf in PANTHER 19.0. Its TreeGrafter placement PTN001702532 is the falciparum Q8ILT5 leaf. GTPase activity, ER localization and ER membrane fusion were all gained at PTN001361290, with no recorded loss along that path. These are candidates for inheritance if PAINT adds Sal-1. No IBA row is present on A5K168.

Run `uv run python genes/PLAVS/SEY1/SEY1-bioinformatics/trace.py PANTHER19.0.sqlite IBD.gaf` with the release 19.0 index and the PAINT GAF of 2026-08-28 (GO release 2026-08-05). The resulting table identifies the graft, gains and source identifiers. The SubCell mapping in the same folder is the id, name and geneOntologies selection from https://rest.uniprot.org/locations/SL-0097.json.
