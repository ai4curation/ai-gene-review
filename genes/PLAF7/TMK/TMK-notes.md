# 3D7 thymidylate kinase

Q8I4S1 (PF3D7_1251300) phosphorylates dTMP to dTDP, a precursor of dTTP. PfTMK also phosphorylates dGMP. Kandeel and Kitade report apparent Km values of 22 µM for TMP and 30 µM for dGMP. UniProt identifies FCR-3 as the source strain for that study. GOA cites it directly on four annotations of the 3D7 entry, three GeneDB IDAs and one UniProt EXP. [Kandeel and Kitade, PMID:18477629](https://pubmed.ncbi.nlm.nih.gov/18477629/) · [UniProt record, reference 2](TMK-uniprot.txt)

## Substrate specificity

Whittingham et al. report the following values in Table 1. Catalytic efficiency is in the authors’ units. Where UniProt provides a verbatim quote for an annotation row, the value was cross-checked against this table. [Original Table 1](https://figures.semanticscholar.org/3e84fc9d0575c4d19d3069088749b97e965fe553/4-Table1-1.png) · [PMID:20353400](https://pubmed.ncbi.nlm.nih.gov/20353400/) · [UniProt kinetic parameters](TMK-uniprot.txt)

| PfTMK substrate | Apparent Km (µM) | kcat (s⁻¹) | kcat/Km (mM⁻¹ s⁻¹) |
| --- | ---: | ---: | ---: |
| dTMP | 10.7 ± 0.5 | 4.9 ± 0.1 | 460 |
| dGMP | 12.6 ± 0.6 | 4.7 ± 0.2 | 370 |
| GMP | 253 ± 24 | 0.30 ± 0.01 | 1.2 |
| dUMP | 155 ± 10 | 6.2 ± 0.4 | 40 |

PfTMK phosphorylates dGMP about 310 times more efficiently than ribo-GMP (370/1.2). For dUMP, the roughly elevenfold efficiency difference from dTMP arises from its higher apparent Km despite its higher turnover number. These assays cannot establish net cellular dUDP synthesis. Independent studies explicitly identify GMP as a phosphate acceptor. [Kandeel et al., PMID:19126267](https://pubmed.ncbi.nlm.nih.gov/19126267/)

The parasite has a separate guanylate kinase, PfGK (PFI1420w, now PF3D7_0928900, PTHR23117:SF13). Kandeel et al. found a 22-fold preference for GMP over dGMP by catalytic efficiency. This identifies a dedicated enzyme for ribo-GMP phosphorylation. PfTMK's measured GMP activity is reproducible, but its cellular contribution to GDP formation is unestablished. PfTMK phosphorylates dGMP at about 81% of its efficiency for dTMP. Independent kinetic and binding measurements support its secondary dGMP activity. Neither within-enzyme ratio measures how much dGDP each enzyme supplies in vivo. [PfGK assay, PMID:18374996](https://pubmed.ncbi.nlm.nih.gov/18374996/) · [3D7 guanylate kinase](https://www.ncbi.nlm.nih.gov/gene/813564) · [PANTHER PfGK assignment](https://www.pantherdb.org/services/oai/pantherdb/geneinfo?geneInputList=Q8I2M1&organism=36329) · [PfTMK kinetics and binding, PMID:31934749](https://pubmed.ncbi.nlm.nih.gov/31934749/)

GMP phosphorylation consumes GMP and yields GDP. Phosphorylating dGMP yields dGDP. Neither forward reaction synthesizes ribo-GMP. UniProt assigned the three GO:0006177 process rows on the same date as the corresponding GO:0004385 activity rows. The reactions warrant checking the direction of the process term. The common assignment date does not by itself establish how the term was chosen. [Source annotations](TMK-goa.tsv)

## PAINT and localization

PANTHER 19.0 places Q8I4S1 in PTHR10344:SF1. It is a seed at PTN000038985, including for the dUDP process. Its own assay measures dUMP turnover and supplies no independent evidence of cellular dUDP flux. A loss of dTMP kinase activity in the separate CMPK2 branch is off the parasite path. The plant and yeast nuclear seeds bracket PTN000038987, which contains PfTMK. The plant and rat mitochondrial seeds instead group four edges below that PAINT node at PTN008498144, outside the PfTMK lineage. PAINT also records a separate mitochondrial loss in fungi. For both compartments, none of the cited parasite enzyme studies localizes endogenous TMK. [Family review](../../../interpro/panther/PTHR10344/PTHR10344-review.yaml) · [PAINT assertions](../../../interpro/panther/PTHR10344/PTHR10344-paint.tsv) · [Tree placement](TMK-phylo.yaml)
