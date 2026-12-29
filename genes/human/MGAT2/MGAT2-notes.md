# MGAT2 curation notes

## 2026-12-29 — Substrate, compartment and pathway

Human MGAT2 (Q10469, GnT-II, EC 2.4.1.143) carries out the second GlcNAc branching reaction in the medial Golgi. MGAT1 places the first β1,2-linked GlcNAc on the α1,3 arm. Golgi α-mannosidase II trims the resulting glycan before MGAT2 accepts it. In the human GnT-II structure, the GlcNAc-bearing α1,3 arm occupies a recognition pocket, while the α1,6-linked mannose occupies the catalytic subsite. The incoming GlcNAc is linked β1,2 to that mannose. The same study resolved manganese and UDP in a donor-analog complex. [PMID:29666272](https://pubmed.ncbi.nlm.nih.gov/29666272/)

> These interactions are composed of a catalytic subsite that binds the Man-α1,6- monosaccharide acceptor and a distal exosite pocket that binds the GlcNAc-β1,2Man-α1,3Manβ- substrate "recognition arm."

Tan et al. expressed full-length human GnT-II in Sf9 insect cells. Purification, enzyme assay and product identification connected the cloned gene directly to the transfer reaction. In a separate cell-free system, GnT-I and a truncated human GnT-II fusion acted sequentially. The GnT-II product was a complex-type glycan, distinguished by mass spectrometry from its monoantennary precursor. [PMID:7635144](https://pubmed.ncbi.nlm.nih.gov/7635144/) · [PMID:36280670](https://pubmed.ncbi.nlm.nih.gov/36280670/)

> The full-length coding region of GlcNAc-T II has been expressed in the baculovirus/Sf9 insect cell system, the recombinant enzyme has been purified to near homogeneity with a specific activity of about 20 mumol.min-1.mg-1 and the product synthesized by the recombinant enzyme has been identified by high-resolution 1H-NMR spectroscopy and mass spectrometry.

> Using 1 as a primer, glycan elaboration with GlcNAc was carried out by sequential treatment with purified Sx-Δ29HsGnTI and Sx-Δ29HsGnTII, yielding hybrid-type glycan 2 (also known as G0-GlcNAc) and complex-type glycan 3 (G0), respectively, as evidenced by MALDI-TOF MS analysis of each reaction (Fig. 4b). [PMID:36280670](https://pubmed.ncbi.nlm.nih.gov/36280670/)

The sequence predicts a type II membrane anchor. Human GnT-II VN and VC fusion proteins gave a Golgi-localized bimolecular fluorescence complementation signal, and Human Protein Atlas antibody HPA056824 independently labelled the Golgi in A-431, U-251MG and U2OS cells. GnT-II self-association was competed by tagged GnT-II. These observations support an interaction under the expression conditions used. Its contribution to endogenous catalytic activity and its prevalence in native membranes remain open. The membrane-enrichment study of NK-like YTS cells resolves membrane association at the fraction level. [PMID:20378551](https://pubmed.ncbi.nlm.nih.gov/20378551/) · [Human Protein Atlas](https://www.proteinatlas.org/ENSG00000168282-MGAT2/subcellular) · [PMID:19946888](https://pubmed.ncbi.nlm.nih.gov/19946888/)

> Thus, in addition to the trans -Golgi enzymes SiaT and GalT, the medial Golgi enzymes GnTI and GnTII also assemble into Golgi-localized homodimers in live cells.

> The present study was initiated to define the composition of the membrane proteome of the Natural Killer (NK) like cell line YTS. [PMID:19946888](https://pubmed.ncbi.nlm.nih.gov/19946888/)

## Native human evidence

In a child with GnT-II deficiency, serum transferrin retained two N-linked glycans, each truncated to a single antenna. Fibroblast GnT-II activity was profoundly deficient. Subsequent genetic and recombinant protein studies identified catalytic-domain variants in two patients, documented reduced expression and loss of recombinant activity, and found reduced enzyme activity in mononuclear cells from heterozygous relatives. These observations connect failure of glycan maturation to MGAT2-CDG. The clinical neurological phenotype supplies no specific neural molecular function. [PMID:7944531](https://pubmed.ncbi.nlm.nih.gov/7944531/) · [PMID:8808595](https://pubmed.ncbi.nlm.nih.gov/8808595/)

> A profoundly deficient activity of the Golgi enzyme N-acetylglucosaminyltransferase II (EC 2.4.1.143) was demonstrated in fibroblasts.

> Both mutations caused both decreased expression of enzyme protein in a baculovirus/insect cell system and inactivation of enzyme activity. [PMID:8808595](https://pubmed.ncbi.nlm.nih.gov/8808595/)

## Annotation decisions

- The experimental process rows resolve Golgi apparatus N-glycan diversification (GO:0016258). Its parent, N-glycan processing (GO:0006491), is part of protein N-linked glycosylation (GO:0006487). MGAT2 thus performs a step in the encompassing process after the glycan is already attached to asparagine. The human protein is itself a PAINT seed, and its product assays resolve the inherited process to the same Golgi branching step. [GO:0016258](https://www.ebi.ac.uk/QuickGO/term/GO:0016258) · [GO:0006491](https://www.ebi.ac.uk/QuickGO/term/GO:0006491)
- The PANTHER 19.0 extract places human MGAT2 in PTHR12871:SF0 downstream of PTN000305532. Catalytic seeds span the animal and plant sides of that root. Process seeds lie in its bilaterian clade, and the human localization experiment seeds the Golgi membrane placement. The direct human experiments establish retention of all three properties in this species. [MGAT2 phylogeny](MGAT2-phylo.yaml)
- The EC, Rhea, InterPro and UniProt location mappings agree with the human enzyme chemistry and localization. The two generic membrane rows are covered by the accepted Golgi membrane annotations. The oligosaccharide biosynthesis mapping is retained as non-core context for elaboration of the protein-bound carbohydrate. The human study identifies the acceptor directly: “We determined the structure of human MGAT2 as a Mn2+-UDP donor analog complex and as a GlcNAcMan3GlcNAc2-Asn acceptor complex to reveal the structural basis for substrate recognition and catalysis.” [PMID:29666272](https://pubmed.ncbi.nlm.nih.gov/29666272/) [Mapping and localization records](MGAT2-bioinformatics/records.tsv)
- The normal Reactome reaction and its disease counterpart describe an “alpha 1,4 branch” in the title or summation. The human enzyme structure resolves the α1,6-linked acceptor arm and the separate α1,3 recognition arm. Both event catalyst records specify the corresponding transferase. The disease event models disruption of the reaction by mutant enzyme. [R-HSA-975829](https://reactome.org/content/detail/R-HSA-975829) · [R-HSA-4793955](https://reactome.org/content/detail/R-HSA-4793955) · [PMID:29666272](https://pubmed.ncbi.nlm.nih.gov/29666272/)
- The cargo-specific Reactome event reuses the normal host enzyme and its Golgi location. The enclosing pathway explicitly identifies the lack of direct evidence for the individual host enzymes in this context. The viral protein processing assertion therefore exceeds the evidence for MGAT2. [R-HSA-9694548](https://reactome.org/content/detail/R-HSA-9694548)
