# Human PIPOX

## Enzymology

The cloned human enzyme oxidizes L-pipecolate and sarcosine. In patients with peroxisome biogenesis disorders the selective accumulation of L-pipecolate identifies the substrate most dependent on this pathway in vivo. Independent human liver fractionation assigned peroxide production from L-pipecolate to a peroxisomal oxidase. Human prostate cell studies also support sarcosine metabolism by PIPOX. These findings support a physiological secondary activity, without making PIPOX the principal route for sarcosine disposal. [Dodt et al.](https://pubmed.ncbi.nlm.nih.gov/10642506/) · [Wanders et al.](https://pubmed.ncbi.nlm.nih.gov/2572224/) · [Khan et al.](https://pubmed.ncbi.nlm.nih.gov/23633921/)

Human PIPOX has a flavoprotein nucleotide-binding fold and a C-terminal AHL import signal. The mouse donor Q9D826 has direct annotations from an isotope-tracing and peroxisome-isolation study in brain. The low activity in mouse brain peroxisomes supports the organelle assignment in the donor. The human tissue survey detected PIPOX in liver and kidney. [Human tissue survey](https://pubmed.ncbi.nlm.nih.gov/11330064/) UniProt flags the species attribution of the earlier sox cDNA in PMID:9045710, so observations of rabbit kidney fractions from that report are not treated as human experiments. [IJlst et al.](https://pubmed.ncbi.nlm.nih.gov/10772957/) · [Posset et al.](https://pubmed.ncbi.nlm.nih.gov/25214427/) · [Original sox report](https://pubmed.ncbi.nlm.nih.gov/9045710/)

## Reactome participants

The human ContentService records identify the physical entity at each step. The strings in backticks are display names from the catalyst and nested input/output participant records checked on 2026-12-17.

- R-HSA-6783880 has catalyst activity `L-pipecolate oxidase activity of PIPOX [peroxisomal matrix]`. [Catalytic event](https://reactome.org/content/detail/R-HSA-6783880)
- R-HSA-9033236 has input `PEX5S,L:Cargo protein [cytosol]`. Its cargo set includes `PIPOX [cytosol]`. [Docking event](https://reactome.org/content/detail/R-HSA-9033236)
- R-HSA-9033235 has nested input member `PIPOX [cytosol]` and output cargo member `PIPOX [peroxisomal matrix]`. [Translocation event](https://reactome.org/content/detail/R-HSA-9033235)

## PAINT and mapping evidence

At PTN000860739 human PIPOX is itself a seed on all four assertions. Human and mouse are one-to-one SF46 orthologs. The Eumetazoa placement crosses nematode duplication PTN000103135. One daughter, PTN000103136, contains the four SF17 proteins. Their GO:0008115 IBAs all derive from PTN000860739 and the human seed. The two other GO:0008115 rows are electronic EC 1.5.3.1 mappings. The PANTHER SF17 name favors sarcosine turnover, while the placement across the duplication remains a prediction. [C. elegans SF17 member](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q8WSW2) PANTHER 19.0 full-length leaf sequences show terminal AHL for human Q9P0Z9 and mouse Q9D826 and TPA for C. elegans SF17 protein Q8WSW2. A terminal tripeptide alone cannot establish localization or substrate specificity. The human measurements support the human calls independently of the unresolved coverage of the deeper branches.

ARBA00027079 includes the joint InterPro condition IPR006076, IPR036188 and IPR045170 for GO:0016647. All three signatures occur in Q9P0Z9. The curated catalytic reactions directly identify the oxygen acceptor and amine substrate. [UniProt rule](https://rest.uniprot.org/arba/ARBA00027079)

QuickGO returned 25 annotations for UniProtKB:Q9P0Z9. The request with optional display fields failed with HTTP 500. The accession query without optional fields returned all 25 rows, which were passed to the project seeder with labels from the GO cache. Perplexity was unavailable. Literature and database research for this review was done manually.
