# RpmH (PP_0009, P0A161)

I searched Europe PMC for rpmH, PP_0009, P0A161 and ribosomal protein L34 under Pseudomonas putida and Pseudomonas alloputida. The search and the deposited structural comparison distinguish native detection from experiments on its homologs.

Weimer et al. identified bL34 in the KT2440 proteome. “Transcriptomic and proteomic changes during bio-electrochemical fermentation of P. putida KT2440 on glucose.” [PMID:39261865](https://pubmed.ncbi.nlm.nih.gov/39261865/) Additional file 3, Table S1, row 972 reads “rpmH | PP_0009 | P0A161 | 50S ribosomal protein L34 | 0.070825666 | -0.177467614 | -0.30152595”. Values are log2 LFQ measurements in three controls. [Table excerpt](rpmH-bioinformatics/PMID_39261865-Table-S1.tsv)

In the CbrB study, Table 1 lists the locus in a promoter analysis. “The ID, annotation of the gene downstream the selected promoter region, fold enrichment of the peak, functional category and selected DNA fragments and peak coordinates in the P. putida KT2440 reference genome (GCF_000007565.1_ASM756v1) are shown.” [PMID:30557364](https://pubmed.ncbi.nlm.nih.gov/30557364/) The row starts “1PP0009rpmH 50S ribosomal protein L342.33Translation8847952488609424”. This provides locus context.

Basu et al. resolved a P. aeruginosa 70S initiation complex. “Here, we report cryo-electron microscopy (cryo-EM) structures of the 70S-IC from Pseudomonas aeruginosa bound to compact IF2-GDP and initiator tRNA.” [PMID:35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/) PDB 7UNR entity 55 identifies its bL34 chain. The observed chain matches KT2440 at 39 of 44 positions. [Chain comparison](rpmH-bioinformatics/RESULTS.md)

Akanuma et al. tested subunit joining after loss of bL34. “To elucidate the biological functions of the ribosomal protein L34, which is encoded by the rpmH gene, the rpmH deletion mutant of Bacillus subtilis and two suppressor mutants were characterized.” [PMID:25182490](https://pubmed.ncbi.nlm.nih.gov/25182490/) “In vitro experiments on subunit association demonstrated that 50S subunits that lacked L34 could form 70S ribosomes only at a high concentration of Mg(2+).” [PMID:25182490](https://pubmed.ncbi.nlm.nih.gov/25182490/) Whether the same magnesium dependence holds in KT2440 is open.

## Mapping provenance

The two InterPro signatures identify bL34 and its conserved site. The translation row also cites UniRule UR000036477 (version 31), which lists `"id": "GO:0006412"` and has a bacterial, non-fragment MF_00391 branch. Its other branch covers chloroplast proteins. The KT2440 locus satisfies the bacterial branch. [UniRule](../../../rules/unirule/UR000036477/UR000036477.json) · [InterPro2GO mappings](../../../rules/arba/_interpro2go.txt)

```text
InterPro:IPR000271 Large ribosomal subunit protein bL34 > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR000271 Large ribosomal subunit protein bL34 > GO:translation ; GO:0006412
InterPro:IPR000271 Large ribosomal subunit protein bL34 > GO:ribosome ; GO:0005840
InterPro:IPR020939 Large ribosomal subunit protein bL34, conserved site > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR020939 Large ribosomal subunit protein bL34, conserved site > GO:translation ; GO:0006412
InterPro:IPR020939 Large ribosomal subunit protein bL34, conserved site > GO:ribosome ; GO:0005840
```

GO:0022625 includes the bacterial 50S subunit, and GO:0002181 describes protein synthesis in the cytoplasm. [GO:0022625](https://www.ebi.ac.uk/QuickGO/term/GO:0022625) · [GO:0002181](https://www.ebi.ac.uk/QuickGO/term/GO:0002181)

The FEBA service was unavailable. The independent research report is outstanding because Perplexity was unavailable and the Claude Code fallback lacked authentication.
