# Squalene synthase in CBS 138

Nakayama et al. identify CgERG9 by comparison with S. cerevisiae ERG9. Their measured endpoints separate biochemical activity (Table 1) from the cellular sterol profile (Table 2). The wild-type microsomal assay establishes native squalene synthase activity. Neither the fraction nor that assay determines the exact compartment or physiological cofactor preference. [Nakayama et al., PMID:10952588](https://pmc.ncbi.nlm.nih.gov/articles/PMC90078/)

The purified S. cerevisiae enzyme converts farnesyl diphosphate through presqualene diphosphate to squalene with NADPH. This supplies the biochemical interpretation of the species-specific activity measurement. The Rhea entries for NADH and NADPH in Q9HGZ6 do not establish their relative use in CBS 138. [Reference-enzyme characterization, PMID:8323279](https://pubmed.ncbi.nlm.nih.gov/8323279/)

The S. cerevisiae donor's membrane IDA rests on microsomal solubilization. Its ER and ER membrane annotations have separate sources. This distinction matters for the general membrane transfer and explains why the location of the native CBS 138 enzyme is described as predicted. [Yeast microsomal activity, PMID:350878](https://pubmed.ncbi.nlm.nih.gov/350878/)

## Squalene synthase reference tree

PTN000179322 joins the S. cerevisiae Erg9 leaf P29704 and the Eremothecium gossypii leaf Q752X9. The PTHR11626 protein table assigns CBS 138 Q9HGZ6 to SF2. The release tree lacks a separate leaf for Q9HGZ6. Its GOA annotation names an internal graft point.

In PANTHER 19.0 the path to the graft is PTN001700951 → PTN000179294 → PTN000179295 → PTN000179296 → PTN000907895 → PTN000907896 → PTN000179320 → PTN000179321 → PTN002267375 → PTN000907898 → PTN000179322. The family PAINT table assigns squalene synthase activity and farnesyl diphosphate metabolism at PTN001700951, ER membrane at PTN000179294 and ergosterol biosynthesis at the fungal node PTN000907895. The cholesterol biosynthesis assertion on PTN000907885 lies outside this path.

For reproduction, call `PantherRelease(database_path).tree("PTHR11626")` with the 19.0 database. Resolve `tree.an_of["PTN000179322"]`, convert its lineage to persistent node identifiers with `tree.ptn_of`, then inspect the two child nodes’ long identifiers.
