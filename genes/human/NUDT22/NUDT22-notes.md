# NUDT22 evidence notes

Human NUDT22 cleaves UDP-glucose and UDP-galactose. The sugar 1-phosphate and UMP products distinguish hydrolysis of the pyrophosphate linkage from removal of an intact nucleotide diphosphate. The GOA annotation extension names both assayed inputs (CHEBI:58885 and CHEBI:66914). The UDP-glucose-bound structure shows an N-terminal domain that recognizes UDP. [Human enzyme and structure](https://pubmed.ncbi.nlm.nih.gov/29413322/)

Production of UMP from UDP-glucose contributes to pyrimidine salvage in human cells. Loss of NUDT22 reduces pyrimidine supply and uridine supplementation rescues replication fork progression. The contribution to salvage is the enzyme's own reaction. [Cellular salvage study](https://pubmed.ncbi.nlm.nih.gov/36871087/)

Arabidopsis AtNUDX9 hydrolyzes GDP-mannose. The plant study also reports earlier tests in which UDP-glucose activity was undetectable. The human assays establish UDP-sugar hydrolysis. They do not establish the fate of GDP-mannose in human cells. The restricted node below contains the donor and its closest release-tree relative. [Plant substrate assays](https://pubmed.ncbi.nlm.nih.gov/26049160/)

The PANTHER 19.0 TreeGrafter bundle supplies the node map and topology. In `PAINT_Annotations/PAINT_Annotatations_TOTAL.txt`, the PTHR31835 persistent ID PTN004887786 maps to AN110. In `Tree_MSF/PTHR31835.tree`, the corresponding Newick subtree is `(AN111:0.120,AN112:0.072):0.200[&&NHX:Ev=0>1:S=Brassicaceae:ID=AN110]`. The leaf records following the tree give the organisms and accessions. [PANTHER 19.0 TreeGrafter bundle](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz)

PTN004887786 maps to AN110 (Brassicaceae). Its two immediate children are AN111 (BRACM, M4DNY1) and AN112 (ARATH, Q8VYR2).

PTN004887786 | Brassicaceae | ARATH, BRACM

The Human Protein Atlas localization record for ENSG00000149761 gives the following result. The imaging experiment does not localize UDP-sugar hydrolysis. [HPA subcellular data](https://www.proteinatlas.org/ENSG00000149761-NUDT22/subcellular)

NUDT22 | Subcellular main location: Nucleoplasm | Reliability (IF): Enhanced

The interaction studies report protein pairs. The UniProt interaction section independently identifies the corresponding gene symbols and isoforms. An interaction by itself does not assign a biochemical role to NUDT22 in transcription or other partner functions. [Binary map](https://pubmed.ncbi.nlm.nih.gov/25416956/) · [Variant interaction survey](https://pubmed.ncbi.nlm.nih.gov/31515488/) · [HuRI](https://pubmed.ncbi.nlm.nih.gov/32296183/)

The Perplexity research provider was unavailable. The source comparisons above were completed manually.

## UMP salvage comparators

UCK1 | GO:0044206 or descendants | 2 annotations. [QuickGO query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO%3A0044206&goUsage=descendants&limit=25&geneProductId=Q9HA47)

UCK2 | GO:0044206 or descendants | 4 annotations. [QuickGO query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO%3A0044206&goUsage=descendants&limit=25&geneProductId=Q9BZX2)

NUDT22 | GO:0044206 or descendants | 0 annotations. [QuickGO query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO%3A0044206&goUsage=descendants&limit=25&geneProductId=Q9BRQ3)

Human UCK1 and UCK2 produce UMP by phosphorylating uridine. NUDT22 supplies the same product by hydrolyzing UDP-glucose. GO:0044206 is a descendant of pyrimidine nucleotide salvage (GO:0032262) and UMP biosynthetic process (GO:0006222). The NUDT22 GOA extract contains no biological process row, and the production GO-CAM index contains no activity for Q9BRQ3. [GO term](https://www.ebi.ac.uk/QuickGO/term/GO:0044206)
