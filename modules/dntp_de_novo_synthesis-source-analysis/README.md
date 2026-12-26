# Iowa II ribonucleotide reductase records

`NCBITaxon_353152-RNR.tsv` is the unedited UniProtKB search response retrieved on 2026-12-26 with the command below. The RefSeq column links each Iowa II locus to its protein accession. Both small chains have the same PANTHER subfamily assignment.

```sh
curl -fGsS 'https://rest.uniprot.org/uniprotkb/search' \
  --data-urlencode 'query=(accession:Q5CX98 OR accession:Q5CXK7 OR accession:A3FPS5) AND organism_id:353152' \
  --data-urlencode 'fields=accession,gene_names,protein_name,xref_refseq,xref_panther' \
  --data-urlencode 'format=tsv'
```

Figure 2 places XP_627447 (cgd6_690) in R2_e1 and XP_001388304 (cgd6_700) in R2_e2. The tree distinguishes their roles more finely than the shared PTHR23409:SF18 assignment. [PMID:24046025 “The R2_e2 clade was sister to the eukaryotic standard R2 proteins (R2_e1) across all analyses, and the joint R2_e1 + R2_e2 clade had support of 99 % BS/1.00 PP.”] [Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3824934/figure/Fig2/)

The corresponding gene reviews cover cgd6_1950 (R1), cgd6_690 (R2_e1), and cgd6_700 (R2_e2). [Large-chain review](https://github.com/ai4curation/ai-gene-review/pull/10040) · [Small-chain reviews](https://github.com/ai4curation/ai-gene-review/pull/10054)
