# FAM194C source records

## Tagged cDNA localization

Lecat et al. (PMID:25759509) published a clone-specific results database. Entry 375 cross-references the original Simpson screen (PMID:11256614) and the Stadler antibody comparison (PMID:23435261). The cDNA AL136781 and historical Swiss-Prot accession Q9H0I7 both map to the current Q8ND61. The page reports results for each method separately. Source https://www.gfpcdnalive-gpcr.cnrs.fr/detail/375.html (2026-12-26).

The following ten field/value pairs are the first ten rows of the published results table. On 2026-12-27 the source HTML had SHA-256 `059c5d195691a479f120363be9cf958249949072b2fa8315b662804589ec0bc2`. To reproduce them, parse entry 375 with BeautifulSoup and print `tr.th.get_text(strip=True)` and `tr.td.get_text(strip=True)` for each of `soup.select("table tr")[:10]`.

Clones | htes3_17n18

cDNA ID | AL136781

Swissprot ID | Q9H0I7

Name | c3orf20

Full Name | Uncharacterized protein C3orf20

Biological Process | Unknown integral membrane protein- mislocalized

Endogenous localisation in Stadler et al. 2013 | IF PM/Focal adhesion

Fusion orientation | CFP-ORF

Localisation in Simpson et al. 2000 | cyt/PM/agg

Localisation during screening | cyt + periN

LIFEdb GO reference https://geneontology.org/GO_REF/0000054

GO Cellular Component terms are manually assigned by curators studying fluorescence microscope images of cells labelled with GFP-fused cDNAs.

## BIRC6 co-purification

IntAct MITAB 2.7 records for Q8ND61 and Q9NR09 citing Huttlin et al. (PMID:33961781). Columns 14, 1, 2, 7 and 9 identify the interaction, proteins, assay, and publication. Source https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/id:Q8ND61?format=tab27 (2026-12-26).

intact:EBI-54801550|imex:IM-29278-17541 | uniprotkb:Q8ND61 | uniprotkb:Q9NR09 | psi-mi:"MI:0007"(anti tag coimmunoprecipitation) | pubmed:33961781|imex:IM-29278|doi:10.1016/j.cell.2021.04.011

intact:EBI-54947498|imex:IM-29278-23169 | uniprotkb:Q8ND61 | uniprotkb:Q9NR09 | psi-mi:"MI:0007"(anti tag coimmunoprecipitation) | pubmed:33961781|imex:IM-29278|doi:10.1016/j.cell.2021.04.011
