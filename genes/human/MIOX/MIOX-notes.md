# MIOX evidence notes

## Human enzyme and compartment

Recombinant human MIOX cleaves the myo-inositol ring using molecular oxygen. The product is D-glucuronate, which enters the glucuronate–xylulose pathway in mammals. Structural work placed a substrate analogue at the diiron center. EPR of human MIOX detected a mixed-valent center containing one ferrous and one ferric ion. These are two oxidation states within one catalytic center. [Thorsell et al., especially Figures 5 and 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC3258897/) and [Arner et al.](https://pubmed.ncbi.nlm.nih.gov/15504367/).

Reactome assigns the human MIOX reaction to the cytosol. Its catalystActivity display name is `inositol oxygenase activity of MIOX:2xFe2+ [cytosol]`. This supplies a compartment for the modeled reaction. The human UniProt location field gives cytoplasm by similarity. The experimental oxidation-state assignment comes from spectroscopy. [Reactome event and catalyst record](https://reactome.org/ContentService/data/query/R-HSA-5678327).

## Mouse NADPH annotations and porcine inclusion bodies

QuickGO traces both NAD(P)-linked activity terms on mouse Q9QXN5 to PMID:10944187. Yang et al. measured NADPH binding by recombinant mouse RSOR using fluorescence quenching and dye-affinity chromatography (Figure 6). They left kinetic properties and substrate specificity for future study. The human clone was identified in the same paper. There is no human alcohol-to-aldehyde or alcohol-to-ketone turnover assay in this paper. A subsequent study explicitly distinguishes human and porcine MIOX from the NADPH-binding mouse protein in its Discussion. [Mouse primary study](https://pmc.ncbi.nlm.nih.gov/articles/PMC27618/), [cross-species discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC3149351/), and [mouse GO annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=UniProtKB%3AQ9QXN5).

QuickGO assigns the pig inclusion-body IDA to Q8WN98 and PMID:11716759. The insoluble inclusion bodies contained inactive recombinant porcine MIOX expressed in bacteria. Arner et al. isolated active enzyme from the soluble fraction. This observation concerns the expression host and gives no endogenous mammalian inclusion-body location. [Results accompanying Figure 4](https://doi.org/10.1042/bj3600313) and [pig source annotation](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=UniProtKB%3AQ8WN98&goId=GO%3A0016234).

## Family scope

The human protein is a seed for both IBD assertions at PTN000287291. The process seeds cluster within Bilateria. The molecular-function seeds also include three Arabidopsis oxygenases. Plant tracer experiments in MIOX1 and MIOX2 insertion mutants link myo-inositol consumption to production of cell-wall precursors. The shared biochemical step can therefore be assigned at the root without transferring the downstream plant or mammalian pathway. [Kanter et al.](https://pubmed.ncbi.nlm.nih.gov/15660207/).

Source review was manual. The configured research provider required a separate Claude Code session. The publication caches supply abstract quotations, and the linked primary articles and Reactome participant record supply the additional assay and compartment context above.
