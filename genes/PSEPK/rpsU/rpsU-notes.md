# RpsU (PP_0389, P0A165)

Searches for rpsU, PP_0389 and 30S ribosomal protein S21 with KT2440, Pseudomonas putida or Pseudomonas alloputida identified native expression and proteomic measurements. I found no initiation assay on purified KT2440 bS21. The worklist assigns it to the bacterial ribosome group.

In KT2440, Weimer et al. identified RpsU by proteomics during growth-condition comparisons. “Transcriptomic and proteomic changes during bio-electrochemical fermentation of P. putida KT2440 on glucose.” “Additionally, the abundance of 27 structural ribosomal proteins decreased, with reductions up to 24-fold, as observed for RpsU (PP_0389), a component of the small 30 S ribosomal subunit (Fig. 6, Additional file 3, Table S1).” The identities and three control LFQ measurements are in row 335. [PMID:39261865](https://pubmed.ncbi.nlm.nih.gov/39261865/) · [Primary data](rpsU-bioinformatics/PMID_39261865-Table-S1.tsv)

The E. coli small subunit places S21 in contact with the 3′ end of 16S rRNA. “RNA-protein cross-links were introduced into E. coli 30S ribosomal subunits by treatment with methyl p-azidophenyl acetimidate.” “Protein S21 is cross-linked to the 3'-terminal dodecanucleotide of the 16S RNA.” [PMID:2437527](https://pubmed.ncbi.nlm.nih.gov/2437527/)

S21-deficient particles failed to translate both natural templates. The authors localized the defect to initiation for MS2 RNA. “The function of ribosomal protein S21 in protein synthesis has been examined by (a) inactivation of S21 in situ with specific antibodies and (b) the use of 30-S subunits reconstituted in the absence of S21.” “The results from the two approaches are consistent, 30-S subunits treated with anti-S21 or lacking S21 are still active in the translation of poly(U) or poly(A, G, U).” “They are not active in the translation of MS2 RNA or Escherichia coli mRNA.” “The defect of S21-deficient 30-S ribosomes can be traced back to their inability to bind MS2 RNA at the initiation step of protein synthesis.” “Addition of S21 to S21-deprived subunits restores the MS2-RNA-dependent initiation complex formation.” [PMID:7028483](https://pubmed.ncbi.nlm.nih.gov/7028483/)

Labeled E. coli S21 retained activity. The authors also measured affinity for isolated particles, including 50S. “Escherichia coli ribosomal protein S21 was labeled at its single cysteine group with a fluorescent probe.” “Labeled S21 showed full activity in supporting MS2 RNA-dependent binding of formylmethionyl-tRNAf to 30S ribosomal subunits.” “Fluorescence anisotropy measurements and direct analysis on glycerol gradients demonstrate conclusively that labeled S21 binds to 50S ribosomal subunits as well as to 30S and 70S particles.” [PMID:6388639](https://pubmed.ncbi.nlm.nih.gov/6388639/)

The MC4100 cytosolic fraction contains bS21 (Additional file 2, row 366, “RS21_ECOLI | P02379 | 30S ribosomal protein S21”). “Combining the results from both types of MS instruments with protein and peptide pre-fractionation [see Additional file 1] further improved identification coverage and resulted in a total of 1655 proteins of the cytosolic lysate of E. coli MC4100, grown in rich medium.” [PMID:18304323](https://pubmed.ncbi.nlm.nih.gov/18304323/) [Table S2](rpsU-bioinformatics/PMID_18304323-Table-S2.tsv)

## Comparator annotations

The bacterial small-subunit comparators on main were E. coli bS1 (rpsA) and P. aeruginosa uS4 (rpsD). Neither snapshot assigns GO:0002183 or GO:0006413. E. coli bS1 carries GO:0002181 (cytoplasmic translation), and the initiation factor IF-2 (infB) carries GO:0006413. For bS21, the loss and restoration of MS2 initiation establish what the 30S particle requires. Whether bS21 directly recruits native KT2440 mRNA remains open, so the process annotation stops at cytoplasmic translation. [bS1](../../ECOLI/rpsA/rpsA-goa.tsv) · [uS4](../../PSEAE/rpsD/rpsD-goa.tsv) · [IF-2](../../ECOLI/infB/infB-goa.tsv) · [S21 add-back, PMID:7028483](https://pubmed.ncbi.nlm.nih.gov/7028483/)

## Mapping provenance

The imported MF and CC rows use the bS21 family and its conserved site. The translation row also names UniRule UR000035393, version 30, which assigns `"id": "GO:0006412"` to non-fragment bacterial MF_00358 hits. ARBA00026971 is the source of the imported cytoplasm row. [UniRule](../../../rules/unirule/UR000035393/UR000035393.json) · [InterPro2GO](../../../rules/arba/_interpro2go.txt)

```text
InterPro:IPR001911 Small ribosomal subunit protein bS21 > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR001911 Small ribosomal subunit protein bS21 > GO:translation ; GO:0006412
InterPro:IPR001911 Small ribosomal subunit protein bS21 > GO:ribosome ; GO:0005840
InterPro:IPR018278 Small ribosomal subunit protein bS21, conserved site > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR018278 Small ribosomal subunit protein bS21, conserved site > GO:translation ; GO:0006412
InterPro:IPR018278 Small ribosomal subunit protein bS21, conserved site > GO:ribosome ; GO:0005840
```

Perplexity was unavailable and the Claude Code fallback lacked authentication. Independent provider research remains outstanding. FEBA was unavailable for this lookup.
