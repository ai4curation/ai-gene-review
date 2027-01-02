# PKD1 mechanobiology review notes

Automated deep research could not be generated for this review. The Falcon wrapper first failed because the sparse checkout was missing `templates/`, then Falcon and the `perplexity-lite` fallback both reported no available provider. This note records manual curation from the seeded GOA rows, the UniProt text, the cached primary papers, and the merged human PKD2 review.

PKD1 encodes polycystin-1/PC1, an 11-pass membrane protein with a large extracellular N-terminal region, a GAIN/GPS autoproteolytic site, a cytosolic PLAT domain N-terminal to a C-terminal voltage-gated-ion-channel-like region, and a short cytosolic C-tail. PKD1 binds PKD2/TRPP2 through their C-terminal coiled-coil regions and assembles with PKD2 in a 1:3 PKD1:PKD2 polycystin channel complex at plasma and ciliary membranes.

The GO ion-channel rows are kept for PKD1 as complex-contribution annotations: PKD1 is not the three-subunit PKD2 pore, but the PKD1-PKD2 heteromer is a WNT-activated calcium-permeable nonselective cation channel, so PKD1 contributes to monoatomic cation channel activity, calcium channel activity, calcium ion transport, calcium ion transmembrane transport, the polycystin complex, the cation channel complex, the calcium channel complex, and protein heterotetramerization; enables Wnt receptor activity; and participates in Wnt signaling pathway and positive regulation of cytosolic calcium ion concentration.

PKD1 functions at the plasma membrane, cell surface, cilium, and ciliary membrane, and the propagated nucleus rows are kept as non-core C-tail signaling locations. PKD1 reaches its mature membrane sites through Golgi apparatus, Golgi membrane, and Golgi-associated vesicle membrane contexts, although the cached Reactome records do not expose PKD1 participant lists. It is also detected in vesicles, extracellular exosomes, and migrasomes; the vesicle, extracellular exosome, migrasome, nucleus, motile-cilium, HDAC5-export, and placenta rows are real but peripheral to its core receptor-channel role, while the gene-level ER and mitocytosis rows remain over-annotated pending stronger mature-PC1 ER-residence and PKD1-mutant mitocytosis evidence.

The homophilic cell-cell adhesion and cell-cell adhesion rows are kept as non-core because PKD1 Ig-like/PKD repeats mediate calcium-independent homophilic adhesion in vitro and support a cell-cell adhesion role, but the older cell-matrix adhesion annotations are marked over-annotated because they rest mainly on predicted extracellular adhesive domains and TAS-level author statements rather than a direct matrix-adhesion assay.

The C-terminal-tail interaction rows separate the core PKD1-PKD2 coiled-coil interaction from secondary signaling partners. PKD1 binds PKD2 to assemble the core receptor/channel complex, and also binds PRKX, RGS7, nephrocystin-1, the Dishevelled 2 DEP domain, and Jade-1; PC2, not PKD1 itself, directly binds Id2, with PKD1-dependent PC2 phosphorylation regulating the PC2-Id2 interaction.

The kidney development, embryonic placenta development, animal organ morphogenesis, regulation of cell cycle, placenta blood vessel development, and metanephric distal tubule morphogenesis rows are kept as non-core downstream phenotypes or signaling outputs, not additional direct PKD1 molecular mechanisms. The broad in utero embryonic development, chordate embryonic development, and expression-only human developmental rows are left undecided when the cached source does not verify the row-specific tissue claim.

The detection of mechanical stimulus row is left undecided. PKD1 is implicated in ciliary polycystin complexes and physical-stimulus biology, but this review did not find direct pressure-clamp, reconstitution, or heterologous-system evidence that PKD1 itself forms a mechanically gated pore.

Bare GO:0005515 protein-binding rows were removed under the repository protein-binding policy. The core PKD1-PKD2 coiled-coil binding rows were accepted, while secondary C-tail partner binding rows were kept as non-core when the evidence named the partner class.

## AI review follow-up: ciliary mechanosensation

