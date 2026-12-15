# MTHFS

## Reaction and compartments

Purified human liver MTHFS uses MgATP to return 5-formyl-THF to the active one-carbon pool. The liver enzyme has higher affinity for the polyglutamate substrate. Reduced activity in patient fibroblasts coincides with substrate accumulation. [PMID:3801490 “The enzyme has a higher affinity for its pentaglutamate substrate”](https://pubmed.ncbi.nlm.nih.gov/3801490/) · [PMID:30031689 “5-formyl-THF, was elevated 30-fold in patient fibroblasts”](https://pubmed.ncbi.nlm.nih.gov/30031689/)

Human liver fractionation identified catalysis in the mitochondrial matrix as well as a larger extramitochondrial pool. HPA054177 stains the cytosol of A-431, MCF-7 and U2OS cells, and Reactome places the polyglutamate reaction there. Neither assay distinguishes the two splice products. [PMID:7766710 “MTHFS activity was identified in the matrix of mitochondria purified from human liver biopsies.”](https://pubmed.ncbi.nlm.nih.gov/7766710/) · [Human Protein Atlas](https://www.proteinatlas.org/ENSG00000136371-MTHFS/subcellular) · [Reactome](https://reactome.org/content/detail/R-HSA-6801342)

Human liver MTHFS requires magnesium for turnover, and the human ADP-bound structure 3HY6 includes magnesium. UniProt assigns the individual Mg²⁺ sites at residues 154 and 189 by similarity (ECO:0000250). Cofactor use is captured with the cyclo-ligase reaction. A separate GO:0000287 annotation would add no independent role for magnesium binding. [Human liver kinetics](https://pubmed.ncbi.nlm.nih.gov/3801490/) · [3HY6](https://www.rcsb.org/structure/3HY6) · [UniProt features](https://www.uniprot.org/uniprotkb/P49914/entry#function)

In the two compound-heterozygous patients reported by Rodan et al., the shared p.Arg145Gln substitution maps to the ATP-binding region spanning residues 145–153. The fibroblast measurements reflect both alleles in each patient. [PMID:30031689](https://pubmed.ncbi.nlm.nih.gov/30031689/) · [UniProt P49914 features](https://www.uniprot.org/uniprotkb/P49914/entry#function)

## Ligands and pathway boundaries

GO defines GO:0005542 as “Binding to folic acid, pteroylglutamic acid.” Field et al. cite weak competitive inhibition by this oxidized ligand in earlier human assays. That is evidence for binding in vitro, with uncertain physiological relevance. Human MTHFS structures directly show the reduced ligands 10-formyl-THF and the N5-iminium phosphate intermediate. Both GO:0005542 rows are retained as non-core under the same substrate-binding convention used for human DHFR. Their assay evidence concerns reduced folates. The chemical scope of the GO term is recorded as an ontology question. [QuickGO definition](https://www.ebi.ac.uk/QuickGO/term/GO:0005542) · [PMID:16365037, Results, p. 4217](https://doi.org/10.1074/jbc.M510624200) · [3HY3, 10-formyl-THF](https://www.rcsb.org/structure/3HY3) · [3HY4, intermediate](https://www.rcsb.org/structure/3HY4)

Field et al. measured inhibition constants of 150 nM for 10-formyl-THF and 30 nM for its triglutamate using mouse MTHFS. Their human neuroblastoma isotope-tracer experiment showed increased flux through de novo purine synthesis. MTHFS can supply the folate pool upstream. A separate purine biosynthetic process annotation would require evidence that MTHFS performs a step in that pathway, such as direct cofactor delivery to a purine transformylase. The tracer result leaves that mechanism open. [PMID:16365037](https://pubmed.ncbi.nlm.nih.gov/16365037/)

The human cloning study assigns the enzyme to an interconversion of substituted folates. No free formate enters or leaves its reaction. The human cell overexpression study measured increased release of a folate degradation product. This connects the enzyme to turnover of the folate pool while the ligase reaction preserves the folate backbone. The yeast FAU1 experiment tested whether an auxotroph could use folinic acid. Human MTHFS performs the corresponding salvage reaction. [PMID:8522195 “the intracellular conversion of 5-formyltetrahydrofolate to other reduced folates”](https://pubmed.ncbi.nlm.nih.gov/8522195/) · [PMID:12764149 “elevated generation of p-aminobenzoylglutamate in culture medium”](https://pubmed.ncbi.nlm.nih.gov/12764149/) · [PMID:11923304](https://pubmed.ncbi.nlm.nih.gov/11923304/)

## Phylogeny and source coverage

MTHFS is the sole reviewed human member in the PTHR23407 inventory. Its SF1 leaf lies outside the paired IF1 losses of ligase activity and folate-cycle participation. All 28 GOA rows, including the two separate PLCL2 interactions, are present in the review. The Perplexity Lite research run was unavailable in the configured client. These notes draw on primary papers, PAINT, Reactome, the Human Protein Atlas and the curated UniProt entry.

The GOA snapshot names GO:0035999 “folate cycle.” The repository ontology uses its exact synonym “tetrahydrofolate interconversion” for the same identifier. The existing source rows preserve the GOA label.

For the mitochondrial proteomics row, Table S1B includes P49914 in group 4900. The adjacent TSV reproduces the first four columns of the header and row 666 from worksheet “(B) MitoCoP (1,134 genes).” Workbook SHA-256 is `10690847c50567e11055d474fbe265fe5d699384f38437acd95734f0a87a9183`. [PMID:34800366, Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)
