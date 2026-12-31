# HEATR6 experimental records

## Human mRNA interactome capture

Baltz et al., Table S1, worksheet `identified proteins`, row 587. The excerpt preserves columns B–F and L. [Publisher’s supplementary workbook, PMID:22681889](https://ars.els-cdn.com/content/image/1-s2.0-S1097276512004376-mmc1.xls). SHA-256 `9a41f6a82fb688fa3bd3437030c9ea6be460e2eafb85b532babb331fe577553e`.

```tsv
Class	Protein.ID	RefSeq	Offical gene symbol	Uniprot	Functional Group
II	IPI00464999	NP_071353	HEATR6	Q6AI08;Q0VD96	candidate mRNA binder
```

The Results define the class II threshold as “a 3-fold enrichment in two experiments (class II)”. Figure 4C reports the individual tests on BTF3, C16orf80 and PRDX1. [Baltz et al., Results and Figure 4](https://www.sciencedirect.com/science/article/pii/S1097276512004376)

## RBPbase study-specific entries

The three excerpts below reproduce columns A (symbol), B (gene ID) and the indicated study columns from worksheet 1 of each RBPbase workbook. Each uses the experiment performed in that species. Study identifiers and short names were checked against the [RBPbase study index](https://apps.embl.de/rbpbase/data/RIC_STUDIES.Rda) (SHA-256 `9b84664f080b9cf5a3128c48a05e2e078605829ac174872c1e08985422f6398a`). These entries index the published experiments and do not constitute independent replication of them.

### Human HEK293

Baltz et al., PMID:22681889. Row 15814, column D, `Hs_HEK293-RIC` (`RBPBASE000000007.1`, Hs_Baltz2012). [Human workbook](https://apps.embl.de/rbpbase/data/RBPbase_Hs_DescriptiveID.xlsx). SHA-256 `59822792d71641b1b5baccf0cf572f4752c599ce1baa0288431264f5a1b1bd46`.

```tsv
HEATR6	ENSG00000068097	YES
```

### Mouse HL-1 cardiomyocytes

Liao et al., PMID:27452465. Row 31704, columns G and H, `Mm_HL-1-RIC` and `Mm_HL-1-RBDmap` (`RBPBASE000000017.1` and `RBPBASE000000018.1`). [Mouse workbook](https://apps.embl.de/rbpbase/data/RBPbase_Mm_DescriptiveID.xlsx). SHA-256 `cac4e1ea6b7d3f35086f4b3350868005b0d2f21ea4b24d2ce9da6446ab085462`.

```tsv
Heatr6	ENSMUSG00000000976	YES	no
```

Liao et al. report a capture hit for Heatr6 in Table S3, worksheet `Table S3`, row 973 (A–D). The capture column is marked `+` and the RBDmap column is empty. Table S2 lists one Heatr6 peptide in the released fraction, worksheet `Table S2. "Rpep"`, row 976 (A–F and Q reproduced below). It lists no Heatr6 peptide in the Npep or candidate Npep worksheets. [Primary Table S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC4977271.1/mmc4.xlsx) (SHA-256 `47a5faa650140faa2a8953f91b621927c00ee30734b843ac4da44c146240c290`) · [Primary Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC4977271.1/mmc3.xlsx) (SHA-256 `2f55fd9f978378cbabad7afdf1c9403176200b4916fc951996f93cf82034d8bd`)

```tsv
Q6P1G0	ENSMUSG00000000976	Heatr6	SEDTTDFLEFK	1056	1066	Rpep
```

### Drosophila embryos

Wessels et al., PMID:27197210. Row 2946, column E, `Dm_embryos-RIC` (`RBPBASE000000006.1`, Dm_Wessels2016). [Fly workbook](https://apps.embl.de/rbpbase/data/RBPbase_Dm_DescriptiveID.xlsx). SHA-256 `9743c5d890fb3394be206449e74e1bfd092944b0213d5dbe15c536732f14b74f`.

```tsv
CG16989	FBgn0025621	YES
```

## Human Protein Atlas immunofluorescence

The HEATR6 record reports “Localized to the mitochondria.” with approved reliability. The two columns below reproduce the cellLine and location values from each ICC/IF data entry for antibody HPA062157. [HEATR6 subcellular images](https://www.proteinatlas.org/ENSG00000068097-HEATR6/subcellular) · [HPA gene record](https://www.proteinatlas.org/ENSG00000068097.xml). XML SHA-256 `891f17acbb19622923b2052532531ea88c2f3e21f4d97eeeb477e4ba9afc2a20`.

```tsv
cellLine	location
MCF-7	mitochondria
Rh30	mitochondria
U2OS	mitochondria
```
