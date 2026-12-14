# PDI8 evidence notes

The reviewed UniProt entry A0A125YQJ0 uses the gene symbol PDI for TGME49_211680. Wang et al. call the protein TgPDI8. Moen and Moreno call the corresponding GT1 product TgPDIA3 (TGGT1_211680). The ME49 GOA export was fetched using PDI8 as the folder alias. [UniProt entry](https://www.uniprot.org/uniprotkb/A0A125YQJ0/entry) · [Moen and Moreno](https://pmc.ncbi.nlm.nih.gov/articles/PMC13170237/)

## Evidence sources

Wang et al. and Moen and Moreno were used directly as the research starting point because both studies examine the PDI8 locus. The review draws on these primary articles without a separate provider-generated research report.

The fresh `just fetch-pmid 41919918` run retrieved and accepted the PMC full text as XML. For the shared publication record we retained the PubMed metadata and abstract, leaving the detailed experimental methods in the original article. The cache fields `full_text_available: false` and `abstract_only` describe the committed copy. Its abstract matches the generated record byte for byte. Both quotations used in the three full-text requests were checked against paragraph 2 of the Discussion in PMC13170237.1, which reports recombinant GFP refolding and explains that native GFP lacks a disulfide bond. The requests let a reviewer verify those passages against the linked article. [Moen and Moreno, Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC13170237/#s3)

## Protein folding and the limits of the assay

Wang et al. provide genetic evidence for the importance of the thioredoxin domains. The 2026 study also reports direct, recombinant GFP refolding. GFP lacks a native disulfide bond, so fluorescence recovery cannot assign an individual disulfide exchange reaction to either domain. This narrower chemical question remains open. The curated EC assignment in UniProt traces to the characterized Neospora homolog. [Wang et al.](https://pubmed.ncbi.nlm.nih.gov/39162526/) · [Moen and Moreno, Fig. 2 and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC13170237/)

## Compartment and stress response

The root ER annotation rests on microscopy. The luminal inference additionally uses the cleavable signal peptide, a soluble mature chain and retention dependent on a terminal retrieval signal. The paper gives a different coordinate range for GEEL than the reviewed 471-residue UniProt sequence, where it occupies the final four residues. The comparison uses its terminal position in each record. [Wang et al., Fig. 1](https://pubmed.ncbi.nlm.nih.gov/39162526/) · [UniProt entry](https://www.uniprot.org/uniprotkb/A0A125YQJ0/entry)

QuickGO lists protein folding (GO:0006457) among the is_a/part_of ancestors of protein folding in endoplasmic reticulum (GO:0034975). Response to endoplasmic reticulum stress (GO:0034976) is absent from that closure. The folding and ER redox results do not settle whether TgPDI8 acts in a response to an imposed stress. The stress annotation remains undecided. [QuickGO ancestor query](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0034975/ancestors?relations=is_a,part_of)
