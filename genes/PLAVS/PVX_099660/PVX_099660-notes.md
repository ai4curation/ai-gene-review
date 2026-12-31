# Sal-1 alpha-tubulin acetyltransferase (PVX_099660)

## Reaction and substrate

A5K6W4 is the 184-residue Sal-1 SF0 protein. Its UniProt record assigns RHEA:15277 and EC 2.3.1.108 through HAMAP MF_03130. The family alignment places the conserved catalytic aspartate at Sal-1 residue 141. The protein contains the GNAT catalytic core and lacks the long mammalian C-terminal extension. [Sal-1 UniProt record](PVX_099660-uniprot.txt) · [PTHR12327 alignment](../../../interpro/panther/PTHR12327/PTHR12327-bioinformatics/RESULTS.md)

The biochemical comparator is *Tetrahymena thermophila* Mec17p (Q22XZ3). “A crude GFP-Mec17p-enriched fraction (obtained from transgenic Tetrahymena) had K40 αTAT activity in vitro that was dependent on the presence of acetyl-CoA (results not shown and Fig. 5a, lanes 1–3).” This supports proposing alpha-tubulin acetylation (GO:0071929) by sequence similarity for Sal-1. The proposed term describes the reaction itself. [PMID:20829795](https://pubmed.ncbi.nlm.nih.gov/20829795/) · [Family review](../../../interpro/panther/PTHR12327/PTHR12327-review.yaml)

Kumar et al. distinguish the *Plasmodium* lineages. “Interestingly, while Toxoplasma gondii and human-infecting Plasmodium species retain both K40 and α TAT, rodent-infecting Plasmodium species have lost α TAT, and K40 has been replaced by glutamine (Q40), a residue that can mimic acetylated lysine.” Their experiments concern *P. berghei* and *T. gondii*. The paper supplies comparative evidence for Sal-1. A Europe PMC search on December 26, 2026 for `"PVX_099660" OR "A5K6W4"` returned zero records. [PMID:41531934](https://pubmed.ncbi.nlm.nih.gov/41531934/)

## Microtubule association and regulation

The located_in row comes from IPR007965. Szyk et al. describe the binding assay: “We employed single-molecule total internal reflection fluorescence (TIRF) microscopy to visualize purified TAT-GFP on microtubules immobilized on coverslips (TAT-GFP activity is comparable to that of the untagged protein, Figure S5).” They report that “The positions where TAT-GFP molecules start their scans are randomly distributed on the microtubule, showing no bias for ends (Figure 5D and S5C).” This supports an inferred microtubule location for A5K6W4. Sal-1 imaging would be needed to identify the native array. [PMID:24906155](https://pubmed.ncbi.nlm.nih.gov/24906155/) · [InterPro2GO](../../../rules/arba/_interpro2go.txt)

The Tetrahymena result links MEC-17 to microtubule stability. “Disruption of the Tetrahymena MEC-17 gene phenocopies the K40R alpha-tubulin mutation and makes microtubules more labile.” The PTHR12327 assessment attributes organization (GO:0000226) to K40 acetylation and lattice binding. HAMAP supplies the separate regulation row (GO:0070507). [PMID:20829795](https://pubmed.ncbi.nlm.nih.gov/20829795/) · [Family assessment](../../../interpro/panther/PTHR12327/PTHR12327-review.yaml)

Kalebic et al. observed an effect with catalytically inactive mouse αTAT1. “Finally, we examined the effects of the catalytically inactive mutant αTAT1-GGL.” “Live imaging of TagRFP–α-tubulin in NIH 3T3 cells showed that microtubule dynamicity (the rate of total tubulin exchanged at a microtubule end during all growing and shortening events) was increased upon αTAT1 or αTAT1-GGL overexpression and reduced when αTAT1 was knocked down ( Fig. 7G ).” Acetylation-independent regulation is therefore plausible for Sal-1. Its direction and magnitude remain unmeasured. [PMID:23275437](https://pubmed.ncbi.nlm.nih.gov/23275437/)

Kumar et al. measured organismal phenotypes in two other apicomplexans. “In Plasmodium berghei, introduction of a Q40K mutation in α 1 tubulin did not affect parasite development or infectivity, suggesting that the absence of K40 acetylation is not detrimental.” “In Toxoplasma gondii, we confirmed that α TAT is responsible for microtubule acetylation but, contrary to previous reports, its deletion had no impact on parasite growth in vitro.” These outcomes leave the effect on Sal-1 microtubule dynamics unresolved. [PMID:41531934](https://pubmed.ncbi.nlm.nih.gov/41531934/)

## Candidate PAINT request

The Sal-1 QuickGO file contains three IEA rows. Its combined activity row already cites TreeGrafter node PTN000269078. In the PANTHER 19.0 tree this node is the family root (AN0). Its seven activity seeds are bilaterian. The ciliate assay independently supports the chemistry on the other side of the root. A5K6W4 has an SF0 classification but no terminal reference-tree leaf. If Sal-1 is added to the reference set, evaluate inheritance of GO:0019799 at the new leaf. The other root IBD names microtubule cytoskeleton organization (GO:0000226) and draws on one mouse seed. Assess it separately from the UniRule annotation for *regulation* of organization (GO:0070507). [PAINT assignments](../../../interpro/panther/PTHR12327/PTHR12327-paint.tsv) · [Node and seed placement](../../../interpro/panther/PTHR12327/PTHR12327-tree-nodes.yaml) · [Sal-1 GOA](PVX_099660-goa.tsv) · [PMID:20829795](https://pubmed.ncbi.nlm.nih.gov/20829795/)

The missing provider research report could not be generated. Falcon and the Perplexity fallback both reported unavailable credentials. The primary papers and tracked family review supply the evidence used here.

## Sal-1 substrate specificity

PVX_098630 (UniProtKB A5K6A8, GenPept EDL44849.1) encodes Lys40. PVX_090155 (A5K661, EDL45396.1) encodes Gln40. Both the UniProt sequences and the single-position GenPept records give this distinction using one-based numbering. The candidate substrate for Lys40 acetylation is therefore PVX_098630. Its modification in native Sal-1 microtubules remains unmeasured in the evidence reviewed here. [Sal-1 substrate records](PVX_099660-substrate-records.md)

Akella et al. demonstrated acetyl-CoA-dependent activity with GFP-tagged Tetrahymena Mec17p and directly assayed mouse GST-MEC-17 on purified Tetrahymena tubulin. Kumar et al. provide the comparative evidence for retention of the enzyme and acceptor lysine in human-infecting Plasmodium. [Akella et al.](https://doi.org/10.1038/nature09324) · [Kumar et al.](https://doi.org/10.15698/mic2025.12.863)
