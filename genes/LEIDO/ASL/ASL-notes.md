# ASL evidence notes

## Reaction and compartment

A7LBL3 is the ASL entry that includes locus LDBPK_040440 and accession ABS11226.1 from EF999429. The earlier native-enzyme specificity study examined adenylosuccinate synthetase and lyase together. The cached record for that paper contains bibliographic metadata only. Boitz et al. resolve the two reactions individually. ADSS makes adenylosuccinate from salvaged IMP, and ASL releases AMP and fumarate. Figure 8 measures turnover of adenylosuccinate by purified recombinant ASL. Fractionation and microscopy in Fig. 9B–D place ASL in the cytosol. The substrate and localization assays directly support the core function. [Boitz et al., Figs. 8–9](https://pmc.ncbi.nlm.nih.gov/articles/PMC3610970/) · [Spector et al.](https://pubmed.ncbi.nlm.nih.gov/468834/) · [UniProt A7LBL3](https://www.uniprot.org/uniprotkb/A7LBL3/entry)

## Pathway specificity

Figure 7 of Boitz et al. shows complementation of a bacterial purB defect. This supports the ability to cleave SAICAR in a cell with a complete purine-ring synthesis pathway. Evidence for endogenous SAICAR turnover in L. donovani is lacking. The authors explicitly discuss why the ancestral reaction can persist in a purine auxotroph. Figure 1 places parasite ASL downstream of IMP. GO:0044208 defines AMP production *from* IMP, whereas GO:0006189 defines construction of the purine ring *to make* IMP. The former fits this enzyme even though both GO labels use “de novo”. The pathway phenotype, purified-enzyme assay and direction of the reaction support the physiological assignment. [Boitz et al., Figs. 1, 7 and 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC3610970/) · [GO:0044208](https://www.ebi.ac.uk/QuickGO/term/GO:0044208) · [GO:0006189](https://www.ebi.ac.uk/QuickGO/term/GO:0006189)

## Candidate PAINT request

The QuickGO accession queries returned six electronic rows for A7LBL3 and two IBA rows for the L. major ASL ortholog Q9U0T7. The latter inherits GO:0004018 and GO:0006163 from PTN009169798. The local PTHR43411 PAINT table lists the matching IBD assertions. The release also contains a cytosol node, PTN000154671, scoped to Gammaproteobacteria. The cytosolic location proposed here rests on L. donovani fractionation and microscopy. Ask PAINT to check terminal coverage for the two shared-node terms if LEIDO is added to the export. [A7LBL3 annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=A7LBL3) · [Q9U0T7 annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q9U0T7)

I checked the Boitz primary paper, the ASL accession, the InterPro2GO mappings, the PANTHER family and the two species’ annotations manually after Falcon and Perplexity were unavailable.
