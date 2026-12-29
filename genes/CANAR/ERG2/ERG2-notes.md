# ERG2 evidence notes

[NCBI Gene 312329294](https://www.ncbi.nlm.nih.gov/gene/312329294) identifies ERG2 as B9J08_03826 in B8441. The UniProtKB record uses the locus tag. A0A2H0ZC88 and its four electronic GOA rows are the reviewed target.

The B8441 Erg2 GOA record has no PAINT IBA. The two TreeGrafter annotations are electronic grafts onto reference node PTN001280221. That distinction matters because the parent PTHR10868 family includes metazoan sigma receptors as well as fungal enzymes. The B8441 sequence matches the fungal Erg2 references over their lengths. Ashman et al. linked S. cerevisiae ERG2 to this isomerization step (PMID:1779709). Moebius et al. state the assignment as background (PMID:8988026). Natter et al. localized yeast lipid-metabolism proteins by GFP microscopy (PMID:15716577); the Erg2-specific ER membrane attribution comes from P32352. No B8441 assay is asserted here.

## Species-specific evidence checked on 20 December 2026

I searched PubMed for the current and older species names, the gene symbol, the enzyme name and the B8441 locus tag. The first query returned 11 abstracts. A narrower query for catalysis or localization returned zero. Full-text searches for both species names with Erg2, fecosterol, episterol, sterol isomerase and ER localization also retrieved pathway and proteomics studies.

```text
("Candida auris"[tiab] OR "Candidozyma auris"[tiab]) AND (ERG2[tiab] OR "C-8 sterol isomerase"[tiab] OR B9J08_03826[All Fields])
("Candida auris"[tiab] OR "Candidozyma auris"[tiab]) AND (ERG2[tiab] OR "sterol isomerase"[tiab]) AND (localization[tiab] OR endoplasmic[tiab] OR fecosterol[tiab] OR episterol[tiab])
```

Zamith-Miranda et al. reported native Erg2 protein abundance in C. auris MMC1 and MMC2 (Figure 3 and Table S4). This gives species-specific evidence of expression. Neither that measurement nor a whole-cell sterol profile identifies the enzyme responsible for a particular conversion. I found no direct C. auris Erg2 substrate-turnover study or endogenous Erg2 localization measurement in B8441. The yeast gene study, the P32352 reaction record and the fungal tree placement support the activity inference. The ER membrane assignment rests on yeast localization plus target sequence hydropathy. [Primary proteomics study](https://doi.org/10.1128/mSystems.00257-19)

QuickGO returned four rows for A0A2H0ZC88 on the same date. Two came from TreeGrafter. Neither assigns a molecular function, although the GO:0000247 IBD lies on the graft lineage. This documents a candidate missing electronic assignment. The snapshot and genealogy do not identify which propagation or release step explains the omission. [QuickGO record](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=A0A2H0ZC88)
