# BIO1 (E9P9F6; non-S288C, SGD S000125018) notes

- Fetched with -u E9P9F6 (S288C lacks BIO1) [source: PMID:32276977 "the S. cerevisiae strain S288C is missing both the ScBIO1 and ScBIO6 genes"]
- BIO1+BIO6 restore prototrophy; BIO1 paralog of YJR154W [source: PMID:18073433 "BIO1 is a paralog of YJR154W, a gene of unknown function and adjacent to BIO6"]
- PhyH family [source: file:yeast/BIO1/BIO1-uniprot.txt "Belongs to the PhyH family."]; conserved 2OG/Fe oxygenase domain [source: PMID:32276977 "all Bio1 orthologs harbored a conserved 2-oxoglutarate- and iron(II)-dependent oxygenase superfamily domain (pfam03171)"]
- Function unresolved, O2-dependent [source: PMID:32276977 "identified Bio1, whose catalytic function remains unresolved"]; BioW-like ligase was only a hypothesis [source: PMID:32276977 "However, no evidence is available for the utilization of free pimelic acid by yeast"]
- ISS with/from P53559 = B. subtilis BioW (pimeloyl-CoA synthase) per UniProt REST lookup; BioW is not homologous to PhyH.

## Decisions
- EC-derived pimeloyl-CoA ligase IEA removed; ISS UNDECIDED; phytanoyl-CoA dioxygenase -> MODIFY to GO:0016706; fatty acid alpha-oxidation removed.
- Core: biotin biosynthetic process, no MF asserted.