The inherited GO:0050982 detection of mechanical stimulus row was left UNDECIDED rather than kept. Nauli et al. 2003 found that kidney epithelial cells from mice lacking functional PC1 formed cilia but lost Ca2+ influx in response to physiological fluid flow [source: PMID:12514735 "Cells isolated from transgenic mice that lack functional PC1 formed cilia but did not increase Ca(2+) influx in response to physiological fluid flow."]. Delling et al. 2016 later used Arl13b-mCherry-GECO1.2 to measure Ca2+ inside primary cilia and reported no cilia-specific Ca2+ influx under physiological or highly supraphysiological flow [source: PMID:27007841 "Cilia-specific Ca(2+) influxes were not observed in physiological or even highly supraphysiological levels of fluid flow."]. Together, the accessible literature does not establish detection of mechanical stimulus for human PKD1.

OpenScientist could not be run for the PKD1/GO:0050982 function hypothesis because the provider is unavailable in this environment: `OPENSCIENTIST_API_KEY` is not configured.

## Endothelial flow signaling by PC-1 and PC-2

MacKay et al. measured cation current in freshly isolated mouse arterial
endothelial cells and dilation in pressurized mesenteric arteries. Deleting
endothelial Pkd1 removed surface clusters of both proteins and reduced the
flow-evoked current. Acetylcholine still dilated the arteries. Loss of Pkd2
or of both genes produced a similar deficit in dilation to flow. These
experiments support the PC-1/PC-2 complex as a transducer in a defined vascular
response. The authors left direct force gating and a contribution from cilia
open. The renal ciliary detection question above therefore remains a separate
experimental question. [Mouse flow study, PMID:35229718](https://pmc.ncbi.nlm.nih.gov/articles/PMC8933003/) · [Endothelial flow module](../../../modules/polycystin_endothelial_flow_vasodilation.yaml)

## Flow-induced nuclear export of HDAC5 in mouse renal epithelium

Xia et al. followed two tagged proteins in mouse embryonic kidney cells. After flow stimulation, wild-type cells exported HDAC5-GFP while FLAG-MEF2C stayed nuclear. Pkd1-null cells retained HDAC5-GFP in the nucleus. This identifies a positive regulatory role for PC1 in the renal epithelial response. Figure 2A did not test PC1 as a nuclear transport factor or identify the molecule that initially detects force. [Xia et al., Figure 2A](https://doi.org/10.1242/dev.049437)

Both human protein-export annotations trace back to the same mouse Pkd1 IMP record from that experiment (UniProtKB:O08852). The proposed term for both is GO:0046827, positive regulation of protein export from nucleus. This downstream response is inferred for human PKD1 by orthology. [Mouse source annotation](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=UniProtKB%3AO08852&goId=GO%3A0006611&goUsage=exact)

## Polycystin-1 at renal epithelial cell contacts

In normal adult human kidney cortex, Figure 8e,f shows endogenous polycystin-1 colocalizing with E-cadherin on the sides of adjacent tubular epithelial cells. The abstract assigns the broader basolateral staining to polycystin-2. The BHF-UCL IDA should therefore name the lateral plasma membrane (GO:0016328). The experiment localizes polycystin-1 without measuring channel activity at the junction. [Foggensteiner et al., Figure 8](https://doi.org/10.1681/ASN.V115814)

The Ensembl IEA already names that lateral surface. Its source is an RGD IDA for rat Pkd1. Kleymenova et al. found that rat renal cells lacking Tsc2 lost lateral membrane polycystin-1 despite retaining both normal Pkd1 alleles. The human microscopy independently corroborates this tissue-specific localization. [Kleymenova et al.](https://doi.org/10.1016/S1097-2765(01)00226-X)

On 2027-01-01, QuickGO returned GO:0005886 (plasma membrane) among the ancestors of each term over `is_a` and `part_of`. Neither list contained the other term. The proposed change from GO:0016323 to GO:0016328 therefore corrects the anatomical site across two distinct GO classes. [Basolateral ancestors](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0016323/ancestors?relations=is_a%2Cpart_of) · [Lateral ancestors](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0016328/ancestors?relations=is_a%2Cpart_of)
