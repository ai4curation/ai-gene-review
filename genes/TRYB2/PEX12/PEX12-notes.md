# TbPEX12 curation notes

## 2026-12-17

- TrypTag identifies Tb927.10.15850 as PEX12, accession Q387S9. The C-terminal fusion was scored as glycosome in a record with five fields. The N-terminal fusion was scored as cytoplasmic points in a record with five fields. These are the two locus-specific atlas calls. [TrypTag locus record](https://tryptag.org/database/Tb927.10.15850.json) · [Atlas publication, PMID:36804636](https://doi.org/10.1038/s41564-022-01295-6)
- QuickGO lists glycosome membrane (GO:0046860) as a direct is_a child of peroxisomal membrane (GO:0005778). The direct glycosome membrane annotation is already present in GOA. [QuickGO hierarchy](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0046860/paths/GO:0005778?relations=is_a)
- All three GO-Central IBAs descend from PTN000306679. Q387S9 lies inside the clade spanned by the organization and membrane seeds. It is itself a membrane seed. The activator seeds sit on the opisthokont branch. The TRYB2 sequence is in SF0, across a later duplication from those orthologs. No PAINT loss was recorded on its path. This gene already receives IBA annotations in the terminal GOA export. [PANTHER tree and alignment summary](PEX12-phylo.yaml)
- The GO:0007031 annotation on the fly seed FBgn0031282 traces to Mast et al. Fig. 2. The study scored import of a GFP reporter bearing the matrix-targeting signal SKL. The parasite cargo-import experiment independently supports the same process. [Fly Pex12 annotation](https://www.ncbi.nlm.nih.gov/gene/33256) · [PMID:21669930](https://pubmed.ncbi.nlm.nih.gov/21669930/) · [PMID:16388862](https://doi.org/10.1016/j.bbamcr.2005.11.002)

### Evidence for the organization IBA

The six accessions in the PANTHER extract were checked against QuickGO for exact GO:0007031 annotations. Arabidopsis, fly, rat and worm have IMP rows. Human has IMP and IDA rows. The current yeast record has IBA and IEA at the exact term and experimental evidence at descendant terms including matrix import. The exact-term query describes the current annotations and does not reconstruct the historical PAINT input. [QuickGO seed annotations](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=Q9M841,Q9VPT5,O88177,Q04370,O00623,Q19189&goId=GO:0007031&goUsage=exact)

Fan et al. reported fewer peroxisomes after silencing Arabidopsis PEX12. This reduction in organelle number and the fly matrix reporter assay support retaining the organization IBD. The direct parasite phenotype remains evidence for the separately annotated matrix-import process. [Fan et al., PMID:16113209](https://pubmed.ncbi.nlm.nih.gov/16113209/) · [Mast et al., PMID:21669930](https://pubmed.ncbi.nlm.nih.gov/21669930/)
