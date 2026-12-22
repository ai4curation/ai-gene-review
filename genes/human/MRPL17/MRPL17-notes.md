# MRPL17 annotation decisions

## Large-subunit assignment

IPR000456 and IPR036373 identify the bacterial-type large-subunit ribosomal protein bL17 and its structural superfamily. Both are present in MRPL17. Their distribution across ribosome types supports the large subunit without specifying its compartment. [Source](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR000456/)

Pulse–chase proteomics places bL17m in the early A1 subassembly with mL45, bL19m and mL39. The mL45 component anchors the mitochondrial ribosome to the inner membrane. The mature bL17m chain is embedded in the ribosomal particle on the matrix side. [Source](https://pubmed.ncbi.nlm.nih.gov/38992089/)

In 7QI4, residues 9–162 of chain O match the human MRPL17 sequence. The protein makes 69 distinct residue-pair contacts within 4 Å of 16S rRNA. Asp116 OD2 contacts the ribose O2′ of G2453 at 2.61 Å, and Arg13 NH2 contacts C2663 OP1 at 2.47 Å. [Source](https://www.rcsb.org/structure/7QI4)

## The LYST interaction and binary screens

In Table 3 of Tchernev et al., three recovered LIP2 clones map to the LYST bait fragment spanning cDNA nucleotides 6586–7449. The fragments containing the named BEACH and WD40 domains are different baits. The LIP2 experiment therefore localizes an interaction to a LYST region without establishing specificity for a defined folded domain. [Source](https://doi.org/10.1007/BF03402003)

UniProt flags a frameshift in the reported LIP2 translation AAG49441.1 (AF141338). Residues 18–184 of that translation match residues 9–175 of canonical MRPL17 without gaps or mismatches. This covers the entire mature ribosomal chain, although the amino termini of the precursor and the cloned product differ. [Source](https://www.ebi.ac.uk/ena/browser/view/AF141338)

HuRI reports human MRPL17 (Q9NRX2) with HNRNPF (P52597). IntAct records the pair by validated two-hybrid assay as EBI-24528908, alongside the array and pooled-prey measurements. [Source](https://www.ebi.ac.uk/intact/interaction/EBI-24528908)

HuRI reports human MRPL17 (Q9NRX2) with UBTD2 (Q8WUN7). IntAct records the pair by validated two-hybrid assay as EBI-24640841, alongside the array and pooled-prey measurements. [Source](https://www.ebi.ac.uk/intact/interaction/EBI-24640841)

MitoCoP Table S1 separates Q9NRX2 (group 10768, row 636) from E9PKV2 (group 1508, row 635). Gene-level row 563 combines them. The 142 residues of E9PKV2, encoded by ENST00000532203, match Q9NRX2 residues 1–58 and 82–165. In 7QI4 the intervening canonical segment 59–81 makes 11 residue-pair contacts with bL19m and two with 16S rRNA within 4 Å. The same segment contacts bL19m in 6ZM5 and 5OOM (10 pairs in each). The structural assignment is thus specific to a product containing this segment. Detection in a mitochondrial protein group leaves incorporation of the shorter product unresolved. [Protein Atlas transcripts](https://www.proteinatlas.org/ENSG00000158042-MRPL17/isoform) · [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx) · [7QI4](https://www.rcsb.org/structure/7QI4) · [6ZM5](https://www.rcsb.org/structure/6ZM5) · [5OOM](https://www.rcsb.org/structure/5OOM)

The LYST interaction used a third sequence, the deposited LIP2 clone AAG49441.1. Its residues 18–184 match all 167 residues of the mature Q9NRX2 chain. The three prey clones in Table 3 start at nucleotides 1, 10 and 21. They were recovered with the same LYST bait in the reverse two-hybrid screen. Figure 1 reports biochemical confirmation on other prey proteins. [LYST study](https://doi.org/10.1007/BF03402003) · [ENA AF141338](https://www.ebi.ac.uk/ena/browser/view/AF141338)
